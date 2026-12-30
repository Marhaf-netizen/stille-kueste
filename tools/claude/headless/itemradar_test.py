# v2.5.13.5: ITEMRADAR von SMILLA im TAUCHERHAUS pruefen.
# A) Start 17_wattenhaven.sav (noch ohne SCHRIFTLESER): erstes Gespraech mit SMILLA gibt SCHRIFTLESER und ITEMRADAR.
# B) Start 18_wanderduenen.sav (SCHRIFTLESER schon da, Radar fehlt = aelterer Spielstand): naechstes Gespraech gibt
#    das Radar nach. Danach in die WANDERDUENEN vor das versteckte Item (36,26), Radar ueber den BEUTEL benutzen.
# Am Ende entsteht spielstaende/34_itemradar.sav (WANDERDUENEN, Radar im Beutel).
# usage: itemradar_test.py [ROM]   Screenshots: $SHOTS/itemradar/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/itemradar'
os.environ.setdefault('TEXTSHOTS', 'MossdeepCity_House2_Text_Radar*')
ROM = sys.argv[1] if len(sys.argv) > 1 else None
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, ROOT
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
FLAGS = open(os.path.join(ROOT, 'include/constants/flags.h')).read()
def flagnr(name):
    return int(re.search(rf'#define {name}\s+FLAG_UNUSED_0x([0-9A-Fa-f]+)', FLAGS).group(1), 16)
RADAR, LESER = flagnr('FLAG_ITEMRADAR'), flagnr('FLAG_SCHRIFTLESER')

def warte_frei(n=800):
    for i in range(n):
        if g.free() and i > 20: return
        if g.tshots and g.overworld(): g.textshot()
        g.key(A, 3, 14)
def tuer(k, ziel):
    g.step(k)
    for _ in range(40):
        if g.map() == ziel and g.free(): break
        g.run(10)
    g.run(30)
def smilla():
    g.goto(31, 7); tuer(UP, 'MossdeepCity_House2')
    g.goto(4, 5); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40)
    warte_frei()
    g.goto(3, 8); tuer(DOWN, 'Wattenhaven')

# A
g = lade(HIER + '/spielstaende/17_wattenhaven.sav', ROM)
check(not g.flag(LESER) and not g.flag(RADAR), 'A: Start ohne SCHRIFTLESER und Radar')
smilla()
check(g.flag(LESER) and g.flag(RADAR), 'A: erstes Gespraech gibt SCHRIFTLESER und ITEMRADAR')
g.p.kill()

# B
g = lade(HIER + '/spielstaende/18_wanderduenen.sav', ROM)
check(g.flag(LESER) and not g.flag(RADAR), 'B: aelterer Stand mit SCHRIFTLESER, ohne Radar')
smilla()
check(g.flag(RADAR), 'B: SMILLA gibt das Radar nach')
g.tshots = []
g.goto(47, 16)
for _ in range(12):
    if g.map() == 'Wanderduenen': break
    g.step(RIGHT); g.run(5)
    if not g.free(): g.mash()
g.run(40)
check(g.map() == 'Wanderduenen', f'in den WANDERDUENEN: {g.map()} {g.pos()}')
g.goto(33, 26); g.shot('vor_item')
# BEUTEL, Tasche BASIS-ITEMS (POCKET_KEY_ITEMS = 4), Cursor oben
bp = g.sym['gBagPosition']
g.cmd(f'w {bp + 5:x} 4')
for o in (8 + 2 * 4, 18 + 2 * 4): g.cmd(f'w {bp + o:x} 0'); g.cmd(f'w {bp + o + 1:x} 0')
g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 2")
g.key(START, 3, 40); g.key(A, 3, 120); g.shot('beutel_0')
gefunden = False
for i in range(12):
    # Name des markierten Items aus der Beschreibung: Screenshot zur Kontrolle, Item-ID aus gSpecialVar_ItemId nach Auswahl
    g.key(A, 3, 40); g.shot(f'beutel_wahl_{i}')
    item = g.u(g.sym['gSpecialVar_ItemId'], 2)
    if item == 712:
        gefunden = True; break
    g.key(B, 3, 30); g.key(DOWN, 3, 20)
check(gefunden, 'ITEMRADAR im Beutel gefunden')
g.key(A, 3, 30)                                  # BENUTZEN
for i in range(60):
    if g.overworld(): break
    g.run(10)
g.run(120); g.shot('radar_1'); g.run(200); g.shot('radar_2')
warte_frei(200)
g.shot('radar_danach')
sichere(g, HIER + '/spielstaende/34_itemradar.sav'); print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
