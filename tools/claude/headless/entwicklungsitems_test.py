# v2.5.4: Entwicklungs-Items aufheben, je Karte die neuen Baelle und versteckten Items.
#  A  Start 04 (Salzhoeft):  ins Lagerhaus,   METALLMANTEL (Ball 8,12), UPGRADE (versteckt 4,2)
#  B  Start 13 (Klippenpfad): in die NEBELGROTTE, MONDSTEIN (Ball 3,40)
#  C  Start 12 (SEEWEG):      Insel, SCHUETZER (Ball 17,49), KING-STEIN (versteckt 13,54)
#  D  Start 17 (WATTENHAVEN): Gezeitenuhr -> Ebbe, im Watt DRACHENSCHUPPE (3,20),
#                             ABYSSZAHN (7,10), ABYSSSCHUPPE (14,22) (Ebene 3: nur bei Ebbe)
#  E  Start 18 (WATTENHAVEN): in die WANDERDUENEN, SONNENSTEIN (Ball 18,29), SCHARFZAHN (36,26)
#  F  Start 19 (DUENENRUINE): FINSTERSTEIN (versteckt 4,28) -> spielstaende/21_entwicklungsitems.sav
#  G  Laden von WATTENHAVEN: die sieben Steine stehen in der Liste (aus der ROM gelesen)
# usage: entwicklungsitems_test.py [A-G ...]   Screenshots: $SHOTS/items/
import sys, os, re, json, struct
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/items'
os.makedirs(os.environ['SHOTS'], exist_ok=True)
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game, ROOT
from spielstand import lade, sichere
sys.path.insert(0, os.path.join(ROOT, 'tools/claude'))
import gen_entwicklungsitems as GE
fehler = []
TEILE = [a for a in sys.argv[1:] if len(a) == 1] or list('ABCDEFG')
RICHT = {(0, -1): UP, (0, 1): DOWN, (-1, 0): LEFT, (1, 0): RIGHT}
LAYOUTS = [l.get('id') for l in json.load(open(ROOT + '/data/layouts/layouts.json'))['layouts']]
g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def surft(): return g.u(g.sym['gPlayerAvatar'], 1) & 8 != 0
_grid = Game.grid
def grid_layout(self):           # geladenes Layout (Ebbe/Flut); zu Fuss kein Wasser
    w, h, v = _grid(self)
    l = self.lay[LAYOUTS[self.u(self.sb1() + 50, 2) - 1]]
    v = struct.unpack(f'<{w*h}H', open(ROOT + '/' + l['blockdata_filepath'], 'rb').read())
    if not surft(): v = tuple(x | (1 << 10) if x >> 12 == 1 else x for x in v)
    return w, h, v
Game.grid = grid_layout

DIRS = {DOWN: 1, UP: 2, LEFT: 3, RIGHT: 4}
def blick():                     # Blickrichtung des Spielers (1 S, 2 N, 3 W, 4 O)
    i = g.u(g.sym['gPlayerAvatar'] + 5, 1)
    return g.u(g.sym['gObjectEvents'] + i * 0x24 + 0x18, 1) & 0xF

def repel(): g.cmd(f'w {g.sb1() + g.varoff + 0x21 * 2:x} fa')   # VAR_REPEL_STEP_COUNT = 250

def warte_frei(n=400):
    for i in range(n):
        if g.free() and i > 10: return
        g.key(A, 3, 14)

def cross(k, ziel):
    for _ in range(14):
        if g.map() == ziel: break
        g.step(k); g.run(5)
        if not g.free(): g.mash()
    g.run(40)

def fund(name, shot=None):
    """Item laut gen_entwicklungsitems.py aufheben: daneben stellen, hinschauen, A."""
    karte, art, x, y, item, flag = [f for f in GE.FUNDE if f[4] == name][0]
    nr = int(flag[-3:], 16)
    check(not g.flag(nr), f'{item}: noch nicht gefunden ({flag})')
    w, h, v = g.grid()
    for (dx, dy), k in RICHT.items():
        n = (x - dx, y - dy)
        if 0 <= n[0] < w and 0 <= n[1] < h and not v[n[1]*w + n[0]] >> 10 & 3:
            try:
                repel()
                if g.goto(*n) and g.pos() == n: break
            except RuntimeError:
                continue
    else:
        check(False, f'{item}: kein Feld neben ({x},{y}) erreicht, steht auf {g.pos()}'); return
    g.run(30)
    for _ in range(4):
        if g.pos() != n: g.goto(*n); g.run(30)   # beim Drehen einen Schritt zu weit
        if blick() == DIRS[k] and g.pos() == n: break
        g.cmd(f'k {k} 1'); g.run(24)
    check(blick() == DIRS[k] and g.pos() == n, f'{item}: steht auf {g.pos()}, schaut {blick()}')
    g.key(A, 3, 60)
    if shot: g.run(60); g.shot(shot)
    warte_frei()
    check(g.flag(nr), f'{item} auf {karte} ({x},{y}) gefunden, von {n} aus [{art}]')

