# Wiederholt den Kampf gegen ILKA in der Funkstation (v2.3) ab /tmp/vor_ilka.state (legt akt2.py an).
# Krabby geht mit vollen KP und den Attacken eines Spielers (Blubbstrahl, Haertner, Durchbruch,
# Metallklaue) in den Kampf; --level L rechnet Krabbys Werte auf Level L um,
# --traenke T wie bei Edda (Supertrank: 60 KP, kostet den Zug).
# usage: ilka_test.py [N] [--level L] [--traenke T]
import sys, random
from gba import *
import edda_hilfe
from akt2 import ECHT_ILKA as ECHT, BESTE_ILKA as BESTE
g = Game()
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10
L = int(sys.argv[sys.argv.index('--level') + 1]) if '--level' in sys.argv else 0
T = int(sys.argv[sys.argv.index('--traenke') + 1]) if '--traenke' in sys.argv else 0
edda_hilfe.EDDA = (602, 170, 479, 171)              # Zapplardin, Lampi, Rotom, Lanturn
edda_hilfe.BASE = (55, 130, 115, 75, 50, 50)      # Kingler: Krabby entwickelt sich mit Lv 28
edda_hilfe.install(g, L, False, T)
basis = g.choose
def choose():
    a = g.sym['gBattleMons']
    if g.voll:
        edda_hilfe.w16(g, a + 42, g.mon(0)[4]); g.voll = False
    if g.mon(0)[1] != list(ECHT):
        for i, m in enumerate(ECHT): edda_hilfe.w16(g, a + 12 + 2 * i, m)
        for i, pp in enumerate((20, 30, 15, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
    hp, mx = g.mon(0)[2], g.mon(0)[4]
    if g.traenke and 0 < hp * 3 < mx: basis(); return
    if L and g.mon(0)[3] not in (0, L): edda_hilfe.boost(g, L)
    mv = g.mon(0)[1]
    g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {mv.index(BESTE.get(g.mon(1)[0], 232)):x}")
g.choose = choose
win = 0
for i in range(N):
    g.cmd('G /tmp/vor_ilka.state'); g.run(random.randint(1, 300))
    g.battles = []; g.traenke = T; g.voll = True
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {random.randrange(256):x}')
    g.key(A, 3, 60); g.mash()
    ok = g.var(0x404E) >= 38; win += ok
    print(i, 'Sieg' if ok else 'Niederlage', g.mon(0)[0], g.battles[-1:], flush=True)
print(f'Level {L or "wie gespielt"}, Supertraenke {T}: {win} von {N} gewonnen')
