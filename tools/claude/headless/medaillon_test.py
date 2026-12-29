# v2.5.12: VATERS MEDAILLON ohne Fenster pruefen.
# A. Start spielstaende/15_turmspitze.sav (Stand 14): Turm hinunter, ins Labor, Morgen-Szene;
#    KLIPP gibt das MEDAILLON (FLAG_MEDAILLON, Item im Beutel). Danach KLIPP noch einmal
#    ansprechen: kein zweites MEDAILLON.
#    -> mit --sichern spielstaende/29_medaillon.sav (Labor am Tisch nach der Szene, Stand 15)
# B. Start spielstaende/28_orden_karte.sav (Stand 15, aelterer Spielstand ohne MEDAILLON):
#    KLIPP ansprechen -> er reicht das MEDAILLON nach.
# C. Start spielstaende/13_glumanda.sav (KRABBY des Vaters + GLUMANDA): Wildkampf am KLIPPENPFAD.
#    Am Attackenmenue wird der Zustand gesichert; jede Variante laedt ihn, setzt das Trage-Item im
#    Kampf (gBattleMons[0].item) und den Zufall gleich und misst den Schaden der ersten Attacke:
#    KRABBY ohne / mit MEDAILLON (Erwartung x1,1), GLUMANDA ohne / mit (gleich).
# usage: medaillon_test.py [ROM] [--sichern]   Screenshots: $SHOTS/medaillon/
import sys, os, random
random.seed(12)
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/medaillon'
os.environ.setdefault('TEXTSHOTS', 'Medaillon_Text_*,Ankerbrueck_Labor_Text_KlippNorden')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import Game, A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
STORY, FLAG_MEDAILLON, ITEM_MEDAILLON = 0x404E, 0x29A, 892
fehler = []

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def im_beutel(g, item):
    """Sucht das Item in den Taschen des Beutels (SaveBlock1.bag, Mengen verschluesselt, IDs nicht)."""
    sb = g.sb1(); m = g.mem(sb, 0x1000)
    return any(int.from_bytes(m[o:o + 2], 'little') == item and 0 < int.from_bytes(m[o + 2:o + 4], 'little')
               for o in range(0x400, 0x1000, 4))

def textzahl(g, n): return g.tcount.get(n, 0)

# ---- A. Morgen-Szene
g = lade(os.path.join(HIER, 'spielstaende/15_turmspitze.sav'), ROM)
check(g.var(STORY) == 14 and not g.flag(FLAG_MEDAILLON), f'Start Turmspitze, Stand {g.var(STORY)}, ohne MEDAILLON')
g.goto(13, 10); g.step(UP); g.run(80); g.mash()
for _ in range(5): g.step(DOWN)
g.goto(6, 17)
for _ in range(8):
    if g.map() == 'Ankerbrueck': break
    g.step(DOWN)
g.run(60); g.mash()
g.goto(15, 17); g.step(UP); g.run(40); g.mash()
check(g.map() == 'Ankerbrueck_Labor' and g.var(STORY) == 15, f'Morgen-Szene gespielt, Stand {g.var(STORY)}')
check(g.flag(FLAG_MEDAILLON) == 1, 'FLAG_MEDAILLON gesetzt')
check(im_beutel(g, ITEM_MEDAILLON), 'MEDAILLON im Beutel')
check(textzahl(g, 'Medaillon_Text_Erinnerung') >= 5 and textzahl(g, 'Medaillon_Text_Erklaerung') >= 3,
      f"Texte: Erinnerung {textzahl(g, 'Medaillon_Text_Erinnerung')}, Erklaerung {textzahl(g, 'Medaillon_Text_Erklaerung')} Boxen")
check(textzahl(g, 'Ankerbrueck_Labor_Text_KlippNorden') >= 1, 'danach KLIPPs Hinweis auf den Norden')
print('Position nach der Szene', g.pos(), flush=True)
if '--sichern' in sys.argv:
    sichere(g, os.path.join(HIER, 'spielstaende/29_medaillon.sav')); print('gesichert: 29_medaillon.sav')
n0 = textzahl(g, 'Medaillon_Text_Nachreichen')
g.key(LEFT, 3, 20); g.key(A, 3, 30); g.mash()
check(textzahl(g, 'Medaillon_Text_Nachreichen') == n0 and textzahl(g, 'Ankerbrueck_Labor_Text_KlippNorden') >= 2,
      'KLIPP noch einmal: nur der Hinweis, kein zweites MEDAILLON')
g.p.kill()

# ---- B. Aelterer Spielstand: KLIPP reicht es nach
g = lade(os.path.join(HIER, 'spielstaende/28_orden_karte.sav'), ROM)
check(g.var(STORY) == 15 and not g.flag(FLAG_MEDAILLON) and not im_beutel(g, ITEM_MEDAILLON),
      f'Start 28: Stand {g.var(STORY)}, kein MEDAILLON')
