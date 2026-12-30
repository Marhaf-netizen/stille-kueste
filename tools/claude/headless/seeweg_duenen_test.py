# v2.5.13.3: SEEWEG (Riff im Westen, WAILMER-Sperre, vier neue Trainer) und WANDERDUENEN (neue Kacheln,
# drei Trainer, drei Items) ohne Fenster pruefen.
#  A  Start 31 (SEEWEG, surfend, Raetsel in der DUENENRUINE noch nicht geloest):
#     drei WAILMER liegen in der Durchfahrt (0-1, 65-67), Ansprechen zeigt den Text, kein Durchkommen;
#     JASPER, TJARDA, RIKLEF (im Wasser) und ANGLER BROER (Sandinsel) besiegt, Level 27-29
#  B  derselbe Lauf, Raetsel-Flag gesetzt (wie nach dem Raetsel), einmal auf die FUNKHOEHE und zurueck:
#     WAILMER weg, am Kartenrand (x 0) Text vom Nebel, LAPRAS dreht um
#  C  Start 19 (nach dem Raetsel): FLAG_SYS_REGIROCK_PUZZLE_COMPLETED ist im echten Spielstand gesetzt
#  D  Start 34 (WANDERDUENEN): GERRIT, TAMMO, ELSKE besiegt (Level 27-29), PUDERSAND, HYPERTRANK und
#     TM SANDSTURM aufgehoben, wilde POKeMON nur im welligen Sand -> spielstaende/36_duenen_seeweg.sav
# usage: seeweg_duenen_test.py [ROM]   Screenshots: $SHOTS/seeweg_duenen/
import sys, os, re, shutil
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/seeweg_duenen'
os.environ.setdefault('TEXTSHOTS', 'Seeweg_Text_Wailmer,Seeweg_Text_Westen,Seeweg_Text_JasperIntro,'
                      'Seeweg_Text_BroerPost,Wanderduenen_Text_TammoPost')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT, ROOT, Game
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

FLAGS = open(os.path.join(ROOT, 'include/constants/flags.h')).read()
def flagnr(name):
    m = re.search(rf'#define {name}\s+FLAG_UNUSED_0x([0-9A-Fa-f]+)', FLAGS)
    if m: return int(m.group(1), 16)
    m = re.search(rf'#define {name}\s+\(SYSTEM_FLAGS \+ 0x([0-9A-Fa-f]+)\)', FLAGS)
    if m: return 0x860 + int(m.group(1), 16)
    return int(re.search(rf'#define {name}\s+0x([0-9A-Fa-f]+)', FLAGS).group(1), 16)
def trainer_flag(name):
    t = open(os.path.join(ROOT, 'include/constants/opponents.h')).read()
    v = re.search(rf'#define {name}\s+(\w+)', t).group(1)
    if not v.isdigit(): v = re.search(rf'#define {v}\s+(\d+)', t).group(1)
    return 0x500 + int(v)
IDS = open(os.path.join(ROOT, 'include/constants/map_event_ids.h')).read()
def lid(name): return int(re.search(rf'#define {name} (\d+)', IDS).group(1))
OFFEN = flagnr('FLAG_SYS_REGIROCK_PUZZLE_COMPLETED')

def objekt(local):
    """Position der aktiven Figur mit dieser localId auf der aktuellen Karte oder None."""
    a = g.sym['gObjectEvents']
    for i in range(16):
        o = g.mem(a + i * 0x24, 0x14)
        if o[0] & 1 and o[8] == local and not o[2] & 1:
            return (int.from_bytes(o[0x10:0x12], 'little', signed=True) - 7,
                    int.from_bytes(o[0x12:0x14], 'little', signed=True) - 7)
    return None

def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

_choose = Game.choose
def choose_stark(self):              # Funktionstest: eigenes POKeMON im Kampf mit Werten 400
    a = self.sym['gBattleMons']
    if self.u(a + 4, 2) != 400:
        for o in (2, 4, 6, 8, 10): self.cmd(f'w {a + o:x} 90'); self.cmd(f'w {a + o + 1:x} 1')
    mx = self.u(a + 46, 2); self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    self.cmd(f"w {self.sym['gActionSelectionCursor']:x} 0")
    _choose(self)
Game.choose = choose_stark
_key = Game.key
def key_ohne_tausch(self, k, hold=4, wait=12):   # Frage "POKeMON tauschen?" fuehrt ins Team-Menue: dort B statt A
    if k == A and self.u(self.sym['gMain'] + 4, 4) & ~1 == self.sym['CB2_UpdatePartyMenu'] & ~1: k = B
    _key(self, k, hold, wait)
