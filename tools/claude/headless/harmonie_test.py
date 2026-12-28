# 28.12.2026 (Wunsch des Nutzers): Kraeuterfrau GESA im Uhlenwald heilt, und in der Halle der Harmonie
# startet bei jeder falschen Antwort ein Kampf gegen die ALTE / den ALTEN (ALMUT, BODO, WILMA).
# Start: spielstaende/10_julian.sav (Uhlenwald). Ablauf: Team verletzen, GESA (Nein, dann Ja) -> volle KP;
# nach LINDENHAG, Halle; je Station falsch antworten (Kampf, Station offen), noch einmal falsch (wieder Kampf),
# dann richtig. Funktionstest mit vollen KP im Kampf. Hilfen aus lindenhag_test.py.
# usage: harmonie_test.py [ROM]   Screenshots: $SHOTS/harmonie/
import sys, os, re
from collections import deque
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/harmonie'
os.environ.setdefault('TEXTSHOTS', 'Uhlenwald_Text_Gesa*,FortreeCity_Gym_Text_StilleNachKampf,FortreeCity_Gym_Text_GabeNachKampf')
from gba import *
from spielstand import lade
import drehtuer
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
F_STILLE, F_EINKLANG, F_GABE = 0x1DF, 0x1E0, 0x1E1
OPP = open(os.path.join(ROOT, 'include/constants/opponents.h')).read()
TF = lambda n: 0x500 + int(re.search(rf'#define {n}\s+(\d+)', OPP).group(1))
ALMUT, BODO, WILMA = TF('TRAINER_DAISUKE'), TF('TRAINER_HEIDI'), TF('TRAINER_BEAU')
ALTE = {'stille': (163, 285), 'einklang': (427, 133), 'gabe': (420, 764)}   # Hoothoot/Knilz, Haspiror/Evoli, Kikugi/Curelei
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def sichern():
    g.run(60); g.mash(btn=B); g.run(30)
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 4")
    g.key(START, 3, 40); g.key(A, 3, 60)
    for i in range(4): g.key(A, 3, 150)
    g.run(300); g.mash(btn=B); g.run(120)
