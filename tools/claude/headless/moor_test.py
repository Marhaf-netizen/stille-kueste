# v2.5.8: Test des neuen Irrlichtmoors (Labyrinth, Trainer).
#   A (Start 03_fennhusen.sav, Stand 18): Ankunft, Schild, Sturz in den Graben (Gabel 1 links), drei Gabeln
#     mit den Lichtern, Sperre nach Norden vor Stand 24, Marin-Kampf 2, Versteck.
#   B (Start 04_salzhoeft.sav, Stand 28): von SALZHÖFT hinunter ins Moor, Pflicht-Trainer TALEA und HAUKE
#     am Bohlenweg, weiter bis zur Hütte, durch Gabel 3 zum freiwilligen Trainer JELLE, zurück nach SALZHÖFT.
# usage: moor_test.py [A] [B] [--sichern]   (ROM wie gba.py)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gba import *
from spielstand import lade, sichere
STORY = 0x404E
HIER = os.path.dirname(os.path.abspath(__file__))
FALLEN = {(5, 25), (17, 25), (15, 39), (7, 53)}
NUR = [a for a in sys.argv[1:] if a in ('A', 'B')] or ['A', 'B']
fehler = []
def check(ok, t):
    print(('OK   ' if ok else 'FEHL ') + t, flush=True)
    if not ok: fehler.append(t)
def tflag(name):                                   # Trainer-Flag (TRAINER_FLAGS_START 0x500 + ID)
    import re
    h = open(ROOT + '/include/constants/opponents.h').read()
    return 0x500 + int(re.search(r'#define %s\s+(\d+)' % name, h).group(1))

def neu(sav):
    g = lade(HIER + '/spielstaende/' + sav)
    def cross(k, ziel):
        for _ in range(8):
            if g.map() == ziel: break
            g.step(k)
        g.run(40); g.mash()
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def talk(x, y, k, name=None, n=6):
        g.goto(x, y, avoid=FALLEN); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    return g, cross, status, talk

if 'A' in NUR:
    g, cross, status, talk = neu('03_fennhusen.sav'); status('Start A')
    def ins_moor():
        for _ in range(20):
            m = g.map()
            if m == 'Irrlichtmoor': return
            if m == 'Fennhusen': g.goto(8, 0); cross(UP, 'Irrlichtmoor')
            else: g.step(DOWN); g.mash()
    ins_moor(); g.run(60); status('im Moor')
    check(g.map() == 'Irrlichtmoor' and g.pos()[1] >= 69, f'unten ins Moor {g.pos()}')
    g.goto(8, 68); g.step(UP); g.run(30); g.mash(); status('Ankunft')
    check(g.var(STORY) == 19, 'Ankunft setzt Stand 19')
    g.goto(8, 63); g.shot('moor_a_eingang')
    talk(7, 55, LEFT, None)                        # tanzendes Licht in Gabel 1
    g.step(UP); g.step(UP); g.run(30); g.mash(); g.run(60); status('nach dem Graben')
    check(g.pos() == (8, 64), f'Graben schickt an den Anfang {g.pos()}')
    talk(11, 26, RIGHT, None); g.shot('moor_a_gabel3')                       # echtes Licht der Gabel 3
    for versuch in range(20):                       # Marin vor der Huette
        ins_moor()
        if g.var(STORY) >= 20: break
        g.goto(11, 23, avoid=FALLEN)
        if versuch == 0: g.shot('moor_a_vor_huette')
        g.step(UP); g.run(20); g.mash(); status(f'Marin-Kampf 2, Versuch {versuch + 1}')
    check(g.var(STORY) == 20, f'Marin besiegt (Stand {g.var(STORY)})')
    g.goto(11, 15); g.step(UP); g.run(30); g.mash(); status('Sperre Norden')
    check(g.pos()[1] >= 15, f'vor Stand 24 zurück auf die Insel {g.pos()}')
    g.goto(11, 20); g.step(UP); g.run(80); g.mash(); status('Versteck')
    check(g.map() == 'Irrlichtmoor_Versteck', 'Hüttentür führt ins Versteck')
    g.goto(7, 6) if g.map() == 'Irrlichtmoor_Versteck' else None
    cross(DOWN, 'Irrlichtmoor'); g.run(40); status('wieder draußen')
    check(g.map() == 'Irrlichtmoor' and g.pos() == (11, 19 + 1) or g.pos() == (11, 19), f'zurück vor der Hütte {g.pos()}')
    if '--sichern' in sys.argv: sichere(g, HIER + '/spielstaende/25_irrlichtmoor.sav')

if 'B' in NUR:
    g, cross, status, talk = neu('04_salzhoeft.sav'); status('Start B')
    for _ in range(30):
        m = g.map()
        if m == 'Salzhoeft': break
        if m == 'Salzhoeft_Lagerhaus': g.goto(15, 2); cross(RIGHT, 'Salzhoeft')
        else: g.step(DOWN); g.mash()
    g.goto(16, 31); cross(DOWN, 'Irrlichtmoor'); g.run(40); status('oben im Moor')
    check(g.map() == 'Irrlichtmoor' and g.pos()[1] <= 1, f'von SALZHÖFT ins Moor {g.pos()}')
    g.goto(16, 6); g.shot('moor_b_oben')
    vorher = len(g.battles)
    g.goto(11, 15, avoid=FALLEN); g.mash(); status('an der Hütte')
    for _ in range(10):
        if g.map() == 'Irrlichtmoor' and g.pos() == (11, 15): break
        if g.map() != 'Irrlichtmoor':                # Niederlage: aus dem Center wieder hinunter
            for _ in range(30):
                if g.map() == 'Irrlichtmoor': break
                if g.map() == 'Salzhoeft': g.goto(16, 31); cross(DOWN, 'Irrlichtmoor')
                else: g.step(DOWN); g.mash()
        g.goto(11, 15, avoid=FALLEN); g.mash()
    check(g.flag(tflag('TRAINER_GRUNT_MT_PYRE_1')) == 1, 'HAUKE gekämpft (Pflicht)')
    check(g.flag(tflag('TRAINER_GRUNT_MT_PYRE_2')) == 1, 'TALEA gekämpft (Pflicht)')
    print('Kämpfe auf dem Weg', g.battles[vorher:], flush=True)
    g.shot('moor_b_huette')
    vorher = len(g.battles)
    g.goto(6, 34, avoid=FALLEN); g.run(30); g.mash(); status('bei JELLE')   # freiwilliger Trainer, Insel westlich
    check(any(b[2] in (194, 339) for b in g.battles[vorher:] if len(b) > 2), f'JELLE gekämpft (WUFFELS/SCHMERBE) {g.battles[vorher:]}')
    if g.map() == 'Irrlichtmoor':
        g.goto(16, 0, avoid=FALLEN); cross(UP, 'Salzhoeft'); status('zurück')
        check(g.map() == 'Salzhoeft', 'zurück nach SALZHÖFT')

print('FEHLER:', fehler if fehler else 'keine', flush=True)
