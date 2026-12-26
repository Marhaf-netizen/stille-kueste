# Uhlenwald (v2.3.13) ohne Fenster pruefen: Abzweigung am Deichweg, Wald, Wildpokemon, drei KAEFERSAMMLER,
# zwei Items, Sichtloch (Nebel reisst auf), Felskante, Weg nach LINDENHAG (seit v2.3.14 offen), Rueckweg.
# Braucht /tmp/deichweg.state aus durchspielen.py (STATE_ROM/STATE_ELF, falls die ROM eine andere ist).
# Weil libmgba nach dem Laden eines Zustands keine Schrift zeichnet, sichert das Skript erst im Spiel und
# startet dann neu ueber WEITER. Screenshots: $SHOTS/uhlenwald/
# usage: uhlenwald_test.py [ROM]
import sys, os
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/uhlenwald'
from gba import *
ROM = [a for a in sys.argv[1:2] if a.endswith('.gba')]
ELF0 = os.environ.get('ELF', ROOT + '/pokeemerald.elf')
TRAINER = {'LASSE': 0x500 + 615, 'JASPER': 0x500 + 616, 'MATTIS': 0x500 + 618}
fehler = []
g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def starte(sav=None, state=None):
    global g
    if g: g.p.kill()
    if sav: os.environ['SAV'] = sav
    else: os.environ.pop('SAV', None)
    rom = [os.environ['STATE_ROM']] if state and os.environ.get('STATE_ROM') else ROM
    os.environ['ELF'] = os.environ.get('STATE_ELF', ELF0) if state and os.environ.get('STATE_ROM') else ELF0
    g = Game(*rom)
    if state: g.run(100); g.cmd(f'G {state}'); g.run(30); g.mash(); return
    g.run(400)
    for i in range(40):
        if g.overworld(): break
        g.key(START if i < 4 else A, 3, 40)
    g.run(60); g.mash(btn=B)
def sichern():
    g.run(60); g.mash(btn=B); g.run(30)
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 4")
    g.key(START, 3, 40); g.key(A, 3, 60)
    for i in range(4): g.key(A, 3, 150)
    g.run(300); g.mash(btn=B); g.run(120)
def talk(x, y, k, name=None, n=4):
    g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
    g.mash(shots=(name, n) if name else None)
