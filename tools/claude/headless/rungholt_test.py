# v2.6: RUNGHOLT ab spielstaende/47_schule.sav (WATTENHAVEN, Stand 41): SMILLA im TAUCHERHAUS (SCHRIFTLESER,
# ITEMRADAR, dann die Furt -> 42), GEZEITENUHR auf Ebbe, Westrand: Furt mit SMILLA nach RUNGHOLT, Ankunftsszene
# (-> 43), TEDE (-> 44), Kette, Kirchentuer, ein Ball, wilde POKeMON im Gras, zurueck nach WATTENHAVEN.
# -> spielstaende/50_rungholt.sav   (Hilfen wie feenwald_test.py; mit DEBUG=1)
import sys, os, re, struct, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/rungholt'
os.environ.setdefault('TEXTSHOTS', 'Rungholt_Text_*,Wattenhaven_Text_Furt*,MossdeepCity_House2_Text_SmillaFurt')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
DEX_SEEN, DEX_CAUGHT = 13720, 13849
SHOTS_AN = True
g = None
fehler = []
g = None
# (Hilfen wie in julian_christian_test.py)

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def trainer_flag(name):
    for l in open(os.path.join(HIER, '../../../include/constants/opponents.h')):
        m = re.match(rf'#define {name}\s+(\d+)', l)
        if m: return 0x500 + int(m.group(1))

