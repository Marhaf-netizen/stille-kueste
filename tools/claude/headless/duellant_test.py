# v2.3.16: Easter Egg „Zeit für ein Duell“ ohne Fenster pruefen.
# Start: spielstaende/07_vater_kingler.sav (Funkstation, Stand 39). Der Test geht aus der Station
# in die Windheide, zur Nische oben links (8,3), laeuft dem DUELLANTEN TORBEN in den Blick, kaempft
# gegen D. MAGIER (KADABRA mit Hut, eigene Art SPECIES_KADABRA_HUT), prueft Texte, die Erzaehlung vom weissen Drachen und Zufallstexte.
# Am Ende entsteht spielstaende/08_duellant.sav (Windheide, TORBEN besiegt).
# usage: duellant_test.py [ROM]   Screenshots: $SHOTS/duellant/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/duellant'
os.environ.setdefault('TEXTSHOTS', 'Windheide_Text_Duellant*,Zufall_Text_Duellant*')
ROM = sys.argv[1] if len(sys.argv) > 1 else None
from gba import A, B, UP, DOWN, LEFT, RIGHT, Game
from spielstand import lade, sichere
fehler = []

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def cross(k, ziel):
    for _ in range(10):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()

g = lade(HIER + '/spielstaende/32_glutstube.sav', ROM)   # v2.6.1: Windheide (SALZGROTTE liegt seit v2.5.13.2 dazwischen)
print('Start:', g.map(), g.pos(), flush=True)
# Trainer-Flag: TRAINER_FLAGS_START (0x500) + Nummer von TRAINER_HIDEO
import re
nr = None
for l in open(os.path.join(HIER, '../../../include/constants/opponents.h')):
    m = re.match(r'#define TRAINER_HIDEO\s+(\d+)', l)
    if m: nr = int(m.group(1))
FLAG = 0x500 + nr

# v2.6.1: TORBEN ist in Stand 32 schon besiegt: Trainer-Flag loeschen
a = g.sb1() + g.flagoff + FLAG // 8; g.cmd(f'w {a:x} {g.u(a, 1) & ~(1 << FLAG % 8):x}')
check(g.map() == 'Windheide', f'in der Windheide: {g.map()} {g.pos()}')

# Nische oben links: TORBEN steht auf (8,3), Blick nach unten, Sicht 2
heilen()
g.goto(9, 6); g.shot('nische')
check(not g.flag(FLAG), 'TORBEN noch nicht besiegt')
heilen()
g.step(LEFT); g.run(30)                       # (8,6): ausserhalb der Sicht
g.step(UP); g.run(60)                         # (8,5): TORBEN sieht den Spieler
gegner = []; besiegt = False; nach = 0
for i in range(3000):
    if g.free() and i > 30: break
    if not g.overworld() and g.mon(1)[3]:
        art = g.mon(1)[0]
        if art not in gegner:
            gegner.append(art); g.run(500); g.shot(f'kampf_{len(gegner)}')
    if g.tshots and g.overworld(): g.textshot()
    if not g.overworld() and g.mon(1)[3] and g.mon(1)[2] == 0 and not besiegt:
        besiegt = True                        # MAGIER besiegt: Spruch nach dem Kampf
        nach = i
    if besiegt and not g.overworld() and (i - nach) % 12 == 0 and i - nach < 120:
        g.shot(f'sieg_{(i - nach) // 12:02d}')
    if not g.overworld() and g.mon(0)[3] and g.mon(1)[3]:
        a = g.sym['gBattleMons']; mx = g.u(a + 46, 2)   # eigenes POKéMON bleibt bei vollen KP
        g.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 43:x} {mx >> 8:x}')
        # Attacke reihum waehlen: AUSSETZER sperrt sonst immer dieselbe
        pp = g.mem(g.sym['gBattleMons'] + 37, 4); gut = [k for k in range(4) if pp[k]]
        g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {gut[(i // 40) % len(gut)]:x}")
    g.key(A, 3, 14)
g.mash()
print('Gegner im Kampf (Art):', gegner, flush=True)
art_hut = None
for l in open(os.path.join(HIER, '../../../include/constants/species.h')):
    if 'SPECIES_GLIMMORA_MEGA =' in l: art_hut = int(l.split('=')[1].strip(' ,\n')) + 1
check(gegner == [art_hut], f'MAGIER ist KADABRA mit Hut (Art {art_hut}): {gegner}')
check(g.flag(FLAG), 'TORBEN besiegt')
check(besiegt, 'MAGIER im Kampf besiegt')
check(g.flag(0x277), 'TORBEN erzaehlt danach vom weissen Drachen (FLAG_DUELLANT_DRACHE)')

# Zufallstexte danach
for i in range(3):
    g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash()
check(g.free() and g.map() == 'Windheide', 'Zufallstexte danach, Spieler wieder frei')
g.shot('danach')
g.step(DOWN); g.run(30)
sichere(g, HIER + '/spielstaende/08_duellant.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
