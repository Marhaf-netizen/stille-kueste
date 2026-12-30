# v2.5.13.9: der Umbau der SALZGROTTE ohne Fenster pruefen (Test-ROM aus salzgrotte_umbau_testrom.sh,
# ROM=/tmp/v25139t.gba, ELF=/tmp/v25139t.elf: die Wandkarte im Center lehrt ZERTRUEMMERER und STAERKE, KLIPP
# leiht LAPRAS). Start: spielstaende/35_salzgrotte.sav (FUNKHOEHE vor der Station, Stand 36).
#   Center der Funkhoehe: Wandkarte -> Feldattacken und LAPRAS; hinunter in die SALZGROTTE B1F (45,4).
#   B1F: vom Ufer (40,6) mit SURFER ueber den Hoehlensee, im Wassergang den Spalt (29,11) lesen und das
#        ZAUBERWASSER (28,12) aufheben, zurueck ueber den See.
#   B2F (5,10) -> neue Leiter (9,13) -> B1F NR1 (10,27), Felsstufe nach Westen, Leiter (3,24) -> 1F (9,34).
#   1F: Fels (4,24) zertruemmern, TM SCHAUFLER (2,22); Findling (43,25) zweimal schieben, AP-PLUS (45,24);
#       Felsstufe (30-32,29) nur nach Sueden.
# Am Ende entsteht spielstaende/39_salzgrotte_umbau.sav (1F (31,30) unter der Felsstufe).
# usage: ELF=/tmp/v25139t.elf salzgrotte_umbau_test.py /tmp/v25139t.gba   Screenshots: $SHOTS/salzgrotte_umbau/
import sys, os, re, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/salzgrotte_umbau'
os.environ.setdefault('TEXTSHOTS', 'Salzgrotte_B1F_Text_Spalt')
ROM = sys.argv[1] if len(sys.argv) > 1 else '/tmp/v25139t.gba'
os.environ.setdefault('ELF', ROM[:-4] + '.elf')
from gba import A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
ROOT = os.path.abspath(HIER + '/../../..')
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def flagnr(name):
    for l in open(ROOT + '/include/constants/flags.h'):
        m = re.match(r'#define %s\s+FLAG_UNUSED_(0x[0-9A-F]+)' % name, l)
        if m: return int(m.group(1), 16)
IT = {n: flagnr('FLAG_SALZGROTTE_ITEM_%d' % n) for n in (10, 11, 12)}