def cross(k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()
def heilen():                                       # Team voll heilen (Tests heilen nicht im Center)
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')
_choose = Game.choose
def choose_heil(self):                              # im Kampf: KRABBY (Lv 15, allein) bleibt bei vollen KP
    a = self.sym['gBattleMons']; mx = self.u(a + 46, 2)
    self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    for i in range(4): self.cmd(f'w {a + 38 + i:x} 14')          # AP
    for i in range(8): self.cmd(f'w {a + 24 + i:x} 6')           # Statuswerte neutral
    _choose(self)
Game.choose = choose_heil

sav = '/tmp/uw.sav'
if os.path.exists(sav): os.remove(sav)
starte(sav=sav, state='/tmp/deichweg.state')
g.goto(10, 27); sichern()
check(any(b != 0xFF for b in open(sav, 'rb').read()), 'im Spiel gesichert')
starte(sav=sav)
print('weiter in', g.map(), g.pos(), flush=True)
check(g.map() == 'Deichweg', f'Spielstand am Deichweg: {g.map()} {g.pos()}')

# Abzweigung und Schild
g.goto(14, 28); g.shot('abzweigung')
talk(11, 27, UP, 'schild', 3)
g.goto(23, 27); g.shot('waldrand'); cross(RIGHT, 'Uhlenwald')
check(g.map() == 'Uhlenwald' and g.pos() == (0, 26), f'Abzweigung in den Uhlenwald: {g.map()} {g.pos()}')
g.run(60); g.shot('eingang')

# Wildpokemon im hohen Gras unten links
start = len(g.battles); wild = []
for i in range(60):
    if len(g.battles) - start >= 6: break
    heilen()
    g.goto(6, 28) if i % 2 else g.goto(8, 29)
    if g.map() != 'Uhlenwald': break
wild = [b[2] for b in g.battles[start:]]
names = {10: 'Raupy', 13: 'Hornliu', 265: 'Waumpel', 43: 'Myrapla', 69: 'Knofensa', 273: 'Samurzel',
         313: 'Volbeat', 314: 'Illumise', 214: 'Skaraborn', 127: 'Pinsir'}
print('wilde Pokemon:', [names.get(s, s) for s in wild], flush=True)
check(len(wild) >= 3 and all(s in names for s in wild), f'Wildpokemon nur PFLANZE/KAEFER: {len(wild)} Kaempfe')
check(g.map() == 'Uhlenwald', f'nach dem Gras noch im Wald: {g.map()}')

# Trainer LASSE (10,24), Blick nach unten
heilen(); g.goto(9, 27); g.step(RIGHT); g.run(30); g.mash(shots=('lasse', 6))
check(g.flag(TRAINER['LASSE']), 'LASSE besiegt')
talk(10, 25, UP, 'lasse_danach', 3)

# Wundersamen (5,14); seit v2.3.18 an JULIANs Blick (x 6, y 16-18) vorbei (eigener Test julian_christian_test.py)
heilen(); g.goto(5, 15, avoid=[(6, 16), (6, 17), (6, 18)]); talk(5, 15, UP, 'item1', 4)
check(g.flag(0x1AA), 'WUNDERSAMEN eingesammelt')

# Trainer JASPER (24,16), Blick nach links
heilen(); g.goto(19, 16); g.step(RIGHT); g.run(30); g.mash(shots=('jasper', 6))
for _ in range(3):
    if not g.free(): g.mash()
check(g.flag(TRAINER['JASPER']), 'JASPER besiegt')

# Silberstaub (34,32)
heilen(); talk(34, 31, DOWN, 'item2', 4)
check(g.flag(0x1AB), 'SILBERSTAUB eingesammelt')

# Trainer MATTIS (29,9), Blick nach unten
heilen(); g.goto(29, 14); g.step(UP); g.run(30); g.mash(shots=('mattis', 6))
check(g.flag(TRAINER['MATTIS']), 'MATTIS besiegt')

# Weg zum Hain (seit v2.3.14 offen): Hainwaechter neben dem Pfad, rechts LINDENHAG
g.goto(35, 6); g.shot('vor_waechter'); talk(38, 6, DOWN, 'waechter', 4)
g.goto(39, 6); cross(RIGHT, 'FortreeCity')
check(g.map() == 'FortreeCity' and g.pos() == (0, 6), f'rechts weiter nach LINDENHAG: {g.map()} {g.pos()}')
g.mash(); g.step(LEFT); g.run(40); g.mash()
check(g.map() == 'Uhlenwald' and g.pos() == (39, 6), f'zurueck aus LINDENHAG: {g.map()} {g.pos()}')

# Sichtloch
g.goto(27, 6); g.shot('vor_sichtloch'); g.step(LEFT); g.run(20); g.step(LEFT); g.run(20); g.step(LEFT); g.run(30)
g.mash(shots=('sichtloch_text', 4))
g.goto(21, 9); g.run(60); g.shot('sichtloch')
talk(20, 8, UP, 'hoothoot', 3)
talk(16, 11, DOWN, 'aussicht', 4)
g.step(DOWN); g.run(60); g.mash()
check(g.pos() == (16, 13), f'Sprung ueber die Felskante: {g.pos()}')
g.run(60); g.shot('unter_der_kante')

# zurueck zum Deichweg
g.goto(0, 26); cross(LEFT, 'Deichweg')
check(g.map() == 'Deichweg' and g.pos() == (23, 27), f'zurueck am Deichweg: {g.map()} {g.pos()}')
g.goto(9, 20); check(g.map() == 'Deichweg', f'Hauptweg frei: {g.pos()}')
print('Kaempfe:', g.battles, flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