Game.key = key_ohne_tausch

def step_kurz(self, k):          # surfend nur kurz druecken, sonst rutscht LAPRAS zwei Felder weit (auch an Land)
    if self.u(self.sym['gPlayerAvatar'], 1) & 8: self.cmd(f'k {k} 4'); self.run(14)
    else: self.cmd(f'k {k} 10'); self.run(10)
Game.step = step_kurz
_goto = Game.goto
def goto_wasser(self, x, y, avoid=(), tries=200, stop=None):   # surfend nicht ueber die Sandinseln (dort steigt man ab)
    if self.map() == 'Seeweg' and self.u(self.sym['gPlayerAvatar'], 1) & 8:
        w, h, v = self.grid()
        avoid = set(avoid) | {(i % w, i // w) for i in range(w * h) if v[i] >> 12 != 1} - {(x, y)}
    return _goto(self, x, y, avoid, tries, stop)
Game.goto = goto_wasser

def cross(k, ziel):
    for _ in range(10):
        if g.map() == ziel: break
        g.step(k)
        if not g.free(): g.mash()
    g.run(40); g.mash()

def surft(): return g.u(g.sym['gPlayerAvatar'], 1) & 8 != 0

def aufs_wasser():
    """Von der Sandinsel wieder aufs Wasser: zum Wasser drehen, SURFER mit A."""
    import struct
    w, h, v = g.grid(); x, y = g.pos()
    for dx, dy, k in ((1, 0, RIGHT), (-1, 0, LEFT), (0, 1, DOWN), (0, -1, UP)):
        t = v[(y + dy) * w + x + dx]
        if not t >> 10 & 3 and t >> 12 == 1:
            g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
            for _ in range(40):
                if surft() and g.free(): break
                g.key(A, 3, 30)
            g.run(60); g.mash(btn=B); g.step(k); g.run(20)
            return surft()
    return surft()

def kaempfe(name, local, tid, nah):
    """In die Naehe (nah) gehen, dann zur Figur (sie laeuft evtl. umher), ansprechen, bis das Trainer-Flag gesetzt ist."""
    f = trainer_flag(tid); start = len(g.battles)
    try: g.goto(*nah)
    except RuntimeError as e:
        print('  ', e, 'frei', g.free(), 'Karte', g.map(), flush=True); g.shot(f'fehler_{name}')
        g.mash(btn=B)
        if g.map() == 'Seeweg': aufs_wasser()
        for k in (UP, DOWN, LEFT, RIGHT, UP):
            g.step(k); g.run(20)
            try:
                g.goto(*nah); break
            except RuntimeError: pass
    g.mash()
    for versuch in range(12):
        if g.flag(f): break
        p = objekt(local)
        if not p: break
        for dx, dy, k in ((1, 0, LEFT), (-1, 0, RIGHT), (0, 1, UP), (0, -1, DOWN)):
            try:
                if g.goto(p[0] + dx, p[1] + dy, tries=80) and objekt(local) == p:
                    g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 40); g.mash(); break
            except RuntimeError:
                continue
            if g.flag(f) or not g.free(): g.mash(); break
        heilen()
    g.mash(btn=B)
    stufen = [b[3][1] for b in g.battles[start:] if len(b) > 3]
    check(g.flag(f), f'{name} besiegt (Gegner-Level, auch wilde, {stufen})')
    party = open(os.path.join(ROOT, 'src/data/trainers.party')).read()
    i = party.index(f'=== {tid} ==='); lv = [int(l) for l in re.findall(r'Level: (\d+)', party[i:party.index('\n===', i + 5)])]
    check(lv and all(27 <= l <= 29 for l in lv), f'{name}: Team Lv 27-29 laut trainers.party ({lv})')

# ---------------------------------------------------------------- A
NUR_D = '--nur-duenen' in sys.argv
if NUR_D: g = None
else:
  g = lade(HIER + '/spielstaende/31_lapras20.sav', ROM)
  print('Start A:', g.map(), g.pos(), flush=True)
  check(g.map() == 'Seeweg' and not g.flag(OFFEN), f'SEEWEG, Raetsel offen: {g.map()} {g.flag(OFFEN)}')
  # Der Spielstand wurde auf dem SEEWEG gesichert und bringt die alten Figuren mit: einmal auf die FUNKHOEHE und zurueck
  g.goto(39, 72); cross(RIGHT, 'Funkhoehe'); cross(LEFT, 'Seeweg')
  check(g.map() == 'Seeweg', f'SEEWEG neu geladen: {g.map()} {g.pos()}')
  wailmer = [lid(f'LOCALID_SEE_WAILMER_{i}') for i in (1, 2, 3)]
  g.goto(4, 66); g.run(30)
  check([objekt(w) for w in wailmer] == [(1, 65), (1, 66), (1, 67)], f'drei WAILMER: {[objekt(w) for w in wailmer]}')
  g.goto(2, 66); g.run(30); g.shot('a_wailmer')
  g.cmd(f'k {LEFT} 3'); g.run(30); g.step(LEFT); g.run(20)
  check(g.pos() == (2, 66), f'kein Durchkommen an den WAILMER: {g.pos()}')
  g.key(A, 3, 60); g.mash(btn=A)
  check(g.tcount.get('Seeweg_Text_Wailmer', 0) > 0, 'Text der WAILMER')
  # Riff statisch: vom Meer aus ist der Westrand (x 0) nur in der Durchfahrt (y 65-67) erreichbar
  from collections import deque
  w, h, v = g.grid(); seen = {(20, 40)}; q = deque(seen)
  while q:
      x, y = q.popleft()
      for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
          if 0 <= n[0] < w and 0 <= n[1] < h and n not in seen and not v[n[1] * w + n[0]] >> 10 & 3:
              seen.add(n); q.append(n)
  rand = sorted(y for x, y in seen if x == 0)
  check(rand == [65, 66, 67], f'Westrand nur in der Durchfahrt erreichbar: {rand}')
  sued = sorted(x for x, y in seen if y == h - 1)
  check(not sued, f'Suedrand geschlossen (v2.5.13.6): {sued}')
  if not surft(): aufs_wasser()
  heilen()
  kaempfe('RIKLEF', lid('LOCALID_SEE_RIKLEF'), 'TRAINER_SPENCER', (22, 66))
  # ANGLER BROER (13,57) steht auf der Sandinsel und schaut nach rechts: von (17,57) an Land springen, er sieht einen
  fb = trainer_flag('TRAINER_JONAH'); start = len(g.battles)
  g.goto(19, 57); g.mash()
  for _ in range(6):
      if g.flag(fb): break
      g.step(LEFT); g.run(30); g.mash()
      if not surft() and not g.flag(fb):
          g.cmd(f'k {LEFT} 3'); g.run(20); g.key(A, 3, 40); g.mash()
  g.mash(btn=B)
  stufen = [b[3][1] for b in g.battles[start:] if len(b) > 3]
  check(g.flag(fb), f'ANGLER BROER besiegt (an Land: {not surft()}, Level {stufen})')
  g.shot('a_broer')
  g.key(A, 3, 40); g.mash(btn=A)
  for _ in range(6):
      if surft(): break
      x, y = g.pos()
      if x < 16: g.step(RIGHT); g.run(10); continue
      g.cmd(f'k {RIGHT} 3'); g.run(20); g.key(A, 3, 60)
      for _ in range(30):
          if surft() and g.free(): break
          g.key(A, 3, 30)
  g.run(60); g.mash(btn=B)
  for _ in range(4):
      if g.pos()[0] >= 18: break
      g.step(RIGHT); g.run(20)
  check(surft() and g.pos()[0] >= 18, f'nach BROER wieder auf dem Wasser: {g.pos()}')
  kaempfe('TJARDA', lid('LOCALID_SEE_TJARDA'), 'TRAINER_GRACE', (12, 34))
  kaempfe('JASPER', lid('LOCALID_SEE_JASPER'), 'TRAINER_DECLAN', (12, 23))

  # ---------------------------------------------------------------- B
  heilen()
  g.cmd(f'w {g.sb1() + g.flagoff + OFFEN // 8:x} {g.u(g.sb1() + g.flagoff + OFFEN // 8, 1) | 1 << OFFEN % 8:x}')
  check(g.flag(OFFEN), 'Raetsel-Flag gesetzt (wie nach dem Raetsel)')
  print('vor B:', g.map(), g.pos(), flush=True)
  g.goto(39, 72); cross(RIGHT, 'Funkhoehe')
  check(g.map() == 'Funkhoehe', f'kurz auf der FUNKHOEHE: {g.map()} {g.pos()}')
  cross(LEFT, 'Seeweg')
  check(g.map() == 'Seeweg', f'zurueck auf dem SEEWEG: {g.map()} {g.pos()}')
  check([objekt(w) for w in wailmer] == [None] * 3, f'WAILMER weg: {[objekt(w) for w in wailmer]}')
  g.goto(1, 66); g.shot('b_durchfahrt')
  g.step(LEFT); g.run(20); g.mash(btn=A); g.run(30)
  check(g.tcount.get('Seeweg_Text_Westen', 0) > 0, 'Text am Westrand (Nebel)')
  check(g.map() == 'Seeweg' and g.pos() == (1, 66), f'LAPRAS dreht um: {g.map()} {g.pos()}')
  g.p.kill()

  # ---------------------------------------------------------------- C
  g = lade(HIER + '/spielstaende/19_regirock.sav', ROM)
  check(g.flag(OFFEN), f'Spielstand 19 (nach dem Raetsel): Flag gesetzt, WAILMER also weg')
  g.p.kill()

# ---------------------------------------------------------------- D
if '--nur-seeweg' in sys.argv: print('FEHLER:', fehler if fehler else 'keine', flush=True); sys.exit(1 if fehler else 0)
g = lade(HIER + '/spielstaende/34_itemradar.sav', ROM)
print('Start D:', g.map(), g.pos(), flush=True)
check(g.map() == 'Wanderduenen', f'in den WANDERDUENEN: {g.map()}')
# im Spielstand stecken die alten Figuren: einmal nach WATTENHAVEN und zurueck
g.goto(0, 16); cross(LEFT, 'Wattenhaven'); cross(RIGHT, 'Wanderduenen')
check(g.map() == 'Wanderduenen', f'WANDERDUENEN neu geladen: {g.map()} {g.pos()}')
# gleich sichern, damit der Stand die neuen Figuren-Vorlagen der Karte traegt
sichere(g)
g.shot('d_start')
heilen()
def spotten(name, tid, ziele, blick):
    """Auf die Sichtlinie stellen, Trainer sieht den Spieler; sonst ansprechen."""
    f = trainer_flag(tid)
    for z in ziele:
        if g.flag(f): break
        try: g.goto(*z, tries=60)
        except RuntimeError as e: print('  ', e, flush=True)
        g.run(60); g.mash()
        if not g.flag(f):
            g.cmd(f'k {blick} 3'); g.run(20); g.key(A, 3, 40); g.mash()
        heilen()
    g.mash(btn=B)
    party = open(os.path.join(ROOT, 'src/data/trainers.party')).read()
    i = party.index(f'=== {tid} ==='); lv = [int(l) for l in re.findall(r'Level: (\d+)', party[i:party.index('\n===', i + 5)])]
    check(g.flag(f), f'{name} besiegt (Team Lv {lv})')
    check(all(27 <= l <= 29 for l in lv), f'{name}: Team Lv 27-29')

for name, x, y, flag in (('HYPERTRANK', 36, 31, 0x2AD), ('TM SANDSTURM', 30, 9, 0x2AE), ('PUDERSAND', 8, 3, 0x2AC)):
    for dx, dy, k in ((0, 1, UP), (-1, 0, RIGHT), (1, 0, LEFT)):
        try:
            if g.goto(x + dx, y + dy, tries=60): break
        except RuntimeError: continue
    g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 40); g.mash(btn=A)
    check(g.flag(flag), f'{name} aufgehoben ({x},{y})')
    heilen()
