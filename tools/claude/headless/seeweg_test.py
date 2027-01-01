# v2.4: KLIPPs Leih-LAPRAS und der SEEWEG ohne Fenster pruefen.
# Start: spielstaende/09_kerbe.sav (Funkstation, Stand 39, vier Orden, FLIEGEN noch nicht erhalten).
#  1. raus auf die Funkhoehe, an der LANDESTELLE (4,14) nach links: ohne LAPRAS kein SURFER
#  2. ILKA ansprechen: EDDA funkt (FLIEGEN), danach KLIPP; KLIPP kommt, leiht LAPRAS (OT KLIPP, Lv 20 seit v2.5.12.2,
#     kennt SURFER), gibt die VERBINDUNGSSCHNUR; Stand 40
#  3. an der LANDESTELLE SURFER mit LAPRAS, links auf den SEEWEG, Schwimmer ONNO, wilde POKeMON
#     (nur Arten aus der Liste), nach Norden bis zur Hafeneinfahrt (Trigger schickt zurueck)
#  4. -> spielstaende/12_seeweg.sav (auf dem SEEWEG vor der Einfahrt, surfend); mit --neu stattdessen
#     spielstaende/31_lapras20.sav (v2.5.12.2: LAPRAS Lv 20, wilde Lv 24-28, Schwimmer 27-29)
# usage: seeweg_test.py [ROM]   Screenshots: $SHOTS/seeweg/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/seeweg'
os.environ.setdefault('TEXTSHOTS', 'Funkhoehe_Text_Klipp*,Funkhoehe_Text_Lapras*,Funkhoehe_Text_Schnur,Seeweg_Text_*')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT, Game
from spielstand import lade, sichere
fehler = []
STORY = 0x404E
WILD = {72, 320, 963, 279, 73}      # Tentacha, Wailmer, Normifin, Pelipper, Tentoxa

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def flagnr(name):
    for l in open(os.path.join(HIER, '../../../include/constants/flags.h')):
        m = re.match(rf'#define {name}\s+FLAG_UNUSED_0x([0-9A-Fa-f]+)', l)
        if m: return int(m.group(1), 16)

def trainer_flag(name):
    for l in open(os.path.join(HIER, '../../../include/constants/opponents.h')):
        m = re.match(rf'#define {name}\s+(\d+)', l)
        if m: return 0x500 + int(m.group(1))

def team():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return n, p

def heilen():
    n, p = team()
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def surft(): return g.u(g.sym['gPlayerAvatar'], 1) & 8 != 0

_choose = Game.choose
def choose_stark(self):              # Funktionstest: eigenes POKeMON im Kampf mit Werten 400
    a = self.sym['gBattleMons']
    if self.u(a + 4, 2) != 400:
        for o in (2, 4, 6, 8, 10): self.cmd(f'w {a + o:x} 90'); self.cmd(f'w {a + o + 1:x} 1')
    mx = self.u(a + 46, 2); self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    self.cmd(f"w {self.sym['gActionSelectionCursor']:x} 0")
    _choose(self)
Game.choose = choose_stark

def cross(k, ziel):
    for _ in range(10):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()

g = lade(HIER + '/spielstaende/09_kerbe.sav', ROM)
print('Start:', g.map(), g.pos(), 'Stand', g.var(STORY), flush=True)
check(g.var(STORY) == 39, f'Stand 39: {g.var(STORY)}')
g.goto(4, 19); cross(DOWN, 'Funkhoehe')
check(g.map() == 'Funkhoehe', f'auf der Funkhoehe: {g.map()} {g.pos()}')

# 1. ohne LAPRAS: an der LANDESTELLE geht nichts
g.goto(4, 14); g.cmd(f'k {LEFT} 3'); g.run(20); g.shot('landestelle')
g.key(A, 3, 60); g.mash(btn=B)
check(not surft() and g.pos() == (4, 14), f'ohne LAPRAS kein SURFER: {g.pos()}')

