# Spielt ohne Fenster vom Intro bis zum aktuellen Story-Ende durch (Demo, dann akt1.py und akt2.py; seit v2.7 bis zum Kirchturm in RUNGHOLT).
# Screenshots landen in /home/claude/shots. usage: durchspielen.py [ROM]
import sys, random
from gba import *
g = Game(*[a for a in sys.argv[1:2] if a.endswith('.gba')])
STORY = 0x404E

DEX_SEEN, DEX_CAUGHT, DEX_BYTES = 13720, 13849, 129   # offsetof(SaveBlock1, dexSeen/dexCaught)
def dex():                                     # (gesehen, gefangen) aus dem RAM
    return tuple(sum(bin(b).count('1') for b in g.mem(g.sb1() + o, DEX_BYTES)) for o in (DEX_SEEN, DEX_CAUGHT))
def bag_shot(name):                            # Beutel, Tasche BASIS-ITEMS, Gegenstand einsetzen
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} {1 + g.flag(0x861):x}")
    g.cmd(f"w {g.sym['gBagPosition'] + 5:x} 4")       # Tasche BASIS-ITEMS
    g.key(START, 4, 30); g.key(A, 4, 120)
    g.shot(name); g.key(A, 4, 30); g.key(A, 4, 150); g.shot(name + '_einsetzen')
    for _ in range(5): g.key(B, 4, 90)        # Meldung, Beutel, Startmenue schliessen
    g.mash(btn=B)
def dex_shot(name):                            # Pokedex-Zaehler ansehen, auch vor der Aktivierung
    a = g.sb1() + g.flagoff + 0x861 // 8; alt = g.u(a, 1)
    g.cmd(f'w {a:x} {alt | 1 << 0x861 % 8:x}'); g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 0")
    g.key(START, 4, 30); g.key(A, 4, 150); g.shot(name)
    for _ in range(4): g.key(B, 4, 90)
    g.mash(btn=B); a = g.sb1() + g.flagoff + 0x861 // 8   # SaveBlock1 wandert beim Neuladen der Karte
    g.cmd(f'w {a:x} {g.u(a, 1) & ~(1 << 0x861 % 8) | alt & 1 << 0x861 % 8:x}')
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
    while g.map() != 'Klippenpfad' or not g.goto(x, y):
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
print('Pokedex vor dem Fund (gesehen, gefangen)', dex())
g.goto(12, 9); g.cmd('F /tmp/vor_boot.state'); g.step(UP); g.key(A); g.mash(shots=('geraet', 4))  # Boot, Logbuch und Pokedex des Vaters
print('Pokedex nach dem Fund', dex(), 'im Startmenue', g.flag(0x861))
bag_shot('beutel_geraet'); dex_shot('dex_vor_aktivierung')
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
    while g.map() != 'Nebelgrotte' or not g.goto(x, y):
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
spring()
while g.map() != 'Klippenpfad': cave(5, 4); cross(UP, 'Klippenpfad')
g.run(60); g.shot('nordstueck'); status('Nordstueck')

# --- Ankerbrueck (v0.8) ---
def door(x, y, ziel): g.goto(x, y); cross(UP, ziel); g.run(60)
def out(x, y): g.goto(x, y); cross(DOWN, 'Ankerbrueck'); g.run(60)
def talk(x, y, k, name=None):
    g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 110)
    if name: g.shot(name)
    g.mash()
g.goto(10, 0); cross(UP, 'Ankerbrueck'); g.shot('ankerbrueck'); status('Ankerbrueck')
g.goto(11, 25); g.step(UP); g.run(30); g.mash(shots=('kai', 10)); status('Klipp am Kai')
g.goto(15, 17); g.cmd('F /tmp/vor_labor.state'); door(15, 17, 'Ankerbrueck_Labor'); g.mash(shots=('labor', 12)); status('Labor')
print('Pokedex', g.flag(0x861), 'Laufschuhe', g.flag(0x8C0), 'Zaehler', dex())
bag_shot('beutel_nach_labor'); dex_shot('dex_nach_aktivierung')
out(6, 12); door(14, 10, 'SlateportCity_House'); talk(4, 5, UP); print('Wiebke', g.flag(0x2F)); out(3, 7)
door(5, 10, 'SlateportCity_PokemonCenter_1F'); talk(7, 4, UP, 'center'); out(7, 8)
door(5, 17, 'SlateportCity_Mart'); out(3, 7)
talk(19, 10, UP); talk(3, 21, UP); print('Items', g.flag(0x2D), g.flag(0x2E))
talk(26, 13, UP, 'leuchtturm'); status('Ende v0.8')

