# v2.5.8.1: Levelkurve Salzhoeft. Ab Spielstand 23 (vor der Siedehaustuer, Story 28) ins Siedehaus,
# durch Schaechte und Dampf bis vor BERTOLD (13,10) und dort /tmp/vor_bertold.state anlegen
# (danach: bertold_test.py N --level 18 / 19). Vorher werden die Level der wilden Pokemon in
# SALZHOEFT und der Trainer aus dem ROM gelesen und geprueft.
# --sichern legt danach Spielstand 26 (vor BERTOLD) an.
# usage: salzhoeft_kurve_test.py [--sichern]
import struct, sys
from gba import *
from spielstand import lade, sichere
import akt1
from akt1 import GYM, gym_plan, gym_weg

g = lade('spielstaende/23_lagerhaus.sav')
# wilde Pokemon: gSalzhoeft_LandMons = 12 x (min, max, species u16)
a = g.sym['gSalzhoeft_LandMons']
mons = [struct.unpack('<BBH', g.mem(a + 4 * i, 4)) for i in range(12)]
print('wild SALZHOEFT:', mons)
assert all(16 <= lo <= hi <= 19 for lo, hi, _ in mons), mons

def cross(k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()
print('Start:', g.map(), g.pos(), 'Story', g.var(0x404E))
assert g.var(0x404E) == 28
g.goto(17, 14); cross(UP, GYM['1']); g.run(30); g.mash()
F = gym_plan()
def floor(): return next((f for f, m in GYM.items() if m == g.map()), None)
for _ in range(40):
    f = floor()
    if f == '1' and g.pos() == (13, 10): break
    w = gym_weg(F, (f, *g.pos()), ('1', 13, 10))
    if not w: g.goto(13, 10, avoid=set(F['1'][4])); continue
    wf, wx, wy = w[0]
    try: g.goto(wx, wy, avoid=set(F[wf][4]) - {(wx, wy)})
    except RuntimeError as e: print('  ', e); g.mash(); continue
    for _ in range(30):
        g.run(10)
        if g.free(): break
    g.mash()
print('vor BERTOLD:', g.map(), g.pos(), 'Kaempfe', g.battles)
assert floor() == '1' and g.pos() == (13, 10)
g.cmd('F /tmp/vor_bertold.state')
g.shot('kurve_vor_bertold')
print('gesichert: /tmp/vor_bertold.state')
if '--sichern' in sys.argv:
    sichere(g, 'spielstaende/26_vor_bertold.sav'); print('Spielstand 26 gesichert')
