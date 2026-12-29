# v2.5.10: Spielbeginn im Zimmer, geweckt vom Radio. Neues Spiel vom Intro an (Startszene geaendert,
# daher laut Testregeln einmal vom Spielstart bis ins Dorf): Weckszene im Bett mit Radio, Treppe
# hinunter, Szene mit der Mutter (KRABBY, Baelle, Traenke), hinaus nach GRAUWASSER. Sichert dort
# und legt spielstaende/27_weckszene.sav an (mit --sichern).
# Screenshots (Textboxen): /home/claude/shots/radio/
# usage: radio_test.py [ROM] [--sichern]
import sys, os, shutil
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/radio'
os.environ.setdefault('TEXTSHOTS', 'Grauwasser_Zimmer_Text_Radio*,DewfordTown_House2_Text_Opening1,DewfordTown_House2_Text_ReceivedMon')
SICHERN = '--sichern' in sys.argv
args = [a for a in sys.argv[1:] if not a.startswith('--')]
SAV = '/tmp/weckszene.sav'
if os.path.exists(SAV): os.remove(SAV)
os.environ['SAV'] = SAV
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gba import Game, A, B, START, UP, DOWN, ROOT
g = Game(*args)
fehler = []
def check(ok, t):
    print(('OK   ' if ok else 'FEHLER ') + t, flush=True)
    if not ok: fehler.append(t)

g.run(400)
for i in range(400):
    cb = g.u(g.sym['gMain'] + 4, 4) & ~1
    naming = cb == g.sym.get('CB2_NamingScreen', 0) & ~1
    g.key(START if i < 6 or naming else A, 3, 25)
    if naming: g.run(20); g.key(A, 3, 60)
    if g.overworld() and g.map() in ('DewfordTown_House2', 'Grauwasser_Zimmer'): break
check(g.map() == 'Grauwasser_Zimmer', f'Spielbeginn im Zimmer: {g.map()} {g.pos()}')
check(g.pos() == (1, 4), f'im Bett: {g.pos()}')
while not g.scripting(): g.run(10)
g.run(150); g.shot('aufwachen')            # vor der ersten Box: Spieler im Bett, Radio
g.mash()
check(g.free() and g.map() == 'Grauwasser_Zimmer' and g.pos() == (2, 4), f'aufgestanden: {g.map()} {g.pos()}')
g.shot('nach_radio')

g.goto(7, 2)
for _ in range(6):
    if g.map() != 'Grauwasser_Zimmer': break
    g.step(UP)
g.run(60)
check(g.map() == 'DewfordTown_House2', f'Treppe hinunter: {g.map()}')
for _ in range(100):
    if g.scripting(): break
    g.run(10)
g.run(120); g.shot('zur_mutter')
g.mash()
check(g.free() and g.pos() == (6, 4), f'bei der Mutter: {g.pos()}')
hp = lambda k: g.u(g.sym['gParties'] + k * 100 + 86, 2)
party = sum(1 for k in range(6) if hp(k))
check(party == 1, f'POKeMON im Team: {party}')

# hinaus ins Dorf
g.goto(3, 7)
for _ in range(6):
    if g.map() != 'DewfordTown_House2': break
    g.step(DOWN)
g.run(60); g.mash()
check(g.map() == 'Grauwasser', f'im Dorf: {g.map()} {g.pos()}')
g.shot('dorf')

if SICHERN:
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 3")   # vor dem Boot ohne POKeDEX: SICHERN ist Eintrag 3
    g.key(START, 3, 40); g.key(A, 3, 60)
    for _ in range(4): g.key(A, 3, 150)
    g.run(300); g.mash(btn=B); g.run(120)
    shutil.copy(SAV, os.path.dirname(os.path.abspath(__file__)) + '/spielstaende/27_weckszene.sav')
    print('gesichert: spielstaende/27_weckszene.sav')

print('FERTIG,', len(fehler), 'Fehler')
sys.exit(1 if fehler else 0)
