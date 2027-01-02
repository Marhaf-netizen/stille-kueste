# v2.8: KLOSTERWEG und KLOSTER STILLWASSER (östlich der FUNKHÖHE).
#  1. FUNKHÖHE: Öffnung im Wald am rechten Rand (x 22-23, y 13-15), der Weg in Zeile 14 läuft bis an den Rand
#     (Kartenübergang nach rechts zum KLOSTERWEG, Versatz 4). Direkt in data/layouts/Funkhoehe/map.bin, damit
#     gen_funkhoehe.py und freistellen.py nicht neu laufen müssen (wiederholbar: setzt immer dieselben Felder).
#  2. KLOSTERWEG (44 x 22, General + Fortree, nur General-Metatiles): Heide mit Wald, hohem Gras und einem
#     gewundenen Sandweg von (0,10) nach (43,10). Links Übergang zur FUNKHÖHE (Versatz -4), rechts zum KLOSTER
#     (Versatz 0).
#  3. Tileset gTileset_Kloster = Kopie von gTileset_Fennhusen, der Moorboden (Kacheln 0x201/0x202) in allen
#     Metatiles wird Gras aus General (0x002/0x003, Palette 2); die Kapelle wird die KLOSTERKIRCHE mit rotem
#     Ziegeldach (Palette 12).
#  4. KLOSTER STILLWASSER (28 x 22, General + Kloster): Kirche oben (Tür (16,8) -> MAP_KLOSTER_KIRCHE),
#     GÄSTEHAUS links (Tür (10,15)), KLOSTERKÜCHE rechts (Tür (20,15)), Klostergärten mit hohem Gras.
#     Die linken 8 Spalten nur General (Übergang zum KLOSTERWEG).
# usage: gen_kloster.py ROOT
import sys, struct, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
root = sys.argv[1]
GEN = root + '/data/tilesets/primary/general'

def schreibe(name, W, H, M, rand=0x0C6 | 0x400 | 0x3000):
    d = root + '/data/layouts/' + name; os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12)
                                              for y in range(H) for x in range(W)))
    open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[rand] * 4))

# ---------------------------------------------------------------- 1. FUNKHÖHE öffnen
p = root + '/data/layouts/Funkhoehe/map.bin'
fw, fh = 24, 22
fb = bytearray(open(p, 'rb').read())
def fset(x, y, m, c=0, z=3): struct.pack_into('<H', fb, (y * fw + x) * 2, m | c << 10 | z << 12)
for y in (13, 15):
    for x in (20, 21, 22, 23): fset(x, y, 0x001)
for x in range(19, 24): fset(x, 14, 0x119)                 # Weg (einreihig, wie links davon)
for x in (22, 23):
    fset(x, 12, 0x016 if x % 2 == 0 else 0x017, 1)         # Baumfuß über der Öffnung
    fset(x, 16, 0x00E if x % 2 == 0 else 0x00F, 1)         # Baumkrone darunter
open(p, 'wb').write(fb)

# ---------------------------------------------------------------- Hilfen für Aussenkarten
def zeichne(G, W, H, M, nur_general_ab=None):
    """T Baum, . Gras, , hohes Gras, = Weg, S Schild (alles General)."""
    def at(x, y):
        if x < 0 or x >= W or y < 0 or y >= H: return 'T'
        return G[y][x]
    for y in range(H):
        for x in range(W):
            k = G[y][x]
            if k == 'T':
                oben = y == 0 or at(x, y - 1) == 'T'
                unten = y == H - 1 or at(x, y + 1) == 'T'
                M[x, y] = [baeume.general(x, y, oben, unten), 1, 3]
            elif k == ',': M[x, y] = [0x00D, 0, 3]
            elif k == 'S': M[x, y] = [0x003, 1, 3]
            elif k == '=':
                p = lambda c: c == '='
                N, S, L, R = not p(at(x, y - 1)), not p(at(x, y + 1)), not p(at(x - 1, y)), not p(at(x + 1, y))
                if x == 0: L = False
                if x == W - 1: R = False
                m = 0x118 if N and L else 0x11A if N and R else 0x119 if N else 0x128 if S and L else 0x12A if S and R \
                    else 0x129 if S else 0x120 if L else 0x122 if R else 0x121
                M[x, y] = [m, 0, 3]
            else: M[x, y] = [0x001, 0, 3]

def neu(W, H): return [['T'] * W for _ in range(H)]
def rect(G, x0, y0, x1, y1, k):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): G[y][x] = k

# ---------------------------------------------------------------- 2. KLOSTERWEG
W, H = 44, 22
G = neu(W, H)
rect(G, 0, 9, W - 1, 11, '.')                              # Durchgang an beiden Rändern
rect(G, 6, 4, 39, 17, '.'); rect(G, 12, 2, 33, 3, '.'); rect(G, 9, 18, 31, 18, '.')
rect(G, 4, 7, 5, 13, '.'); rect(G, 40, 6, 41, 14, '.')
for x0, y0, x1, y1 in ((6, 4, 8, 5), (37, 4, 39, 5), (6, 16, 7, 17), (36, 16, 39, 17)):
    rect(G, x0, y0, x1, y1, 'T')                           # Ecken abrunden
for x0, y0, x1, y1 in ((14, 7, 15, 8), (25, 7, 26, 8), (13, 14, 15, 14), (35, 12, 36, 13), (28, 16, 29, 17)):
    rect(G, x0, y0, x1, y1, 'T')                           # Baumgruppen
