# v2.4.1: Easter Egg "Das zurueckgelassene GLUMANDA" ohne Fenster pruefen.
# Braucht die Test-ROM aus vater_testrom.sh (/tmp/v2315t.gba, ELF /tmp/v2315t.elf): Sprung per RAM
# (gVaterTestWarp), gVaterTest = 3 nimmt dem POKeMON des Vaters das Merkmal (Fall "ohne KRABBY").
# Start jeweils: spielstaende/01_vor_edda.sav (Stand 12, KRABBY des Vaters im Team).
# A: mit KRABBY: Fund am KLIPPENPFAD von rechts (3,24), KRABBY stupst GLUMANDA an, ZETTEL VON ULF;
#    ULF in ANKERBRUECK von links (19,22): Kampf, Schlag, ULF am Boden, BALL MIT GLUMANDA;
#    zurueck: GLUMANDA im Team (Lv 5, SOLARKRAFT = Faehigkeit 2, 1 KP, OT ULF). -> spielstaende/13_glumanda.sav
# B: ohne KRABBY: Fund ohne KRABBY-Szene, ULF lacht, kein Kampf, kein Ball.
# C: volles Team: Fund von unten (2,25) mit KRABBY-Szene, dann (Ball per Flag) GLUMANDA in den PC.
# usage: glumanda_test.py [TEST_ROM] [A|B|C ...]   Screenshots: $SHOTS/glumanda/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/glumanda'
os.environ.setdefault('ELF', '/tmp/v2315t.elf')
os.environ.setdefault('TEXTSHOTS', 'Glumanda_Text_Stupsen,Glumanda_Text_UlfZettel,Glumanda_Text_UlfLiegt,'
                      'Glumanda_Text_BallRollt,Glumanda_Text_ImTeam,Glumanda_Text_UlfLacht,Glumanda_Text_Fund,'
                      'Glumanda_Text_ImPC')
ARGS = sys.argv[1:]
ROM = next((a for a in ARGS if a.endswith('.gba')), '/tmp/v2315t.gba')
TEILE = [a for a in ARGS if a in ('A', 'B', 'C')] or ['A', 'B', 'C']
from gba import A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
DEX_SEEN, DEX_CAUGHT = 13720, 13849
GLUMANDA = 4
F_GEFUNDEN, F_BALL, F_WEG, F_ULF_WEG = 0x27D, 0x27E, 0x27F, 0x280
ITEM_ZETTEL_ULF, ITEM_BALL = 888, 889
SUBSTRUCT3 = [3, 2, 3, 2, 1, 1, 3, 2, 3, 2, 1, 1, 3, 2, 3, 2, 1, 1, 0, 0, 0, 0, 0, 0]
SUBSTRUCT0 = [0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3]
fehler = []
g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def trainer_flag(name):
    for l in open(os.path.join(HIER, '../../../include/constants/opponents.h')):
        m = re.match(rf'#define {name}\s+(\d+)', l)
        if m: return 0x500 + int(m.group(1))