g = lade(HIER + '/spielstaende/35_salzgrotte.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
def schutz(n=250):
    a = g.sb1() + g.varoff + (0x4021 - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8:x}')
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def warte(): g.mash()
def blockiert():
    """Wasserfelder (Hoehe 1) fuer die Wegsuche sperren, solange man nicht surft."""
    if not g.map().startswith('Salzgrotte'): return set()
    w, h, v = g.grid()
    return {(i % w, i // w) for i in range(w * h) if v[i] >> 12 == 1}
def warps():
    return {(w['x'], w['y']) for w in json.load(open(f"{ROOT}/data/maps/{g.map()}/map.json"))['warp_events']}
def hin(x, y):
    avoid = (warps() | blockiert()) - {(x, y)}
    for _ in range(4):
        if g.goto(x, y, avoid) or g.pos() == (x, y): return True
        warte()
    return g.pos() == (x, y)
def durch(x, y, ziel, richtung=None):
    start = g.map()
    try: g.goto(x, y, (warps() | blockiert()) - {(x, y)})
    except RuntimeError: pass              # Tuer: der Schritt hinein zaehlt erst nach der Animation
    if g.map() == start and richtung: g.step(richtung)
    for _ in range(40):
        if g.map() != start: break
        g.run(10)
    g.run(60); warte()
    check(g.map() == ziel, f'{start} -> {ziel}: {g.map()} {g.pos()}')
def drehen(k): g.cmd(f'k {k} 3'); g.run(20)
def ja():
    for _ in range(3): g.key(A, 3, 40)
    g.run(60); warte()
def schritte(k, n):
    for _ in range(n): g.step(k); g.run(10)
def bis(k, y, n=12):                       # surfend: Schritte dauern laenger, bis zur Zeile y gehen
    for _ in range(n):
        if g.pos()[1] == y: break
        g.cmd(f'k {k} 3'); g.run(40)

# --- Center der Funkhoehe: Wandkarte (Test-ROM)
schutz()
# Der Spielstand stellt beim Laden die alte Ansicht um den Spieler wieder her (mapView, vor v2.5.13.4):
# einmal in die Grotte und zurueck, damit die FUNKHOEHE frisch aus der ROM geladen wird.
durch(11, 20, 'Salzgrotte_B1F', UP)
g.step(LEFT); g.run(10)
durch(45, 4, 'Funkhoehe')
durch(7, 13, 'FortreeCity_PokemonCenter_1F', UP)
hin(11, 2); drehen(UP); g.key(A, 3, 60); g.run(60)
for _ in range(40):
    if cb() == g.sym['MCB2_FieldUpdateRegionMap'] & ~1: break
    g.key(A, 3, 30)
g.run(60); g.key(B, 3, 60); g.run(120); g.mash(btn=B)
durch(7, 8, 'Funkhoehe', DOWN)
schutz()
durch(11, 20, 'Salzgrotte_B1F', UP)
check(g.pos() == (45, 4), f'B1F an der Leiter zur FUNKHOEHE (45,4): {g.pos()}')

# --- Wassergang
hin(40, 6); drehen(DOWN); g.key(A, 3, 40); ja()
bis(DOWN, 10)
check(g.pos() == (40, 10), f'auf dem Hoehlensee (40,10): {g.pos()}'); g.shot('b1f_see')
bis(DOWN, 12)
check(g.pos() == (40, 12), f'am anderen Ufer (40,12): {g.pos()}')
hin(29, 12); drehen(UP); g.key(A, 3, 30); warte(); g.shot('b1f_spalt')
check(g.pos() == (29, 12), f'Spalt verschlossen, Spieler bleibt (29,12): {g.pos()}')
drehen(LEFT); g.key(A, 3, 30); warte()
check(g.flag(IT[12]), f'ZAUBERWASSER im Wassergang (FLAG_SALZGROTTE_ITEM_12): {g.flag(IT[12])}')
hin(40, 12); drehen(UP); g.key(A, 3, 40); ja()
bis(UP, 6)
check(g.pos() == (40, 6), f'zurueck am Ufer (40,6): {g.pos()}')

# --- Kreis ueber B2F und den Nebenraum NR1
durch(39, 4, 'Salzgrotte_B2F')
check(g.pos() == (5, 10), f'B2F (5,10): {g.pos()}')
durch(9, 13, 'Salzgrotte_B1F')
check(g.pos() == (10, 27), f'B1F NR1 am Loch (10,27): {g.pos()}')
hin(8, 27); g.step(LEFT); g.run(40)
check(g.pos() == (6, 27), f'Felsstufe nach Westen gesprungen (6,27): {g.pos()}'); g.shot('b1f_nr1')
g.step(RIGHT); g.run(20)
check(g.pos() == (6, 27), f'Felsstufe zurueck gesperrt: {g.pos()}')
durch(3, 24, 'Salzgrotte_1F')
check(g.pos() == (9, 34), f'1F an der neuen Leiter (9,34): {g.pos()}')

# --- ZERTRUEMMERER-Tasche
hin(4, 25); drehen(UP); g.key(A, 3, 40); ja(); g.run(100); warte()
hin(2, 23)
check(g.pos() == (2, 23), f'durch den zertruemmerten Fels in die Tasche (2,23): {g.pos()}')
drehen(UP); g.key(A, 3, 30); warte(); g.shot('1f_tm')
check(g.flag(IT[10]), f'TM SCHAUFLER (FLAG_SALZGROTTE_ITEM_10): {g.flag(IT[10])}')

# --- STAERKE-Tasche
schutz()
hin(42, 25); drehen(RIGHT); g.key(A, 3, 40); ja(); g.run(60)
for _ in range(4): g.step(RIGHT); g.run(30)
check(g.pos() == (44, 25), f'Findling zweimal geschoben, Spieler (44,25): {g.pos()}')
g.step(UP); g.run(10); drehen(RIGHT); g.key(A, 3, 30); warte(); g.shot('1f_findling')
check(g.flag(IT[11]), f'AP-PLUS hinter dem Findling (FLAG_SALZGROTTE_ITEM_11): {g.flag(IT[11])}')

# --- Felsstufe auf 1F
hin(31, 28); g.step(DOWN); g.run(40)
check(g.pos() == (31, 30), f'Felsstufe nach Sueden gesprungen (31,30): {g.pos()}')
g.step(UP); g.run(20)
check(g.pos() == (31, 30), f'Felsstufe nach Norden gesperrt: {g.pos()}'); g.shot('1f_stufe')
sichere(g, HIER + '/spielstaende/39_salzgrotte_umbau.sav'); print('Spielstand gesichert:', g.map(), g.pos(), flush=True)

g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
