# v2.3.17: KRABBY und KINGLER mit Kerbe (das POKéMON des Vaters) ohne Fenster pruefen.
# Braucht die Test-ROM aus kerbe_testrom.sh (/tmp/v2317t.gba, ELF /tmp/v2317t.elf).
# A: 07_vater_kingler.sav (KINGLER von v2.3.15, noch normale Art): Nachruestung beim Laden zu KINGLER mit Kerbe,
#    Figur auf der Karte, Team-Menue, Bericht, Kampf (Rueckansicht), Box (ablegen und wieder holen).
# B: 02_deichweg.sav (KRABBY von v2.3.14, ohne Merkmal): Nachruestung zu KRABBY mit Kerbe, Figur, Team-Menue, Bericht,
#    Kampf; dann Lv 27 kurz vor 28, Sieg, Entwicklung zu KINGLER mit Kerbe.
# C: neues Spiel: Startszene gibt KRABBY mit Kerbe.
# Am Ende entsteht spielstaende/09_kerbe.sav (wie 07, KINGLER mit Kerbe).
# usage: kerbe_test.py [TEST_ROM]   Screenshots: $SHOTS/kerbe/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/kerbe'
os.environ.setdefault('ELF', '/tmp/v2317t.elf')
ROM = sys.argv[1] if len(sys.argv) > 1 else '/tmp/v2317t.gba'
from gba import Game, A, B, START, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
KRABBY, KINGLER, KRABBY_K, KINGLER_K = 98, 99, 1574, 1575
fehler = []; g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def arten(): return [g.u(g.sym['gKerbeArten'] + 2 * i, 2) for i in range(6)]
def test(n):
    g.cmd(f"w {g.sym['gKerbeTest']:x} {n:x}")
    for i in range(60):                           # wird erst ausgefuehrt, wenn die Steuerung frei ist
        g.run(5)
        if g.u(g.sym['gKerbeTest'], 1) == 0: break
        if i % 10 == 9: g.key(B, 3, 20)
    g.run(10)
def box_art(): # Box 1, Platz 1 (nur pruefen, ob belegt: Art ist verschluesselt)
    return g.u(g.u(g.sym['gPokemonStoragePtr'], 4) + 4, 4)
def team(name):
    for _ in range(30):
        if g.free(): break
        g.key(B, 3, 20)
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 1")
    g.key(START, 3, 60); g.key(A, 3, 180); g.shot(f'{name}_team')
    g.key(A, 3, 90); g.key(A, 3, 200); g.shot(f'{name}_bericht')
    for _ in range(20):
        if g.free(): break
        g.key(B, 3, 60)
    g.run(30)
def kampf(name, entwicklung=False):
    test(2)
    bild = 0
    for i in range(1200):
        if g.overworld() and i > 30: break
        if g.mon(0)[3] and g.mon(1)[3] and not g.overworld():
            bild += 1
            if bild in (20, 26): g.shot(f'{name}_kampf{bild}')
        if entwicklung and not g.overworld() and g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym.get('CB2_EvolutionSceneUpdate', 1) & ~1 and i % 25 == 0:
            g.shot(f'{name}_entwicklung_{i:04d}')
        if bild: g.choose()
        g.key(A, 3, 14)
    g.run(60); g.mash()
def figur(name):                                # KRABBY-Figur am Steg in Grauwasser (Szene mit dem Geraet)
    test(5)
    for _ in range(60):
        g.run(10)
        if g.map() == 'Grauwasser' and g.free(): break
    g.run(60); test(6); g.run(30)
    check(g.map() == 'Grauwasser', f'{name}: in Grauwasser am Steg')
    g.shot(f'{name}_figur')

# A: KINGLER
g = lade(HIER + '/spielstaende/07_vater_kingler.sav', ROM)
a = arten(); print('A Team:', a, flush=True)
check(KINGLER_K in a and KINGLER not in a, 'A: KINGLER des Vaters nach dem Laden mit Kerbe')
team('a'); kampf('a')
check(KINGLER_K in arten(), 'A: nach dem Kampf weiter mit Kerbe')
test(3); a = arten()
check(KINGLER_K not in a and box_art() != 0, 'A: in Box 1 gelegt')
test(4); a = arten()
check(KINGLER_K in a, 'A: aus der Box wieder im Team, Art mit Kerbe')
sichere(g, HIER + '/spielstaende/09_kerbe.sav'); g.p.kill()

# B: KRABBY und Entwicklung
g = lade(HIER + '/spielstaende/02_deichweg.sav', ROM)
a = arten(); print('B Team:', a, flush=True)
check(KRABBY_K in a and KRABBY not in a, 'B: KRABBY des Vaters nach dem Laden mit Kerbe')
team('b'); kampf('b')
test(1); kampf('b2', entwicklung=True)
a = arten(); print('B Team nach Entwicklung:', a, flush=True)
check(KINGLER_K in a and KRABBY_K not in a, 'B: KRABBY mit Kerbe hat sich zu KINGLER mit Kerbe entwickelt')
team('b2'); figur('b')
g.p.kill()

# C: neues Spiel
os.environ.pop('SAV', None)
g = Game(ROM); g.intro()
a = arten(); print('C Team:', a, flush=True)
check(a[0] == KRABBY_K, 'C: Startszene gibt KRABBY mit Kerbe')
g.shot('c_start'); g.p.kill()

print('FEHLER:' if fehler else 'ALLES OK', fehler)