# wilde POKeMON: im glatten Sand (Zeile 17, x 9-20) keine, im welligen Sand (Feld 21-28, 10-15) schon
vorher = len(g.battles)
for i in range(12):
    try: g.goto(9 + (i % 2) * 11, 17, tries=60)
    except RuntimeError as e:
        print('  ', e, 'frei', g.free(), flush=True); g.shot(f'flach_{i}'); g.mash(btn=B)
        for k in (UP, DOWN, LEFT, RIGHT): g.step(k); g.run(20)
flach = len(g.battles) - vorher
check(flach == 0, f'keine wilden POKeMON im glatten Sand: {flach} Kaempfe')
vorher = len(g.battles)
for i in range(40):
    if len(g.battles) > vorher: break
    try: g.goto(22 + (i % 2) * 5, 11 + (i // 2 % 4), tries=60)
    except RuntimeError: pass
    heilen()
check(len(g.battles) > vorher, f'wilde POKeMON im welligen Sand: {g.battles[vorher:vorher + 1]}')
spotten('GERRIT', 'TRAINER_CHIP', [(23, 8), (23, 7)], LEFT)
spotten('TAMMO', 'TRAINER_GARRISON', [(30, 18), (30, 19), (29, 21)], DOWN)
g.shot('d_tammo')
spotten('ELSKE', 'TRAINER_CELIA', [(26, 28), (26, 29)], DOWN)
heilen()
g.goto(20, 17); g.shot('d_ende')
sichere(g, HIER + '/spielstaende/36_duenen_seeweg.sav')
print('Spielstand 36:', g.map(), g.pos(), flush=True)
g.p.kill()

print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
