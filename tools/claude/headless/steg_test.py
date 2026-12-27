# v2.4: Nordausgang von Ankerbrueck ohne Fenster pruefen (Steg statt Zaun) und Level am Deichweg.
# A: ab spielstaende/01_vor_edda.sav (Stand 12): Steg (x 10, y 7-8) unter Wasser, kein Weg nach Norden.
# B: Stand 15 setzen, einmal ins Center und zurueck (Karte neu geladen): Steg trocken, ueber den Steg
#    nach Norden auf den Deichweg.
# C: ab spielstaende/02_deichweg.sav: wilde POKeMON am Deichweg auf Lv 9-12.
# usage: steg_test.py [ROM]   Screenshots: $SHOTS/steg/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/steg'
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT, Game
from spielstand import lade
STORY = 0x404E
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def setze_stand(v):
    a = g.sb1() + g.varoff + (STORY - 0x4000) * 2
    g.cmd(f'w {a:x} {v & 0xFF:x}'); g.cmd(f'w {a + 1:x} {v >> 8:x}')

g = lade(HIER + '/spielstaende/01_vor_edda.sav', ROM)
g.goto(6, 17)
for _ in range(6):
    if g.map() == 'Ankerbrueck': break
    g.step(DOWN); g.run(40)
g.run(40); g.mash()
g.goto(10, 9); g.cmd(f'k {UP} 3'); g.run(20); g.shot('a_unter_wasser')
for _ in range(3): g.step(UP); g.run(10)
check(g.map() == 'Ankerbrueck' and g.pos() == (10, 9), f'A: Steg unter Wasser, kein Durchgang: {g.pos()}')
setze_stand(15)
g.goto(5, 10); g.step(UP); g.run(80); g.mash()           # ins Center
for _ in range(4):
    if g.map() == 'Ankerbrueck': break
    g.step(DOWN); g.run(60); g.mash()
g.goto(10, 9); g.cmd(f'k {UP} 3'); g.run(20); g.shot('b_steg_trocken')
g.goto(10, 6)
check(g.pos() == (10, 6), f'B: ueber den Steg nach Norden: {g.pos()}')
g.goto(10, 0)
for _ in range(6):
    if g.map() == 'Deichweg': break
    g.step(UP); g.run(20)
check(g.map() == 'Deichweg', f'B: Deichweg erreicht: {g.map()}')
g.p.kill()

g = lade(HIER + '/spielstaende/02_deichweg.sav', ROM)
lv = []
for i in range(80):
    if len(lv) >= 5: break
    vorher = len(g.battles)
    if g.map() != 'Deichweg': print('nicht mehr am Deichweg:', g.map(), g.battles[-1:]); break
    try: g.goto(13 + (i % 2) * 3, 3 + (i // 2) % 3)
    except RuntimeError: break
    for b in g.battles[vorher:]:
        if len(b) > 3 and b[3]: lv.append(b[3][1])
print('Level der wilden Gegner:', lv, flush=True)
check(lv and all(9 <= l <= 12 for l in lv), f'C: Deichweg Lv 9-12: {lv}')
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
