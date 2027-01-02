# v2.5.17: BLUETENPFAD und FEENWALD ohne Fenster pruefen, ab spielstaende/03_fennhusen.sav.
# Der Test setzt Orden 2 und lehrt das erste POKeMON ZERSCHNEIDER (direkt im Speicher), schneidet das
# Gestruepp am Eingang, kaempft gegen die fuenf Trainer, setzt FLAG_CHANTI_EVOLI (wie nach dem UHLENWALD),
# kaempft im FEENWALD gegen CHANTI (Kampf 2), liest den Text am Teich und sammelt wilde POKeMON
# (Arten und Level gegen die Tabellen). -> spielstaende/45_feenwald.sav
# Wie chanti_test.py: mit DEBUG=1 laufen lassen (ohne bleibt der Treiber manchmal in Kaempfen haengen).
# usage: feenwald_test.py [ROM]   Screenshots: $SHOTS/feenwald/
import sys, os, re, struct, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/feenwald'
os.environ.setdefault('TEXTSHOTS', 'Bluetenpfad_Text_*,Feenwald_Text_*')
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

def cross(k, ziel):                                 # seit 02.01.2027 auch durch den NEBELGANG (Warps)
    for _ in range(40):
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

g = lade(HIER + '/spielstaende/03_fennhusen.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
setflag(0x868); setflag(0x869)                              # Orden 2 und 3 (seit 02.01.2027 ab Orden 3)
lehre(0, 15, 30); lehre(1, 70, 15)                          # ZERSCHNEIDER, STÄRKE
hin(21, 16); hin(23, 16); cross(RIGHT, 'Bluetenpfad')
check(g.map() == 'Bluetenpfad', f'auf dem BLUETENPFAD: {g.map()} {g.pos()}')
hin(2, 8); g.shot('gestruepp')
g.cmd(f'k {RIGHT} 3'); g.run(20); g.key(A, 3, 60); g.mash(); g.run(60)
check(hin(4, 8, tries=10), f'Gestruepp geschnitten: {g.pos()}')
g.cmd(f'k {RIGHT} 3'); g.run(20); g.key(A, 3, 60); g.mash(btn=A); g.run(30)   # Felsbrocken: STÄRKE einsetzen
g.shot('felsbrocken')
for _ in range(6):                                          # oberen Brocken nach rechts schieben
    g.cmd(f'k {RIGHT} 20'); g.run(40)
check(g.pos()[0] >= 7, f'Felsbrocken weggeschoben, Weg frei: {g.pos()}')
heilen(); g.shot('bluetenpfad_eingang')
TRAINER = [('PAULA', 'TRAINER_DIANA_2', 13, 11), ('MIA & LEA', 'TRAINER_MIU_AND_YUKI', 27, 8),
           ('ROSI', 'TRAINER_VANESSA', 41, 10), ('ELFI', 'TRAINER_JESSICA_1', 35, 15), ('FINE', 'TRAINER_PAT', 49, 14)]
for name, tid, x, y in TRAINER:
    hin(x, y); heilen()
    if name == 'ROSI': g.step(UP); g.run(40)              # von unten in ihre Sichtlinie (41,9)
    for _ in range(3):
        if not g.free(): hin(x, y)
        g.run(30)
    check(g.flag(trainer_flag(tid)), f'{name} besiegt ({g.pos()})')
hin(58, 14); g.shot('bluetenpfad_ende')
setflag(0x49A)                                              # FLAG_CHANTI_EVOLI wie nach dem UHLENWALD
cross(RIGHT, 'Feenwald')
check(g.map() == 'Feenwald', f'im FEENWALD: {g.map()} {g.pos()}')
heilen(); g.shot('feenwald_eingang')
hin(19, 13); g.shot('feenwald_platz')
hin(19, 12); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash(btn=B)      # Text am Teich
hin(20, 13); heilen()
flag = trainer_flag('TRAINER_ANGELICA')
check(not g.flag(flag), 'CHANTI im FEENWALD noch nicht besiegt')
g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
gegner, sieg = kampf_und_skript('chanti2'); g.mash(btn=B)
print('CHANTI:', gegner, sieg, flush=True)
check(sorted(gegner) == [(36, 25), (39, 24), (60, 25), (173, 24), (176, 26), (700, 27)], f'Gegner PUMMELUFF 24, PII 24, PIXI 25, QUAPSEL 25, TOGETIC 26, FEELINARA 27: {gegner}')
check(sieg == 1 and g.flag(flag), 'CHANTI (Kampf 2) besiegt')
g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash(btn=B)
check(g.free(), 'Text danach, Spieler frei')
# wilde POKeMON im hohen Gras
SHOTS_AN = False
for i in range(3):
    for x, y in ((7, 17), (10, 17), (7, 19), (30, 17), (33, 19), (10, 27), (9, 29), (27, 27), (30, 29)):
        hin(x, y, tries=8)
    if len(wild.get('Feenwald', [])) >= 4: break
hin(19, 13)
for karte, lid in (('Bluetenpfad', 'MAP_BLUETENPFAD'), ('Feenwald', 'MAP_FEENWALD')):
    tab = tabelle(lid); gef = wild.get(karte, [])
    print(karte, 'wild:', gef, flush=True)
    check(all(x in tab for x in gef), f'{karte}: wilde POKeMON aus der Tabelle, hoechstens Lv 25: {gef}')
    check(all(l <= 25 for a, l in gef), f'{karte}: Level hoechstens 25')
check(len(wild.get('Feenwald', [])) > 0, 'mindestens ein wildes POKeMON im FEENWALD')
sichere(g, HIER + '/spielstaende/45_feenwald.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
