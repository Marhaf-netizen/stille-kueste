# v2.6: RUNGHOLT, die versunkene Stadt im Watt westlich von WATTENHAVEN (nur bei Ebbe über die Furt).
# Erzeugt das Tileset gTileset_Rungholt (data/tilesets/secondary/rungholt = Kopie von Fennhusen) und
# data/layouts/Rungholt/{map,border}.bin.
#  - Die Moorkapelle aus FENNHUSEN (Metatiles 0x36F-0x39A, 5x8) wird die alte KIRCHE mit dem Kirchturm:
#    Palette 12 verwittert (grau-grün, Algen, dunkles Schieferdach), unten Sand statt Moorboden.
#  - Mauerreste: einzelne Stücke der Kirchenwand (mit Sand darunter).
#  - Boden aus General: Sand 0x11C/0x124, Priele 0x170 mit Sandkanten wie im Watt bei Ebbe, Steine 0x12E,
#    Salzwiesen 0x001 mit hohem Gras 0x00D (dort wilde POKeMON), Sandkanten zur Wiese 0x118-0x12A.
# Legende der Karte: s Sand, ~ Priel, g Wiese, , hohes Gras, o Stein; Kirche und Mauern werden aufgestempelt.
# Ausgang nach WATTENHAVEN: rechter Rand (x 35, y 12-15, Skript-Trigger).
# usage: gen_rungholt.py ROOT
import sys, struct, os, shutil, math
root = sys.argv[1]
QUELLE = root + '/data/tilesets/secondary/fennhusen'
ZIEL = root + '/data/tilesets/secondary/rungholt'
GEN = root + '/data/tilesets/primary/general'

# ---------------------------------------------------------------- Tileset
os.makedirs(ZIEL + '/palettes', exist_ok=True)
for i in range(16): shutil.copy(QUELLE + '/palettes/%02d.pal' % i, ZIEL + '/palettes/%02d.pal' % i)
shutil.copy(QUELLE + '/tiles.png', ZIEL + '/tiles.png')
def lies_pal(p): return [tuple(map(int, l.split())) for l in open(p).read().split('\n')[3:19]]
def schreib_pal(p, farben):
    open(p, 'w').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % tuple(c) for c in farben))
P12 = lies_pal(QUELLE + '/palettes/12.pal')
ALGE = (62, 96, 78)
def verwittert(c, i):
    if i == 0: return c
    g = int(0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2])
    t = 0.35
    return tuple(max(0, min(255, int((g * (1 - t) + ALGE[k] * t) * 0.92))) for k in range(3))
schreib_pal(ZIEL + '/palettes/12.pal', [verwittert(c, i) for i, c in enumerate(P12)])
mt = bytearray(open(QUELLE + '/metatiles.bin', 'rb').read())
GMT = open(GEN + '/metatiles.bin', 'rb').read()
SAND_UNTEN = list(struct.unpack_from('<8H', GMT, 16 * 0x124))[:4]
KIRCHE = list(range(0x36F, 0x39B))
for m in KIRCHE:                                          # Moorboden (Kacheln 513/514) -> Sand
    e = list(struct.unpack_from('<8H', mt, 16 * (m - 0x200)))
    for k in range(4):
        if e[k] & 0x3FF in (513, 514): e[k] = SAND_UNTEN[k]
    struct.pack_into('<8H', mt, 16 * (m - 0x200), *e)
# v2.7: 0x300 = Sand mit MB_SOUTH_ARROW_WARP (Ausgang unten im KIRCHTURM, gen_kirchturm.py)
struct.pack_into('<8H', mt, 16 * (0x300 - 0x200), *struct.unpack_from('<8H', GMT, 16 * 0x124))
open(ZIEL + '/metatiles.bin', 'wb').write(mt)
att = bytearray(open(QUELLE + '/metatile_attributes.bin', 'rb').read())
GATT = open(GEN + '/metatile_attributes.bin', 'rb').read()
struct.pack_into('<H', att, 2 * (0x300 - 0x200), (struct.unpack_from('<H', GATT, 2 * 0x124)[0] & 0xFF00) | 0x65)
open(ZIEL + '/metatile_attributes.bin', 'wb').write(att)

# ---------------------------------------------------------------- Karte
W, H = 36, 28
G = [['s'] * W for _ in range(H)]
def rect(x0, y0, x1, y1, k):
    for y in range(max(0, y0), min(H, y1 + 1)):
        for x in range(max(0, x0), min(W, x1 + 1)): G[y][x] = k