# --- Leuchtturm-Arena (v0.9) ---
BADGE1 = 0x860 + 7
def tower():                                   # von Ankerbrueck (auch nach Niederlage) in den Leuchtturm
    while g.map() != 'Leuchtturm':
        if g.map() != 'Ankerbrueck': out(7, 8)
        g.goto(26, 13); g.step(UP); g.run(60); g.mash(shots=('turm_ankunft', 8))
def mirror(x, y, k, name=None):              # Spiegel von (x,y) aus in Richtung k anstossen
    g.goto(x, y); g.step(k); g.run(10); g.key(A, 3, 60)
    if name: g.shot(name)
    g.mash()
tower(); status('Leuchtturm'); g.shot('turm_start')
g.goto(8, 16); talk(8, 16, DOWN, 'jost')
# v2.4.3: elf Spiegel, sieben davon umstellen (Loesung siehe leuchtturm_test.py / gen_leuchtturm.py)
mirror(9, 16, DOWN, 'spiegel_falsch'); mirror(9, 16, DOWN)              # Irrweg-Spiegel hin und zurueck
for n, (x, y, k) in enumerate(((3, 10, UP), (8, 9, RIGHT), (10, 11, LEFT), (4, 11, RIGHT), (5, 16, UP), (3, 16, UP))):
    mirror(x, y, k, 'spiegel_1' if n == 0 else None)
mirror(7, 13, LEFT, 'spiegel_geloest')
print('Gitter offen', g.flag(0x30), 'Spiegel', g.var(0x4083))
mirror(7, 13, LEFT, 'spiegel_fest')
g.cmd('F /tmp/vor_edda.state')                # fuer edda_test.py
import edda_hilfe
n = 0
while not g.flag(BADGE1):                      # Felsgrab wie von Jost gelehrt; ab Versuch 4 Abkuerzung Lv 16
    n += 1; tower(); edda_hilfe.install(g, 16 if n > 3 else 0)
    g.goto(6, 7)
    for _ in range(4): g.step(UP)
    g.run(10); g.key(A); g.mash(shots=('edda', 10)); status(f'Edda Versuch {n}' + (' (Lv 16 simuliert)' if n > 3 else ''))
g.choose = lambda: Game.choose(g)
g.run(30); g.shot('nach_edda'); print('Orden', g.flag(BADGE1), 'TM', g.flag(0xAA))
g.cmd('F /tmp/nach_edda.state')

# --- Turmspitze, Cliffhanger (v1.0) ---
g.goto(6, 2); g.step(UP); g.run(60); status('Turmspitze')
g.mash(shots=('spitze', 6)); g.shot('spitze_ende'); status('Ende der Demo')
print('Boot versteckt', g.flag(0x31), 'Edda oben versteckt', g.flag(0x32))
g.cmd('F /tmp/spitze.state'); g.goto(13, 10); g.step(UP); g.run(80); g.mash(); status('wieder unten'); g.shot('wieder_unten')   # v2.6.1: Laternentuer seit v2.4.3 auf (13,9)
for _ in range(5): g.step(DOWN)                # durchs offene Gitter zurueck nach Ankerbrueck
g.goto(6, 17); cross(DOWN, 'Ankerbrueck'); g.run(60); g.shot('tor_von_aussen'); status('Ende v0.9')
door(5, 10, 'SlateportCity_PokemonCenter_1F'); talk(7, 4, UP); out(7, 8)    # heilen vor dem Rueckweg
g.goto(10, 38); cross(DOWN, 'Klippenpfad'); g.run(60)

# Rueckweg: durch die Grotte ins Dorf, Mutter sieht die Muetze
cave_exit = lambda: (cave(13, 46), g.step(DOWN), [cross(DOWN, 'Klippenpfad') for _ in range(1)])
g.goto(5, 2); cross(UP, 'Nebelgrotte'); cave_exit(); status('Grotte verlassen')
g.goto(6, 18) and g.goto(8, 45); cross(DOWN, 'Grauwasser'); g.goto(7, 10); g.step(UP); g.key(A); g.mash(shots=('mutter', 10)); status('Mutter')


# --- Akt 1 (ab v1.4): eigenes Skript, startet vom Zustand auf der Turmspitze ---
# v2.6.1: ab Akt 1 sind die Gegner auf ein Team ausgelegt; der Bot spielt mit festen Kampfwerten (testbot_stark.py)
import testbot_stark; testbot_stark.an()
import akt1; akt1.run(g)

# --- Akt 2 (ab v2.2): Windheide und Funkhoehe ---
import akt2; akt2.run(g)
