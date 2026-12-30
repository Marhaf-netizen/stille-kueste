# v2.5.13.1: Strand mit Treppe links vom Center der FUNKHOEHE und verschobenes Center pruefen.
# Start: spielstaende/11_christian.sav (Funkhoehe 19,6). Weg ueber den Klippenvorsprung (3,7) die Treppe (3,8)
# hinunter auf den Strand (x 1-3, y 9-13), dort entlang, wieder hinauf, dann ins Center (Tuer 7,13 seit v2.5.13.4) und zurueck.
# Am Ende entsteht spielstaende/33_funkstrand.sav (vor der Center-Tuer).
# usage: funkhoehe_strand_test.py [ROM]   Screenshots: $SHOTS/funkstrand/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/funkstrand'
ROM = sys.argv[1] if len(sys.argv) > 1 else None
from gba import A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
g = lade(HIER + '/spielstaende/11_christian.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
g.goto(3, 7); g.shot('vorsprung')
g.step(DOWN); g.run(10); check(g.pos() == (3, 8), f'auf der Treppe: {g.pos()}')
g.step(DOWN); g.run(10); check(g.pos() == (3, 9), f'unten am Strand: {g.pos()}')
for k in (DOWN, DOWN, LEFT, DOWN, LEFT, DOWN): g.step(k); g.run(5)
check(g.pos() == (1, 13), f'am Strand entlang bis (1,13): {g.pos()}'); g.shot('strand')
for _ in range(4): g.step(RIGHT); g.run(5)
check(g.pos()[0] == 3, f'Klippe zum Center blockt (x bleibt 3): {g.pos()}')
g.goto(3, 9); g.step(UP); g.run(5); g.step(UP); g.run(5)
check(g.pos() == (3, 7), f'wieder oben: {g.pos()}')
g.goto(7, 14); g.step(UP); g.run(80); g.mash()
check('Center' in g.map(), f'im Center: {g.map()}')
for _ in range(8):
    if 'Center' not in g.map(): break
    g.step(DOWN); g.run(20)
g.run(80); g.mash()
check(g.map() == 'Funkhoehe' and g.pos() == (7, 14), f'vor der Center-Tuer: {g.map()} {g.pos()}'); g.shot('center')
sichere(g, HIER + '/spielstaende/33_funkstrand.sav'); print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
