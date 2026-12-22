# Balancing (v1.0): erster Kampf gegen MARIN am Strand ohne Training und ohne Tränke.
# Jede Runde spielt das Intro neu und mischt vorher den Zufall, damit Krabby andere Werte (DVs, Wesen) hat;
# danach wird der Kampf K-mal mit neuem Zufall wiederholt.
# usage: strand_test.py [RUNDEN] [K] [ROM]
import sys, random
from gba import *
zahlen = [int(a) for a in sys.argv[1:] if a.isdigit()]
R, K = (zahlen + [5, 3])[:2] if len(zahlen) < 2 else zahlen[:2]
rom = [a for a in sys.argv[1:] if a.endswith('.gba')]
def mischen(g):
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {random.randrange(256):x}')
win = n = 0
for runde in range(R):
    g = Game(*rom); orig = g.mash
    def erst(*a, **k):                                 # vor der Startszene (givemon) mischen
        mischen(g); g.mash = orig; return orig(*a, **k)
    g.mash = erst; g.intro()
    m = g.map(); w = json.load(open(f'{ROOT}/data/maps/{m}/map.json'))['warp_events'][0]
    g.goto(w['x'], w['y'])
    for _ in range(6):
        if g.map() != m: break
        g.step(DOWN)
    g.run(60); g.mash(); g.goto(0, 10)
    for _ in range(8):
        if g.map() == 'GrauwasserStrand': break
        g.step(LEFT)
    g.run(40); g.mash(); g.cmd('F /tmp/vor_marin.state')
    for i in range(K):
        g.cmd('G /tmp/vor_marin.state'); g.battles = []; mischen(g); g.run(random.randint(1, 60))
        g.goto(18, 10); g.mash()
        b = [x for x in g.battles if x[2] == 819]       # 819 = Raffel (Skwovet)
        ok = bool(b) and b[0][0] == 1; win += ok; n += 1
        print(runde, i, 'Sieg' if ok else 'Niederlage', b[:1], flush=True)
    g.p.kill()
print(f'Marin am Strand: {win} von {n} gewonnen')
