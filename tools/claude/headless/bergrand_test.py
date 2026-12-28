# v2.5.7: Bergraender links unten in ANKERBRUECK und Nahtstelle zum KLIPPENPFAD (Wunsch des Nutzers, 28.12.2026).
# Test-ROM aus vater_testrom.sh (Sprung per gVaterTestWarp). Start: spielstaende/04_salzhoeft.sav.
#  A. ANKERBRUECK Sued: Bild vom Berg links unten (Spieler auf der Wiese davor), Wiese begehbar, Berg nicht
#  B. KLIPPENPFAD Nord: Bild von Felswand mit Hoehle und Grat, Hoehleneingang (5,2) erreichbar
# usage: bergrand_test.py   Screenshots: $SHOTS/v257/   -> spielstaende/24_bergrand.sav
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/v257'
os.environ.setdefault('ELF', '/tmp/v2315t.elf')
ROM = '/tmp/v2315t.gba'
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game, ROOT
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def springe(karte, x, y):
    gr, nu = {v: k for k, v in g.maps.items()}[karte]; a = g.sym['gVaterTestWarp']
    for i, v in enumerate((gr + 1, nu, x, y)): g.cmd(f'w {a + i:x} {v:x}')
    for _ in range(60):
        g.run(10)
        if g.map() == karte: break
    g.run(30)

g = lade(HIER + '/spielstaende/04_salzhoeft.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
# A. Ankerbrueck Sued
springe('Ankerbrueck', 4, 33)
check(g.map() == 'Ankerbrueck', f'in Ankerbrueck: {g.map()}')
g.goto(3, 32); g.run(30); g.shot('a_berg_links')
x0, y0 = g.pos(); g.cmd(f'k {DOWN} 4'); g.run(10); g.cmd(f'k {DOWN} 4'); g.run(20)
check(g.pos() == (3, 33), f'Wiese (3,33) begehbar, Berg (3,34) nicht: {g.pos()}')
g.cmd(f'k {LEFT} 4'); g.run(10); g.cmd(f'k {LEFT} 4'); g.run(10); g.cmd(f'k {LEFT} 4'); g.run(20)
check(g.pos() == (1, 33), f'bis (1,33), Ufer (0,33) gesperrt: {g.pos()}')
g.run(10); g.shot('a_ufer_links')
g.goto(10, 36); g.run(30); g.shot('a_berg_rechts')
check(g.pos() == (10, 36), f'Bruecke (10,36): {g.pos()}')
# B. Klippenpfad Nord
springe('Klippenpfad', 6, 3)
check(g.map() == 'Klippenpfad', f'im Klippenpfad: {g.map()}')
g.goto(5, 3); g.run(30); g.shot('b_klippenpfad_nord')
g.goto(5, 2); g.run(10)
check(g.pos() == (5, 2), f'vor der Hoehle (5,2): {g.pos()}')
sichere(g, HIER + '/spielstaende/24_bergrand.sav')
print('FEHLER:', len(fehler)); sys.exit(1 if fehler else 0)
