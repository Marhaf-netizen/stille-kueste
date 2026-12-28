# v2.5.2: Pforte von REGIROCK in der DUENENRUINE ohne Fenster pruefen (Test-ROM aus regirock_testrom.sh).
# Start: spielstaende/18_wanderduenen.sav (WATTENHAVEN unter MAIK, SCHRIFTLESER im Beutel, Orden 3).
#  1. in die Ruine, beide Tafeln lesen (Punkte, Hinweis in Punkten, Uebersetzung samt Hinweis)
#  2. ZERTRUEMMERER an falscher Stelle (8,24): geht nicht, Pforte zu
#  3. an der richtigen Stelle (10,24) ohne GESTEIN voran: Boden knirscht, Pforte zu
#  4. mit LITHOMITH (KAEFER/GESTEIN) an erster Stelle: Pforte offen
#  5. Kammer: REGIROCK erwacht, HARK und FENNA, zwei Kaempfe, Geraet, REGIROCK fort, Flags
#  6. erneut betreten: keine Szene, kein REGIROCK; -> spielstaende/19_regirock.sav
# usage: regirock_test.py   Screenshots: $SHOTS/regirock/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/regirock'
os.environ.setdefault('ELF', '/tmp/v252t.elf')
os.environ.setdefault('TEXTSHOTS', 'DesertRuins_Text_Hinweis*,DesertRuins_Text_KeinStein,DesertRuins_Text_PforteOffen,'
                      'DesertRuins_Text_Erwacht,DesertRuins_Text_FennaGefolgt,DesertRuins_Text_Geraet,DesertRuins_Text_Erlischt,'
                      'DesertRuins_Text_Leer,DesertRuins_Text_PforteIstOffen')
ROM = '/tmp/v252t.gba'
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game, ROOT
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
    m = re.search(rf'#define {name}\s+0x([0-9A-Fa-f]+)', FLAGS)
    return int(m.group(1), 16)
def trainer_flag(name):
    t = open(os.path.join(ROOT, 'include/constants/opponents.h')).read()
    m = re.search(rf'#define {name}\s+(\w+)', t); v = m.group(1)
    if not v.isdigit(): v = re.search(rf'#define {v}\s+(\d+)', t).group(1)
    return 0x500 + int(v)
OFFEN = flagnr('FLAG_SYS_REGIROCK_PUZZLE_COMPLETED')
GERAUBT, HIDE = flagnr('FLAG_REGIROCK_GERAUBT'), flagnr('FLAG_HIDE_REGIROCK')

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
def key_ohne_wechsel(self, k, hold=4, wait=12):  # Frage „Wechseln?“ nach einem K.O.: im Team-Menue zurueck
    if not self.overworld() and self.u(self.sym['gMain'] + 4, 4) & ~1 == self.sym['CB2_UpdatePartyMenu'] & ~1:
        k = B
    _key(self, k, hold, wait)

def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def warte_frei(n=600, btn=A):
    for i in range(n):
        if g.free() and i > 20: return
        if g.tshots and g.overworld(): g.textshot()
        g.key(btn, 3, 14)
def tuer(k, ziel):
    start = (g.map(), g.pos())
    for _ in range(3):
        g.run(30); g.step(k)
        for _ in range(40):
            if g.map() == ziel and g.free(): break
            g.run(10)
        if (g.map(), g.pos()) != start: break
    g.run(30)
def cross(k, ziel):
    for _ in range(12):
        if g.map() == ziel: break
        g.step(k); g.run(5)
        if not g.free(): g.mash()
    g.run(40)
def lesen(x, y, test=0):
    g.goto(x, y); g.cmd(f'k {UP} 3'); g.run(20)
    if test: g.cmd(f"w {g.sym['gRuineTest']:x} {test}")
    g.key(A, 3, 60)
def zertruemmerer(name):
    """Team-Menue, erstes POKeMON, Eintrag 1 (erste Feldattacke = ZERTRUEMMERER)."""
    for _ in range(4):
        g.run(60); g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 1")
        g.key(START, 3, 40); g.key(A, 3, 90); g.run(30)
        if cb() == g.sym['CB2_UpdatePartyMenu'] & ~1: break
        g.key(B, 3, 40); g.mash(btn=B)
    g.key(A, 3, 40); g.run(20)
    g.key(DOWN, 3, 20); g.shot(f'{name}_menue'); g.key(A, 3, 60); g.run(120); g.shot(name)
def zu():
    for _ in range(10):
        if g.free(): break
        if g.overworld(): g.textshot()
        g.key(B, 3, 40); g.run(20)
    g.run(30); g.mash(btn=B)
    for _ in range(3): g.key(B, 3, 40); g.run(30)          # Startmenue schliessen

