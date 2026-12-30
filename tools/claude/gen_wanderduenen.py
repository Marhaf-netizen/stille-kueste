# Erzeugt data/layouts/Wanderduenen/{map,border}.bin (v2.5.1, neu v2.5.13.3: glatter Sand mit Duenenfeldern, Felskegel, Huegel): Route WANDERDUENEN oestlich von WATTENHAVEN,
# Duenen wie auf Sylt aus den Sandkacheln von Route 111 (General + Mauville). Links (x 0-7) nur General
# (Kartenuebergang zu WATTENHAVEN, Versatz 0, Sandweg in Zeile 16-17), unten Strand und Meer, oben und
# rechts Wald. Duenenkaemme sind 3x3-Felder aus 0x248-0x25A (begehbar), Felsen 0x24B/0x24C.
# Die Ruine (Huegel aus Route 111 mit Tuer) liegt halb im Sand bei (24-28, 4-7), Tuer (26, 7) -> DesertRuins.
# usage: gen_wanderduenen.py ROOT
import sys, struct, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
root = sys.argv[1]
W, H = 40, 40
RUINE, TUER = (24, 4), (26, 7)
# T Wald  s Sandweg (General)  d Wuestensand  b Strand  ~ Meer
G = [['d'] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        if y >= 35: G[y][x] = '~'
        elif y >= 32: G[y][x] = 'b'
        elif y <= 1 or x >= 38 or x < 8: G[y][x] = 'T'
for x in range(0, 9):
    G[16][x] = G[17][x] = 's'
for x in range(2, 8):                     # Strand reicht unten links bis an den Wald
    for y in (30, 31): G[y][x] = 'b'
for y in range(2, 4):                     # oben rechts eine Bucht im Wald
    for x in (36, 37): G[y][x] = 'd'
def at(x, y): return G[min(max(y, 0), H - 1)][min(max(x, 0), W - 1)]
M = {}
def put(x, y, m, c=1, z=3): M[x, y] = [m, c, z]
# Seit v2.5.13.3 (Wunsch des Nutzers): Grund ist der glatte Sand 0x121 (wie auf Route 111, mit Grasrand
# 0x118-0x12A zum Wald hin), darauf liegen Duenenfelder aus dem welligen Sand 0x251 mit sauberem Rand
# (0x248-0x25A, aussen glatter Sand). Nur im welligen Sand gibt es wilde POKeMON.
def flach(x, y):
    t = lambda xx, yy: at(xx, yy) == 'T' and 0 <= yy < H and 0 <= xx < W
    o, u, l, r = t(x, y - 1), t(x, y + 1), t(x - 1, y), t(x + 1, y)
    if o and l: return 0x118
    if o and r: return 0x11A
    if u and l: return 0x128
    if u and r: return 0x12A
    if o: return 0x119
    if u: return 0x129
    if l: return 0x120
    if r: return 0x122
    return 0x121
for y in range(H):
    for x in range(W):
        k = G[y][x]
        if k == 'T':
            baum = lambda xx, yy: at(xx, yy) == 'T' or yy < 0 or (xx < 0 and at(0, yy) == 'T')
            put(x, y, baeume.general(x, y, baum(x, y - 1), baum(x, y + 1)))
        elif k == 's':
            f = lambda xx, yy: at(xx, yy) == 'T'
            put(x, y, 0x119 if f(x, y - 1) else 0x129 if f(x, y + 1) else 0x121, 0)
        elif k == 'd': put(x, y, flach(x, y), 0)
        elif k == 'b':
            put(x, y, 0x11C if at(x, y - 1) == '~' else 0x124, 0)
        elif k == '~':
            put(x, y, 0x12C if at(x, y - 1) == 'b' else 0x170, 0, 1)
# Duenenfelder (x0, y0, Breite, Hoehe), dazwischen mindestens ein Feld glatter Sand
KAEMME = [(10, 3, 10, 8), (31, 4, 7, 8), (9, 19, 9, 10), (21, 10, 8, 6), (31, 14, 7, 10), (20, 19, 9, 9)]
for x0, y0, w, h in KAEMME:
    for j in range(h):
        for i in range(w):
            assert G[y0 + j][x0 + i] == 'd', (x0 + i, y0 + j)
            col = 0 if i == 0 else 2 if i == w - 1 else 1
            row = 0 if j == 0 else 2 if j == h - 1 else 1
            put(x0 + i, y0 + j, [0x248, 0x250, 0x258][row] + col, 0)
def innen(x, y): return any(x0 < x < x0 + w - 1 and y0 < y < y0 + h - 1 for x0, y0, w, h in KAEMME)
# Felskegel (2 x 2 wie auf Route 111: 0x24B 0x24C / 0x090 0x092), nur mitten im welligen Sand
KEGEL = [(12, 5), (16, 7), (33, 6), (11, 22), (15, 24), (24, 12), (34, 17), (33, 20), (22, 22), (26, 24)]
for x, y in KEGEL:
    assert all(innen(x + i, y + j) for i in (0, 1) for j in (0, 1)), (x, y)
    put(x, y, 0x24B); put(x + 1, y, 0x24C); put(x, y + 1, 0x090); put(x + 1, y + 1, 0x092)
# Kleine Steine (0x0E2) im glatten Sand
for x, y in ((9, 13), (29, 13), (19, 30), (29, 18), (36, 12), (8, 26), (24, 30), (37, 27), (20, 8)):
    assert M[x, y][0] in (0x121, 0x120, 0x122, 0x119, 0x129), (x, y, hex(M[x, y][0])); put(x, y, 0x0E2)
put(9, 15, 0x003)                                          # Schild am Weg
# Ruine: Huegel mit Tuer aus Route 111 (x 27-31, y 84-87)
src = open(root + '/data/layouts/Route111/map.bin', 'rb').read()
for j in range(4):
    for i in range(5):
        v = struct.unpack_from('<H', src, ((84 + j) * 40 + 27 + i) * 2)[0]
        M[RUINE[0] + i, RUINE[1] + j] = [v & 0x3FF, v >> 10 & 3, v >> 12]
for i in range(5): put(RUINE[0] + i, RUINE[1] - 1, 0x121, 0)   # glatter Sand ueber dem Huegel
assert M[TUER][0] == 0x0A7, hex(M[TUER][0])
# Felserhebungen (v2.5.13.3): derselbe Huegel ohne Tuer (0x0A7 -> Fels 0x079) im glatten Sand
for hx, hy in ((12, 12), (30, 27)):
    for j in range(4):
        for i in range(5):
            v = struct.unpack_from('<H', src, ((84 + j) * 40 + 27 + i) * 2)[0]
            m = v & 0x3FF
            if m == 0x0A7: m = 0x079
            assert G[hy + j][hx + i] == 'd' and not innen(hx + i, hy + j), (hx + i, hy + j)
            M[hx + i, hy + j] = [m, v >> 10 & 3 if m != 0x079 else 1, v >> 12]
assert all(M[x, y][0] < 0x200 for y in range(H) for x in range(8)), 'Kartenuebergang links nur General'
d = root + '/data/layouts/Wanderduenen'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x0C6 | 0x400 | 0x3000] * 4))
print('Wanderduenen', W, 'x', H, '| Ruinentuer', TUER)
