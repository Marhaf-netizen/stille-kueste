# Hilfen fuer Kaempfe gegen Edda im Test: Felsgrab (TM von Jost) und Level-Simulation.
# Der Bot kann keine TM ueber das Menue lehren; stattdessen ersetzt Felsgrab im Kampf den Silberblick.
# Mit Level L werden Krabbys Kampfwerte rechnerisch auf Level L gesetzt (IV 15, keine EVs).
# Mit T Supertraenken (v1.0): faellt Krabby unter ein Drittel der KP, heilt der Bot 60 KP und setzt in
# diesem Zug Haertner ein (kostet wie ein echter Trank den Zug, Haertner wirkt kaum gegen Flug-Attacken).
from gba import Game
FELSGRAB, SILBERBLICK, HAERTNER = 317, 43, 106
BASE = (30, 105, 90, 50, 25, 25)                  # Krabby: KP, Angr, Vert, Init, SpAng, SpVert
EDDA = (278, 279, 821)                            # Wingull, Pelipper, Rookidee
def stat(b, l, hp=False): return (2 * b + 15) * l // 100 + (l + 10 if hp else 5)
def w16(g, a, v): g.cmd(f'w {a:x} {v & 255:x}'); g.cmd(f'w {a + 1:x} {v >> 8 & 255:x}')
def boost(g, L):
    a = g.sym['gBattleMons']; m = g.mem(a, 48); u = lambda o: m[o] | m[o + 1] << 8
    l0 = m[44]
    for i, o in enumerate((2, 4, 6, 8, 10)): w16(g, a + o, u(o) + stat(BASE[i + 1], L) - stat(BASE[i + 1], l0))
    d = stat(30, L, True) - stat(30, l0, True)
    for o in (42, 46): w16(g, a + o, u(o) + d)
    g.cmd(f'w {a + 44:x} {L:x}')
def install(g, level=0, felsgrab=True, traenke=0):
    """Ersetzt g.choose: Felsgrab bevorzugen, nach Level-Aufstieg im Kampf Level L erneut setzen."""
    g.traenke = traenke
    def choose():
        a = g.sym['gBattleMons']
        hp, mx = g.mon(0)[2], g.mon(0)[4]
        wahl = g.u(g.sym['gBattlerControllerFuncs'], 4) & ~1 == g.sym['HandleInputChooseMove'] & ~1
        if wahl and g.traenke and g.mon(1)[0] in EDDA and 0 < hp * 3 < mx and HAERTNER in g.mon(0)[1]:
            g.traenke -= 1; w16(g, a + 42, min(mx, hp + 60))
            g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {g.mon(0)[1].index(HAERTNER):x}"); return
        if g.mon(1)[0] in EDDA:
            if level and g.mon(0)[3] not in (0, level): boost(g, level)
            mv = g.mon(0)[1]
            if felsgrab and FELSGRAB not in mv and SILBERBLICK in mv:
                i = mv.index(SILBERBLICK); w16(g, a + 12 + 2 * i, FELSGRAB); g.cmd(f'w {a + 37 + i:x} f')
        mv = g.mon(0)[1]; pp = g.mem(a + 37, 4)
        if FELSGRAB in mv and pp[mv.index(FELSGRAB)]: g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {mv.index(FELSGRAB):x}")
        else: Game.choose(g)
    g.choose = choose
