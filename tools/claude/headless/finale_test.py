# Wiederholt das Akt-1-Finale (v2.0) ab /tmp/vor_finale.state (legt akt1.py an): Marin-Kampf 3,
# TELSE heilt, dann GRETE. Krabby mit Lehmschuss, Haertner, Durchbruch und Metallklaue, waehlt je
# Gegner die beste Attacke; --level L rechnet Krabbys Werte auf Level L um, --traenke T Supertraenke
# je Kampf (60 KP, kostet den Zug). Zaehlt Siege gegen Marin und gegen GRETE getrennt.
# usage: finale_test.py [N] [--level L] [--traenke T]
import sys, random
from gba import *
import edda_hilfe
g = Game()
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10
L = int(sys.argv[sys.argv.index('--level') + 1]) if '--level' in sys.argv else 0
T = int(sys.argv[sys.argv.index('--traenke') + 1]) if '--traenke' in sys.argv else 0
edda_hilfe.EDDA = (820, 747, 592, 198, 318)
BESTE = {820: 280, 747: 232, 592: 232, 198: 280, 318: 280}
edda_hilfe.install(g, L, False, T)
basis = g.choose
ECHT = (341, 106, 280, 232)
def choose():
    a = g.sym['gBattleMons']
    if g.mon(0)[1] != list(ECHT):
        for i, m in enumerate(ECHT): edda_hilfe.w16(g, a + 12 + 2 * i, m)
        for i, pp in enumerate((15, 30, 15, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
    if L and g.mon(0)[3] not in (0, L): edda_hilfe.boost(g, L)
    if g.mon(1)[0] != g.gegner: g.gegner = g.mon(1)[0]
    if g.mon(1)[0] in (198, 318) and not g.grete: g.grete = True; g.traenke = T
    mv = g.mon(0)[1]; hp, mx = g.mon(0)[2], g.mon(0)[4]
    if g.traenke and 0 < hp * 3 < mx: basis(); return
    b = BESTE.get(g.mon(1)[0])
    if b in mv: g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {mv.index(b):x}")
    else: basis()
g.choose = choose
marin = grete = 0
for i in range(N):
    g.cmd('G /tmp/vor_finale.state'); g.run(random.randint(1, 300))
    g.battles = []; g.traenke = T; g.grete = False; g.gegner = 0
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {random.randrange(256):x}')
    g.step(UP); g.run(30); g.mash()
    m = g.var(0x404E) >= 32; e = g.var(0x404E) >= 33; marin += m; grete += e
    print(i, 'Marin', 'Sieg' if m else 'Niederlage', 'GRETE', 'Sieg' if e else ('Niederlage' if m else '-'), g.battles[-2:], flush=True)
print(f'Level {L or "wie gespielt"}, Supertraenke {T}: Marin {marin} von {N}, GRETE {grete} von {marin}')
