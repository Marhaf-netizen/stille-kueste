# Akt 1 ohne Fenster: vom Zustand auf der Turmspitze (/tmp/spitze.state aus durchspielen.py)
# durch den Morgen in Ankerbrueck und ueber den Deichweg (v1.4). usage: akt1.py [ROM]
import sys
from gba import *
STORY = 0x404E

def run(g):
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def cross(k, ziel):
        for _ in range(8):
            if g.map() == ziel: break
            g.step(k)
        g.run(40); g.mash()
    def out(x, y): g.goto(x, y); cross(DOWN, 'Ankerbrueck'); g.run(60)
    g.cmd('G /tmp/spitze.state'); g.run(10)
    g.goto(10, 3); g.step(UP); g.run(80); g.mash()
    for _ in range(5): g.step(DOWN)
    g.goto(6, 17); cross(DOWN, 'Ankerbrueck'); g.run(60)
    g.goto(15, 17); g.step(UP); g.run(40); g.mash(shots=('morgen', 5)); status('Morgen im Labor')
    g.cmd('F /tmp/morgen.state')
    out(6, 12); g.goto(10, 7); g.shot('nordtor_offen')
    def deich(x, y):                               # laufen auf dem Deichweg, auch ueber Niederlagen hinweg
        while g.map() != 'Deichweg' or not g.goto(x, y):
            if g.map() != 'Deichweg':
                print('  Niederlage auf dem Deichweg', g.battles[-1:])
                while g.map() != 'Ankerbrueck': g.step(DOWN); g.mash()
                g.goto(10, 6); cross(UP, 'Deichweg')
    g.goto(10, 6); cross(UP, 'Deichweg'); g.run(30); g.shot('deichweg'); status('Deichweg')
    deich(9, 40); deich(9, 30); status('nach Jan'); deich(10, 16); g.step(RIGHT); g.key(A); g.mash(shots=('harm', 4))
    deich(13, 17); g.goto(14, 17); g.shot('weide'); deich(9, 18)
    deich(9, 12); status('nach Frieda'); deich(9, 10); g.step(UP); g.run(30); g.mash(shots=('fernsicht', 5)); status('Fernsicht')
    deich(9, 6); g.step(RIGHT); g.key(A); g.mash(shots=('schild', 4))
    deich(7, 2); g.step(UP); g.run(20); g.mash(shots=('gesperrt', 4)); status('Sperre im Norden')
    print('Kaempfe auf dem Deichweg', g.battles[-6:])
    g.cmd('F /tmp/deichweg.state')


if __name__ == '__main__':
    g = Game(*[a for a in sys.argv[1:2] if a.endswith('.gba')]); g.run(10)
    run(g)
