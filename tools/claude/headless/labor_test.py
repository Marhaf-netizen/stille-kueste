# v2.4: Labor in Ankerbrueck ohne Fenster pruefen.
# Start: spielstaende/01_vor_edda.sav (Leuchtturm, Stand 12). Raus nach Ankerbrueck, dann
#  A: Stand auf 10 setzen und durch die RECHTE Labortuer (16,16) hinein: der Spieler steht nach dem
#     Hineinlaufen auf (6,5) direkt vor KLIPP (6,4), Szene bis Pokedex und Laufschuhe (Stand 11).
#  B: Stand auf 14 setzen und wieder durch die rechte Tuer: Morgen-Szene, KLIPP und Spieler gehen an den
#     oberen Tisch (KLIPP 7,2, Spieler 8,2), die Seekarte liegt auf dem Tisch, Stand 15; nach dem
#     Verlassen und Wiederkommen liegt die Karte noch da.
# usage: labor_test.py [ROM]   Screenshots: $SHOTS/labor/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/labor'
os.environ.setdefault('TEXTSHOTS', 'Ankerbrueck_Labor_Text_Welcome,Ankerbrueck_Labor_Text_KarteKomm,Ankerbrueck_Labor_Text_Karte')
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

def objekt_pos(local_id):
    """Position eines Objekts auf der Karte (gObjectEvents, 24 Objekte zu je 0x24 Byte)."""
    a = g.sym['gObjectEvents']
    for i in range(16):
        o = a + i * 0x24
        if g.u(o, 1) & 1 and g.u(o + 8, 1) == local_id:
            return g.u(o + 0x10, 2) - 7, g.u(o + 0x12, 2) - 7
    return None

def szene(name, bis):
    for i in range(3000):
        if g.free() and i > 30: break
        if g.tshots and g.overworld(): g.textshot()
        if i == bis: g.shot(f'{name}_stand')
        g.key(A, 3, 14)
    g.mash()

def raus(x):
    g.goto(x, 11)
    for _ in range(4):
        if g.map() == 'Ankerbrueck': break
        g.step(DOWN); g.run(40)
    g.run(40); g.mash()

def rein():
    g.goto(16, 17); g.step(UP); g.run(5)

g = lade(HIER + '/spielstaende/01_vor_edda.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
g.goto(6, 17)
for _ in range(6):
    if g.map() == 'Ankerbrueck': break
    g.step(DOWN); g.run(40)
g.run(40); g.mash()
check(g.map() == 'Ankerbrueck', f'in Ankerbrueck: {g.map()} {g.pos()}')

# A: erster Besuch durch die rechte Tuer
setze_stand(10)
rein()
for i in range(400):                       # bis der Spieler oben steht und der erste Text kommt
    if g.pos()[1] <= 5 and g.map() == 'Ankerbrueck_Labor': break
    g.run(5)
g.run(40); g.shot('a_vor_klipp')
check(g.map() == 'Ankerbrueck_Labor' and g.pos() == (6, 5), f'A: Spieler direkt vor KLIPP: {g.map()} {g.pos()}')
szene('a', 99999)
check(g.var(STORY) == 11, f'A: Szene vorbei, Stand 11: {g.var(STORY)}')

# raus, B: Morgen-Szene durch die rechte Tuer
raus(7)
check(g.map() == 'Ankerbrueck', f'wieder in Ankerbrueck: {g.map()} {g.pos()}')
setze_stand(14)
rein()
for i in range(400):
    if g.pos()[1] <= 5 and g.map() == 'Ankerbrueck_Labor': break
    g.run(5)
check(g.pos() == (6, 5), f'B: Spieler vor KLIPP: {g.pos()}')
for i in range(3000):
    if g.pos() == (8, 2): break
    if g.tshots and g.overworld(): g.textshot()
    g.key(A, 3, 14)
g.run(80); g.shot('b_am_tisch')
check(g.pos() == (8, 2), f'B: Spieler am oberen Tisch (8,2): {g.pos()}')
szene('b', 99999)
g.shot('b_danach')
check(g.var(STORY) == 15, f'B: Stand 15: {g.var(STORY)}')
check(not g.flag(0x282), 'B: Seekarte sichtbar (FLAG_SEEKARTE_WEG geloescht)')
raus(6)
g.goto(15, 17); g.step(UP); g.run(80); g.mash()
check(g.map() == 'Ankerbrueck_Labor' and not g.flag(0x282), 'B: Karte liegt nach dem Wiederkommen noch da')
g.goto(7, 2); g.cmd(f'k {UP} 3'); g.run(20); g.shot('b_karte_wieder')
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