def start(sav):
    global g
    g = lade(HIER + '/spielstaende/' + sav)
    repel()
    print('Start', sav, g.map(), g.pos(), flush=True)

if 'A' in TEILE:
    start('04_salzhoeft.sav')
    g.goto(5, 14)
    cross(UP, 'Salzhoeft_Lagerhaus')
    check(g.map() == 'Salzhoeft_Lagerhaus', f'im Lagerhaus: {g.map()} {g.pos()}')
    fund('ITEM_METAL_COAT', 'a_metallmantel')
    fund('ITEM_UPGRADE')

if 'B' in TEILE:
    start('13_glumanda.sav')
    g.goto(5, 10)
    cross(UP, 'Nebelgrotte')
    check(g.map() == 'Nebelgrotte', f'in der NEBELGROTTE: {g.map()} {g.pos()}')
    fund('ITEM_MOON_STONE', 'b_mondstein')

if 'C' in TEILE:
    start('12_seeweg.sav')
    check(g.map() == 'Seeweg' and surft(), f'SEEWEG, surfend: {g.map()} {surft()}')
    cross(UP, 'Wattenhaven'); cross(DOWN, 'Seeweg')     # Figurenliste der neuen ROM laden
    check(g.map() == 'Seeweg', f'wieder auf dem SEEWEG: {g.pos()}')
    g.goto(17, 47); g.run(20)
    for _ in range(6):                      # an Land gehen (Sprung vom Wasser)
        if not surft(): break
        g.step(DOWN); g.run(40); g.mash()
    check(not surft(), f'auf der Insel: {g.pos()}')
    fund('ITEM_PROTECTOR', 'c_schuetzer')
    fund('ITEM_KINGS_ROCK')

if 'D' in TEILE:
    start('17_wattenhaven.sav')
    ebbe = 0x285
    check(not g.flag(ebbe), 'Flut beim Start')
    # bei Flut: ueber dem versteckten ABYSSZAHN surfen und A druecken -> nichts
    g.goto(20, 13); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40)
    warte_frei(600); g.run(60)
    lay = LAYOUTS[g.u(g.sb1() + 50, 2) - 1]
    check(g.flag(ebbe) and lay == 'LAYOUT_WATTENHAVEN_EBBE', f'Ebbe an der Gezeitenuhr: {lay}')
    fund('ITEM_DRAGON_SCALE', 'd_drachenschuppe')
    fund('ITEM_DEEP_SEA_TOOTH')
    fund('ITEM_DEEP_SEA_SCALE')

if 'E' in TEILE:
    start('18_wanderduenen.sav')
    g.goto(39, 16)
    cross(RIGHT, 'Wanderduenen')
    check(g.map() == 'Wanderduenen', f'in den WANDERDUENEN: {g.map()} {g.pos()}')
    fund('ITEM_SUN_STONE', 'e_sonnenstein')
    fund('ITEM_RAZOR_FANG')

if 'F' in TEILE:
    start('19_regirock.sav')
    check(g.map() == 'DesertRuins', f'in der DUENENRUINE: {g.map()}')
    fund('ITEM_DUSK_STONE', 'f_finsterstein')
    if not fehler:
        sichere(g, HIER + '/spielstaende/21_entwicklungsitems.sav')

if 'G' in TEILE:
    if g is None: start('19_regirock.sav')
    a = g.sym['MossdeepCity_Mart_Pokemart']
    liste = []
    for i in range(40):
        v = g.u(a + 2 * i, 2)
        if v == 0: break
        liste.append(v)
    t = open(os.path.join(ROOT, 'include/constants/items.h')).read()
    def nr(n): return int(re.search(rf'\b{n}\s*=\s*(\d+)', t).group(1))
    for s in GE.LADEN[1]:
        check(nr(s) in liste, f'Laden WATTENHAVEN verkauft {s}')

print('Fehler:', fehler if fehler else 'keine', flush=True)
