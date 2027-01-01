# v2.5.13.8: See und Wasserfall im Stil der METEORFAELLE in der SALZGROTTE B1F ohne Fenster pruefen.
# Start: spielstaende/40_schrift_alten.sav (B1F (45,13) am Ende des Wassergangs, KLIPPs LAPRAS im Team).
#   Vom Wassergang (40,12) mit SURFER auf den See, nach Westen unter den Wasserfall (32,8) und in die Gischt (32,7):
#   der Wasserfall sperrt (Kulisse), A zeigt den Text. Kacheln von Wasser und Wasserfall muessen sich bewegen
#   (Animation TilesetAnim_CaveFrlg). Dann hinauf ans Ufer (40,6), Hauptweg: Leiter (45,4) zur FUNKHOEHE und zurueck,
#   Leiter (39,4) nach B2F und zurueck.
# Am Ende entsteht spielstaende/41_salzgrotte_wasserfall.sav (B1F (40,6) am Ufer ueber dem See).
# usage: meteor_salz_test.py [ROM]   Screenshots: $SHOTS/meteor_salz/
import sys, os, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/meteor_salz'
os.environ.setdefault('TEXTSHOTS', 'Salzgrotte_B1F_Text_Wasserfall')
from gba import A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
ROOT = os.path.abspath(HIER + '/../../..')
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

g = lade(HIER + '/spielstaende/40_schrift_alten.sav', *sys.argv[1:2])
print('Start:', g.map(), g.pos(), flush=True)
def schutz(n=250):
    a = g.sb1() + g.varoff + (0x4021 - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8:x}')
def warps():
    return {(w['x'], w['y']) for w in json.load(open(f"{ROOT}/data/maps/{g.map()}/map.json"))['warp_events']}
def land():
    w, h, v = g.grid(); return {(i % w, i // w) for i in range(w * h) if v[i] >> 12 != 1}
def wasser():
    w, h, v = g.grid(); return {(i % w, i // w) for i in range(w * h) if v[i] >> 12 == 1}
def hin(x, y, avoid=()):
    avoid = (warps() | set(avoid)) - {(x, y)}
    for _ in range(4):
        if g.goto(x, y, avoid) or g.pos() == (x, y): return True
        g.mash()
    return g.pos() == (x, y)
def durch(x, y, ziel, richtung=None):
    start = g.map()
    try: g.goto(x, y, (warps() | wasser()) - {(x, y)})
    except RuntimeError: pass
    if g.map() == start and richtung: g.step(richtung)
    for _ in range(40):
        if g.map() != start: break
        g.run(10)
    g.run(60); g.mash()
    check(g.map() == ziel, f'{start} -> {ziel}: {g.map()} {g.pos()}')
def drehen(k): g.cmd(f'k {k} 3'); g.run(20)
def ja():
    for _ in range(3): g.key(A, 3, 40)
    g.run(60); g.mash()
def surf_schritt(k):
    p = g.pos()
    for _ in range(3):                     # erster Druck dreht evtl. nur
        g.cmd(f'k {k} 8'); g.run(40)
        if g.pos() != p: return True
    return False
def surf_zu(x, y):
    from collections import deque
    W = wasser(); p = g.pos(); prev = {p: None}; q = deque([p])
    while q:
        c = q.popleft()
        for k, dx, dy in ((UP, 0, -1), (DOWN, 0, 1), (LEFT, -1, 0), (RIGHT, 1, 0)):
            n = (c[0] + dx, c[1] + dy)
            if n in W and n not in prev and not g.grid()[2][n[1] * g.grid()[0] + n[0]] >> 10 & 3:
                prev[n] = (c, k); q.append(n)
    if (x, y) not in prev: return False
    weg = []; c = (x, y)
    while prev[c]: weg.append(prev[c][1]); c = prev[c][0]
    for k in reversed(weg):
        surf_schritt(k)
    return g.pos() == (x, y)
VRAM = 0x06000000
def kachel(n, k=6): return g.mem(VRAM + (640 + n) * 32, 32 * k)

schutz()
check(g.map() == 'Salzgrotte_B1F', f'Start in der SALZGROTTE B1F: {g.map()} {g.pos()}')
# Der Spielstand bringt die alte Ansicht um den Spieler mit (Smaragd speichert sie): erst ueber den See
# ans Ufer, einmal zur FUNKHOEHE und zurueck, dann ist die Karte frisch aus der ROM geladen.
hin(40, 12, wasser()); drehen(UP); g.key(A, 3, 40); ja(); g.run(40)
hin(40, 7, land()); surf_schritt(UP); g.run(40); g.mash()
check(g.pos() == (40, 6), f'ueber den See ans Ufer (40,6): {g.pos()}')
durch(45, 4, 'Funkhoehe')
durch(11, 20, 'Salzgrotte_B1F', UP)
check(g.pos() == (45, 4), f'B1F an der Leiter zur FUNKHOEHE (45,4): {g.pos()}')
schutz()
hin(40, 6, wasser()); drehen(DOWN); g.key(A, 3, 40); ja(); g.run(80)
check(g.pos() == (40, 7), f'auf dem See (40,7): {g.pos()}'); g.shot('see_osten')
surf_zu(32, 8)
check(g.pos() == (32, 8), f'unter dem Wasserfall (32,8): {g.pos()}'); g.shot('see_wasserfall')
w1, f1 = kachel(272, 30), kachel(302)
g.run(140)
w2, f2 = kachel(272, 30), kachel(302)
check(w1 != w2, 'Wasser-Kacheln animiert (Platz 272)')
check(f1 != f2, 'Wasserfall-Kacheln animiert (Platz 302)')
surf_schritt(UP); g.run(30)
check(g.pos() == (32, 7), f'in der Gischt am Fuss des Wasserfalls (32,7): {g.pos()}')
surf_schritt(UP)
check(g.pos() == (32, 7), f'Wasserfall sperrt (Kulisse): {g.pos()}')
drehen(UP); g.key(A, 3, 30); g.mash()
check(g.tcount.get('Salzgrotte_B1F_Text_Wasserfall', 0) >= 1, 'Text am Wasserfall gezeigt')
surf_zu(29, 8)
check(g.pos() == (29, 8), f'linker Rand des Sees (29,8): {g.pos()}')
check(not surf_schritt(LEFT), f'links davon Fels: {g.pos()}')
surf_zu(44, 11); g.shot('see_sued')
surf_zu(40, 7); surf_schritt(UP); g.run(40); g.mash()
check(g.pos() == (40, 6), f'zurueck am Ufer (40,6): {g.pos()}')
durch(39, 4, 'Salzgrotte_B2F')
g.step(DOWN); g.run(20)
durch(5, 10, 'Salzgrotte_B1F')
check(g.pos() == (39, 4), f'B1F an der Leiter von B2F (39,4): {g.pos()}')
hin(40, 6, wasser()); drehen(UP)
check(g.pos() == (40, 6), f'Ufer fuer den Spielstand (40,6): {g.pos()}')
if '--sichern' in sys.argv or not fehler:
    sichere(g, HIER + '/spielstaende/41_salzgrotte_wasserfall.sav'); print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
print('FEHLER:', len(fehler)); sys.exit(1 if fehler else 0)
