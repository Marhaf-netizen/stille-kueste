# Testtreiber ohne Fenster: steuert gba.c, liest Position/Variablen aus dem RAM.
# Bauen: apt-get install libmgba-dev; gcc -O2 -o /tmp/gba tools/claude/headless/gba.c -lmgba
import subprocess, struct, json, re, os, bisect
from collections import deque
A, B, SEL, START, RIGHT, LEFT, UP, DOWN = 1, 2, 4, 8, 16, 32, 64, 128
ROOT = os.path.abspath(os.path.dirname(__file__) + '/../../..')
SHOTS = os.environ.get('SHOTS', '/home/claude/shots')

class Game:
    varoff, flagoff = 0x139C, 0x1270   # SaveBlock1.vars / .flags
    monsize = 0x230 // 4                # Groesse von gBattleMons / 4
    def __init__(self, rom=ROOT + '/pokeemerald.gba', exe='/tmp/gba'):
        os.makedirs(SHOTS, exist_ok=True)
        sav = [os.environ['SAV']] if os.environ.get('SAV') else []   # Spielstand (Flash), z. B. fuer --spielstand
        self.p = subprocess.Popen([exe, rom] + sav, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        nm = subprocess.run(['arm-none-eabi-nm', os.environ.get('ELF', ROOT + '/pokeemerald.elf')], capture_output=True, text=True).stdout
        self.sym = {l.split()[2]: int(l.split()[0], 16) for l in nm.splitlines() if len(l.split()) == 3}
        g = json.load(open(ROOT + '/data/maps/map_groups.json'))
        self.maps = {(i, j): m for i, n in enumerate(g['group_order']) for j, m in enumerate(g[n])}
        self.lay = {l.get('id'): l for l in json.load(open(ROOT + '/data/layouts/layouts.json'))['layouts']}
        self.battles = []; self.last = ()
        # v2.3.2: TEXTSHOTS=Label1,Label2,Praefix* macht in mash() je wartender Textbox dieser Labels einen Screenshot
        self.tshots = [s for s in os.environ.get('TEXTSHOTS', '').split(',') if s]
        if self.tshots:
            self.tlab = sorted((a, n) for n, a in self.sym.items() if '_Text_' in n)
            self.taddr = [a for a, n in self.tlab]; self.tdone = set(); self.tcount = {}
    def textshot(self):
        # Quelle der Box: msgbox-Text (sGlobalScriptContext.data[0]) oder Trainer-Intro (gTrainerBattleParameter.introTextA)
        n = None
        for src in (self.u(self.sym['sGlobalScriptContext'] + 100, 4), self.u(self.sym['gTrainerBattleParameter'] + 4, 4)):
            i = bisect.bisect_right(self.taddr, src) - 1
            if i >= 0 and any(self.tlab[i][1] == s or s.endswith('*') and self.tlab[i][1].startswith(s[:-1]) for s in self.tshots):
                n = self.tlab[i][1]; break
        if not n: return
        cur = lambda: (lambda a: self.u(a, 4) if a else 0)(self.u(self.sym['sFirstTextPrinter'], 4))
        p = cur()
        for _ in range(100):                       # warten, bis die Box fertig geschrieben ist
            self.run(6); q = cur()
            if q == p: break
            p = q
        if (src, p) in self.tdone: return
        self.tdone.add((src, p)); k = self.tcount.get(n, 0) + 1; self.tcount[n] = k
        self.shot(f'text_{n}_{k:02d}')
    def cmd(self, s):
        self.p.stdin.write(s + '\n'); self.p.stdin.flush(); return self.p.stdout.readline().strip()
    def run(self, n=1): self.cmd(f'r {n}')
    def key(self, k, hold=4, wait=12): self.cmd(f'k {k} {hold}'); self.run(wait)
    def mem(self, a, n): return bytes.fromhex(self.cmd(f'm {a:x} {n}'))
    def u(self, a, n): return int.from_bytes(self.mem(a, n), 'little')
    def shot(self, name):
        self.cmd(f's {SHOTS}/s.ppm')
        subprocess.run(['convert', f'{SHOTS}/s.ppm', '-filter', 'point', '-resize', '200%', f'{SHOTS}/{name}.png'])
    def save(self, n=0): self.cmd(f'S {n}')
    def load(self, n=0): self.cmd(f'L {n}')
    def intro(self):
        """Neues Spiel bis zur freien Bewegung zu Hause."""
        self.run(400)
        for i in range(400):
            cb = self.u(self.sym['gMain'] + 4, 4) & ~1
            naming = cb == self.sym.get('CB2_NamingScreen', 0) & ~1
            self.key(START if i < 6 or naming else A, 3, 25)
            if naming: self.run(20); self.key(A, 3, 60)
            if self.overworld() and self.map() in ('DewfordTown_House2', 'Grauwasser_Zimmer'): break
        while not self.scripting(): self.run(10)   # Truck-Sequenz aus Smaragd laeuft noch
        ok = self.mash()
        if self.map() == 'Grauwasser_Zimmer':      # v2.5.10: Weckszene mit Radio, dann die Treppe hinunter
            self.goto(7, 2)
            for _ in range(6):
                if self.map() != 'Grauwasser_Zimmer': break
                self.step(UP)
            self.run(60)
            for _ in range(100):
                if self.scripting(): break
                self.run(10)
            ok = self.mash()
        return ok
    def sb1(self): return self.u(self.sym['gSaveBlock1Ptr'], 4)
    def pos(self): return struct.unpack('<hh', self.mem(self.sb1(), 4))
    def map(self):
        a, b = self.mem(self.sb1() + 4, 2); return self.maps.get((a, b), (a, b))
    def var(self, v): return int(self.u(self.sb1() + self.varoff + (v - 0x4000) * 2, 2))
    def flag(self, f): return self.u(self.sb1() + self.flagoff + f // 8, 1) >> f % 8 & 1
    def overworld(self): return self.u(self.sym['gMain'] + 4, 4) & ~1 == self.sym['CB2_Overworld'] & ~1
    def scripting(self): return self.u(self.sym['sGlobalScriptContextStatus'], 1) != 2
    def outcome(self): return self.u(self.sym['gBattleOutcome'], 1)
    def free(self): return self.overworld() and not self.scripting()
    def mon(self, i):
        """Kampf-Pokemon i: (Art, Attacken, KP, Level, max. KP)"""
        a = self.sym['gBattleMons']; n = self.monsize
        m = self.mem(a + i * n, 48); u = lambda o: m[o] | m[o + 1] << 8
        return u(0), [u(12 + 2 * k) for k in range(4)], u(42), m[44], u(46)
    def choose(self):
        """Attackenwahl: Metallklaue (232), gegen Voltilamm Lehmschuss (341), sonst Aquaknarre (Platz 1)"""
        mv = self.mon(0)[1]; pp = self.mem(self.sym['gBattleMons'] + 37, 4)
        best = 341 if self.mon(1)[0] == 179 and 341 in mv else 232   # Lehmschuss gegen Voltilamm (v2.1)
        good = [i for i in (mv.index(best) if best in mv else 0, 0, 1, 2, 3) if pp[i]]
        self.cmd(f"w {self.sym['gMoveSelectionCursor']:x} {(good or [0])[0]:x}")
    def mash(self, limit=3000, shots=None, btn=A):
        """A druecken, bis der Spieler wieder frei ist. Gibt True bei Erfolg."""
        calm = 0; n = 0; was = False
        for i in range(limit):
            b = not self.overworld()
            if was and not b:
                self.battles.append((self.outcome(), *self.last))
                if self.outcome() == 2:              # Niederlage: Text und Heilung im Center
                    for _ in range(60): self.key(A, 3, 30)
            was = b
            if self.free():
                calm += 1
                if calm > 4: return True
                self.run(10); continue
            calm = 0
            if b and self.mon(0)[3] and self.mon(1)[3]: self.choose(); self.last = [self.mon(0)[2:], self.mon(1)[0], self.mon(1)[2:]]
            if self.tshots and not b: self.textshot()
            # v2.6.1: mit mehr als einem POKeMON fragt der Kampf beim Wechsel des Gegners "Tauschen?";
            # A fuehrt ins Team-Menue (dort haengt der Bot sonst fest) -> dort immer B
            im_team = self.u(self.sym['gMain'] + 4, 4) & ~1 == self.sym['CB2_UpdatePartyMenu'] & ~1
            self.key(B if im_team else btn, 3, 14)
            if shots and i % shots[1] == 0: self.shot(f'{shots[0]}_{n:03d}'); n += 1
        return False
    def grid(self):
        m = json.load(open(f'{ROOT}/data/maps/{self.map()}/map.json')); l = self.lay[m['layout']]
        w, h = l['width'], l['height']
        v = struct.unpack(f'<{w*h}H', open(ROOT + '/' + l['blockdata_filepath'], 'rb').read())
        return w, h, v
    def goto(self, x, y, avoid=(), tries=200, stop=None):
        """Laeuft mit BFS zum Ziel; Kaempfe und Texte werden weggedrueckt."""
        avoid = set(avoid); start = self.map()
        for _ in range(tries):
            if not self.free(): self.mash()
            if self.map() != start or (stop and stop()): return False
            p = self.pos()
            if p == (x, y): return True
            w, h, v = self.grid(); prev = {p: None}; q = deque([p])
            while q:
                c = q.popleft()
                if c == (x, y): break
                for k, dx, dy in ((UP, 0, -1), (DOWN, 0, 1), (LEFT, -1, 0), (RIGHT, 1, 0)):
                    n = (c[0] + dx, c[1] + dy)
                    if 0 <= n[0] < w and 0 <= n[1] < h and n not in prev and n not in avoid and (n == (x, y) or not v[n[1]*w+n[0]] >> 10 & 3):
                        prev[n] = (c, k); q.append(n)
            if (x, y) not in prev: raise RuntimeError(f'kein Weg {p}->{(x, y)}')
            c = (x, y)
            while prev[c][0] != p: c = prev[c][0]
            self.step(prev[c][1])
            for _ in range(3):
                if self.pos() != p or not self.free(): break
                self.run(20); self.step(prev[c][1])
            else: avoid.add(c)
        return False
    def step(self, k):
        p = self.pos(); self.cmd(f'k {k} 10'); self.run(10)