def cross(k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()
def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')
def team():                                         # (Anzahl, Level des letzten)
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return n, g.u(p + (n - 1) * 100 + 84, 1)
def gefangen(nr): return g.u(g.sb1() + DEX_CAUGHT + (nr - 1) // 8, 1) >> ((nr - 1) % 8) & 1
_choose = Game.choose
import edda_hilfe
def choose_heil(self):                              # Funktionstest: KRABBY (im Kampf auf Lv 25) bleibt bei vollen KP
    if self.mon(0)[3] and self.mon(0)[3] < 25 and self.mon(0)[0] == 98: edda_hilfe.boost(self, 25)
    a = self.sym['gBattleMons']; mx = self.u(a + 46, 2)
    self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    for i in range(4): self.cmd(f'w {a + 38 + i:x} 14')
    for i in range(8): self.cmd(f'w {a + 24 + i:x} 6')
    _choose(self)
Game.choose = choose_heil

# --------------------------------------------------------------- Laufen mit Hoehenstufen und Figuren
def figuren():
    a = g.sym['gObjectEvents']; r = set()
    for i in range(16):
        m = g.mem(a + i * 0x24, 0x14)
        if m[0] & 1 and not m[2] & 1 and m[8] not in (0xFE, 0xFF):
            r.add((int.from_bytes(m[0x10:0x12], 'little', signed=True) - 7, int.from_bytes(m[0x12:0x14], 'little', signed=True) - 7))
    return r
def hoehe():
    a = g.sym['gObjectEvents']
    for i in range(16):
        m = g.mem(a + i * 0x24, 0x0C)
        if m[0] & 1 and m[2] & 1: return m[0x0B] & 0xF
    return 0
def goto_e(x, y, neben=False, tries=150):
    """BFS mit Hoehenstufen (Plattformen in LINDENHAG) und den Figuren aus dem RAM."""
    start = g.map()
    for _ in range(tries):
        if not g.free(): g.mash()
        if g.map() != start: return False
        p = g.pos()
        if (abs(p[0] - x) + abs(p[1] - y) == 1) if neben else p == (x, y): return True
        w, h, v = g.grid(); fig = figuren() - {(x, y)}
        s = (p[0], p[1], hoehe()); prev = {s: None}; q = deque([s]); ziel = None
        while q:
            c = q.popleft()
            if (abs(c[0] - x) + abs(c[1] - y) == 1) if neben else (c[0], c[1]) == (x, y): ziel = c; break
            for k, dx, dy in ((UP, 0, -1), (DOWN, 0, 1), (LEFT, -1, 0), (RIGHT, 1, 0)):
                nx, ny = c[0] + dx, c[1] + dy
                if not (0 <= nx < w and 0 <= ny < h) or (nx, ny) in fig: continue
                t = v[ny * w + nx]
                if t >> 10 & 3: continue
                e = t >> 12
                if e not in (0, 15) and c[2] not in (0, 15) and e != c[2]: continue
                n = (nx, ny, c[2] if e == 15 else e)
                if n not in prev: prev[n] = (c, k); q.append(n)
        if not ziel: raise RuntimeError(f'kein Weg {p}->{(x, y)}')
        c = ziel
        while prev[c][0] != s: c = prev[c][0]
        g.step(prev[c][1])
        for _ in range(3):
            if g.pos() != p or not g.free(): break
            g.run(20); g.step(prev[c][1])
    return False
def blick(x, y):
    p = g.pos(); return RIGHT if x > p[0] else LEFT if x < p[0] else DOWN if y > p[1] else UP
def talk(x, y, name=None, n=4, mash=True):
    goto_e(x, y, neben=True) if g.map() != 'FortreeCity_Gym' else goto_tuer(x, y, neben=True)
    g.run(10); g.cmd(f'k {blick(x, y)} 3'); g.run(20); g.key(A, 3, 60)
    if mash: g.mash(shots=(name, n) if name else None)
def menu_offen(name):
    a, f = g.sym['gTasks'], g.sym[name] & ~1
    return any(g.u(a + 40 * i, 4) & ~1 == f and g.mem(a + 40 * i + 4, 1)[0] for i in range(16))
def warte_menu(name='Task_HandleScrollingMultichoiceInput', shot=None):
    war_kampf = False
    for _ in range(800):
        if menu_offen(name) or (name == 'Task_HandleScrollingMultichoiceInput' and menu_offen('Task_HandleMultichoiceInput')): break
        kampf = not g.overworld()
        if war_kampf and not kampf: g.battles.append((g.outcome(), *g.last))
        war_kampf = kampf
        if kampf and g.mon(0)[3] and g.mon(1)[3]: g.choose(); g.last = [g.mon(0)[2:], g.mon(1)[0], g.mon(1)[2:]]
        g.key(A, 3, 20)
    else: return False
    g.run(20)
    if shot: g.shot(shot)
    return True
def waehle(i, shot=None, name=None):
    ok = warte_menu(shot=shot)
    for _ in range(i): g.key(DOWN, 3, 14)
    g.key(A, 3, 30)
    g.mash(shots=(name, 3) if name else None) if name is not False else None
    return ok
def jaodernein(ja, shot=None):
    ok = warte_menu('Task_HandleYesNoInput', shot)
    if not ja: g.key(DOWN, 3, 14)
    g.key(A, 3, 30)
    return ok

# --------------------------------------------------------------- Drehtueren in der Halle
def oris(): return tuple(g.mem(g.sb1() + g.varoff, 8))
def goto_tuer(x, y, neben=False, tries=20):
    for _ in range(tries):
        if not g.free(): g.mash()
        p = g.pos()
        if (abs(p[0] - x) + abs(p[1] - y) == 1) if neben else p == (x, y): return True
        weg = drehtuer.loese(p, (x, y), oris(), figuren() - {(x, y)}, neben)
        if weg is None: raise RuntimeError(f'Halle: kein Weg {p}->{(x, y)} {oris()}')
        tasten = {'N': UP, 'S': DOWN, 'W': LEFT, 'E': RIGHT}
        for r in weg:
            q = g.pos(); g.step(tasten[r])
            for _ in range(3):
                if g.pos() != q or not g.free(): break
                g.run(20); g.step(tasten[r])
            if not g.free() or g.pos() == q: break          # Kampf oder Text: neu planen
    p = g.pos(); return (abs(p[0] - x) + abs(p[1] - y) == 1) if neben else p == (x, y)

def kp():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return [(g.u(p + i * 100 + 86, 2), g.u(p + i * 100 + 88, 2)) for i in range(n)]
def verletzen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n): g.cmd(f'w {p + i * 100 + 86:x} 1'); g.cmd(f'w {p + i * 100 + 87:x} 0')

g = lade(HIER + '/spielstaende/10_julian.sav', ROM)
g.cmd(f"w {g.sb1() + g.varoff + (0x4021 - 0x4000) * 2:x} e7"); g.cmd(f"w {g.sb1() + g.varoff + (0x4021 - 0x4000) * 2 + 1:x} 3")
p0 = g.u(g.sym['gPlayerPartyPtr'], 4); g.cmd(f'w {p0 + 84:x} 64')     # SCHUTZ wirkt mit Level 100 vorn
print('Start', g.map(), g.pos(), flush=True)
sb2 = g.u(g.sym['gSaveBlock2Ptr'], 4); g.cmd(f'w {sb2 + 0x15:x} {g.u(sb2 + 0x15, 1) | 2:x}')   # Kampfstil FOLGE: keine Tausch-Abfrage
# Spielstand im Uhlenwald: Figurenliste stammt aus dem Spielstand (ohne GESA) -> Karte einmal neu betreten
g.goto(0, 26)
for _ in range(4):
    if g.map() == 'Deichweg': break
    g.step(LEFT); g.run(20)
g.run(40)
for _ in range(4):
    if g.map() == 'Uhlenwald': break
    g.step(RIGHT); g.run(20)
g.run(40); print('neu betreten', g.map(), g.pos(), flush=True)

# 1. GESA im Uhlenwald
verletzen(); check(all(h == 1 for h, m in kp()), f'Team verletzt: {kp()}')
talk(14, 22, mash=False); jaodernein(False, 'gesa_frage'); g.mash()
check(all(h == 1 for h, m in kp()), 'Nein: keine Heilung')
talk(14, 22, mash=False); jaodernein(True); g.mash(); g.shot('gesa_danach')
check(all(h == m for h, m in kp()), f'GESA heilt das Team: {kp()}')

# 2. nach LINDENHAG und in die Halle
g.goto(36, 6); talk(38, 7, None, 3)
g.goto(39, 6)
for _ in range(4):
    if g.map() == 'FortreeCity': break
    g.step(RIGHT); g.run(30)
g.mash()
check(g.map() == 'FortreeCity', f'in LINDENHAG: {g.map()} {g.pos()}')
goto_e(22, 12); g.step(UP); g.run(60); g.mash()
check(g.map() == 'FortreeCity_Gym', f'in der Halle: {g.map()} {g.pos()}')

def station(x, y, falsch, richtig, flag, trainer, name):
    for n in (1, 2):                                # zweimal falsch: jedes Mal ein Kampf
        k = len(g.battles); heilen()
        talk(x, y, mash=False); waehle(falsch, f'{name}_frage' if n == 1 else None, f'{name}_falsch{n}')
        check(len(g.battles) > k and g.battles[-1][0] == 1 and g.battles[-1][2] in ALTE[name], f'{name}: falsche Antwort {n} -> Kampf gegen die ALTE/den ALTEN gewonnen {g.battles[k:]}')
        check(not g.flag(flag), f'{name}: Station nach falscher Antwort noch offen')
    heilen(); talk(x, y, mash=False); waehle(richtig, None, f'{name}_richtig')
    check(g.flag(flag) == 1, f'{name}: richtige Antwort besteht die Station')
station(4, 14, 0, 1, F_STILLE, ALMUT, 'stille')       # Meer (falsch), Wald
station(10, 10, 2, 1, F_EINKLANG, BODO, 'einklang')   # Liegen (falsch), Heilen
station(1, 10, 1, 0, F_GABE, WILMA, 'gabe')           # Salz (falsch), Trank
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