g.key(LEFT, 3, 20); g.key(A, 3, 30); g.mash()
check(g.flag(FLAG_MEDAILLON) == 1 and im_beutel(g, ITEM_MEDAILLON), 'KLIPP hat das MEDAILLON nachgereicht')
check(textzahl(g, 'Medaillon_Text_Nachreichen') >= 1, 'Text Nachreichen gezeigt')
g.p.kill()

# ---- C. Schaden
g = lade(os.path.join(HIER, 'spielstaende/13_glumanda.sav'), ROM)
GB = g.sym['gBattleMons']
def w16(a, v): g.cmd(f'w {a:x} {v & 255:x}'); g.cmd(f'w {a + 1:x} {v >> 8 & 255:x}')
def wahl(): return g.u(g.sym['gBattlerControllerFuncs'], 4) & ~1 == g.sym['HandleInputChooseMove'] & ~1
# Wildkampf suchen: im Gras am Klippenpfad hin und her
for i in range(400):
    if not g.overworld(): break
    g.step((UP, DOWN, LEFT, RIGHT)[random.randrange(4)] if i % 8 == 0 else (LEFT if i // 4 % 2 else RIGHT))
check(not g.overworld(), f'Wildkampf gefunden auf {g.map()}')

def bis_wahl():
    for _ in range(400):
        if wahl(): return True
        g.key(A, 3, 20)
    return False

def messe(attacke, item, seed):
    g.load(1)
    w16(GB + 48, item)
    w16(GB + 42, 999)                                   # KP des Angreifers hoch (GLUMANDA hat 1 KP)
    w16(GB + 2, 150)                                    # Angriff hoch, damit Rundung den Bonus nicht schluckt
    w16(GB + g.monsize + 42, 999)                   # Gegner darf nicht vorher fallen
    hp0 = g.mon(1)[2]
    g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {attacke:x}")
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {(seed * 37 + k * 11) & 255:x}')
    g.key(A, 3, 10)
    for _ in range(120):
        if g.mon(1)[2] != hp0: break
        g.run(10)
    g.run(30)
    return hp0 - g.mon(1)[2]

def physisch(mv):
    # Klammer 11, Krabbhammer 152, Metallklaue 232, Kratzer 10, Tackle 33, Pfund 1
    for i, m in enumerate(mv):
        if m in (11, 152, 232, 10, 33, 1): return i
    return 0

ok = bis_wahl(); check(ok, 'Attackenmenue erreicht')
g.save(1)
print('Team-Pokemon im Kampf:', g.mon(0)[0], g.mon(0)[1], 'Gegner', g.mon(1)[0], flush=True)
att = physisch(g.mon(0)[1])
krabby = []
for seed in range(4):
    ohne, mit = messe(att, 0, seed), messe(att, ITEM_MEDAILLON, seed)
    krabby.append((ohne, mit)); print('KRABBY', seed, 'ohne', ohne, 'mit', mit, flush=True)
check(all(m > o > 0 for o, m in krabby), f'KRABBY mit MEDAILLON staerker: {krabby}')
q = sum(m for o, m in krabby) / max(1, sum(o for o, m in krabby))
check(1.03 < q < 1.2, f'Verhaeltnis {q:.3f} (Erwartung etwa 1,1)')
g.shot('kampf_krabby')

# GLUMANDA als Angreifer: im Kampf auf Teamplatz 1 umstellen (gBattlerPartyIndexes[0] = 1,
# gBattleMons[0] bekommt Art und Attacken von GLUMANDA; die Pruefung im Code liest das Team-POKeMON)
g.load(1)
pi = g.sym['gBattlerPartyIndexes']
g.cmd(f'w {pi:x} 1'); g.cmd(f'w {pi + 1:x} 0')
w16(GB, 4)                                              # GLUMANDA
w16(GB + 12, 10)                                        # Kratzer
g.cmd(f'w {GB + 37:x} 23')
g.save(1)
glu = []
for seed in range(3):
    ohne, mit = messe(0, 0, seed), messe(0, ITEM_MEDAILLON, seed)
    glu.append((ohne, mit)); print('GLUMANDA', seed, 'ohne', ohne, 'mit', mit, flush=True)
check(all(m == o > 0 for o, m in glu), f'GLUMANDA: MEDAILLON ohne Wirkung {glu}')
g.p.kill()

# ---- D. Beutel: Bild und Beschreibung, Wegwerfen gesperrt (Start 29, START -> BEUTEL, Taschen ITEMS)
g = lade(os.path.join(HIER, 'spielstaende/29_medaillon.sav'), ROM)
g.key(8, 3, 40); g.key(DOWN, 3, 10); g.key(DOWN, 3, 10); g.key(A, 3, 120)
for _ in range(5): g.key(DOWN, 3, 10)
g.run(30); g.shot('beutel_medaillon')
g.key(A, 3, 30); g.key(DOWN, 3, 10); g.key(A, 3, 200); g.shot('beutel_wegwerfen')
g.key(A, 3, 60); g.key(B, 3, 60); g.key(B, 3, 60)
check(im_beutel(g, ITEM_MEDAILLON), 'Wegwerfen gesperrt, MEDAILLON noch im Beutel')
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