# Meer rundherum (oben, unten, links)
rect(0, 0, W - 1, 0, '~'); rect(0, H - 1, W - 1, H - 1, '~'); rect(0, 0, 0, H - 1, '~')
rect(1, 0, 14, 0, '~')
# Priel von oben in einen Tuempel in der Mitte
for y in range(0, 13):
    x = 21 + int(round(2 * math.sin(y / 3.0)))
    rect(x, y, x + 1, y, '~')
rect(18, 12, 24, 15, '~'); rect(19, 11, 23, 16, '~')
# ein zweiter Priel unten links ins Meer
for x in range(1, 12):
    y = 24 + int(round(math.sin(x / 2.5)))
    rect(x, y, x, y + 1, '~')
# Salzwiesen mit hohem Gras
rect(25, 18, 32, 24, 'g'); rect(26, 19, 31, 23, ',')
rect(12, 18, 17, 23, 'g'); rect(13, 19, 16, 22, ',')
rect(27, 2, 33, 6, 'g'); rect(28, 3, 32, 5, ',')
# Steine
for x, y in ((10, 4), (15, 9), (24, 9), (30, 11), (9, 20), (20, 21), (33, 15), (26, 14), (2, 14), (17, 3)):
    G[y][x] = 'o'
# Weg zum Ausgang rechts frei halten
rect(33, 11, 35, 16, 's')

def at(x, y):
    if x < 0 or y < 0 or x >= W or y >= H: return '~'
    return G[y][x]
M = {}
def put(x, y, m, c=0, z=3): M[x, y] = [m, c, z]
sand = lambda x, y: at(x, y) in 'so'
wiese = lambda x, y: at(x, y) in 'g,'
for y in range(H):
    for x in range(W):
        k = G[y][x]
        if k == '~':
            n, w, e, nw, ne = sand(x, y - 1), sand(x - 1, y), sand(x + 1, y), sand(x - 1, y - 1), sand(x + 1, y - 1)
            m = 0x146 if n and w else 0x145 if n and e else 0x12C if n else (0x125 if nw else 0x11D) if w \
                else (0x123 if ne else 0x11B) if e else 0x12D if nw else 0x12B if ne else 0x170
            put(x, y, m, 0, 1)
        elif k == 'g': put(x, y, 0x001)
        elif k == ',': put(x, y, 0x00D)
        elif k == 'o': put(x, y, 0x12E, 1)
        else:
            N, S, L, R = wiese(x, y - 1), wiese(x, y + 1), wiese(x - 1, y), wiese(x + 1, y)
            if N or S or L or R:                           # Sand mit Wiesenrand (Sandweg aus General)
                m = 0x118 if N and L else 0x11A if N and R else 0x119 if N else 0x128 if S and L else 0x12A if S and R \
                    else 0x129 if S else 0x120 if L else 0x122 if R else 0x121
                put(x, y, m)
            else: put(x, y, 0x11C if (x * 7 + y * 3) % 5 else 0x124)

# Kirche (5 breit, 8 hoch) oben links; Tuer (5,9) bleibt bis v2.7 zu
KX, KY = 3, 2
ZEILEN = [[None, None, 0x36F, None, None], [None, 0x370, 0x371, 0x372, None], [None, 0x373, 0x374, 0x375, None],
          [0x376, 0x377, 0x378, 0x379, 0x37A], [0x37B, 0x37C, 0x37D, 0x37E, 0x37F], [0x380, 0x381, 0x382, 0x383, 0x384],
          [0x385, 0x386, 0x387, 0x388, 0x389], [0x38A, 0x38B, 0x38C, 0x38D, 0x38E]]
for j, r in enumerate(ZEILEN):
    for i, m in enumerate(r):
        if m is None: continue
        put(KX + i, KY + j, m, 1, 0)
TUER = (KX + 2, KY + 7)
# Mauerreste (Stücke der Kirchenwand, 2x2 bzw. 3x2)
for x, y, teile in ((10, 11, [[0x385, 0x386, 0x389], [0x38A, 0x38B, 0x38E]]), (28, 8, [[0x385, 0x389], [0x38A, 0x38E]]),
                    (8, 16, [[0x380, 0x384], [0x385, 0x389]]), (16, 25, [[0x385, 0x386, 0x389], [0x38A, 0x38B, 0x38E]])):
    for j, r in enumerate(teile):
        for i, m in enumerate(r): put(x + i, y + j, m, 1, 0)

for y in range(H):
    for x in range(W): assert (x, y) in M, (x, y)
d = root + '/data/layouts/Rungholt'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x170 | 0x400 | 0x1000] * 4))
print('Rungholt', W, 'x', H, 'Kirchentuer', TUER)
