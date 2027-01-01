# Erzeugt Tileset "fennhusen" (Auswahl aus fallarbor plus selbst gezeichnete Moorkapelle mit Turm)
# und data/layouts/Fennhusen/{map,border}.bin. Metatile-Nummern bleiben wie in Fallarbor, damit die
# Tuer-Animationen (src/field_door.c) passen; die Kapelle haengt hinten an, dazu eine zweite Fassung
# der Laternenkacheln mit brennendem Licht (fuer v1.7, per setmetatile).
# Die untersten 8 Zeilen bestehen nur aus Metatiles aus General (Kartenuebergang zum Deichweg).
# usage: gen_fennhusen.py ROOT
import sys, struct, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
from PIL import Image
root = sys.argv[1]
SRC = root + '/data/tilesets/secondary/fallarbor'
OUT = root + '/data/tilesets/secondary/fennhusen'

# ~ Meer  . Moorboden  , Bulten  f Kraut  = Weg  T Wald  S Schild   (Gebaeude werden aufgestempelt)
KARTE = '''
TTTTTTT===TTTTT.....TTTT
TTTTTTT===TTTTT.....TTTT
TT.....===,....,....,.TT
TT.....===..........,.TT
TT,....===............TT
TT.....===............TT
TT.....===..........,.TT
TT.....===............TT
TT=====================T
TT=====================T
TT.....===.............T
TT.....===...,.........T
TT.....===...........,TT
TT.....===............TT
TT.,...===............TT
TT.....===............TT
TT======================
TT======================
TT...,.===.,..,...,..,TT
TTTT...===...ff.,..,TTTT
TTTTTTT===TTTTTTTTTTTTTT
TTTTTTT===TTTTTTTTTTTTTT
.......===..TTTTTTTTTTTT
.......===..TTTTTTTTTTTT
.......===..TTTTTTTTTTTT
~~~~~..===..TTTTTTTTTTTT
~~~~~..===..TTTTTTTTTTTT
~~~~~..===..TTTTTTTTTTTT
~~~~~..===..TTTTTTTTTTTT
~~~~~..===..TTTTTTTTTTTT
'''.strip('\n').split('\n')
H, W = len(KARTE), len(KARTE[0])
assert all(len(r) == W for r in KARTE), [len(r) for r in KARTE]
GEN = H - 8                                            # ab dieser Zeile nur General
def at(x, y):
    if y >= H: return '=' if 7 <= x <= 9 else KARTE[H - 1][min(max(x, 0), W - 1)]
    return KARTE[max(y, 0)][min(max(x, 0), W - 1)]
M = {}
def put(x, y, m, c=1, z=3): M[x, y] = [m, c, z]

# ---------------------------------------------------------------- Dorf (Fallarbor-Metatiles)
for y in range(GEN):
    for x in range(W):
        k = KARTE[y][x]
        if k == 'T':
            m = baeume.zweibreit(x, y, lambda a, b: 0 <= a < W and b < GEN and at(a, b) == 'T')   # v2.4.2
            put(x, y, m, 1, 3)
        elif k == ',': put(x, y, 0x29F, 0)
        elif k == 'f': put(x, y, 0x2A7, 0)
        elif k == 'S': put(x, y, 0x003)
        elif k == '=':
            p = lambda c: c == '='
            N, S, L, R = not p(at(x, y - 1)), not p(at(x, y + 1)), not p(at(x - 1, y)), not p(at(x + 1, y))
            if y == 0: N = False
            if y == GEN - 1: S = False
            m = 0x2E8 if N and L else 0x2EA if N and R else 0x2E9 if N else 0x2F8 if S and L else 0x2FA if S and R else 0x2F9 if S \
                else 0x2F0 if L else 0x2F2 if R else 0x2F1
            put(x, y, m, 0)
        else: put(x, y, 0x279, 0)

