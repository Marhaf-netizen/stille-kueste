# v2.5.18: KAUMALAT selten in den WANDERDUENEN und CAMPER BENNO, der es vorher zeigt.
#  1  Tabelle aus der ROM: gWanderduenen_LandMons, Platz 11 (1 %) = KAUMALAT Lv 19-22, sonst keines
#  2  Start 36 (WANDERDUENEN): auf dem Sandweg sieht BENNO (10,13) den Spieler, Kampf
#     (KNACKLION Lv 27, KAUMALAT Lv 28), danach KAUMALAT im POKeDEX gesehen, Nachtext
#  3  im welligen Sand (Zufallswert: SFC32-Zustand vor jedem Schritt neu, bis ein Kampf gegen
#     KAUMALAT kommt), Level 19-22, mit einem Ball fangen -> POKeDEX gefangen
#     -> spielstaende/46_kaumalat.sav
# usage: kaumalat_test.py [ROM]   Screenshots: $SHOTS/kaumalat/
import sys, os, re, random
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/kaumalat'
os.environ.setdefault('TEXTSHOTS', 'Wanderduenen_Text_BennoIntro,Wanderduenen_Text_BennoPost')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT, ROOT, Game
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def konst(datei, name):
    m = re.search(rf'(?:#define {name}\s+|\b{name} = )(\d+)', open(os.path.join(ROOT, datei)).read())
    return int(m.group(1))
GIBLE = konst('include/constants/species.h', 'SPECIES_GIBLE')
DEX_GIBLE = 443
DEX_SEEN, DEX_CAUGHT = 13720, 13849
def dex(o, nr): return g.u(g.sb1() + o + (nr - 1) // 8, 1) >> ((nr - 1) % 8) & 1
def trainer_flag(name):
    t = open(os.path.join(ROOT, 'include/constants/opponents.h')).read()
    v = re.search(rf'#define {name}\s+(\w+)', t).group(1)
    if not v.isdigit(): v = re.search(rf'#define {v}\s+(\d+)', t).group(1)
    return 0x500 + int(v)
def team():
    return g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1), g.u(g.sym['gPlayerPartyPtr'], 4)
def heilen():
    n, p = team()
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

_choose = Game.choose
def choose_stark(self):              # Funktionstest: eigenes POKeMON im Kampf mit Werten 400
    a = self.sym['gBattleMons']
    if self.u(a + 4, 2) != 400:
        for o in (2, 4, 6, 8, 10): self.cmd(f'w {a + o:x} 90'); self.cmd(f'w {a + o + 1:x} 1')
    mx = self.u(a + 46, 2); self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    self.cmd(f"w {self.sym['gActionSelectionCursor']:x} 0")
    _choose(self)
Game.choose = choose_stark
_key = Game.key
def key_ohne_tausch(self, k, hold=4, wait=12):
    if k == A and self.u(self.sym['gMain'] + 4, 4) & ~1 == self.sym['CB2_UpdatePartyMenu'] & ~1: k = B
    _key(self, k, hold, wait)
Game.key = key_ohne_tausch

def cross(k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k); g.run(40)
    g.run(60); g.mash(btn=B)

