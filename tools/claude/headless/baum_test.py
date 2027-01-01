# v2.4.2: Baumraender ohne Fenster pruefen (Bilder der geaenderten Stellen, Wege frei).
# A: ab spielstaende/13_glumanda.sav (Klippenpfad, Stand 12): Klippenpfad unten -> GRAUWASSER -> STRAND,
#    am Strand die Baumreihe ablaufen, Fels und Einzelbaum sind fest, MARINs Weg (Zeile 9) frei.
# B: ab 02_deichweg.sav: Deichweg nach unten bis vor Ankerbrueck (Weg frei), Bild unten.
# C: ab 03_fennhusen.sav: Fennhusen unten.
# D/E: ab 05_funkhoehe.sav: Funkhoehe unten, nach Sueden durch die Windheide bis SALZHOEFT.
# Mit --sichern legt A den Spielstand 14_strand.sav an (Strand (10,6), Stand 12).
# usage: baum_test.py [ROM] [--sichern]   Screenshots: $SHOTS/baum/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/baum'
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT, Game
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def weiter(richtung, ziel, n=8):
    for _ in range(n):
        if g.map() == ziel: break
        g.step(richtung); g.run(30); g.mash()
    g.run(30); g.mash()
    return g.map() == ziel
def gehe(x, y, text):
    try: g.goto(x, y)
    except RuntimeError as e: print('  goto:', e)
    check(g.pos() == (x, y), f'{text}: {g.pos()} (Ziel {(x, y)})')

# ---------------------------------------------------------------- A
g = lade(HIER + '/spielstaende/13_glumanda.sav', ROM)
gehe(8, 44, 'A: Klippenpfad unten erreichbar')
g.shot('a_klippenpfad_unten')
check(weiter(DOWN, 'Grauwasser'), f'A: nach GRAUWASSER: {g.map()}')
gehe(4, 5, 'A: Grauwasser oben links unter dem Wald')
g.shot('a_grauwasser_oben')
gehe(12, 16, 'A: Grauwasser unten bei den zwei Baeumen')
g.shot('a_grauwasser_unten')
gehe(0, 9, 'A: Grauwasser Westrand')
check(weiter(LEFT, 'GrauwasserStrand'), f'A: zum STRAND: {g.map()}')
gehe(13, 6, 'A: Strand vor der Baumgruppe')
g.shot('a_strand_rechts')
gehe(6, 5, 'A: Strand links unter der Nische')
g.shot('a_strand_links')
gehe(6, 3, 'A: in die Nische links (6,3)')
gehe(14, 3, 'A: in die Nische rechts (14,3)')
for ziel, text in (((8, 3), 'Fels (8,3)'), ((8, 7), 'Einzelbaum (8,7)'), ((10, 4), 'Baumgruppe (10,4)')):
    try: g.goto(*ziel)
    except RuntimeError: pass
    check(g.pos() != ziel, f'A: {text} nicht betretbar: {g.pos()}')
gehe(18, 9, 'A: MARINs Ausloeser-Spalte (18,9)')
gehe(6, 9, 'A: MARINs Weg bis ans Ufer (6,9)')
gehe(10, 6, 'A: Strand unter der Baumgruppe (Spielstand 14)')
if '--sichern' in sys.argv: sichere(g, HIER + '/spielstaende/14_strand.sav')
g.p.kill()

# ---------------------------------------------------------------- B
g = lade(HIER + '/spielstaende/02_deichweg.sav', ROM)
gehe(10, 36, 'B: Deichweg Weg nach unten')
g.shot('b_deichweg_unten')
gehe(10, 43, 'B: Deichweg bis vor Ankerbrueck')
g.p.kill()

# ---------------------------------------------------------------- C
g = lade(HIER + '/spielstaende/03_fennhusen.sav', ROM)
gehe(8, 21, 'C: Fennhusen Weg nach Sueden')
g.shot('c_fennhusen_unten')
g.p.kill()

# ---------------------------------------------------------------- D/E
g = lade(HIER + '/spielstaende/05_funkhoehe.sav', ROM)
gehe(11, 20, 'E: Funkhoehe Weg nach Sueden')
g.shot('e_funkhoehe_unten')
g.p.kill()
# v2.6.1: seit v2.5.13.2 liegt die SALZGROTTE zwischen FUNKHOEHE und WINDHEIDE: D startet in der Windheide
g = lade(HIER + '/spielstaende/32_glutstube.sav', ROM)
check(g.map() == 'Windheide', f'D: in der Windheide: {g.map()}')
gehe(10, 17, 'D: Windheide Mitte am Weg')
g.shot('d_windheide_mitte')
gehe(20, 36, 'D: Windheide unten am Weg')
g.shot('d_windheide_unten')
gehe(21, 43, 'D: Windheide Suedausgang')
check(weiter(DOWN, 'Salzhoeft'), f'D: nach SALZHOEFT: {g.map()}')
gehe(21, 8, 'D: Salzhoeft rechts oben')
g.shot('d_salzhoeft_oben')
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