def dex(o, nr): return g.u(g.sb1() + o + (nr - 1) // 8, 1) >> ((nr - 1) % 8) & 1
def test(n): g.cmd(f"w {g.sym['gVaterTest']:x} {n:x}")
def setflag(f):
    a = g.sb1() + g.flagoff + f // 8
    g.cmd(f'w {a:x} {g.u(a, 1) | 1 << (f % 8):x}')

def team():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return n, p

def entschluesselt(a):
    """Art und Faehigkeitsnummer eines POKeMON an Adresse a (BoxPokemon entschluesseln)."""
    pers, ot = g.u(a, 4), g.u(a + 4, 4); key = pers ^ ot
    raw = [g.u(a + 32 + 4 * i, 4) ^ key for i in range(12)]
    s0 = SUBSTRUCT0[pers % 24] * 3; s3 = SUBSTRUCT3[pers % 24] * 3
    return raw[s0] & 0x7FF, raw[s3 + 2] >> 29 & 3

def ot_name(a):
    tab = {0xCF: 'U', 0xC6: 'L', 0xC0: 'F'}
    roh = g.mem(a + 20, 7); roh = roh[:roh.index(0xFF)] if 0xFF in roh else roh
    return ''.join(tab.get(b, '?') for b in roh)

def heilen():
    n, p = team()
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def team_auffuellen():
    n, p = team()
    erstes = g.mem(p, 100)
    for i in range(n, 6):
        for k, b in enumerate(erstes):
            g.cmd(f'w {p + i * 100 + k:x} {b:x}')
    g.cmd(f"w {g.u(g.sym['gPlayerPartyCountPtr'], 4):x} 6")

def hat_item(item):
    """Sucht das Item in allen Taschen des Beutels (gBagPockets: Zeiger + Kapazitaet je Tasche)."""
    bp = g.sym['gBagPockets']
    for t in range(8):
        zeiger, kap = g.u(bp + 8 * t, 4), g.u(bp + 8 * t + 4, 2) & 0x3FF
        if not (0x02000000 <= zeiger < 0x04000000) or kap > 400: continue
        for i in range(kap):
            if g.u(zeiger + 4 * i, 2) == item: return True
    return False

def springe(karte, x, y):
    gr, nu = {v: k for k, v in g.maps.items()}[karte]; a = g.sym['gVaterTestWarp']
    for i, v in enumerate((gr + 1, nu, x, y)): g.cmd(f'w {a + i:x} {v:x}')
    for _ in range(60):
        g.run(10)
        if g.map() == karte and g.free(): break
    g.run(30); g.mash()

def ansprechen(richtung, wenig=False):
    g.cmd(f'k {richtung} 3'); g.run(20); g.key(A, 3, 60)
    for i in range(600):
        if g.free() and i > 10: break
        if g.tshots and g.overworld(): g.textshot()
        g.key(A, 3, 14)

def kampf_und_skript(name):
    gegner = []; sieg = None; war = False
    for i in range(4000):
        kampf = not g.overworld()
        if war and not kampf: sieg = g.outcome()
        war = kampf
        if not kampf and not g.scripting() and i > 30: break
        if kampf and g.mon(1)[3]:
            art = g.mon(1)[0]
            if art not in gegner:
                gegner.append(art); g.run(400)
                if len(gegner) == 1: g.shot(f'{name}_kampf')
            if g.mon(0)[3]:
                a = g.sym['gBattleMons']
                if g.u(a + 4, 2) != 400:
                    for o in (2, 4, 6, 8, 10): g.cmd(f'w {a + o:x} 90'); g.cmd(f'w {a + o + 1:x} 1')
                g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 0")
                pp = g.mem(a + 37, 4); gut = [k for k in range(4) if pp[k]] or [0]
                g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {gut[(i // 40) % len(gut)]:x}")
        if g.tshots and not kampf: g.textshot()
        im_team = g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym['CB2_UpdatePartyMenu'] & ~1
        g.key(B if im_team else A, 3, 14)
    return gegner, sieg

def fund(von_unten, name):
    springe('Klippenpfad', 4, 24 if not von_unten else 25)
    if von_unten:
        g.goto(3, 25); g.goto(2, 25)
    else:
        g.goto(3, 24)
    print('vor GLUMANDA:', g.map(), g.pos(), flush=True)
    if name == 'A': g.shot('A_nische')
    ansprechen(UP if von_unten else LEFT)

def teil_a():
    global g
    g = lade(HIER + '/spielstaende/01_vor_edda.sav', ROM)
    n0, p = team()
    print('Start:', g.map(), g.pos(), 'Team', n0, flush=True)
    fund(False, 'A')
    check(g.flag(F_GEFUNDEN), 'A: GLUMANDA gefunden (Flag)')
    check(hat_item(ITEM_ZETTEL_ULF), 'A: ZETTEL VON ULF im Beutel')
    check(not g.flag(F_WEG), 'A: GLUMANDA liegt noch da')
    # nochmal ansehen: ohne Ball nicht mitnehmen
    ansprechen(LEFT)
    n1, _ = team(); check(n1 == n0, 'A: ohne Ball kein GLUMANDA im Team')
    # ULF in Ankerbrueck, von links
    springe('Ankerbrueck', 18, 22); g.goto(19, 22); heilen()
    flag = trainer_flag('TRAINER_GRUNT_SEAFLOOR_CAVERN_1')
    g.cmd(f'k {RIGHT} 3'); g.run(20); g.key(A, 3, 60)
    gegner, sieg = kampf_und_skript('A_ulf')
    for i in range(400):
        if g.free() and i > 10: break
        if g.tshots and g.overworld(): g.textshot()
        g.key(A, 3, 14)
    print('Gegner:', gegner, 'Ergebnis:', sieg, flush=True)
    check(len(gegner) == 3, f'A: drei Gegner (FIFFYEN, KLEPTIFUX, MAREAIMIN): {gegner}')
    check(sieg == 1 and g.flag(flag), 'A: ULF besiegt')
    check(g.flag(F_BALL) and hat_item(ITEM_BALL), 'A: BALL MIT GLUMANDA aufgehoben')
    check(g.flag(F_ULF_WEG), 'A: ULF steht nicht mehr am Kai')
    g.shot('A_kai_danach')
    # zurueck zu GLUMANDA
    springe('Klippenpfad', 4, 24); g.goto(3, 24)
    ansprechen(LEFT)
    n, p = team()
    check(n == n0 + 1, f'A: GLUMANDA im Team: {n0} -> {n}')
    a = p + (n - 1) * 100
    art, fae = entschluesselt(a)
    check(art == GLUMANDA, f'A: Art GLUMANDA: {art}')
    check(fae == 2, f'A: versteckte Faehigkeit (SOLARKRAFT, Nr. 2): {fae}')
    check(g.u(a + 84, 1) == 5, f'A: Lv 5: {g.u(a + 84, 1)}')
    check(g.u(a + 86, 2) == 1, f'A: 1 KP: {g.u(a + 86, 2)} / {g.u(a + 88, 2)}')
    check(ot_name(a) == 'ULF', f'A: Originaltrainer ULF: {ot_name(a)}')
    check(dex(DEX_CAUGHT, GLUMANDA), 'A: GLUMANDA im Pokedex gefangen')
    check(g.flag(F_WEG) and not hat_item(ITEM_BALL) and not hat_item(ITEM_ZETTEL_ULF),
          'A: Figur weg, Ball und Zettel aus dem Beutel')
    g.shot('A_nische_leer')
    sichere(g, HIER + '/spielstaende/13_glumanda.sav')
    print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
    g.p.kill()

def teil_b():
    global g
    g = lade(HIER + '/spielstaende/01_vor_edda.sav', ROM)
    test(3)                                   # POKeMON des Vaters verliert das Merkmal
    fund(False, 'B')
    check(g.flag(F_GEFUNDEN) and hat_item(ITEM_ZETTEL_ULF), 'B: gefunden, Zettel im Beutel')
    springe('Ankerbrueck', 20, 21)
    ansprechen(DOWN)
    flag = trainer_flag('TRAINER_GRUNT_SEAFLOOR_CAVERN_1')
    check(not g.flag(flag) and not g.flag(F_BALL), 'B: ohne KRABBY kein Kampf, kein Ball')
    check(not g.flag(F_ULF_WEG), 'B: ULF steht noch am Kai')
    g.p.kill()

def teil_c():
    global g
    g = lade(HIER + '/spielstaende/01_vor_edda.sav', ROM)
    team_auffuellen()
    fund(True, 'C')
    check(g.flag(F_GEFUNDEN), 'C: gefunden (von unten)')
    setflag(F_BALL)
    ansprechen(UP)
    n, _ = team()
    check(n == 6 and g.flag(F_WEG), f'C: Team bleibt voll ({n}), GLUMANDA aufgenommen')
    check(dex(DEX_CAUGHT, GLUMANDA), 'C: GLUMANDA im Pokedex gefangen (im PC)')
    g.p.kill()

for t in TEILE:
    {'A': teil_a, 'B': teil_b, 'C': teil_c}[t]()
print('FEHLER:', len(fehler), fehler, flush=True)
