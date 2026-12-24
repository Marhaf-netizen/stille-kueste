# Wiederholt den Kampf gegen BERTOLD im Siedehaus (v1.9) ab /tmp/vor_bertold.state (legt akt1.py an).
# Krabby geht mit vollen KP und den Attacken eines Spielers (Lehmschuss, Blubbstrahl, Haertner,
# Metallklaue) in den Kampf; --level L rechnet Krabbys Werte auf Level L um,
# --traenke T wie bei Edda (Supertrank: 60 KP, kostet den Zug).
# usage: bertold_test.py [N] [--level L] [--traenke T]
import sys, random
from gba import *
import edda_hilfe
g = Game()
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10
L = int(sys.argv[sys.argv.index('--level') + 1]) if '--level' in sys.argv else 0
T = int(sys.argv[sys.argv.index('--traenke') + 1]) if '--traenke' in sys.argv else 0
edda_hilfe.EDDA = (1320, 688, 1321, 1322)          # Geosali, Bithora, Sedisal, Saltigant
edda_hilfe.install(g, L, False, T)
basis = g.choose
ECHT = (341, 61, 106, 232)
def choose():
    a = g.sym['gBattleMons']
    if g.voll:
        edda_hilfe.w16(g, a + 42, g.mon(0)[4]); g.voll = False
    if g.mon(0)[1] != list(ECHT):
        for i, m in enumerate(ECHT): edda_hilfe.w16(g, a + 12 + 2 * i, m)
        for i, pp in enumerate((15, 20, 30, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
    basis()
g.choose = choose
win = 0
for i in range(N):
    g.cmd('G /tmp/vor_bertold.state'); g.run(random.randint(1, 300))
    g.battles = []; g.traenke = T; g.voll = True
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {random.randrange(256):x}')
    g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash()
    ok = g.var(0x404E) >= 29; win += ok
    print(i, 'Sieg' if ok else 'Niederlage', g.battles[-1:], flush=True)
print(f'Level {L or "wie gespielt"}, Supertraenke {T}: {win} von {N} gewonnen')