def dex(o, nr): return g.u(g.sb1() + o + (nr - 1) // 8, 1) >> ((nr - 1) % 8) & 1

def team():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return n, p

def heilen():
    n, p = team()
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def team_auffuellen():
    """Team mit Kopien des ersten POKeMON auf 6 auffuellen (andere PID, damit keine echten Doppel)."""
    n, p = team()
    erstes = g.mem(p, 100)
    for i in range(n, 6):
        for k, b in enumerate(erstes):
            g.cmd(f'w {p + i * 100 + k:x} {b:x}')
    g.cmd(f"w {g.u(g.sym['gPlayerPartyCountPtr'], 4):x} 6")

def cross(k, ziel):
    for _ in range(10):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()

def kampf_und_skript(name):
    """Kampf ausfechten (eigenes POKeMON mit Werten 400), danach Skript mit B (Nein beim Spitznamen)."""
    gegner = []; sieg = None; war = False
    for i in range(4000):
        kampf = not g.overworld()
        if war and not kampf: sieg = g.outcome()
        war = kampf
        if not kampf and not g.scripting() and i > 30: break
        if kampf and g.mon(1)[3]:
            art = g.mon(1)[0]
            if art not in [a for a, l in gegner]:
                gegner.append((art, g.mon(1)[3])); g.run(400)
                if SHOTS_AN: g.shot(f'{name}_kampf_{len(gegner)}')
            if g.mon(0)[3]:
                a = g.sym['gBattleMons']
                if g.u(a + 4, 2) != 400:                           # Funktionstest: Werte 400 im Kampf
                    for o in (2, 4, 6, 8, 10): g.cmd(f'w {a + o:x} 90'); g.cmd(f'w {a + o + 1:x} 1')
                g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 0")      # immer KAMPF
                pp = g.mem(a + 37, 4); gut = [k for k in range(4) if pp[k]] or [0]
                g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {gut[(i // 40) % len(gut)]:x}")
        if g.tshots and not kampf: g.textshot()
        if os.environ.get('DEBUG') and i % 100 == 0: g.shot(f'{name}_dbg_{i:04d}')
        im_team = g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym['CB2_UpdatePartyMenu'] & ~1
        g.key(B if im_team else A if kampf or sieg is None else B, 3, 14)   # Tauschen? -> zurueck
    heilen()
    return gegner, sieg


def setflag(f, an=True):
    a = g.sb1() + g.flagoff + f // 8; v = g.u(a, 1)
    g.cmd(f'w {a:x} {(v | 1 << f % 8) if an else (v & ~(1 << f % 8)):x}')

OFFS = [[0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3],
        [1, 1, 2, 3, 2, 3, 0, 0, 0, 0, 0, 0, 2, 3, 1, 1, 3, 2, 2, 3, 1, 1, 3, 2]]
def lehre(slot, move, pp):
    """Attacke in Platz slot des ersten POKeMON schreiben (Substruktur 1 entschluesseln, Pruefsumme neu)."""
    n, p = team(); raw = bytearray(g.mem(p, 100))
    pid, ot = struct.unpack_from('<II', raw, 0); key = pid ^ ot
    dec = bytearray(48)
    for i in range(12): struct.pack_into('<I', dec, 4 * i, struct.unpack_from('<I', raw, 32 + 4 * i)[0] ^ key)
    o = OFFS[1][pid % 24] * 12
    w = struct.unpack_from('<H', dec, o + 2 * slot)[0]; struct.pack_into('<H', dec, o + 2 * slot, (w & ~0x7FF) | move)
    dec[o + 8 + slot] = (dec[o + 8 + slot] & 0x80) | pp
    cs = 0
    for i in range(12):
        v = struct.unpack_from('<I', dec, 4 * i)[0]; cs += v + (v >> 16)
    struct.pack_into('<H', raw, 28, cs & 0xFFFF)
    for i in range(12): struct.pack_into('<I', raw, 32 + 4 * i, struct.unpack_from('<I', dec, 4 * i)[0] ^ key)
    for k in range(100): g.cmd(f'w {p + k:x} {raw[k]:x}')

wild = {}
def hin(x, y, tries=40):
    for _ in range(tries):
        if g.pos() == (x, y): return True
        if not g.free():
            karte = g.map()
            gg, s = kampf_und_skript('weg'); g.mash(btn=B); t = g.u(g.sym['gBattleTypeFlags'], 4)
            if not t & 8:                                   # kein Trainerkampf: wilde POKeMON merken
                for art, lv in gg: wild.setdefault(karte, []).append((art, lv))
        else:
            echt = g.mash; g.mash = lambda *a, **k: True      # Kaempfe nicht in goto, sondern hier
            try: g.goto(x, y, tries=4, stop=lambda: not g.free())
            except RuntimeError as e: print('goto', e, flush=True); return False
            finally: g.mash = echt
    return g.pos() == (x, y)

def tabelle(karte):
    d = json.load(open(HIER + '/../../../src/data/wild_encounters.json'))
    sp = {}
    for l in open(HIER + '/../../../include/constants/species.h'):
        m = re.match(r'\s*(SPECIES_\w+) = (\d+),', l)
        if m: sp[m.group(1)] = int(m.group(2))
    sp['SPECIES_FLABEBE'] = sp['SPECIES_FLABEBE_RED']
    for e in d['wild_encounter_groups'][0]['encounters']:
        if e.get('map') == karte:
            return {(sp[m['species']], lv) for m in e['land_mons']['mons'] for lv in range(m['min_level'], m['max_level'] + 1)}



from gba import SEL
VAR_AUFTRAG = 0x40FA
ZETTEL, RAD = 893, 706
def inhalt(p):
    base = g.sym['gBagPockets'] + p * 8; ptr, cap = g.u(base, 4), g.u(base + 4, 2)
    return [g.u(ptr + i * 4, 2) for i in range(cap) if g.u(ptr + i * 4, 2)]
def alle(): return sum((inhalt(p) for p in (0, 3, 4)), [])
def ansprechen(richtung):
    g.run(30)
    for _ in range(3):
        g.cmd(f'k {richtung} 3'); g.run(20); g.key(A, 3, 60)
        if g.scripting(): break
    g.mash()
def raus():
    m = g.map(); w = json.load(open(f'{HIER}/../../../data/maps/{m}/map.json'))['warp_events'][0]
    hin(w['x'], w['y'] - 1)
    for _ in range(6):
        if g.map() != m: break
        g.step(DOWN)
    g.run(60); g.mash()
def laden_rein():
    hin(5, 23); g.step(UP); g.run(80); g.mash()
    check(g.map() == 'Ankerbrueck_Fahrradladen', f'im FAHRRADLADEN: {g.map()} {g.pos()}')
def laden_raus():
    hin(3, 8)
    for _ in range(4):
        g.run(30); g.step(DOWN); g.run(80); g.mash()
        if g.map() != 'Ankerbrueck_Fahrradladen': break
    check(g.map() == 'Ankerbrueck', f'aus dem Laden: {g.map()} {g.pos()}')

from gba import Game
STORY = 0x404E
LAYOUTS = [l.get('id') for l in json.load(open(HIER + '/../../../data/layouts/layouts.json'))['layouts']]
_grid = Game.grid
def grid_layout(self):           # Ebbe/Flut: die geladene Karte; Wasser (Ebene 1) ist zu Fuss nicht begehbar
    w, h, v = _grid(self)
    if self.map() == 'Wattenhaven':
        l = self.lay[LAYOUTS[self.u(self.sb1() + 50, 2) - 1]]
        v = struct.unpack(f'<{w*h}H', open(HIER + '/../../../' + l['blockdata_filepath'], 'rb').read())
    if self.map() in ('Wattenhaven', 'Rungholt'):
        v = tuple(x | (1 << 10) if x >> 12 == 1 else x for x in v)
    return w, h, v
Game.grid = grid_layout
def ansprechen(richtung):
    g.run(30)
    for _ in range(3):
        g.cmd(f'k {richtung} 3'); g.run(20); g.key(A, 3, 60)
        if g.scripting(): break
    g.mash()
def durch(k, ziel):
    for _ in range(4):
        g.run(30); g.step(k); g.run(80); g.mash()
        if g.map() == ziel: return True
    return g.map() == ziel

g = lade(HIER + '/spielstaende/47_schule.sav', ROM)
print('Start:', g.map(), g.pos(), g.var(STORY), flush=True)
hin(31, 7); durch(UP, 'MossdeepCity_House2')
check(g.map() == 'MossdeepCity_House2', f'im TAUCHERHAUS: {g.map()}')
for i in range(3):
    if g.var(STORY) == 42: break
    hin(4, 5); ansprechen(UP)
check(g.var(STORY) == 42 and g.flag(0x284), f'SMILLA erzaehlt von der Furt, Stand 42: {g.var(STORY)}')
hin(4, 7); durch(DOWN, 'Wattenhaven')
hin(20, 13); ansprechen(UP); g.run(60); g.mash()
check(g.flag(0x285), 'Ebbe an der GEZEITENUHR')
hin(17, 13); hin(2, 12); g.shot('watt_westrand')
g.step(LEFT); g.run(30)
for _ in range(80):
    if g.map() == 'Rungholt': break
    if g.tshots: g.textshot()
    g.key(A, 3, 20)
g.run(120); g.mash()
check(g.map() == 'Rungholt', f'ueber die Furt nach RUNGHOLT: {g.map()} {g.pos()}')
check(g.var(STORY) == 43, f'Ankunftsszene mit SMILLA, Stand 43: {g.var(STORY)}')
g.shot('rungholt_ankunft')
hin(31, 9); g.shot('tede'); ansprechen(LEFT)
check(g.var(STORY) == 44, f'TEDE erzaehlt von TIEFHOLM, Stand 44: {g.var(STORY)}')
hin(12, 15); ansprechen(UP)
check(g.flag(0x4A5), 'DUESTERUMHANG aufgehoben')
hin(11, 13); ansprechen(UP)
hin(5, 10); ansprechen(UP)
# v2.7: SMILLA nach TEDE öffnet jetzt die Kirche (kirchturm_test.py), hier nicht ansprechen
g.shot('kirche')
SHOTS_AN = False
for i in range(4):
    for x, y in ((27, 19), (30, 19), (30, 22), (27, 22), (14, 19), (16, 22)):
        hin(x, y, tries=8)
    if len(wild.get('Rungholt', [])) >= 3: break
print('wild:', wild.get('Rungholt'), flush=True)
check(len(wild.get('Rungholt', [])) > 0 and all(32 <= l <= 35 for a, l in wild['Rungholt']), f'wilde POKeMON im Gras (Lv 32-35): {wild.get("Rungholt")}')
hin(34, 13); g.step(RIGHT); g.run(30); g.key(A, 3, 60)
for _ in range(60):
    if g.map() == 'Wattenhaven': break
    g.key(A, 3, 20)
g.run(80); g.mash()
check(g.map() == 'Wattenhaven' and g.pos() == (2, 12), f'zurueck in WATTENHAVEN: {g.map()} {g.pos()}')
sichere(g, HIER + '/spielstaende/50_rungholt.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