g = lade(HIER + '/spielstaende/36_duenen_seeweg.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
# 1 Tabelle
t = g.mem(g.sym['gWanderduenen_LandMons'], 48)
slots = [(t[i * 4], t[i * 4 + 1], t[i * 4 + 2] | t[i * 4 + 3] << 8) for i in range(12)]
print('Tabelle:', slots, flush=True)
check(slots[11] == (19, 22, GIBLE), f'1: Platz 11 (1 %) = KAUMALAT Lv 19-22: {slots[11]}')
check(sum(s[2] == GIBLE for s in slots) == 1, '1: KAUMALAT nur auf diesem Platz')
check(all(26 <= s[0] <= s[1] <= 30 for s in slots[:11]), '1: alle anderen Plaetze Lv 26-30')
check(not dex(DEX_SEEN, DEX_GIBLE), '2: KAUMALAT vorher nicht im POKeDEX')

# 2 BENNO
g.goto(0, 16); cross(LEFT, 'Wattenhaven'); cross(RIGHT, 'Wanderduenen')
check(g.map() == 'Wanderduenen', f'2: WANDERDUENEN neu geladen: {g.pos()}')
heilen()
fb = trainer_flag('TRAINER_DUDLEY'); vorher = len(g.battles)
for z in ((8, 16), (10, 16), (12, 16)):
    if g.flag(fb): break
    try: g.goto(*z, tries=60)
    except RuntimeError as e: print('  ', e, flush=True)
    g.run(60); g.mash()
g.mash(btn=B)
check(g.flag(fb), f'2: BENNO hat den Spieler gesehen und ist besiegt ({g.battles[vorher:]})')
check(dex(DEX_SEEN, DEX_GIBLE) and not dex(DEX_CAUGHT, DEX_GIBLE), '2: KAUMALAT im POKeDEX gesehen, nicht gefangen')
def objekt(local):
    a = g.sym['gObjectEvents']
    for i in range(16):
        o = g.mem(a + i * 0x24, 0x14)
        if o[0] & 1 and o[8] == local and not o[2] & 1:
            return (int.from_bytes(o[0x10:0x12], 'little', signed=True) - 7,
                    int.from_bytes(o[0x12:0x14], 'little', signed=True) - 7)
IDS = open(os.path.join(ROOT, 'include/constants/map_event_ids.h')).read()
bx, by = objekt(int(re.search(r'#define LOCALID_DUENEN_BENNO (\d+)', IDS).group(1)))
print('BENNO steht auf', (bx, by), 'Spieler', g.pos(), flush=True)
if g.pos() != (bx, by + 1):
    try: g.goto(bx, by + 1, tries=60)
    except RuntimeError as e: print('  ', e, flush=True)
g.cmd(f'k {UP} 3'); g.run(20); n = len(g.tshots); g.key(A, 3, 40); g.mash()
gelesen = any(f.startswith('text_Wanderduenen_Text_BennoPost') for f in os.listdir(os.environ['SHOTS']))
check(gelesen, '2: Nachtext von BENNO gelesen (Textbild)')
heilen()

# 3 wildes KAUMALAT
n0, _ = team()
g.goto(22, 11); g.run(30)
g.cmd('S 1')
rng = g.sym['gRngValue']; zufall = random.Random(18)
gefunden = None; kaempfe = 0
for versuch in range(3000):
    g.cmd('L 1')
    for i in range(16): g.cmd(f'w {rng + i:x} {zufall.randrange(256):x}')
    g.step(RIGHT if versuch % 2 else DOWN); g.run(20)
    if g.overworld(): continue
    kaempfe += 1
    for _ in range(600):
        if g.mon(1)[3]: break
        g.run(5)
    if g.mon(1)[0] == GIBLE:
        gefunden = g.mon(1); break
print('Versuche:', versuch + 1, 'Kaempfe:', kaempfe, flush=True)
check(gefunden is not None, f'3: wildes KAUMALAT im welligen Sand ({kaempfe} Kaempfe)')
if gefunden:
    check(19 <= gefunden[3] <= 22, f'3: Level 19-22: {gefunden[3]}')
    g.cmd('F /tmp/kaumalat_wild.state')
    WAHL = {int(l.split()[0], 16) & ~1 for l in os.popen(f"arm-none-eabi-nm {ROOT}/pokeemerald.elf").read().splitlines()
            if l.endswith(' HandleInputChooseAction')}
    def wahl(): return g.u(g.sym['gBattlerControllerFuncs'], 4) & ~1 in WAHL
    def warte_wahl():
        for _ in range(600):
            if g.overworld() or wahl(): return
            g.key(B, 3, 14)
    warte_wahl(); g.shot('wild_kaumalat')
    a = g.sym['gBattleMons'] + g.monsize           # Funktionstest: 1 KP, damit der erste Ball sitzt
    g.cmd(f'w {a + 42:x} 1'); g.cmd(f'w {a + 43:x} 0')
    for versuch in range(6):
        warte_wahl()
        if g.overworld(): break
        g.cmd(f"w {g.sym['gBagPosition'] + 5:x} 1")               # Balltasche
        g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 1")         # BEUTEL
        g.key(A, 3, 60); g.run(60)
        if versuch == 0: g.shot('beutel')
        g.key(A, 3, 30); g.key(A, 3, 60)                          # Ball, Einsetzen
        ruhig = 0                                                 # Ball fliegt, Text, Spitzname: nein
        for _ in range(1500):
            if g.overworld(): break
            ruhig = ruhig + 1 if wahl() else 0
            if ruhig > 40: break                                  # wieder in der Auswahl: nicht gefangen
            g.key(B, 3, 14)
        if g.overworld(): break
    g.mash(btn=B)
    n1, _ = team()
    check(dex(DEX_CAUGHT, DEX_GIBLE), f'3: KAUMALAT gefangen (POKeDEX), Team {n0} -> {n1}')
    g.goto(20, 17); g.shot('ende')
    sichere(g, HIER + '/spielstaende/46_kaumalat.sav')
    print('Spielstand 46:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
