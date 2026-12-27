# v2.5: WATTENHAVEN ohne Fenster pruefen.
# Start: spielstaende/12_seeweg.sav (SEEWEG (18,4) vor der Hafeneinfahrt, surfend mit KLIPPs LAPRAS, Stand 40).
#  1. bei Flut durch die Einfahrt nach Norden: Karte WATTENHAVEN (Flut-Layout), Flugziel gesetzt
#  2. am Anleger (24,25) anlegen: SMILLA kommt, Stand 41, SMILLA am Kai weg und im TAUCHERHAUS da
#  3. GEZEITENUHR (20,12): auf die Ebbe warten -> FLAG_EBBE, Layout LAYOUT_WATTENHAVEN_EBBE
#  4. Treppe (18,13) ins trockene Watt, verstecktes STERNENSTUECK (12,4), am Westrand (x 1) nach RUNGHOLT:
#     Text und zurueck
#  5. zurueck an die Uhr, auf die Flut warten -> Flut-Layout
#  6. Center (Heilort), Laden (VERBINDUNGSSCHNUR im Angebot), TAUCHERHAUS (SMILLA)
#  7. Ebbe: vom Anleger auf den SEEWEG (nach Sueden frei), wieder nach Norden: Sandbank sperrt
#  8. -> spielstaende/17_wattenhaven.sav (WATTENHAVEN vor der Gezeitenuhr, Flut)
# usage: wattenhaven_test.py [ROM]   Screenshots: $SHOTS/wattenhaven/
import sys, os, re, json, struct
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/wattenhaven'
os.environ.setdefault('TEXTSHOTS', 'Wattenhaven_Text_SmillaRuf,Wattenhaven_Text_UhrFlut,Wattenhaven_Text_RungholtEbbe,'
                      'MossdeepCity_House2_Text_Smilla,Seeweg_Text_Einfahrt')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game, ROOT
from spielstand import lade, sichere
fehler = []
STORY = 0x404E

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def flagnr(name):
    for l in open(os.path.join(ROOT, 'include/constants/flags.h')):
        m = re.match(rf'#define {name}\s+FLAG_UNUSED_0x([0-9A-Fa-f]+)', l)
        if m: return int(m.group(1), 16)
    for l in open(os.path.join(ROOT, 'include/constants/flags.h')):
        m = re.match(rf'#define {name}\s+\(FLAG_HIDDEN_ITEMS_START \+ 0x([0-9A-Fa-f]+)\)', l)
        if m: return 0x1F4 + int(m.group(1), 16)
    m = re.search(rf'#define {name}\s+0x([0-9A-Fa-f]+)', open(os.path.join(ROOT, 'include/constants/flags.h')).read())
    return int(m.group(1), 16)

LAYOUTS = [l.get('id') for l in json.load(open(ROOT + '/data/layouts/layouts.json'))['layouts']]
def layout(): return LAYOUTS[g.u(g.sb1() + 50, 2) - 1]

_grid = Game.grid
def grid_layout(self):           # Wege mit der Karte suchen, die gerade geladen ist (Ebbe oder Flut)
    w, h, v = _grid(self)
    if self.map() == 'Wattenhaven':
        l = self.lay[LAYOUTS[self.u(self.sb1() + 50, 2) - 1]]
        v = struct.unpack(f'<{w*h}H', open(ROOT + '/' + l['blockdata_filepath'], 'rb').read())
        # Wasser (Ebene 1) ist zu Fuss nicht begehbar, Sand und Kai (Ebene 3) schon
        if not surft(): v = tuple(x | (1 << 10) if x >> 12 == 1 else x for x in v)
    return w, h, v
Game.grid = grid_layout

def surft(): return g.u(g.sym['gPlayerAvatar'], 1) & 8 != 0
def warte_frei(n=600, btn=A):
    for i in range(n):
        if g.free() and i > 20: return
        if g.tshots and g.overworld(): g.textshot()
        g.key(btn, 3, 14)

def tuer(k, ziel):               # durch eine Tuer gehen und warten, bis die neue Karte da ist
    g.step(k)
    for _ in range(40):
        if g.map() == ziel and g.free(): break
        g.run(10)
    g.run(30)

def cross(k, ziel):
    for _ in range(12):
        if g.map() == ziel: break
        g.step(k); g.run(5)
        if not g.free(): g.mash()
    g.run(40)

def uhr():                       # an der Uhr warten (Ja ist vorgewaehlt)
    g.goto(20, 13); g.cmd(f'k {UP} 3'); g.run(20)
    g.key(A, 3, 40)
    for i in range(600):
        if g.free() and i > 30: break
        if g.tshots and g.overworld(): g.textshot()
        g.key(A, 3, 14)
    g.run(60)

g = lade(HIER + '/spielstaende/12_seeweg.sav', ROM)
print('Start:', g.map(), g.pos(), 'Stand', g.var(STORY), 'surft', surft(), flush=True)
check(g.var(STORY) == 40 and surft(), f'Stand 40, surfend: {g.var(STORY)} {surft()}')

# 1. Einfahrt bei Flut
cross(UP, 'Wattenhaven')
check(g.map() == 'Wattenhaven', f'in WATTENHAVEN: {g.map()} {g.pos()}')
check(layout() == 'LAYOUT_WATTENHAVEN', f'Flut-Karte: {layout()}')
vis = 0x860 + 0x1C                                       # FLAG_VISITED_MOSSDEEP_CITY (Flugziel)
check(g.flag(vis), f'FLAG_VISITED_MOSSDEEP_CITY ({vis:#x})')
g.run(30); g.shot('ankunft_hafen')

