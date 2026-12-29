# v2.5.12.1: Akt-1-Finale mit der neuen, leichteren Kurve (MARIN 3 alle Lv 24, GRETE 24/25/26).
# Teil A (einmal): ab Spielstand 26 (vor BERTOLD) BERTOLD mit kurz verstaerktem KRABBY besiegen,
# Siedefeuer, hinaus, Gespraech mit BERTOLD am Abend (Neumondnacht), bis vor die Kutten (10,9);
# legt /tmp/vor_finale.state an (Savestate, nur fuer diese ROM).
# Teil B: N Versuche ab /tmp/vor_finale.state mit einem Team aus drei KRABBY (Kopien des eigenen,
# Werte auf die Level aus --team gerechnet, IV 15, keine EVs) und T Supertraenken je Kampf (wie
# finale_test.py: Lehmschuss, Haertner, Durchbruch, Metallklaue). Zaehlt Siege gegen MARIN und GRETE.
# Ein Team aus drei KRABBY ist nur ein grobes Abbild eines echten Teams (Geosali, Lithomith ...).
# --sichern: nach Teil A ein Versuch mit KRABBY allein (Werte im Kampf auf Lv 30 gerechnet), danach
# das eigene KRABBY wie vor BERTOLD zurueckgeschrieben und Spielstand 30 am Morgen nach dem Finale gesichert.
# usage: finale_kurve_test.py [N] [--team 21,22,23] [--traenke T] [--neu] [--sichern]
import sys, os, random
from gba import *
import edda_hilfe
from spielstand import lade
HERE = os.path.dirname(os.path.abspath(__file__))
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10
TEAM = [int(x) for x in sys.argv[sys.argv.index('--team') + 1].split(',')] if '--team' in sys.argv else [21, 22, 23]
T = int(sys.argv[sys.argv.index('--traenke') + 1]) if '--traenke' in sys.argv else 3
STORY = 0x404E
BASE = edda_hilfe.BASE

def party(g):
    return g.u(g.sym['gPlayerPartyPtr'], 4), g.u(g.sym['gPlayerPartyCountPtr'], 4)

def setze_werte(g, slot, L, kp=None):
    p, _ = party(g); a = p + slot * 100
    g.cmd(f'w {a + 84:x} {L:x}')
    mx = edda_hilfe.stat(BASE[0], L, True)
    werte = [kp or mx, mx] + [edda_hilfe.stat(BASE[i], L) for i in range(1, 6)]
    for i, v in enumerate(werte): edda_hilfe.w16(g, a + 86 + 2 * i, v)
    g.cmd(f'w {a + 80:x} 0')                       # kein Statusproblem

def team_bauen(g, levels):
    p, c = party(g); erstes = g.mem(p, 100)
    for i in range(1, len(levels)):
        for k, b in enumerate(erstes): g.cmd(f'w {p + i * 100 + k:x} {b:x}')
    g.cmd(f'w {c:x} {len(levels):x}')
    for i, L in enumerate(levels): setze_werte(g, i, L)

def cross(g, k, ziel):
    for _ in range(10):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()

def teil_a():
    g = lade(HERE + '/spielstaende/26_vor_bertold.sav')
    g.orig = g.mem(party(g)[0], 100)
    print('Start', g.map(), g.pos(), 'Story', g.var(STORY), 'Level', g.u(party(g)[0] + 84, 1), flush=True)
    assert g.var(STORY) == 28
    edda_hilfe.EDDA = (1320, 688, 1321, 1322)      # BERTOLD: im Kampf auf Lv 45 gerechnet, damit der Sieg sicher ist
    edda_hilfe.install(g, 45, False, 0)
    g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash()
    g.choose = lambda: Game.choose(g)
    g.run(60); g.mash()
    print('nach BERTOLD', g.var(STORY), g.battles[-1:], flush=True)
    assert g.var(STORY) == 30, g.var(STORY)
    g.goto(13, 17); cross(g, DOWN, 'Salzhoeft'); g.run(60); g.mash()
    setze_werte(g, 0, 22)
    g.goto(18, 15); g.run(10); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash(); g.run(120); g.mash()
    print('Nacht', g.map(), g.pos(), 'Story', g.var(STORY), flush=True)
    assert g.var(STORY) == 31, g.var(STORY)
    g.goto(10, 9); g.cmd('F /tmp/vor_finale.state'); g.shot('kurve_vor_finale')
    return g

