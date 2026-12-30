# v2.5.13.10 (Hinweise des Nutzers, 30.12.2026):
#   A (Start 04_salzhoeft.sav): von SALZHÖFT ins Moor, HAUKE und TALEA besiegen; danach sind beide weg
#     (FLAG_UNUSED_0x2AF / 0x2B0), auch nach Kartenwechsel; alter Spielstand (Flags im RAM gelöscht, Trainer
#     besiegt) bekommt sie beim Betreten des Moors gesetzt.
#   B (Start 23_lagerhaus.sav): Siedehaus betreten zeigt den Text einmal; nach Schacht und Ventil zurück
#     auf 1F kommt er nicht wieder (FLAG_UNUSED_0x2B1).
# usage: kutten_siedehaus_test.py [A] [B] [--sichern]
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/kutten'
from gba import *
from spielstand import lade, sichere
HIER = os.path.dirname(os.path.abspath(__file__))
FALLEN = {(5, 25), (17, 25), (15, 39), (7, 53)}
NUR = [a for a in sys.argv[1:] if a in ('A', 'B')] or ['A', 'B']
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
fehler = []
def check(ok, t):
    print(('OK     ' if ok else 'FEHLER ') + t, flush=True)
    if not ok: fehler.append(t)
def tflag(name):
    h = open(ROOT + '/include/constants/opponents.h').read()
    return 0x500 + int(re.search(r'#define %s\s+(\d+)' % name, h).group(1))
def setflag(g, f, wert):
    a = g.sb1() + g.flagoff + f // 8; b = g.u(a, 1)
    b = b | (1 << f % 8) if wert else b & ~(1 << f % 8)
    g.cmd(f'w {a:x} {b}')
def cross(g, k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()

if 'A' in NUR:
    g = lade(HIER + '/spielstaende/04_salzhoeft.sav', ROM)
    for _ in range(30):
        if g.map() == 'Salzhoeft': break
        if g.map() == 'Salzhoeft_Lagerhaus': g.goto(15, 2); cross(g, RIGHT, 'Salzhoeft')
        else: g.step(DOWN); g.mash()
    check(g.flag(tflag('TRAINER_GRUNT_MT_PYRE_1')) == 0 and g.flag(0x2AF) == 0, 'Start: HAUKE unbesiegt, nicht versteckt')
    g.goto(16, 31); cross(g, DOWN, 'Irrlichtmoor')
    g.goto(14, 6); g.run(20); g.shot('a_vorher')
    for _ in range(10):
        if g.map() == 'Irrlichtmoor' and g.pos() == (11, 15): break
        if g.map() != 'Irrlichtmoor':
            for _ in range(30):
                if g.map() == 'Irrlichtmoor': break
                if g.map() == 'Salzhoeft': g.goto(16, 31); cross(g, DOWN, 'Irrlichtmoor')
                else: g.step(DOWN); g.mash()
        g.goto(11, 15, avoid=FALLEN); g.mash()
    check(g.flag(tflag('TRAINER_GRUNT_MT_PYRE_1')) == 1 and g.flag(tflag('TRAINER_GRUNT_MT_PYRE_2')) == 1, 'HAUKE und TALEA besiegt')
    check(g.flag(0x2AF) == 1 and g.flag(0x2B0) == 1, 'beide nach dem Sieg versteckt (0x2AF, 0x2B0)')
    g.goto(11, 9, avoid=FALLEN); g.run(20); g.shot('a_nachher')
    g.goto(9, 11, avoid=FALLEN); g.step(LEFT); g.run(10); check(g.pos() == (8, 11), f'Feld von TALEA frei begehbar {g.pos()}')
    g.goto(16, 0, avoid=FALLEN); cross(g, UP, 'Salzhoeft')
    setflag(g, 0x2AF, 0); setflag(g, 0x2B0, 0)          # wie ein Spielstand von vor v2.5.13.10
    g.goto(16, 31); cross(g, DOWN, 'Irrlichtmoor'); g.run(20)
    check(g.flag(0x2AF) == 1 and g.flag(0x2B0) == 1, 'alter Stand: beim Betreten des Moors versteckt')
    g.goto(14, 9, avoid=FALLEN); g.step(DOWN); g.run(20); g.shot('a_alter_stand')
    check(g.pos() == (14, 10), f'Feld von HAUKE frei {g.pos()}')
    if '--sichern' in sys.argv: sichere(g, HIER + '/spielstaende/38_kutten_weg.sav'); print('gesichert', g.map(), g.pos())
    g.p.kill()

if 'B' in NUR:
    os.environ['TEXTSHOTS'] = 'Siedehaus_Text_Betreten'
    g = lade(HIER + '/spielstaende/23_lagerhaus.sav', ROM)
    check(g.flag(0x2B1) == 0, 'Start: Text noch nicht gesehen')
    g.goto(17, 14); g.step(UP); g.run(60)
    texte = 0
    for _ in range(40):
        if g.free(): break
        texte += 1; g.key(A, 3, 30)
    check(g.map() == 'LavaridgeTown_Gym_1F' and texte > 2, f'im Siedehaus, Text beim Betreten ({texte} Tasten)')
    check(g.flag(0x2B1) == 1, 'Flag 0x2B1 gesetzt')
    g.shot('b_drin')
    from akt1 import gym_plan, gym_weg, GYM
    F = gym_plan()
    w = gym_weg(F, ('1', *g.pos()), ('1', 13, 10))     # erster Schacht und erstes Ventil des Wegs zu BERTOLD
    for wf, wx, wy in w[:2]:
        vorher = g.map()
        g.goto(wx, wy, avoid=set(F[wf][4]) - {(wx, wy)})
        for _ in range(60):                             # Fall bzw. Dampf beginnt erst nach gut einer Sekunde
            g.run(10)
            if g.map() != vorher: break
        for _ in range(40):
            g.run(10)
            if g.free(): break
        g.run(30)
        print('  Wechsel', wf, (wx, wy), '->', g.map(), g.pos(), flush=True)
    lauf = not g.free()
    check(g.map() == 'LavaridgeTown_Gym_1F', f'Schacht und Ventil, zurück auf 1F: {g.map()} {g.pos()}')
    check(not lauf, 'kein Text beim Zurückkommen auf 1F')
    g.shot('b_zurueck')
    g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
