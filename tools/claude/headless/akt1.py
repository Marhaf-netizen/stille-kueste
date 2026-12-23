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
    print('Kaempfe auf dem Deichweg', g.battles[-6:])
    g.cmd('F /tmp/deichweg.state')
    fennhusen(g, cross)


def fennhusen(g, cross):                           # v1.5: Dorf, Ankunft, Hanne, Center, Laden, Sperre im Norden
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)}', flush=True)
    def door(x, y, ziel): g.goto(x, y); cross(UP, ziel); g.run(60)
    def out(x, y): g.goto(x, y); cross(DOWN, 'Fennhusen'); g.run(60)
    def talk(x, y, k, name=None, n=6):
        g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    while g.map() != 'Fennhusen':                  # auch ueber Niederlagen (Klaas oben am Deich) hinweg
        m = g.map()
        if m == 'Deichweg':
            if g.goto(8, 0): g.step(UP); g.run(30)
        elif m == 'Ankerbrueck': g.goto(10, 6); cross(UP, 'Deichweg')
        else: g.step(DOWN); g.mash()
    g.run(60); g.shot('fennhusen_eingang'); status('Fennhusen')
    g.goto(8, 22); g.step(UP); g.run(30); g.mash(shots=('ankunft', 5)); status('Ankunft')
    g.goto(8, 18); g.shot('fennhusen_dorf')
    g.goto(12, 5); g.shot('kapelle_turm'); g.goto(17, 10); g.shot('kapelle')
    talk(17, 9, UP, 'hanne', 10); status('Hanne')
    talk(17, 9, UP, 'hanne_danach', 3)
    talk(10, 8, UP, 'kapellenschild', 3); talk(14, 16, UP, 'hannes_tuer', 3); talk(19, 16, UP, 'okkes_tuer', 3)
    talk(6, 18, DOWN, 'ortsschild', 3)
    door(3, 8, 'FallarborTown_PokemonCenter_1F'); g.shot('center_fenn'); talk(7, 4, UP, 'schwester_fenn', 4)
    talk(3, 3, LEFT, 'center_torf', 3); out(7, 8); status('nach Center')
    door(3, 16, 'FallarborTown_Mart'); g.goto(3, 3); g.cmd(f'k {LEFT} 3'); g.run(20); g.key(A, 3, 90); g.key(A, 3, 60)
    g.key(A, 3, 90); g.shot('laden_fenn')
    for _ in range(12): g.key(B, 3, 30)
    g.mash(btn=B); out(3, 7); status('nach Laden')
    g.goto(7, 2); g.step(UP); g.run(20); g.mash(shots=('okke', 4)); status('Sperre im Norden')
    g.cmd('F /tmp/fennhusen.state')


if __name__ == '__main__':
    g = Game(*[a for a in sys.argv[1:2] if a.endswith('.gba')]); g.run(10)
    run(g)
