# Wiederholt den Kampf gegen Edda ab einem Savestate (durchspielen.py legt /tmp/vor_edda.state an).
# Optionen siehe edda_hilfe.py. usage: edda_test.py [N] [--level L] [--ohne-felsgrab] [--traenke T]
import sys, random
from gba import *
import edda_hilfe
g = Game()
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 10
L = int(sys.argv[sys.argv.index('--level') + 1]) if '--level' in sys.argv else 0
T = int(sys.argv[sys.argv.index('--traenke') + 1]) if '--traenke' in sys.argv else 0
edda_hilfe.install(g, L, '--ohne-felsgrab' not in sys.argv, T)
win = 0
for i in range(N):
    g.cmd('G /tmp/vor_edda.state'); g.run(random.randint(1, 300))
    g.battles = []; g.traenke = T
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {random.randrange(256):x}')
    g.goto(6, 7)
    for _ in range(4): g.step(UP)
    g.run(10); g.key(A); g.mash()
    ok = g.flag(0x867); win += ok
    print(i, 'Sieg' if ok else 'Niederlage', g.battles[-1:], flush=True)
print(f'Level {L or "wie gespielt"}, Supertraenke {T}: {win} von {N} gewonnen')
