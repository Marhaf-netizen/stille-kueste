# Spielt die Demo ohne Fenster vom Intro bis zum Ende von v0.6 durch (ca. 1 Minute).
# Screenshots landen in /home/claude/shots. usage: durchspielen.py [ROM]
import sys, random
from gba import *
g = Game(*sys.argv[1:2])
STORY = 0x404E

def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
def cross(k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()
def leave():                                   # Haus verlassen
    m = g.map(); w = json.load(open(f'{ROOT}/data/maps/{m}/map.json'))['warp_events'][0]
    g.goto(w['x'], w['y'])
    for _ in range(6):
        if g.map() != m: break
        g.step(DOWN)
    g.run(60); g.mash()
def back():                                    # nach Niederlage zurueck zum Klippenpfad
    leave(); g.goto(8, 0); cross(UP, 'Klippenpfad')
def heal():
    if g.map() == 'Klippenpfad': g.goto(8, 45)
    if g.map() == 'Klippenpfad': cross(DOWN, 'Grauwasser')
    if g.map() == 'Grauwasser': g.goto(2, 11); cross(UP, 'DewfordTown_PokemonCenter_1F')
    g.goto(7, 4); g.step(UP); g.key(A); g.mash(); back()
def safe(x, y):                                # laufen, auch ueber Niederlagen hinweg
    while not g.goto(x, y):
        if g.map() != 'Klippenpfad': back()
def train(level):
    while True:
        safe(*random.choice([(5, 33), (6, 35), (5, 34)]))
        if not g.battles: continue
        hp, lv, mx = g.battles[-1][1]
        if lv >= level: return heal()
        if hp * 2 < mx: heal(); g.battles.append((0, (mx, lv, mx), 0, 0))

g.intro(); status('Intro'); leave()
while g.var(STORY) < 1:                        # Strand, Marin
    if g.map() != 'Grauwasser': leave()
    g.goto(0, 10); cross(LEFT, 'GrauwasserStrand'); g.goto(18, 10); g.mash(); g.run(60); g.mash()
status('Strand')
g.goto(19, 10); g.step(RIGHT); g.run(40); g.mash()
g.goto(7, 10); g.step(UP); g.key(A); g.mash()  # Mutter
g.goto(12, 9); g.step(UP); g.key(A); g.mash()  # Boot
status('Abend'); g.goto(8, 0); cross(UP, 'Klippenpfad'); g.shot('klippenpfad')
train(8); status('Training')
safe(13, 33); g.step(UP); g.key(A); g.mash(); print('Trank', g.flag(0x24))
safe(11, 23); g.step(RIGHT); g.key(A); g.mash(); print('Supertrank', g.flag(0x25))
heal(); safe(6, 20); heal()
while g.var(STORY) < 6:                        # Versammlung
    safe(6, 20); g.step(UP); g.step(UP); g.run(20); g.mash(shots=('versammlung', 12)); status('Versammlung')
    if g.map() != 'Klippenpfad': back()
safe(5, 10); g.step(UP); g.run(60); g.shot('grotte'); g.mash(); status('Grotte')
