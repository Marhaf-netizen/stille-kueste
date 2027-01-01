# v2.3.15: Szenen mit dem POKéMON des Vaters als KRABBY und als KINGLER pruefen (ohne Fenster).
# Braucht die Test-ROM aus vater_testrom.sh (/tmp/v2315t.gba, ELF /tmp/v2315t.elf): Dort springt der
# Spieler per RAM (gVaterTestWarp) auf eine Karte, und gVaterTest macht das POKéMON des Vaters zum
# KINGLER (1), zum KRABBY (2) oder zu einem fremden (3: ohne Merkmal, fremder Originaltrainer).
# Start: spielstaende/06_stand39.sav (Stand von v2.3.14, also noch ohne Merkmal: prueft die Nachruestung).
# Prueft: Messgeraet im Labor, ERMITTLUNGSWAND in der Basis (Menue und Text), Kellertuer der APOTHEKE
# (mit dem POKéMON des Vaters und mit einem fremden KRABBY im Team), Kellerszene mit Figur und Ruf,
# Graben im Irrlichtmoor; je einmal als KINGLER und als KRABBY. Dazu: neues Spiel, Startszene setzt das
# Merkmal. Am Ende entsteht spielstaende/07_vater_kingler.sav (wie 06, Merkmal gesetzt).
# usage: vater_test.py [TEST_ROM]   Screenshots: $SHOTS/vater/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/vater'
os.environ.setdefault('ELF', '/tmp/v2315t.elf')
os.environ.setdefault('TEXTSHOTS', 'Ankerbrueck_Labor_Text_Machine,Basis_Text_Krabby,Basis_Text_Kingler,'
                      'Fennhusen_Apotheke_Text_Unruhig,Fennhusen_Apotheke_Text_OhneKrabby,'
                      'Fennhusen_Keller_Text_Hinnerk4,Fennhusen_Keller_Text_Still,Irrlichtmoor_Text_Graben2')
ROM = sys.argv[1] if len(sys.argv) > 1 else '/tmp/v2315t.gba'
from gba import A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade
KRABBY, KINGLER = 98, 99
KRABBY_K, KINGLER_K = 1574, 1575   # seit v2.3.17: POKeMON des Vaters mit Kerbe (Nachruestung schon beim Laden)
STORY, TRITT = 0x404E, 0x40DB
fehler = []; g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def setvar(v, n):
    a = g.sb1() + g.varoff + (v - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8 & 0xFF:x}')
def test(n): g.cmd(f"w {g.sym['gVaterTest']:x} {n:x}")
def art(): return g.u(g.sym['gVaterTestArt'], 2)
def weg(): return g.u(g.sym['gVaterTestWeg'], 1)
def springe(karte, x, y, laufen=True):
    gr, nu = {v: k for k, v in g.maps.items()}[karte]; a = g.sym['gVaterTestWarp']
    for i, v in enumerate((gr + 1, nu, x, y)): g.cmd(f'w {a + i:x} {v:x}')
    for _ in range(60):
        g.run(10)
        if g.map() == karte and (g.free() or not laufen): break
    if laufen: g.run(30); g.mash()
def ansehen(k, n=None):
    g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
    if n is None: g.mash()
def menue_offen():                                # Task der Liste von dynmultichoice laeuft
    t = g.mem(g.sym['gTasks'], 16 * 40); f = g.sym['Task_HandleScrollingMultichoiceInput'] & ~1
    return any(t[40 * i + 4] and int.from_bytes(t[40 * i:40 * i + 4], 'little') & ~1 == f for i in range(16))
def neu():
    global g
    if g: g.p.kill()
    g = lade(HIER + '/spielstaende/06_stand39.sav', ROM)

def labor(name):
    springe('Ankerbrueck_Labor', 10, 8); ansehen(UP)
    g.shot(f'{name}_labor')
def wand(name):
    springe('Fennhusen_Keller', 35, 2)
    g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 90)
    for _ in range(20):                           # Einleitung, bis „Woran denkst du?“ mit dem Menue steht
        if menue_offen(): break
        g.key(A, 3, 40)
    g.run(90); g.shot(f'{name}_wand_menue')
    for _ in range(4): g.key(DOWN, 3, 20)
    g.key(A, 3, 60)
    for _ in range(6): g.run(40); g.textshot(); g.key(A, 3, 30)
    for _ in range(3): g.key(B, 3, 40)
    g.mash(btn=B)
