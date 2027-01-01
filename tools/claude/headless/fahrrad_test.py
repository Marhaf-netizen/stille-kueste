# v2.5.20: FAHRRAD ab spielstaende/24_bergrand.sav (Orden 3, KLIPPENPFAD): ROLF im FAHRRADLADEN, Zettel am Brett
# im FUNKRAUM von ANKERBRUECK, FLITZ im WUENSCHELWALD, Lohn FAHRRAD, Aufsteigen (registriert, SELECT).
# -> spielstaende/47_fahrrad.sav   (Hilfen wie feenwald_test.py; mit DEBUG=1)
# Der Test setzt Orden 2 und lehrt das erste POKeMON ZERSCHNEIDER (direkt im Speicher), schneidet das
# Gestruepp am Eingang, kaempft gegen die fuenf Trainer, setzt FLAG_CHANTI_EVOLI (wie nach dem UHLENWALD),
# kaempft im FEENWALD gegen CHANTI (Kampf 2), liest den Text am Teich und sammelt wilde POKeMON
# (Arten und Level gegen die Tabellen). -> spielstaende/45_feenwald.sav
# Wie chanti_test.py: mit DEBUG=1 laufen lassen (ohne bleibt der Treiber manchmal in Kaempfen haengen).
# usage: feenwald_test.py [ROM]   Screenshots: $SHOTS/feenwald/
import sys, os, re, struct, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/fahrrad'
os.environ.setdefault('TEXTSHOTS', 'Fahrradladen_Text_*,Vermisst_Text_*Schwalbini*,Funkraum_Text_AnkerSchwalbini')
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
g = lade(HIER + '/spielstaende/24_bergrand.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
hin(10, 0); cross(UP, 'Ankerbrueck')
check(g.map() == 'Ankerbrueck', f'in ANKERBRUECK: {g.map()} {g.pos()}')
hin(6, 23); g.shot('laden_aussen')
laden_rein(); g.shot('laden_innen')
hin(2, 6); ansprechen(UP)
check(g.var(VAR_AUFTRAG) == 0, 'ROLF erzaehlt von FLITZ (Stand 0)')
laden_raus()
hin(5, 10); g.step(UP); g.run(80); g.mash()
hin(2, 6); g.step(LEFT); g.run(80); g.mash()
check(g.map() == 'Funkraum', f'im FUNKRAUM: {g.map()} {g.pos()}')
hin(8, 5); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash(btn=A)
check(g.var(VAR_AUFTRAG) == 1 and ZETTEL in alle(), f'Zettel SCHWALBINI genommen (Stand {g.var(VAR_AUFTRAG)})')
hin(2, 6); g.step(LEFT); g.run(80); g.mash(); raus()
check(g.map() == 'Ankerbrueck', f'wieder in ANKERBRUECK: {g.map()}')
hin(10, 0); cross(UP, 'Deichweg')
hin(23, 27); cross(RIGHT, 'Uhlenwald')
check(g.map() == 'Uhlenwald', f'im WUENSCHELWALD: {g.map()} {g.pos()}')
hin(9, 14); g.shot('flitz_wald'); ansprechen(LEFT)
check(g.var(VAR_AUFTRAG) == 2 and g.flag(0x4A2), f'FLITZ erkannt und heimgeflogen (Stand {g.var(VAR_AUFTRAG)})')
hin(0, 26); cross(LEFT, 'Deichweg')
w, h, v = g.grid(); hin(10, h - 1); cross(DOWN, 'Ankerbrueck')
laden_rein(); g.shot('flitz_heim')
hin(2, 6); ansprechen(UP)
check(g.var(VAR_AUFTRAG) == 3 and RAD in alle() and ZETTEL not in alle(), f'FAHRRAD erhalten, Zettel abgegeben (Stand {g.var(VAR_AUFTRAG)})')
laden_raus()
a = g.sb1() + 0x496; g.cmd(f'w {a:x} {RAD & 0xFF:x}'); g.cmd(f'w {a + 1:x} {RAD >> 8:x}')   # registrieren
g.key(SEL, 4, 60); g.mash()
flags = g.u(g.sym['gPlayerAvatar'], 1)
check(flags & 6 != 0 and g.map() == 'Ankerbrueck', f'auf dem FAHRRAD in ANKERBRUECK (Avatar-Flags {flags:#x})')
for k in (RIGHT, RIGHT, RIGHT, UP, UP): g.step(k); g.run(5)
g.shot('fahrrad')
sichere(g, HIER + '/spielstaende/47_fahrrad.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