# ---------------------------------------------------------------- Suedrand (General, wie oben am Deichweg)
wasser = lambda x, y: at(x, y) == '~'
EW = (0x17A, 0x17C, 0x182, 0x079, 0x184, 0x172, 0x173, 0x174)   # Kante zum Wasser: L R UL U UR OL O OR
for y in range(GEN, H):
    for x in range(W):
        k = KARTE[y][x]
        if k == '~': put(x, y, 0x170, 1, 1); continue
        n, s, w, e = wasser(x, y - 1), wasser(x, y + 1), x > 0 and wasser(x - 1, y), wasser(x + 1, y)
        if n or s or w or e:
            m = (EW[2] if w else EW[4] if e else EW[3]) if s else (EW[5] if w else EW[7] if e else EW[6]) if n else (EW[0] if w else EW[1])
            put(x, y, m, 1, 3); continue
        if x > 0 and wasser(x - 1, y + 1): put(x, y, 0x089); continue
        if wasser(x + 1, y + 1): put(x, y, 0x074); continue
        if k == 'T': put(x, y, baeume.general(x, y, y > GEN and at(x, y - 1) == 'T', at(x, y + 1) == 'T'))   # v2.4.2
        elif k == '=':
            L, R = at(x - 1, y) != '=', at(x + 1, y) != '='
            put(x, y, 0x120 if L else 0x122 if R else 0x121, 0)
        else: put(x, y, 0x001, 0)

# ---------------------------------------------------------------- Gebaeude
def stamp(x, y, rows, free=()):
    for j, r in enumerate(rows):
        for i, m in enumerate(r):
            if m is not None: put(x + i, y + j, m, 0 if m in free else 1, 0)
r4 = lambda a: list(range(a, a + 4))
CENTER, LADEN = (2, 4), (2, 12)
stamp(*CENTER, [r4(0x2A0), r4(0x050), r4(0x058), [0x2A9, 0x061, 0x062, 0x2AA]], {0x061})              # Pokemon-Center
stamp(*LADEN, [[0x2BB, 0x2A8, 0x2A8, 0x2BC], r4(0x030), r4(0x038), [0x2A9, 0x041, 0x042, 0x2AB]], {0x041})  # Laden
HAUS = [[0x322, 0x323, 0x323, 0x324], [0x285, 0x286, 0x286, 0x287], [0x28D, 0x29D, 0x29E, 0x28F], [0x295, 0x2A5, 0x2A6, 0x297]]
HAEUSER = [(13, 12), (18, 12)]                         # Hannes Haus (verschlossen), HINNERKs Apotheke (v2.3.8)
stamp(*HAEUSER[0], HAUS)
stamp(*HAEUSER[1], HAUS, {0x2A5})                      # Tuer (19,15) begehbar, ON_LOAD sperrt sie vor der Quest
put(6, 19, 0x003); put(10, 7, 0x003)
# v2.5.21: Eingangshaus der MOOR-SAFARI am Waldrand unten rechts (16-19, 18-21), Tuer (17,21), Schild (15,18);
# Zugang ueber einen Weg in Zeile 22 (x 12-19, General-Gras, darunter Kronen). In map.bin direkt eingesetzt.                   # Schilder: Ortsschild, Kapelle

# ---------------------------------------------------------------- Moorkapelle 80x128 (5x8 Metatiles)
PAL = [(115,197,164), (38,34,44), (176,168,152), (138,130,118), (98,92,86), (102,108,124), (74,78,94),
       (50,52,66), (118,78,52), (78,50,38), (22,26,38), (62,62,70), (255,246,184), (250,204,100),
       (222,142,62), (92,110,70)]