def kellerszene(name, versuche=3):
    for _ in range(versuche):                     # Kampf gegen HINNERK kann verloren gehen: dann noch einmal
        if keller_einmal(name): break
    check(g.var(TRITT) == 4, f'{name}: Kellerszene durch, Figur gesehen (Quest {g.var(TRITT)})')
def keller_einmal(name):
    test(1 if name == 'kingler' else 2)          # heilt das Team vor dem Kampf
    setvar(TRITT, 3); springe('Fennhusen_Keller', 9, 2, laufen=False)
    # Szene laeuft beim Betreten (ON_FRAME); Kampf gegen HINNERK wird weggedrueckt.
    figur = False
    for i in range(1500):
        if g.free() and i > 50: break
        if g.tshots and g.overworld(): g.textshot()
        if g.overworld():
            lab = g.u(g.sym['sGlobalScriptContext'] + 100, 4)
            if not figur and lab == g.sym['Fennhusen_Keller_Text_Hinnerk4']:
                g.run(30); g.shot(f'{name}_keller_figur'); figur = True
        elif g.mon(0)[3] and g.mon(1)[3]: g.choose()
        g.key(A, 3, 14)
    return figur and g.var(TRITT) == 4

# ---------------------------------------------------------------- KINGLER (Spielstand von v2.3.14)
neu()
check(g.var(STORY) == 39, f'Start: {g.map()} Stand {g.var(STORY)}')
labor('kingler')
check(art() in (KINGLER, KINGLER_K) and weg() in (1, 2), f'Altstand: POKéMON des Vaters erkannt und nachgerüstet (Art {art()}, Weg {weg()})')
labor('kingler2')
check(art() in (KINGLER, KINGLER_K) and weg() == 1, f'danach über das Merkmal gefunden (Weg {weg()})')
wand('kingler')
setvar(TRITT, 2); springe('Fennhusen_Apotheke', 5, 4)
ansehen(UP, n=1)
for _ in range(6): g.textshot(); g.key(A, 3, 40)
g.key(B, 3, 40); g.mash(btn=B)
check(g.var(TRITT) == 2 and g.map() == 'Fennhusen_Apotheke', f'Kellertür mit KINGLER: Schloss gefragt, Nein (Quest {g.var(TRITT)})')
test(3); ansehen(UP)
check(art() == 0 and g.var(TRITT) == 2, f'fremdes KRABBY im Team zählt nicht (Art {art()})')

neu()
test(1)
kellerszene('kingler')
springe('Irrlichtmoor', 5, 26); g.shot('kingler_moor_vor')
g.step(UP); g.run(30); g.mash()
check(art() == KINGLER, f'Irrlichtmoor: Graben mit KINGLER (Art {art()}, {g.map()} {g.pos()})')

# ---------------------------------------------------------------- KRABBY
neu()
test(2)
labor('krabby')
check(art() == KRABBY, f'als KRABBY erkannt (Art {art()})')
wand('krabby')
kellerszene('krabby')

# ---------------------------------------------------------------- Neues Spiel: Startszene setzt das Merkmal
import gba
g.p.kill(); os.environ.pop('SAV', None); g = gba.Game(ROM); g.intro(); g.mash()
check(g.map() == 'DewfordTown_House2' and g.var(0x4052) == 1, f'Startszene durch: {g.map()} {g.pos()}')
labor('neu')
check(art() in (KRABBY, KRABBY_K) and weg() == 1, f'neues Spiel: KRABBY über das Merkmal erkannt (Art {art()}, Weg {weg()})')

# ---------------------------------------------------------------- Spielstand 07 (Merkmal gesetzt, KINGLER)
from spielstand import sichere
neu(); labor('stand07'); springe('MauvilleCity_Gym', 4, 20)
check(art() in (KINGLER, KINGLER_K) and g.map() == 'MauvilleCity_Gym', f'Spielstand 07: {g.map()} {g.pos()}')
sichere(g, HIER + '/spielstaende/07_vater_kingler.sav')

g.p.kill()
print('FEHLER:', len(fehler)); [print(' -', f) for f in fehler]
sys.exit(1 if fehler else 0)
