# v2.5.11: Texte zu Leuchtfeuern, Feuerwaertern und Orden ohne Fenster pruefen.
# 1. Start spielstaende/01_vor_edda.sav: EDDA (Lv 16 simuliert) mit neuem Intro und neuem Text
#    nach dem LEUCHTORDEN.
# 2. Start spielstaende/15_turmspitze.sav (Stand 14): Turm hinunter, ins Labor, Morgen-Szene mit
#    KLIPPs Karte und der neuen Erklaerung, Stand 15.
#    -> mit --sichern spielstaende/28_orden_karte.sav (Labor am Tisch nach der Szene, Stand 15)
# (KLIPPs erste Erklaerung beim POKeDEX, Stand 10, prueft labor_test.py mit
#  TEXTSHOTS=Ankerbrueck_Labor_Text_Edda.)
# usage: orden_text_test.py [ROM] [--sichern]   Screenshots: $SHOTS/orden/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/orden'
os.environ.setdefault('TEXTSHOTS', 'Leuchtturm_Text_EddaIntro,Leuchtturm_Text_OrdenInfo,Ankerbrueck_Labor_Text_Karte')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import Game, A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
import edda_hilfe
STORY, BADGE1 = 0x404E, 0x867
fehler = []

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

# ---- 1. EDDA
g = lade(os.path.join(HIER, 'spielstaende/01_vor_edda.sav'), ROM)
edda_hilfe.install(g, 16)
for versuch in range(4):
    if g.flag(BADGE1): break
    if g.map() != 'Leuchtturm': g.goto(26, 13); g.step(UP); g.run(60); g.mash()
    g.goto(6, 7)
    for _ in range(4): g.step(UP)
    g.run(10); g.key(A); g.mash()
check(g.flag(BADGE1), 'EDDA besiegt, LEUCHTORDEN')
check(g.tcount.get('Leuchtturm_Text_EddaIntro', 0) >= 10, f"EDDA-Intro mit neuen Seiten: {g.tcount.get('Leuchtturm_Text_EddaIntro', 0)} Boxen")
check(g.tcount.get('Leuchtturm_Text_OrdenInfo', 0) >= 3, f"Ordentext mit neuen Seiten: {g.tcount.get('Leuchtturm_Text_OrdenInfo', 0)} Boxen")
g.p.kill()

# ---- 2. Morgen bei KLIPP
g = lade(os.path.join(HIER, 'spielstaende/15_turmspitze.sav'), ROM)
check(g.var(STORY) == 14, f'Start Turmspitze, Stand {g.var(STORY)}')
g.goto(13, 10); g.step(UP); g.run(80); g.mash()
for _ in range(5): g.step(DOWN)
g.goto(6, 17)
for _ in range(8):
    if g.map() == 'Ankerbrueck': break
    g.step(DOWN)
g.run(60); g.mash()
check(g.map() == 'Ankerbrueck', f'in Ankerbrueck {g.pos()}')
g.goto(15, 17); g.step(UP); g.run(40); g.mash()
check(g.map() == 'Ankerbrueck_Labor' and g.var(STORY) == 15, f'Morgen-Szene gespielt, Stand {g.var(STORY)}')
check(g.tcount.get('Ankerbrueck_Labor_Text_Karte', 0) >= 14, f"Kartentext mit neuen Seiten: {g.tcount.get('Ankerbrueck_Labor_Text_Karte', 0)} Boxen")
g.shot('nach_szene')
if '--sichern' in sys.argv:
    sichere(g, os.path.join(HIER, 'spielstaende/28_orden_karte.sav')); print('gesichert: 28_orden_karte.sav')
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
