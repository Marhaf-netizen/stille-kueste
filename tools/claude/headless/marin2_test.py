# Wiederholt den Marin-Kampf 2 im Irrlichtmoor (v1.6) ab /tmp/vor_marin2.state (legt akt1.py an).
# Krabby geht mit vollen KP in den Kampf; --level L rechnet Krabbys Werte auf Level L um, --traenke T wie bei Edda.
# usage: marin2_test.py [N] [--level L] [--traenke T]
import sys, random
from gba import *
import edda_hilfe
g = Game()
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10
L = int(sys.argv[sys.argv.index('--level') + 1]) if '--level' in sys.argv else 0
T = int(sys.argv[sys.argv.index('--traenke') + 1]) if '--traenke' in sys.argv else 0
MARIN = (819, 592)                                 # Skwovet, Frillish
edda_hilfe.EDDA = MARIN                            # Level und Traenke gelten fuer Marins Pokemon
edda_hilfe.install(g, L, False, T)
basis = g.choose
def choose():                                      # erster Zug: Krabby auf volle KP
    if g.voll:
        a = g.sym['gBattleMons']; edda_hilfe.w16(g, a + 42, g.mon(0)[4]); g.voll = False
    basis()
g.choose = choose
win = 0
for i in range(N):
    g.cmd('G /tmp/vor_marin2.state'); g.run(random.randint(1, 300))
    g.battles = []; g.traenke = T; g.voll = True
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {random.randrange(256):x}')
    g.step(UP); g.run(20); g.mash()
    ok = g.var(0x404E) == 20; win += ok
    print(i, 'Sieg' if ok else 'Niederlage', g.battles[-1:], flush=True)
print(f'Level {L or "wie gespielt"}, Supertraenke {T}: {win} von {N} gewonnen')
