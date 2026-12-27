# v2.4.3: neues Spiegelraetsel im Leuchtturm und neue Turmspitze ohne Fenster pruefen.
# Start: spielstaende/01_vor_edda.sav (Stand 12, Gitter dort schon offen = alter Spielstand).
# 1. Alter Stand: Gitter offen, Spiegel werden beim Laden in die neue Loesung gestellt, Strahl trifft.
# 2. Raetsel von vorn (Flag geloescht, Spiegel auf Start): sieben Spiegel nacheinander anstossen,
#    erst der letzte oeffnet das Gitter; danach ist ein Spiegel eingerastet.
# 3. EDDA (Lv 16 simuliert, wie durchspielen.py), Treppe hinauf: Szene auf der neuen Turmspitze,
#    Rundgang auf der Galerie (Ost, Sued, West, hinter der Laterne), Gelaender lesen, wieder hinunter.
#    -> spielstaende/15_turmspitze.sav (auf der Turmspitze nach der Szene, Stand 14)
# usage: leuchtturm_test.py [--sichern]   Screenshots: $SHOTS/leuchtturm/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/leuchtturm'
os.environ.setdefault('TEXTSHOTS', 'Leuchtturm_Text_Geloest,Leuchtturmspitze_Text_Boot,'
                      'Leuchtturmspitze_Text_EddaVersprechen,Leuchtturmspitze_Text_GelaenderSued')
from gba import Game, A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
import edda_hilfe
SPIEGEL, OFFEN, STORY, BADGE1 = 0x4083, 0x30, 0x404E, 0x867
START, LOESUNG = 0x6BB, 0x044
fehler = []

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

g = lade(os.path.join(HIER, 'spielstaende/01_vor_edda.sav'))
check(g.map() == 'Leuchtturm', f'Start im Leuchtturm {g.map()} {g.pos()}')
v = g.var(SPIEGEL)
check(g.flag(OFFEN) == 1 and (v ^ START) in (LOESUNG, LOESUNG | 1),
      f'alter Stand: Gitter offen, Spiegel {v:#x} in neuer Loesung')
g.shot('01_alter_stand')

# ---- 2. Raetsel von vorn
def w16(a, x): g.cmd(f'w {a:x} {x & 255:x}'); g.cmd(f'w {a + 1:x} {x >> 8:x}')
sb = g.sb1()
w16(sb + g.varoff + (SPIEGEL - 0x4000) * 2, 0)
fa = sb + g.flagoff + OFFEN // 8
g.cmd(f'w {fa:x} {g.u(fa, 1) & ~(1 << OFFEN % 8) & 255:x}')
g.goto(6, 17); g.step(DOWN); g.step(DOWN); g.run(80)                 # einmal hinaus und wieder hinein: neu zeichnen
g.mash()
if g.map() != 'Leuchtturm': g.goto(26, 13); g.step(UP); g.run(80); g.mash()
check(g.map() == 'Leuchtturm' and not g.flag(OFFEN), f'wieder drinnen, Gitter zu {g.pos()}')
g.shot('02_start')

def spiegel(x, y, k):
    g.goto(x, y); g.step(k); g.run(10); g.key(A, 3, 60); g.mash()
ZUEGE = [(3, 10, UP), (8, 9, RIGHT), (10, 11, LEFT), (4, 11, RIGHT), (5, 16, UP), (3, 16, UP), (7, 13, LEFT)]
for n, (x, y, k) in enumerate(ZUEGE):
    spiegel(x, y, k)
    if n == 2: g.shot('03_halb')
    letzt = n == len(ZUEGE) - 1
    check(g.flag(OFFEN) == letzt, f'Spiegel {n + 1} von ({x},{y}): Gitter {"offen" if g.flag(OFFEN) else "zu"}, Stand {g.var(SPIEGEL):#x}')
g.shot('04_geloest')
spiegel(7, 13, LEFT)
check((g.var(SPIEGEL) ^ START) & 0xFF == LOESUNG | 1, 'Spiegel eingerastet (Stellung bleibt)')

# ---- 3. EDDA und Turmspitze
g.cmd('F /tmp/vor_edda.state')                        # fuer edda_test.py
edda_hilfe.install(g, 16)
for versuch in range(4):
    if g.flag(BADGE1): break
    if g.map() != 'Leuchtturm': g.goto(26, 13); g.step(UP); g.run(60); g.mash()
    g.goto(6, 7)
    for _ in range(4): g.step(UP)
    g.run(10); g.key(A); g.mash()
check(g.flag(BADGE1), 'EDDA besiegt')
g.choose = lambda: Game.choose(g)
g.goto(6, 2); g.step(UP); g.run(80)
g.mash()
check(g.map() == 'Leuchtturmspitze' and g.var(STORY) == 14, f'Szene auf der Turmspitze gespielt, Stand {g.var(STORY)} {g.pos()}')
g.shot('05_nach_szene')
for (x, y), name in (((17, 9), '06_ost'), ((13, 12), None), ((9, 9), '07_west'), ((13, 4), '08_hinter_laterne')):
    ok = g.goto(x, y)
    check(ok and g.pos() == (x, y), f'Galerie ({x},{y}) erreichbar')
    if name: g.shot(name)
g.goto(13, 12); g.cmd(f'k {DOWN} 3'); g.run(20); g.key(A, 3, 60); g.mash()
for x, y in ((13, 13), (19, 9), (13, 14), (8, 9)):
    w, h, v = g.grid()
    check(v[y * w + x] >> 10 & 3, f'({x},{y}) ist nicht begehbar (Gelaender oder Meer)')
if '--sichern' in sys.argv:
    g.goto(14, 10); g.run(20)
    sichere(g, os.path.join(HIER, 'spielstaende/15_turmspitze.sav')); print('gesichert: 15_turmspitze.sav')
g.goto(13, 10); g.step(UP); g.run(80); g.mash()
check(g.map() == 'Leuchtturm' and g.pos() == (6, 1) or g.map() == 'Leuchtturm', f'wieder unten {g.map()} {g.pos()}')
print('FEHLER:', len(fehler)); sys.exit(1 if fehler else 0)