for x0, y0, x1, y1 in ((9, 5, 13, 7), (23, 2, 28, 3), (22, 11, 27, 13), (10, 16, 17, 17), (25, 14, 30, 15), (33, 6, 38, 8)):
    rect(G, x0, y0, x1, y1, ',')                           # hohes Gras
WEG = [((0, 10), (8, 10)), ((8, 10), (8, 15)), ((8, 15), (20, 15)), ((20, 4), (20, 15)), ((20, 4), (31, 4)),
       ((31, 4), (31, 10)), ((31, 10), (43, 10))]
for (ax, ay), (bx, by) in WEG: rect(G, min(ax, bx), min(ay, by), max(ax, bx), max(ay, by), '=')
G[9][3] = 'S'                                              # Wegweiser
M = {}
zeichne(G, W, H, M)
for y in range(H):                                         # nur General (beide Ränder sind Kartenübergänge)
    for x in range(W): assert M[x, y][0] < 0x200
schreibe('Klosterweg', W, H, M)
print('Klosterweg', W, 'x', H)

# ---------------------------------------------------------------- 3. Tileset gTileset_Kloster
QUELLE = root + '/data/tilesets/secondary/fennhusen'
ZIEL = root + '/data/tilesets/secondary/kloster'
os.makedirs(ZIEL + '/palettes', exist_ok=True)
for i in range(16): shutil.copy(QUELLE + '/palettes/%02d.pal' % i, ZIEL + '/palettes/%02d.pal' % i)
shutil.copy(QUELLE + '/tiles.png', ZIEL + '/tiles.png')
shutil.copy(QUELLE + '/metatile_attributes.bin', ZIEL + '/metatile_attributes.bin')
def lies_pal(p): return [tuple(map(int, l.split())) for l in open(p).read().split('\n')[3:19]]
def schreib_pal(p, farben):
    open(p, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % tuple(c) for c in farben))
P12 = lies_pal(QUELLE + '/palettes/12.pal')
P12[5], P12[6], P12[7] = (176, 86, 62), (138, 60, 46), (96, 40, 34)     # Ziegeldach statt Schiefer
P12[1], P12[2], P12[3] = (214, 206, 190), (186, 178, 162), (150, 142, 128)   # heller Kalkstein
schreib_pal(ZIEL + '/palettes/12.pal', P12)
mt = bytearray(open(QUELLE + '/metatiles.bin', 'rb').read())
GRAS = {0x201: 0x002, 0x202: 0x003}
for i in range(len(mt) // 16):
    e = list(struct.unpack_from('<8H', mt, 16 * i))
    for k in range(4):
        t = e[k] & 0x3FF
        if t in GRAS: e[k] = GRAS[t] | (e[k] & 0xC00) | 2 << 12
    struct.pack_into('<8H', mt, 16 * i, *e)
open(ZIEL + '/metatiles.bin', 'wb').write(mt)

# ---------------------------------------------------------------- 4. KLOSTER STILLWASSER
W, H = 28, 22
G = neu(W, H)
rect(G, 0, 9, 10, 11, '.')                                 # Zugang vom KLOSTERWEG
rect(G, 9, 2, 25, 19, '.'); rect(G, 12, 1, 20, 1, '.')
for x0, y0, x1, y1 in ((9, 2, 10, 3), (24, 2, 25, 3), (9, 18, 10, 19), (24, 18, 25, 19)):
    rect(G, x0, y0, x1, y1, 'T')
for x0, y0, x1, y1 in ((11, 3, 13, 6), (20, 3, 23, 6), (14, 18, 19, 19)):
    rect(G, x0, y0, x1, y1, ',')                           # Klostergärten
rect(G, 0, 10, 16, 10, '='); rect(G, 16, 8, 16, 16, '='); rect(G, 10, 16, 20, 16, '=')
G[9][13] = 'S'; G[9][7] = 'S'
M = {}
zeichne(G, W, H, M)
def stamp(x, y, rows, free=()):
    for j, r in enumerate(rows):
        for i, m in enumerate(r):
            if m is not None: M[x + i, y + j] = [m, 0 if m in free else 1, 0]
KIRCHE = [[None, None, 0x36F, None, None], [None, 0x370, 0x371, 0x372, None], [None, 0x373, 0x374, 0x375, None],
          [0x376, 0x377, 0x378, 0x379, 0x37A], [0x37B, 0x37C, 0x37D, 0x37E, 0x37F], [0x380, 0x381, 0x382, 0x383, 0x384],
          [0x385, 0x386, 0x387, 0x388, 0x389], [0x38A, 0x38B, 0x38C, 0x38D, 0x38E]]
KX, KY = 14, 1
stamp(KX, KY, KIRCHE, {0x38C})
HAUS = [[0x322, 0x323, 0x323, 0x324], [0x285, 0x286, 0x286, 0x287], [0x28D, 0x29D, 0x29E, 0x28F], [0x295, 0x2A5, 0x2A6, 0x297]]
GAST, KUECHE = (9, 12), (19, 12)
stamp(*GAST, HAUS, {0x2A5}); stamp(*KUECHE, HAUS, {0x2A5})
for y in range(H):
    for x in range(8): assert M[x, y][0] < 0x200, (x, y)
schreibe('Kloster', W, H, M)
print('Kloster', W, 'x', H, '| Kirchentuer', (KX + 2, KY + 7), '| Gaestehaus', (GAST[0] + 1, GAST[1] + 3),
      '| Kueche', (KUECHE[0] + 1, KUECHE[1] + 3))