# 2. ILKA (13,9): EDDA, dann KLIPP
g.goto(13, 10); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
for i in range(1500):
    if g.free() and i > 40: break
    if g.tshots and g.overworld(): g.textshot()
    if i in (300, 600): g.shot(f'klipp_{i}')
    g.key(B if g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym['CB2_UpdatePartyMenu'] & ~1 else A, 3, 14)
g.mash(btn=B)
g.shot('klipp_danach')
check(g.var(STORY) == 40, f'Stand 40: {g.var(STORY)}')
check(g.flag(flagnr('FLAG_LAPRAS_GELIEHEN')), 'FLAG_LAPRAS_GELIEHEN')
n, p = team()
check(n >= 2, f'LAPRAS im Team: {n} POKeMON')
# Art ist verschluesselt; Pruefung ueber Level 20 (seit v2.5.12.2) und OT-ID 30461 des letzten POKeMON
a = p + (n - 1) * 100
check(g.u(a + 84, 1) == 20 and g.u(a + 4, 4) & 0xFFFF == 30461, f'LAPRAS Lv 20 mit OT-ID von KLIPP: Lv {g.u(a + 84, 1)}, ID {g.u(a + 4, 4) & 0xFFFF}')
print('Team (Level):', [g.u(p + i * 100 + 84, 1) for i in range(n)], flush=True)

# 3. SURFER an der LANDESTELLE
g.goto(4, 14); g.cmd(f'k {LEFT} 3'); g.run(20); g.key(A, 3, 60)
for i in range(60):
    if surft() and g.free(): break
    g.key(A, 3, 30)
g.run(60)
check(surft(), f'SURFER mit LAPRAS: surft {surft()} {g.pos()}')
g.shot('surfen')
for _ in range(6):
    if g.map() == 'Seeweg': break
    g.step(LEFT); g.run(10)
    if not g.free(): g.mash()
check(g.map() == 'Seeweg', f'auf dem SEEWEG: {g.map()} {g.pos()}')
g.run(60); g.shot('seeweg_start')

# Schwimmer ONNO (19,60), Blick nach rechts, Sicht 4
flag_onno = trainer_flag('TRAINER_LUIS')
start = len(g.battles)
g.goto(24, 60); g.run(30); g.mash()
for _ in range(3):
    if g.flag(flag_onno): break
    g.goto(23, 61); g.goto(23, 60); g.run(60); g.mash(btn=A)
g.mash(btn=B)
check(g.flag(flag_onno), 'Schwimmer ONNO besiegt')

# wilde POKeMON: hin und her surfen
wild = []
for i in range(80):
    if len(wild) >= 4: break
    vorher = len(g.battles)
    try:
        g.goto(20 + (i % 2) * 6, 50 - (i // 2 % 3))
    except RuntimeError:
        pass
    for b in g.battles[vorher:]:
        if len(b) > 2: wild.append(b[2])
    heilen()
wild = [w for w in wild if w]
stufen = [b[3][1] for b in g.battles[start:] if len(b) > 3]
print('Gegner-Level (ONNO und wilde):', stufen, flush=True)
check(stufen and all(24 <= l <= 30 for l in stufen), f'Gegner auf dem SEEWEG Lv 24-30 (wild 24-28 seit v2.5.13, Trainer 27-29): {stufen}')
print('wilde und Trainer-Gegner (Art):', wild, flush=True)
check(len(wild) >= 1, f'wilde Kaempfe auf dem SEEWEG: {wild}')
fremd = [w for w in wild if w not in WILD and w not in (418, 72)]   # 418 Bamelin (ONNO)
check(not fremd, f'nur Arten aus der Liste: fremd {fremd}')

# nach Norden zur Hafeneinfahrt
heilen()
g.goto(18, 5); g.run(20)
g.step(UP); g.run(20)
for i in range(300):
    if g.free() and i > 20: break
    if g.tshots and g.overworld(): g.textshot()
    g.key(A, 3, 14)
check(g.map() == 'Seeweg' and g.pos()[1] >= 4, f'Einfahrt gesperrt, Spieler zurueck: {g.pos()}')
g.shot('einfahrt')
sichere(g, HIER + ('/spielstaende/31_lapras20.sav' if '--neu' in sys.argv else '/spielstaende/12_seeweg.sav'))
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
