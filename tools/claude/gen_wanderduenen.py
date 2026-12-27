# Erzeugt data/layouts/Wanderduenen/{map,border}.bin (v2.5.1): Route WANDERDUENEN oestlich von WATTENHAVEN,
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
for y in range(H):
    for x in range(W):
        k = G[y][x]
        if k == 'T':
            baum = lambda xx, yy: at(xx, yy) == 'T' or yy < 0 or (xx < 0 and at(0, yy) == 'T')
            put(x, y, baeume.general(x, y, baum(x, y - 1), baum(x, y + 1)))
        elif k == 's':
            f = lambda xx, yy: at(xx, yy) == 'T'
            put(x, y, 0x119 if f(x, y - 1) else 0x129 if f(x, y + 1) else 0x121, 0)
        elif k == 'd': put(x, y, 0x251, 0)
        elif k == 'b':
            put(x, y, 0x11C if at(x, y - 1) == '~' else 0x124, 0)
        elif k == '~':
            put(x, y, 0x12C if at(x, y - 1) == 'b' else 0x170, 0, 1)
# Duenenkaemme (3x3 und groesser, begehbar)
KAEMME = [(10, 4, 5, 3), (16, 9, 6, 4), (28, 12, 7, 3), (11, 21, 6, 4), (22, 24, 8, 3), (31, 20, 5, 5), (19, 15, 4, 3)]
for x0, y0, w, h in KAEMME:
    for j in range(h):
        for i in range(w):
            col = 0 if i == 0 else 2 if i == w - 1 else 1
            row = 0 if j == 0 else 2 if j == h - 1 else 1
            put(x0 + i, y0 + j, [0x248, 0x250, 0x258][row] + col, 0)
# Felsen im Sand
for x, y, m in ((14, 12, 0x24B), (25, 18, 0x24C), (33, 9, 0x24B), (9, 27, 0x24C), (29, 29, 0x24B), (21, 5, 0x24C),
                (35, 26, 0x24C), (17, 29, 0x24B)):
    assert G[y][x] == 'd'; put(x, y, m, 1, 0)
put(9, 15, 0x003)                                          # Schild am Weg
# Ruine: Huegel mit Tuer aus Route 111 (x 27-31, y 84-87)
src = open(root + '/data/layouts/Route111/map.bin', 'rb').read()
for j in range(4):
    for i in range(5):
        v = struct.unpack_from('<H', src, ((84 + j) * 40 + 27 + i) * 2)[0]
        M[RUINE[0] + i, RUINE[1] + j] = [v & 0x3FF, v >> 10 & 3, v >> 12]
for i in range(5): put(RUINE[0] + i, RUINE[1] - 1, 0x251, 0)   # Sand ueber dem Huegel
assert M[TUER][0] == 0x0A7, hex(M[TUER][0])
assert all(M[x, y][0] < 0x200 for y in range(H) for x in range(8)), 'Kartenuebergang links nur General'
d = root + '/data/layouts/Wanderduenen'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x0C6 | 0x400 | 0x3000] * 4))
print('Wanderduenen', W, 'x', H, '| Ruinentuer', TUER)
