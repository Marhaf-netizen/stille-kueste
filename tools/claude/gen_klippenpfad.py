# Erzeugt data/layouts/Klippenpfad/map.bin und border.bin (General + Dewford).
# Hoehenstufen werden gemalt, Klippenkanten automatisch gesetzt.
# usage: gen_klippenpfad.py ROOT
import sys, struct, os
root = sys.argv[1]
W, H = 20, 46
G = [['w'] * W for _ in range(H)]   # Untergrund: w Wasser, s Sand, g Gras, r Fels
Z = [[0] * W for _ in range(H)]     # Hoehe
T = {}                              # feste Kacheln (x,y) -> (Metatile, Kollision)

def rect(x0, y0, x1, y1, g=None, z=None):
    for y in range(max(0, y0), min(H, y1 + 1)):
        for x in range(max(0, x0), min(W, x1 + 1)):
            if g: G[y][x] = g
            if z is not None: Z[y][x] = z
def put(x, y, m, c=1): T[(x, y)] = (m, c)
def stairs(x, y): put(x, y, 0x0AF, 0); put(x + 1, y, 0x0CF, 0)
def tall(x0, y0, x1, y1, skip=()):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if (x, y) not in skip: put(x, y, 0x00D, 0)

# --- Anschluss an Grauwasser (Sueden) ---
rect(0, 40, 10, 45, 's', 0)
rect(13, 41, 19, 45, 'g', 1)
# --- Westliches Massiv ---
rect(0, 0, 3, 39, 'r', 4); rect(0, 0, 2, 38, 'r', 5); rect(0, 0, 1, 37, 'r', 6)
# --- Absatz A (Hoehe 1) ---
rect(4, 31, 14, 39, 'g', 1); rect(15, 33, 15, 37, 'g', 1)
# --- Absatz B (Hoehe 2) ---
rect(4, 20, 12, 30, 'g', 2); rect(13, 22, 13, 28, 'g', 2)
rect(2, 24, 3, 25, 'g', 2)                     # v2.4.1: Nische im Fels (GLUMANDA)
# --- Absatz C (Hoehe 3): Versammlungsplatz ---
rect(4, 8, 15, 19, 'g', 3); rect(16, 10, 16, 17, 'g', 3)
# --- Noerdliches Massiv mit Grotte ---
rect(0, 5, 15, 9, 'r', 4); rect(0, 5, 14, 8, 'r', 5); rect(0, 5, 14, 7, 'r', 6)
# --- Nordstueck Richtung Ankerbrueck (noch nicht erreichbar) ---
rect(3, 0, 12, 4, 'g', 3); rect(13,0,13,4,'g',3)
rect(0, 0, 2, 4, 'r', 4); rect(0, 0, 1, 4, 'r', 5)
rect(0, 0, 8, 1, 'r', 4); rect(0, 0, 7, 0, 'r', 5)     # Felswand mit zweitem Grottenausgang (v0.7)

EDGE = {  # L R  BL B BR  TL T TR
 'g': (0x070, 0x072, 0x078, 0x079, 0x07A, 0x068, 0x069, 0x06A),
 's': (0x088, 0x08A, 0x090, 0x091, 0x092, 0x080, 0x081, 0x082),
 'w': (0x17A, 0x17C, 0x182, 0x079, 0x184, 0x172, 0x173, 0x174),
 'r': (0x073, 0x075, 0x07B, 0x07C, 0x07D, 0x06B, 0x06C, 0x06D)}
BASE = {'w': 0x170, 's': 0x121, 'g': 0x001, 'r': 0x071}
def h(x, y): return 0 if x < 0 and y < 40 else Z[min(max(y, 0), H - 1)][min(max(x, 0), W - 1)]
def g(x, y):
    if x < 0: return 'w'                     # Westrand faellt ins Meer ab
    x = min(max(x, 0), W - 1); y = min(max(y, 0), H - 1)
    return G[y][x]
out = []
for y in range(H):
    for x in range(W):
        z = Z[y][x]
        n, s, w, e = (h(x, y-1) < z, h(x, y+1) < z, h(x-1, y) < z, h(x+1, y) < z)
        col = 0
        if s or w or e or n:
            col = 1
            nb = g(x, y+1) if s else g(x-1, y) if w else g(x+1, y) if e else g(x, y-1)
            E = EDGE[nb]
            m = (E[2] if w else E[4] if e else E[3]) if s else \
                (E[5] if w else E[7] if e else E[6]) if n else (E[0] if w else E[1])
        elif h(x-1, y+1) < z: m, col = 0x089, 1
        elif h(x+1, y+1) < z: m, col = 0x074, 1
        else:
            m = BASE[G[y][x]]; col = 1 if G[y][x] == 'r' else 0
        out.append([m, col, 1 if (G[y][x] == 'w' and z == 0) else 3])

# --- Details ---
for y in range(40, 46):                      # Baeume und Ufer wie in Grauwasser
    for x in range(0, 6): put(x, y, 0x243)
    put(11, y, 0x125, 1)
for y in range(40, 46): put(0, y, 0x17A)
for x in range(1, 4): put(x, 40, 0x242)
for x in range(4, 6): put(x, 40, 0x239)
for x in range(14, 20):
    for y in range(42, 46): put(x, y, 0x2D6 if y == 42 else 0x243)   # v2.4.2: oben Krone auf Gras
stairs(7, 39); stairs(10, 30); stairs(6, 19)
tall(9, 33, 13, 37, {(13, 37), (9, 33)}); tall(5, 33, 6, 35)
tall(5, 22, 8, 24); tall(10, 26, 11, 28); tall(5, 25, 6, 25)
for x, y in ((5, 38), (12, 32), (8, 28), (11, 21), (14, 18), (13, 11), (8, 11)): put(x, y, 0x0E0)
put(6, 41, 0x232)
def trail(x, y0, y1, top, bottom):      # ausgetretener Sandweg, 2 breit
    for y in range(y0, y1 + 1):
        a = (0x118, 0x11A) if top and y == y0 else (0x128, 0x12A) if bottom and y == y1 else (0x120, 0x122)
        put(x, y, a[0], 0); put(x + 1, y, a[1], 0)
trail(7, 34, 38, True, False); trail(10, 31, 32, False, True)
trail(6, 20, 21, False, True); trail(6, 15, 18, True, False)
# Opferbecken auf dem Versammlungsplatz
for i, m in enumerate((0x188, 0x189, 0x189, 0x18A)): put(9 + i, 12, m)
for i, m in enumerate((0x190, 0x170, 0x170, 0x192)): put(9 + i, 13, m)
for i in range(4): put(9 + i, 14, 0x002, 0)
# Grotteneingang
put(5, 8, 0x064); put(5, 9, 0x0A7, 0)
put(5, 0, 0x064); put(5, 1, 0x0A7, 0)                  # Ausgang Nord

for (x, y), (m, c) in T.items():
    o = out[y * W + x]; o[0] = m; o[1] = c
    if c == 0: o[2] = 3
d = root + '/data/layouts/Klippenpfad'
os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', m | c << 10 | e << 12) for m, c, e in out))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x3170 | 0x400] * 4))
