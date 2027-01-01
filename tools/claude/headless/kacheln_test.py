# v2.4.4: Neue Kacheln (ORAS-Stil von leob0505) und Gruen aus gen_gruen.py ohne Fenster pruefen.
# A: ab 14_strand.sav (Strand, Abend): Palme und Beerenbusch fest, MARINs Weg (Zeile 9) frei, Bild;
#    weiter nach GRAUWASSER (Bild), ins Elternhaus, Treppe hoch, Zettel "DANKE" lesen (Textbilder).
# B: ab 02_deichweg.sav: Laubbaum und Tanne fest, Bilder, Weg bis vor Ankerbrueck frei.
# C: ab 05_funkhoehe.sav: Funkhoehe (Bild), Windheide mit Felsen und Taennchen, weiter bis SALZHOEFT.
# Uhlenwald nur gerendert (render_map.py): vom Spielstand 10 aus haengt der Weg nach oben.
# Mit --sichern legt A den Spielstand 16_zimmer_danke.sav an (Zimmer (6,2) unter dem Zettel, Stand 12).
# usage: kacheln_test.py [ROM] [--sichern]   Screenshots: $SHOTS/kacheln/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/kacheln'
os.environ.setdefault('TEXTSHOTS', 'Grauwasser_Zimmer_Text_Danke')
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
def fest(ziele):
    for ziel, text in ziele:
        try: g.goto(*ziel)
        except RuntimeError: pass
        check(g.pos() != ziel, f'{text} {ziel} nicht betretbar: {g.pos()}')

# ---------------------------------------------------------------- A
# Hinweis: Ein Spielstand stellt beim Laden die Felder rund um den Spieler aus dem Speicher wieder
# her (Kartenausschnitt im Spielstand). Deshalb erst einmal die Karte wechseln und zurueckkommen.
g = lade(HIER + '/spielstaende/14_strand.sav', ROM)
gehe(19, 9, 'A: Strand Ostrand')
check(weiter(RIGHT, 'Grauwasser'), f'A: nach GRAUWASSER: {g.map()}')
check(weiter(LEFT, 'GrauwasserStrand'), f'A: zurueck zum STRAND: {g.map()}')
fest((((7, 13), 'A: Palme'), ((9, 5), 'A: Beerenbusch')))
gehe(8, 11, 'A: Strand neben der Palme')
g.shot('a_strand_palme')
gehe(18, 9, 'A: MARINs Ausloeser-Spalte (18,9)')
gehe(6, 9, 'A: MARINs Weg bis ans Ufer (6,9)')
gehe(19, 9, 'A: Strand Ostrand')
check(weiter(RIGHT, 'Grauwasser'), f'A: nach GRAUWASSER: {g.map()}')
gehe(10, 11, 'A: Grauwasser Mitte')
g.shot('a_grauwasser')
gehe(8, 9, 'A: vor dem Elternhaus')
check(weiter(UP, 'DewfordTown_House2', 3), f'A: ins Elternhaus: {g.map()}')
gehe(7, 2, 'A: vor der Treppe')
check(weiter(UP, 'Grauwasser_Zimmer', 3), f'A: Treppe hoch: {g.map()}')
gehe(6, 2, 'A: unter dem Zettel')
g.cmd(f'k {UP} 8'); g.run(30); g.key(A, 3, 20); g.run(60); g.shot('a_zettel'); g.mash()
check(g.tcount.get('Grauwasser_Zimmer_Text_Danke', 0) >= 6, f"A: Zettel DANKE gelesen ({g.tcount.get('Grauwasser_Zimmer_Text_Danke', 0)} Boxen)")
check(g.free(), 'A: nach dem Zettel frei')
if '--sichern' in sys.argv: sichere(g, HIER + '/spielstaende/16_zimmer_danke.sav')
g.p.kill()

# ---------------------------------------------------------------- B
g = lade(HIER + '/spielstaende/02_deichweg.sav', ROM)
gehe(10, 43, 'B: Deichweg bis vor Ankerbrueck')
check(weiter(DOWN, 'Ankerbrueck'), f'B: nach ANKERBRUECK: {g.map()}')
check(weiter(UP, 'Deichweg'), f'B: zurueck auf den Deichweg: {g.map()}')
fest((((14, 8), 'B: Laubbaum'), ((15, 36), 'B: Tanne'), ((13, 37), 'B: Felsen')))
gehe(12, 9, 'B: Deichweg am Laubbaum')
g.shot('b_deichweg_laubbaum')
gehe(13, 36, 'B: Deichweg an der Tanne')
g.shot('b_deichweg_tanne')
g.p.kill()

# ---------------------------------------------------------------- C
g = lade(HIER + '/spielstaende/05_funkhoehe.sav', ROM)
gehe(11, 20, 'C: Funkhoehe Weg nach Sueden')
g.shot('c_funkhoehe')
g.p.kill()
# v2.6.1: seit v2.5.13.2 liegt die SALZGROTTE zwischen FUNKHOEHE und WINDHEIDE: weiter ab der Windheide
g = lade(HIER + '/spielstaende/32_glutstube.sav', ROM)
check(g.map() == 'Windheide', f'C: in der Windheide: {g.map()}')
# v2.6.1: Felsen (9,8) und Taennchen (18,15) gibt es seit dem Umbau der Windheide (v2.5.13) dort nicht mehr
gehe(17, 16, 'C: Windheide am Taennchen')
g.shot('c_windheide')
gehe(10, 17, 'C: Windheide Mitte am Weg')
gehe(20, 36, 'C: Windheide unten am Weg')
g.shot('c_windheide_unten')
gehe(21, 43, 'C: Windheide Suedausgang')
check(weiter(DOWN, 'Salzhoeft'), f'C: nach SALZHOEFT: {g.map()}')
g.p.kill()

print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
