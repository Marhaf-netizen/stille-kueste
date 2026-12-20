# Spielt die Demo ohne Fenster vom Intro bis zum Ende von v0.8 durch (wenige Minuten).
# Screenshots landen in /home/claude/shots. usage: durchspielen.py [ROM]
import sys, random
from gba import *
g = Game(*[a for a in sys.argv[1:2] if a.endswith('.gba')])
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
heal() if g.map() != 'Klippenpfad' else None
g.goto(6, 18); g.step(DOWN); g.run(30); g.shot('kein_rueckweg'); g.mash(); print('Sperre', g.pos())

# --- Nebelgrotte (v0.7) ---
def enter():                                   # von ueberall in die Grotte
    while g.map() != 'Nebelgrotte':
        if g.map() != 'Klippenpfad': back()
        if g.goto(5, 10): cross(UP, 'Nebelgrotte')
def cave(x, y):                                # laufen in der Grotte, auch ueber Niederlagen hinweg
    while not g.goto(x, y):
        if g.map() != 'Nebelgrotte': print('  Niederlage in der Grotte', g.battles[-1]); enter()
def spring(): cave(6, 46); g.step(UP); g.key(A); g.run(30); g.mash()
def train_cave(level):
    while True:
        cave(*random.choice([(10, 43), (12, 44), (9, 42)]))
        if not g.battles or g.battles[-1][0] == 0: continue
        hp, lv, mx = g.battles[-1][1]
        if lv >= level: return spring()
        if hp * 2 < mx: spring(); g.battles.append((0, (mx, lv, mx), 0, 0))
def item(x, y, dx, flag):
    cave(x, y); g.step(dx); g.key(A); g.mash(); print('Item', hex(flag), g.flag(flag))
enter(); g.shot('grotte'); g.mash(); status('Grotte'); spring(); g.shot('quelle')
if '--level' in sys.argv: train_cave(int(sys.argv[sys.argv.index('--level') + 1]))
item(13, 37, RIGHT, 0x29); item(13, 30, RIGHT, 0x28); spring()
cave(11, 27); g.step(UP); g.run(30); g.mash(shots=('kammer', 12)); status('Kammer')
cave(10, 11); g.step(UP); g.run(30); g.shot('noch_nicht'); g.mash(); print('Nordsperre', g.pos())
cave(9, 21); g.step(UP); g.key(A); g.run(60); g.shot('marins_boot'); g.mash()
n = 0
while g.var(STORY) < 9:
    n += 1; cave(9, 15); g.step(UP); g.key(A); g.run(30); g.mash(shots=('boss', 6)); status(f'Boss Versuch {n}')
    if g.map() != 'Nebelgrotte': enter(); spring()
g.run(60); g.shot('nach_boss')
item(21, 29, RIGHT, 0x2A); cave(21, 39); g.step(DOWN); g.run(40); g.shot('stufe'); print('Abkuerzung', g.pos())
spring(); cave(5, 4); cross(UP, 'Klippenpfad'); g.run(60); g.shot('nordstueck'); status('Nordstueck')

# --- Ankerbrueck (v0.8) ---
def door(x, y, ziel): g.goto(x, y); cross(UP, ziel); g.run(60)
def out(x, y): g.goto(x, y); cross(DOWN, 'Ankerbrueck'); g.run(60)
def talk(x, y, k, name=None):
    g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 110)
    if name: g.shot(name)
    g.mash()
g.goto(10, 0); cross(UP, 'Ankerbrueck'); g.shot('ankerbrueck'); status('Ankerbrueck')
g.goto(11, 25); g.step(UP); g.run(30); g.mash(shots=('kai', 10)); status('Klipp am Kai')
door(15, 17, 'Ankerbrueck_Labor'); g.mash(shots=('labor', 12)); status('Labor')
print('Pokedex', g.flag(0x861), 'Laufschuhe', g.flag(0x8C0))
out(6, 12); door(14, 10, 'SlateportCity_House'); talk(4, 5, UP); print('Wiebke', g.flag(0x2F)); out(3, 7)
door(5, 10, 'SlateportCity_PokemonCenter_1F'); talk(7, 4, UP, 'center'); out(7, 8)
door(5, 17, 'SlateportCity_Mart'); out(3, 7)
talk(19, 10, UP); talk(3, 21, UP); print('Items', g.flag(0x2D), g.flag(0x2E))
talk(26, 13, UP, 'leuchtturm'); status('Ende v0.8')
g.goto(10, 38); cross(DOWN, 'Klippenpfad'); g.run(60)

# Rueckweg: durch die Grotte ins Dorf, Mutter sieht die Muetze
cave_exit = lambda: (cave(13, 46), g.step(DOWN), [cross(DOWN, 'Klippenpfad') for _ in range(1)])
g.goto(5, 2); cross(UP, 'Nebelgrotte'); cave_exit(); status('Grotte verlassen')
g.goto(6, 18) and g.goto(8, 45); cross(DOWN, 'Grauwasser'); g.goto(7, 10); g.step(UP); g.key(A); g.mash(shots=('mutter', 10)); status('Mutter')