# 2. Anlegen und SMILLA
g.goto(24, 26); g.run(20)
g.step(UP); g.run(30); g.mash(); g.run(20)
check(not surft() and g.pos() == (24, 25), f'angelegt: {g.pos()} surft {surft()}')
g.step(UP); g.run(30)
warte_frei(800)
g.shot('smilla_danach')
check(g.var(STORY) == 41, f'Stand 41: {g.var(STORY)}')
check(g.flag(flagnr('FLAG_SMILLA_KAI_WEG')) and not g.flag(flagnr('FLAG_SMILLA_HAUS_WEG')), 'SMILLA vom Kai ins TAUCHERHAUS')
check(g.pos() == (24, 24), f'SMILLA weg, Spieler am Kai: {g.pos()}')

# 3. Gezeitenuhr -> Ebbe
uhr()
check(g.flag(flagnr('FLAG_EBBE')), 'FLAG_EBBE gesetzt')
check(layout() == 'LAYOUT_WATTENHAVEN_EBBE' and g.map() == 'Wattenhaven', f'Ebbe-Karte: {layout()} {g.map()} {g.pos()}')
g.shot('ebbe_uhr')

# 4. ins Watt
g.goto(17, 13); g.run(20); g.shot('ebbe_treppe')
check(g.pos() == (17, 13), f'auf dem Sand unter der Treppe: {g.pos()}')
item = flagnr('FLAG_HIDDEN_ITEM_ROUTE_128_HEART_SCALE_1')
g.goto(12, 5); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40); g.mash()
check(g.flag(item), f'STERNENSTUECK gefunden (Flag {item:#x})')
g.goto(2, 10); g.run(10); g.shot('ebbe_westrand')
g.step(LEFT); g.run(20)
warte_frei(400)
check(g.pos()[0] == 2 and g.tcount.get('Wattenhaven_Text_RungholtEbbe', 0) > 0, f'RUNGHOLT gesperrt (Text), zurueck: {g.pos()}')

# 5. zurueck, Flut
g.goto(17, 14); g.goto(19, 14)
uhr()
check(not g.flag(flagnr('FLAG_EBBE')) and layout() == 'LAYOUT_WATTENHAVEN', f'wieder Flut: {layout()}')

# 6. Center, Laden, Taucherhaus
g.goto(21, 7); tuer(UP, 'MossdeepCity_PokemonCenter_1F')
check(g.map() == 'MossdeepCity_PokemonCenter_1F', f'im Center: {g.map()}')
g.shot('center')
g.goto(7, 8); tuer(DOWN, 'Wattenhaven')
check(g.map() == 'Wattenhaven' and g.pos() == (21, 7), f'zurueck vor dem Center: {g.map()} {g.pos()}')
g.goto(26, 7); tuer(UP, 'MossdeepCity_Mart')
check(g.map() == 'MossdeepCity_Mart', f'im Laden: {g.map()}')
g.goto(3, 3); g.cmd(f'k {LEFT} 3'); g.run(20)
g.key(A, 3, 40)
for i in range(30):
    if g.u(g.sym['gMain'] + 4, 4) & ~1 != g.sym['CB2_Overworld'] & ~1: break
    g.key(A, 3, 30)
g.run(120)
for i in range(14): g.key(DOWN, 3, 12)
g.run(30); g.shot('laden_liste')
for i in range(30):
    if g.overworld(): break
    g.key(B, 3, 30)
g.mash(btn=B)
g.goto(4, 7); tuer(DOWN, 'Wattenhaven')
g.goto(31, 7); tuer(UP, 'MossdeepCity_House2')
check(g.map() == 'MossdeepCity_House2', f'im TAUCHERHAUS: {g.map()}')
g.goto(4, 5); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40)
warte_frei(300)
g.shot('taucherhaus')
g.goto(3, 8); tuer(DOWN, 'Wattenhaven')
check(g.map() == 'Wattenhaven' and g.pos() == (31, 7), f'zurueck vor dem TAUCHERHAUS: {g.pos()}')

# 7. Ebbe: auf den Seeweg und zurueck
uhr()
g.goto(24, 25); g.cmd(f'k {DOWN} 3'); g.run(20); g.key(A, 3, 60)
for i in range(60):
    if surft() and g.free(): break
    g.key(A, 3, 30)
g.run(40)
check(surft(), f'SURFER am Anleger: {surft()}')
g.goto(18, 39)
cross(DOWN, 'Seeweg')
for _ in range(4): g.step(DOWN); g.run(10)
check(g.map() == 'Seeweg', f'bei Ebbe hinaus auf den SEEWEG: {g.map()} {g.pos()}')
g.goto(18, 4); g.step(UP); g.run(20)
warte_frei(400)
check(g.map() == 'Seeweg' and g.pos()[1] >= 4, f'Ebbe: Einfahrt gesperrt: {g.map()} {g.pos()}')
g.shot('seeweg_ebbe')
# Flut setzen (wie an der Uhr) und durch
a = g.sb1() + g.flagoff + flagnr('FLAG_EBBE') // 8
g.cmd(f'w {a:x} {g.u(a, 1) & ~(1 << flagnr("FLAG_EBBE") % 8) & 0xFF:x}')
cross(UP, 'Wattenhaven')
check(g.map() == 'Wattenhaven' and layout() == 'LAYOUT_WATTENHAVEN', f'Flut: wieder im Hafen: {g.map()} {layout()}')
g.goto(24, 26); g.step(UP); g.run(40); g.mash()
g.goto(20, 13); g.cmd(f'k {UP} 3'); g.run(20)
check(g.pos() == (20, 13) and not surft(), f'vor der Uhr: {g.pos()}')
sichere(g, HIER + '/spielstaende/17_wattenhaven.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
