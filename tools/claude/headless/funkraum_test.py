# Funkraum im Pokemon-Center (v2.3.5) ohne Fenster pruefen.
# Braucht die Zustaende aus durchspielen.py (/tmp/vor_edda.state, /tmp/spitze.state, /tmp/fennhusen.state,
# /tmp/salzhoeft.state, /tmp/funkhoehe.state). Screenshots: /home/claude/shots/funkraum/
# Achtung: Nach dem Laden eines Zustands aus einer Datei (G) zeichnet libmgba 0.10 keine Schrift mehr.
# Fuer Bilder mit Text sichert das Skript darum im Spiel und startet einen neuen Prozess mit diesem
# Spielstand (SAV=...) ueber WEITER.
# usage: funkraum_test.py [ROM] [--nur A,B,C,D]
import sys, os
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/funkraum'
from gba import *
ROM = [a for a in sys.argv[1:2] if a.endswith('.gba')]
NUR = sys.argv[sys.argv.index('--nur') + 1].split(',') if '--nur' in sys.argv else 'ABCDE'
FLAG, STORY, BADGE1 = 0x45, 0x404E, 0x867
fehler = []
ELF0 = os.environ.get('ELF', ROOT + '/pokeemerald.elf')
g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def cross(k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()
def talk(x, y, k, name=None, n=4):
    g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
    g.mash(shots=(name, n) if name else None)
def sb2(): return g.u(g.sym['gSaveBlock2Ptr'], 4)
def geld(): return g.u(g.sb1() + 0x490, 4) ^ g.u(sb2() + 0xAC, 4)
def setze_geld(n):                                 # Geld ist mit dem Schluessel aus SaveBlock2 verschluesselt
    v = n ^ g.u(sb2() + 0xAC, 4)
    for i in range(4): g.cmd(f'w {g.sb1() + 0x490 + i:x} {v >> 8 * i & 0xFF:x}')
def starte(sav=None, state=None):
    """Neuer Emulator: mit state ab Zustandsdatei, sonst ueber WEITER aus dem Spielstand sav."""
    global g
    if g: g.p.kill()
    if sav: os.environ['SAV'] = sav
    else: os.environ.pop('SAV', None)
    # Zustandsdateien passen nur zur ROM, mit der sie entstanden: STATE_ROM/STATE_ELF (Spielstaende passen immer)
    rom = [os.environ['STATE_ROM']] if state and os.environ.get('STATE_ROM') else ROM
    os.environ['ELF'] = os.environ.get('STATE_ELF', ELF0) if state and os.environ.get('STATE_ROM') else ELF0
    g = Game(*rom)
    if state: g.run(100); g.cmd(f'G {state}'); g.run(30); g.mash(); return
    g.run(400)
    for i in range(40):
        if g.overworld(): break
        g.key(START if i < 4 else A, 3, 40)
    g.run(60); g.mash(btn=B)
def sichern(name="sichern"):
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 4")   # POKeDEX, POKeMON, BEUTEL, Name, SICHERN
    g.key(START, 3, 40); g.key(A, 3, 60)
    for i in range(4): g.key(A, 3, 150)
    g.run(300); g.mash(btn=B); g.run(120)
def umziehen(state, weg, sav):
    """Zustand laden, weg() laufen, im Spiel sichern, neu ueber WEITER starten (Schrift sichtbar)."""
    if os.path.exists(sav): os.remove(sav)
    starte(sav=sav, state=state); weg(); sichern()
    starte(sav=sav)
    print('weiter in', g.map(), g.pos(), flush=True)
def hoch(name):                                    # vom Center-Eingang die Treppe hinauf
    g.goto(2, 6); g.step(LEFT); g.run(80); g.mash()
    check(g.map() == 'Funkraum', f'{name}: Treppe hoch, jetzt {g.map()} {g.pos()}')
def runter(center):
    g.goto(2, 6); g.step(LEFT); g.run(80); g.mash()
    check(g.map() == center and g.pos() in ((1, 6), (2, 6)), f'Treppe runter nach {center}: {g.map()} {g.pos()}')
def brett(name): talk(3, 6, RIGHT, f'brett_{name}', 4)

if 'A' in NUR:   # vor dem Orden ist die Treppe gesperrt
    def weg_a():
        g.goto(6, 17); cross(DOWN, 'Ankerbrueck'); g.goto(5, 10); cross(UP, 'SlateportCity_PokemonCenter_1F'); g.run(60)
    umziehen('/tmp/vor_edda.state', weg_a, '/tmp/fr_a.sav')
    check(g.map() == 'SlateportCity_PokemonCenter_1F' and not g.flag(FLAG) and not g.flag(BADGE1),
          f'vor dem Orden im Center: Flag {g.flag(FLAG)}, Orden {g.flag(BADGE1)}')
    g.shot('a_center'); talk(3, 6, LEFT, 'a_umbau', 3)
    g.goto(3, 6); g.step(LEFT); g.run(30); g.step(LEFT); g.run(30)
    check(g.map() == 'SlateportCity_PokemonCenter_1F', f'vor dem Orden kein Weg nach oben: {g.map()} {g.pos()}')

if 'B' in NUR:   # nach dem Orden: Einfuehrung genau einmal, danach Treppe frei
    def weg_b():
        g.goto(10, 3); g.step(UP); g.run(80); g.mash()
        for _ in range(5): g.step(DOWN)
        g.goto(6, 17); cross(DOWN, 'Ankerbrueck'); g.goto(5, 10)
    umziehen('/tmp/spitze.state', weg_b, '/tmp/fr_b.sav')
    check(g.flag(BADGE1) == 1 and not g.flag(FLAG), f'Orden 1, Szene noch nicht gesehen ({g.map()} {g.pos()})')
    g.step(UP); g.run(20)
    for i in range(40):
        g.run(12)
        if i % 2 == 0: g.shot(f'b_szene_{i:02d}')
        if i > 8 and i % 2: g.key(A, 3, 10)
    g.mash(shots=('b_einfuehrung', 2))
    check(g.flag(FLAG) == 1, 'Einfuehrung gesehen, Flag 0x45 gesetzt')
    talk(3, 5, LEFT, 'b_hinweis', 3)              # Figur steht jetzt neben der Treppe auf (2,5)
    g.goto(6, 7); cross(DOWN, 'Ankerbrueck'); g.goto(5, 10); cross(UP, 'SlateportCity_PokemonCenter_1F'); g.run(80)
    check(g.free(), 'zweiter Besuch: keine Szene mehr'); g.shot('b_zweiter_besuch')
    hoch('Ankerbrueck'); g.shot('b_funkraum')
    sichern('sichern_funkraum'); os.replace('/tmp/fr_b.sav', '/tmp/fr_funkraum.sav')

if 'C' in NUR:   # Funkraum von Ankerbrueck: Brett, Funkerin, Funkgeraet, Erinnerer
    starte(sav='/tmp/fr_funkraum.sav')
    check(g.map() == 'Funkraum', f'WEITER im Funkraum: {g.map()} {g.pos()}')
    brett('ankerbrueck')
    talk(2, 4, UP, 'c_funkerin', 3)
    talk(3, 4, UP, 'c_funkgeraet', 3)
    setze_geld(3000); talk(6, 4, UP, 'c_erinnerer_arm', 3)
    check(geld() == 3000, f'Erinnerer ohne genug Geld: nichts abgezogen ({geld()})')
    setze_geld(20000)
    def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
    def bis(name, k=A, n=80, wait=40):
        for _ in range(n):
            if cb() == g.sym[name] & ~1: g.run(60); return True
            g.key(k, 3, wait)
        return False
    def erinnerer_bis_liste(tag):
        g.goto(6, 4); g.cmd(f'k {UP} 3'); g.run(20)
        check(bis('CB2_PokeStorage'), f'{tag}: PC-Box zur Auswahl offen'); g.shot(f'c_{tag}_box')
        g.key(A, 3, 60); g.shot(f'c_{tag}_box_menue'); g.key(A, 3, 60)   # Krabby, WAEHLEN
        check(bis('CB2_MoveRelearnerMain'), f'{tag}: Attackenliste offen'); g.shot(f'c_{tag}_liste')
    # Abbruch in der Attackenliste: nichts bezahlt
    erinnerer_bis_liste('abbruch')
    print('Geld in der Liste', geld())
    g.key(B, 3, 60)
    for _ in range(10): g.run(30)
    g.shot('c_abbruch_frage'); g.key(A, 3, 60)
    check(bis('CB2_PokeStorage', k=B), 'Abbruch: zurueck zur Auswahl')
    print('Geld nach Abbruch', geld()); g.shot('c_abbruch_wieder_box')
    bis('CB2_Overworld', k=B); g.mash(shots=('c_abbruch_ende', 3))
    check(geld() == 20000, f'Erinnerer abgebrochen: Geld unveraendert ({geld()})')
    # Erfolg: Aquaknarre wieder lernen, eine Attacke vergessen
    erinnerer_bis_liste('lernen')
    g.key(A, 3, 60); g.shot('c_lernen_frage'); g.key(A, 3, 60)
    for i in range(40):
        if cb() == g.sym['CB2_Overworld'] & ~1: break
        if i % 3 == 0: g.shot(f'c_lernen_{i:02d}')
        g.key(A, 3, 50)
    g.mash(shots=('c_lernen_ende', 2))
    check(geld() == 15000, f'Attacke gelernt: 5.000 P abgezogen ({geld()})')
    runter('SlateportCity_PokemonCenter_1F')

if 'D' in NUR:   # Grauwasser: dynamischen Warp im Funkraum auf das Center in Grauwasser umbiegen
    starte(sav='/tmp/fr_funkraum.sav')
    grp, num = [k for k, v in g.maps.items() if v == 'DewfordTown_PokemonCenter_1F'][0]
    g.cmd(f'w {g.sb1() + 0x14:x} {grp:x}'); g.cmd(f'w {g.sb1() + 0x15:x} {num:x}')
    brett('grauwasser'); talk(2, 4, UP, 'd_funkerin_grauwasser', 3)
    runter('DewfordTown_PokemonCenter_1F'); g.shot('d_grauwasser_unten')
    hoch('Grauwasser'); runter('DewfordTown_PokemonCenter_1F')

if 'E' in NUR:   # Fennhusen, Salzhoeft, Funkhoehe aus spaeteren Zustaenden
    for state, ort, tuer, center in (('/tmp/fennhusen.state', 'Fennhusen', (3, 8), 'FallarborTown_PokemonCenter_1F'),
                                     ('/tmp/salzhoeft.state', 'Salzhoeft', (4, 19), 'VerdanturfTown_PokemonCenter_1F'),
                                     ('/tmp/funkhoehe.state', 'Funkhoehe', (4, 14), 'FortreeCity_PokemonCenter_1F')):
        def weg():
            if g.map() == ort: g.goto(*tuer); cross(UP, center); g.run(80); g.mash()
        umziehen(state, weg, f'/tmp/fr_{ort}.sav')
        print(ort, 'Story', g.var(STORY), 'Flag', g.flag(FLAG), g.map(), g.pos(), flush=True)
        check(g.map() == center, f'{ort}: im Center')
        g.shot(f'e_{ort.lower()}_center'); talk(3, 5, LEFT, f'e_{ort.lower()}_hinweis', 4)
        hoch(ort); brett(ort.lower()); talk(2, 4, UP, f'e_funkerin_{ort.lower()}', 3); talk(3, 4, UP, f'e_funk_{ort.lower()}', 3)
        runter(center)
    # Fennhusen nach HANNEs Orden (Stand 23+): FIETEs Zettel ist abgenommen
    def weg():
        if g.map() == 'Fennhusen': g.goto(3, 8); cross(UP, 'FallarborTown_PokemonCenter_1F'); g.run(80); g.mash()
    umziehen('/tmp/kapelle.state', weg, '/tmp/fr_kapelle.sav')
    print('Fennhusen spaet: Story', g.var(STORY), g.map(), g.pos(), flush=True)
    if g.map() == 'FallarborTown_PokemonCenter_1F': hoch('Fennhusen spaet'); brett('fennhusen_spaet')

print('FEHLER:', fehler if fehler else 'keine')