g = lade(HIER + '/spielstaende/18_wanderduenen.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
g.goto(47, 16); cross(RIGHT, 'Wanderduenen')
g.goto(26, 8); tuer(UP, 'DesertRuins')
check(g.map() == 'DesertRuins', f'in der DUENENRUINE: {g.map()} {g.pos()}')

# 1. Tafeln
lesen(5, 21, test=1); g.shot('tafel1_punkte'); g.key(A, 3, 40); g.run(30); g.shot('tafel1_hinweis_punkte')
warte_frei(400)
check(g.tcount.get('DesertRuins_Text_Hinweis1', 0) > 0, 'Tafel 1: Hinweis „Stein gehe voran“ uebersetzt')
lesen(11, 21); warte_frei(400)
check(g.tcount.get('DesertRuins_Text_Hinweis2', 0) > 0, 'Tafel 2: Hinweis mit den Schritten uebersetzt')
lesen(8, 21); warte_frei(400)
check(g.tcount.get('DesertRuins_Text_Hinweis3', 0) > 0, 'Pforte: „Dort zerbrich, was keiner sieht“')

# 2. falsche Stelle
g.goto(8, 24); zertruemmerer('falsch'); zu()
check(not g.flag(OFFEN), 'ZERTRUEMMERER auf (8,24): Pforte bleibt zu')
# 3. richtige Stelle, kein Stein voran
g.goto(10, 24); zertruemmerer('ohne_stein'); warte_frei(400); zu()
check(g.tcount.get('DesertRuins_Text_KeinStein', 0) > 0 and not g.flag(OFFEN), 'auf (10,24) ohne GESTEIN voran: Boden knirscht, Pforte zu')
# 4. mit LITHOMITH voran
lesen(5, 21, test=2); warte_frei(400)
art = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1)
g.goto(10, 24); zertruemmerer('mit_stein'); warte_frei(400); zu()
check(g.flag(OFFEN) and g.tcount.get('DesertRuins_Text_PforteOffen', 0) > 0, 'mit LITHOMITH voran: Pforte offen')
g.goto(8, 21); g.shot('pforte_offen')
lesen(7, 21); warte_frei(200)
lesen(5, 21, test=3); warte_frei(400)          # LITHOMITH wieder nach hinten (Test-ROM)

# 5. Kammer und Szene
g.goto(8, 21); tuer(UP, 'DesertRuins'); g.run(30)
print('Kammer:', g.pos(), flush=True)
heilen()
check(g.pos() == (8, 11), f'durch die Pforte in die Kammer: {g.pos()}')
Game.key = key_ohne_wechsel
g.step(UP); g.run(30)
for i in range(5):
    g.mash(limit=6000)
    if g.flag(GERAUBT) and g.free(): break
Game.key = _key
print('Kaempfe:', [b[0] for b in g.battles], flush=True)
g.run(30); g.shot('nach_szene')
check(g.flag(trainer_flag('TRAINER_HARK')) and g.flag(trainer_flag('TRAINER_FENNA')), 'HARK und FENNA besiegt')
check(g.flag(GERAUBT) and g.flag(HIDE), 'REGIROCK fortgeschleppt (FLAG_REGIROCK_GERAUBT, versteckt)')
check(g.flag(flagnr('FLAG_RUINE_KUTTEN_WEG')) and not g.flag(flagnr('FLAG_FLUGSPERRE')), 'Kutten weg, Flugsperre aufgehoben')
for n in ('Erwacht', 'FennaGefolgt', 'Geraet', 'Erlischt', 'Leer'):
    check(g.tcount.get('DesertRuins_Text_' + n, 0) > 0, f'Text {n} gezeigt')
# 6. wieder hinein
g.goto(8, 11); g.run(60)
if g.pos() != (8, 21): g.step(DOWN); g.run(60)
print('draussen:', g.map(), g.pos(), flush=True)
g.goto(8, 29); tuer(DOWN, 'Wanderduenen')
print('Duenen:', g.map(), g.pos(), flush=True)
g.goto(26, 8); tuer(UP, 'DesertRuins')
print('Ruine:', g.map(), g.pos(), flush=True)
g.goto(8, 21); tuer(UP, 'DesertRuins'); g.run(30)
print('Kammer:', g.map(), g.pos(), flush=True)
g.goto(8, 8); g.run(30); g.shot('kammer_leer')
check(g.map() == 'DesertRuins' and g.pos() == (8, 8) and g.free(), f'Kammer ohne Szene begehbar, REGIROCK fehlt: {g.map()} {g.pos()}')
g.goto(8, 11); g.run(60)
if g.pos() != (8, 21): g.step(DOWN); g.run(60)
lesen(5, 21, test=4); warte_frei(400)          # LITHOMITH wieder aus dem Team (Test-ROM)
n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1)
check(n == 2, f'Team wieder ohne LITHOMITH: {n} POKeMON')
g.goto(8, 23)
sichere(g, HIER + '/spielstaende/19_regirock.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