if '--sichern' in sys.argv: N = 1; TEAM = [30]; g = teil_a()
elif '--neu' in sys.argv or not os.path.exists('/tmp/vor_finale.state'): g = teil_a()
else: g = Game()

edda_hilfe.EDDA = (820, 747, 592, 198, 318)        # Marin: Greedent, Mareanie, Frillish; GRETE: Murkrow, Mareanie, Carvanha
BESTE = {820: 280, 747: 232, 592: 232, 198: 280, 318: 280}
edda_hilfe.install(g, 0, False, T)
basis = g.choose
ECHT = (341, 106, 280, 232)
def im_teammenue():
    return g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym['CB2_UpdatePartyMenu'] & ~1
def choose():
    a = g.sym['gBattleMons']
    if im_teammenue():                             # nach K.O.: naechstes KRABBY mit KP waehlen (slotId)
        p, _ = party(g)
        lebt = [i for i in range(1, len(TEAM)) if g.u(p + i * 100 + 86, 2)]
        if lebt: g.cmd(f"w {g.sym['gPartyMenu'] + 9:x} {lebt[0]:x}")
        return
    L = TEAM[min(g.u(g.sym['gBattlerPartyIndexes'], 2), len(TEAM) - 1)]
    if g.mon(0)[3] not in (0, L): edda_hilfe.boost(g, L)   # Level-Aufstieg im Kampf zuruecknehmen
    if g.mon(0)[1] != list(ECHT):
        for i, m in enumerate(ECHT): edda_hilfe.w16(g, a + 12 + 2 * i, m)
        for i, pp in enumerate((15, 30, 15, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
    if g.mon(1)[0] in (198, 318) and not g.grete: g.grete = True; g.traenke = T
    mv = g.mon(0)[1]; hp, mx = g.mon(0)[2], g.mon(0)[4]
    if g.traenke and 0 < hp * 3 < mx: basis(); return
    b = BESTE.get(g.mon(1)[0])
    if b in mv: g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {mv.index(b):x}")
    else: basis()
g.choose = choose
marin = grete = 0; gegner_lv = set()
for i in range(N):
    g.cmd('G /tmp/vor_finale.state'); g.run(random.randint(1, 300))
    team_bauen(g, TEAM)
    g.battles = []; g.traenke = T; g.grete = False
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {random.randrange(256):x}')
    g.step(UP); g.run(30)
    # Gegnerlevel mitschreiben, solange gekaempft wird
    for _ in range(400):
        if not g.overworld() and not im_teammenue() and g.mon(1)[3]: gegner_lv.add((g.mon(1)[0], g.mon(1)[3]))
        if g.mash(limit=40): break
    m = g.var(STORY) >= 32; e = g.var(STORY) >= 33; marin += m; grete += e
    if i == 0 and e: g.shot('kurve_morgen')
    print(i, 'Marin', 'Sieg' if m else 'Niederlage', 'GRETE', 'Sieg' if e else ('Niederlage' if m else '-'), g.battles[-2:], flush=True)
if '--sichern' in sys.argv:
    from spielstand import sichere
    assert g.var(STORY) == 33, g.var(STORY)
    p, c = party(g)
    for k, b in enumerate(g.orig): g.cmd(f'w {p + k:x} {b:x}')
    g.cmd(f'w {c:x} 1'); g.run(30)
    sichere(g, HERE + '/spielstaende/30_finale_leichter.sav')
    print('gesichert', g.map(), g.pos(), 'Story', g.var(STORY), 'Orden 3', g.flag(0x869))
print('Gegner (Art, Lv):', sorted(gegner_lv))
print(f'Team {TEAM}, Supertraenke {T}: Marin {marin} von {N}, GRETE {grete} von {marin}')