K, S1, S2, S3, R1, R2, R3, H1, H2, DK, FE, G1, G2, G3, MO = range(1, 16)
LW, LH, CX = 80, 128, 39.5
def zeichne(brennt):
    px = [[0] * LW for _ in range(LH)]
    def box(x0, y0, x1, y1, f):
        for y in range(max(y0, 0), min(y1, LH - 1) + 1):
            for x in range(max(x0, 0), min(x1, LW - 1) + 1):
                v = f(x, y)
                if v is not None: px[y][x] = v
    stein = lambda x, y: (S3 if (y % 6 == 5) or ((x + (y // 6 % 2) * 4) % 8 == 0) else
                          MO if (x * 7 + y * 13) % 41 == 0 else S1 if (x * 3 + y) % 11 == 0 else S2)
    # Dach des Kirchenschiffs (Schiefer, Reihen), 0..79 x 54..89
    box(1, 54, 78, 89, lambda x, y: K if x in (1, 78) or y == 54 else
        (R3 if y % 5 == 4 else R1 if (x + (y // 5) * 3) % 9 == 0 else R2))
    box(0, 88, 79, 90, lambda x, y: K if y in (88, 90) else S3)          # Traufe
    # Vorderwand 0..79 x 91..127
    box(0, 91, 79, 127, lambda x, y: K if x in (0, 79) or y == 127 else S3 if y == 91 else stein(x, y))
    def fenster(cx, y0, y1, hw):                                          # Rundbogenfenster
        for y in range(y0, y1 + 1):
            for x in range(int(cx - hw - 1), int(cx + hw + 2)):
                d = abs(x - cx); bog = y < y0 + hw and math.hypot(x - cx, y - (y0 + hw)) > hw
                if bog and math.hypot(x - cx, y - (y0 + hw)) <= hw + 1: px[y][x] = K
                elif not bog and d <= hw + 1:
                    px[y][x] = K if d > hw or y == y1 else (G2 if brennt and y > y0 + 2 else FE) if d < hw - .5 else K
    fenster(14, 98, 116, 4); fenster(65, 98, 116, 4)
    # Tuer mit Bogen 30..49 x 100..127
    for y in range(100, 127):
        for x in range(29, 51):
            d = abs(x - CX); bog = y < 110 and math.hypot(x - CX, y - 110) > 10
            if bog: continue
            px[y][x] = K if d > 9 else H2 if int(d) in (0, 5) or y == 101 else H1
    box(32, 114, 33, 115, lambda x, y: G3)                                 # Riegel
    # Turm 26..53, oben Spitze
    TL, TR = 27, 52
    box(TL, 30, TR, 97, lambda x, y: K if x in (TL, TR) else stein(x, y))
    box(TL - 2, 58, TR + 2, 61, lambda x, y: K if y in (58, 61) or x in (TL - 2, TR + 2) else S3)      # Gesims
    box(TL - 2, 28, TR + 2, 31, lambda x, y: K if y in (28, 31) or x in (TL - 2, TR + 2) else S3)
    fenster(CX, 66, 82, 2.5)                                               # Schlitzfenster im Turm
    # Laternenraum 33..46 x 36..55
    for y in range(35, 56):
        for x in range(31, 49):
            d = abs(x - CX)
            if d > 8.5: continue
            rahmen = d > 7 or y in (35, 55) or int(d) == 3 and y < 55 or y == 45
            if rahmen: px[y][x] = G1 if not (d > 7.8 or y in (35, 55)) else K
            elif brennt: px[y][x] = G1 if (y == 50 and d < 3) else (G1 if d < 1.5 else G2 if d < 4 else G3) if y < 48 else G3
            else: px[y][x] = FE if (x + y) % 7 else DK
    if not brennt: box(37, 47, 42, 53, lambda x, y: K if y in (47, 53) or x in (37, 42) else G1)       # kalte Laterne
    # Spitze 0..27
    for y in range(0, 29):
        hw = 1 + (y / 28) ** 1.1 * 14.5
        for x in range(LW):
            t = (x - CX) / hw
            if abs(t) <= 1: px[y][x] = K if abs(x - CX) > hw - 1.2 or y == 28 else R3 if t < -.3 else R1 if t > .45 else R2
    box(39, 0, 40, 3, lambda x, y: G1 if y else K)                         # Wetterfahne
    return px
BILD = {False: zeichne(False), True: zeichne(True)}

# ---------------------------------------------------------------- Tileset zusammenstellen
mts = [list(t) for t in struct.iter_unpack('<8H', open(SRC + '/metatiles.bin', 'rb').read())]
att = list(struct.unpack('<%dH' % len(mts), open(SRC + '/metatile_attributes.bin', 'rb').read()))
used = {m for m, _, _ in M.values() if m >= 512}
img = Image.open(SRC + '/tiles.png'); cols = img.width // 8
def src(i): return tuple(img.crop((i % cols * 8, i // cols * 8, i % cols * 8 + 8, i // cols * 8 + 8)).getdata())
tiles = [(0,) * 64]; nr = {}
def flip(t, h, v): return tuple(t[(7 - y if v else y) * 8 + (7 - x if h else x)] for y in range(8) for x in range(8))
def tile(t):                                           # Kachel einsortieren, Spiegelungen wiederverwenden
    for h in (0, 1):
        for v in (0, 1):
            f = flip(t, h, v)
            if f in nr: return nr[f] | h << 10 | v << 11
    nr[t] = 512 + len(tiles); tiles.append(t); return nr[t]
nr[tiles[0]] = 512
leer = [0] * 8
for i in range(len(mts)):
    if i + 512 not in used: mts[i] = leer; att[i] = 0; continue
    for j, v in enumerate(mts[i]):
        if v & 0x3FF >= 512:
            t = tile(src((v & 0x3FF) - 512)); mts[i][j] = t ^ (v & 0xC00) | v & 0xF000
GRUND = mts[0x279 - 512][:4]                           # Moorboden als untere Ebene
# v2.3.8: verschlossene Tuer der APOTHEKE = Kopie der Haustuer 0x2A5 ohne Tuer-Verhalten im freien Platz 0x2FE
# (ON_LOAD setzt sie vor der Quest per setmetatile; eine animierte Tuer oeffnet sich trotz Kollision)
assert not any(mts[0x2FE - 512]); mts[0x2FE - 512] = list(mts[0x2A5 - 512]); att[0x2FE - 512] = 0
TX, TY = 15, 0
LATERNE = {}                                           # (mx,my) -> Metatile der brennenden Fassung
def kachel(px, mx, my):
    ids = []
    for ty in (0, 8):
        for tx in (0, 8):
            t = tuple(px[my * 16 + ty + y][mx * 16 + tx + x] for y in range(8) for x in range(8))
            ids.append(tile(t) | 12 << 12 if any(t) else 0)
    return ids
for my in range(8):
    for mx in range(5):
        ids = kachel(BILD[False], mx, my)
        if not any(ids): continue
        tuer = (mx, my) == (2, 7)                      # Kapellentuer: seit v1.7 begehbar (MB_NON_ANIMATED_DOOR);
        M[TX + mx, TY + my] = [512 + len(mts), 0 if tuer else 1, 0]   # verriegelt per setmetatile im Skript
        mts.append(GRUND + ids); att.append(0x1060 if tuer else 0x1000)
for my in range(8):
    for mx in range(5):
        a, b = kachel(BILD[False], mx, my), kachel(BILD[True], mx, my)
        if a != b:
            LATERNE[TX + mx, TY + my] = 512 + len(mts); mts.append(GRUND + b); att.append(0x1000)
print('Kapellentuer', (TX + 2, TY + 7), 'Metatile', hex(M[TX + 2, TY + 7][0]))
print('Moorlaterne brennt (setmetatile x, y, Metatile):', ', '.join('%d,%d,0x%X' % (x, y, m) for (x, y), m in sorted(LATERNE.items())))
assert len(tiles) <= 512 and len(mts) <= 512, (len(tiles), len(mts))

# ---------------------------------------------------------------- Dateien schreiben
os.makedirs(OUT + '/palettes', exist_ok=True)
def writepal(p, cs): open(p, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in cs))
for i in range(16):
    writepal(OUT + '/palettes/%02d.pal' % i, PAL if i == 12 else [tuple(map(int, l.split())) for l in open(SRC + '/palettes/%02d.pal' % i).read().split('\n')[3:19]])
t = Image.new('P', (128, (len(tiles) + 15) // 16 * 8)); t.putpalette(img.getpalette())
for i, d in enumerate(tiles):
    s = Image.new('P', (8, 8)); s.putdata(d); t.paste(s, (i % 16 * 8, i // 16 * 8))
t.save(OUT + '/tiles.png', bits=4)
open(OUT + '/metatiles.bin', 'wb').write(b''.join(struct.pack('<8H', *m) for m in mts))
open(OUT + '/metatile_attributes.bin', 'wb').write(struct.pack('<%dH' % len(att), *att))
d = root + '/data/layouts/Fennhusen'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x0C6 | 0x400 | 0x3000] * 4))
print('Kacheln', len(tiles), 'Metatiles', len(mts), 'Karte', W, H)
