# v2.5.13.4: Gebaeude sauber freigestellt (tools/claude/freistellen.py) – Bilder im Spiel vor den Gebaeuden.
# Spielstaende: 03 (Fennhusen), 27 (Grauwasser), 04 (Salzhoeft), 32 (Windheide), 33 (Funkhoehe).
# Prueft ausserdem, dass die Center-Tueren in Fennhusen, Grauwasser und Salzhoeft noch hineinfuehren.
# Am Ende entsteht spielstaende/37_freigestellt.sav (FUNKHOEHE (11,9) vor der Station).
# usage: freistellen_test.py [ROM]   Screenshots: $SHOTS/freistellen/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/freistellen'
ROM = sys.argv[1] if len(sys.argv) > 1 else None
from gba import UP, DOWN
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
S = HIER + '/spielstaende/'
def center(g, tuer, karte):
    g.goto(tuer[0], tuer[1] + 1); g.step(UP); g.run(80); g.mash()
    check('PokemonCenter' in g.map(), f'{karte}: durch die Center-Tuer {tuer} ins Center: {g.map()}')
    for _ in range(8):
        if 'PokemonCenter' not in g.map(): break
        g.step(DOWN); g.run(20)
    g.run(80); g.mash()
    check(g.map() == karte, f'{karte}: wieder draussen {g.pos()}')
for sav, karte, ziele, tuer in [
        ('03_fennhusen.sav', 'Fennhusen', [(5, 8, 'fennhusen_center'), (17, 16, 'fennhusen_haeuser')], (3, 7)),
        ('27_weckszene.sav', 'Grauwasser', [(5, 9, 'grauwasser_center'), (12, 14, 'grauwasser_haeuser')], (2, 10)),
        ('04_salzhoeft.sav', 'Salzhoeft', [(7, 19, 'salzhoeft_center')], (4, 18)),
        ('32_glutstube.sav', 'Windheide', [(17, 16, 'windheide_huette')], None),
        ('33_funkstrand.sav', 'Funkhoehe', [(8, 15, 'funkhoehe_center'), (11, 9, 'funkhoehe_station')], None)]:
    g = lade(S + sav, ROM)
    check(g.map() == karte, f'Start {sav}: {g.map()} {g.pos()}')
    for x, y, n in ziele:
        g.goto(x, y); g.run(30); g.shot(n)
        check(g.pos() == (x, y), f'{karte}: Blickpunkt {n} {g.pos()}')
    if tuer: center(g, tuer, karte)
    if karte == 'Funkhoehe':
        sichere(g, S + '37_freigestellt.sav'); print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
    g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
