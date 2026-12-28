# v2.5.8: Irrlichtmoor neu (Labyrinth, dunkles Moorwasser, Bohlenwege, Grasinseln).
# Erzeugt das Tileset gTileset_Irrlichtmoor (data/tilesets/secondary/irrlichtmoor = Kopie von Fennhusen,
# Paletten 10 und 11 ersetzt, eigene Metatiles ab 0x39B angehaengt) und data/layouts/Irrlichtmoor/{map,border}.bin.
# Paletten: 10 = Moorwasser (Palette 4 aus General, Blau -> dunkles Braun; die Wasseranimation aus General
# laeuft weiter), 11 = Moorland (olives Gras, Schlammrand, Bohlen, Boden von Fennhusen fuer die Uferraender).
# Fennhusen nutzt die Paletten 10 und 11 nicht.
# Uferraender und Bohlen zeichnet das Skript pro Feld aus der Nachbarschaft (weicher Schlammrand statt harter
# Kante). Die obersten und untersten 7 Zeilen nutzen nur Metatiles aus Fennhusen (0x200-0x39A), weil der
# verbundene Kartenteil mit dem Tileset von Salzhoeft bzw. Fennhusen gezeichnet wird.
# usage: gen_irrlichtmoor.py ROOT [VORSCHAU.png]
import sys, struct, os, shutil, math
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
root = sys.argv[1]
# ~ Moorwasser  = Bohlenweg  . Gras  , hohes Gras  b Grasbuckel  B Busch (fest)
# s Moorboden (Fennhusen)  r Sandweg (Fennhusen)  t Bulten auf Boden  T Wald  H Huette  S Schild
KARTE = '''
TTTTTTTTTTTTTTsrrrssTTTT
TTTTTTTTTTTTTTsrrrssTTTT
TTTTTTTTTTsstssrrrststTT
TTTTTTsssstssssrrrsstsTT
TTTTsssstssssssrrrssssTT
TTsssssstssssssrrrsstsTT
TTsssssssssssssrrrssssTT
~~~~~~~~~~~~~~~~=~~~~~~~
~~~~~~~~~~~~~~~~=~~.B.~~
~~~~~~~~~========~~..~~~
~~~~~~..~=~~~~.~~~~~~~~~
~~~~~~.,.=~~~,,,~~~~~B~~
~~~~~~..~===~~~~~~~~~~~~
~~~~~~~~~~~=~~~~~~~~~~~~
~~~~~~~~~~~=~~~~~~~~~~~~
~~~~~~~stsssssssts~~~~~~
~~~~~~ssssHHHHsss,,~~~~~
~~~~~,ssssHHHHss,,,~~~~~
~~~~~,,sssHHHHsss,,~~~~~
~~~~~~ssstHHHHsss~~~~~~~
~~~~~~sssssssssss~~~~~~~
~~~~~~~sssssssss~~~~~~~~
~~~~~~~~~~~s~~~~~~~~~~~~
~~~~~=============~~~~~~
~~~~~=~~~~~=~~~~~=~~~~~~
~~~~~=~~~~~=~~~~~=~~~~~~
~~~~~=~~~~~=~~~~~=~~~~~~
~~~~~=~~~~~=~~~~~=~~.B.~
~~~~~=~~~~~=~~~~~=~~~.~~
~~~~~=~~~~~=~~~~~=~~~~~~
~~~~~=============~~~~~~
~~~~~=~~~~~=~~~~~=~~~~~~
~~~~~=~~~~~=~~~~~=~~~.~~
~~~~~=~~~~~~~~~~~=~~.B.~
~~,..,,~~~~~~~~~~=~~~.~~
~~,B.,~~~~~========~~~~~
~~~~~~~~~~~=~~~~~~~~~~~~
~~~~~~~=========~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=~.B.~~~=~~~~~~~~
~~~~~~~=~~.~~~~=~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=========~~~~~~~~
~~,,.~~~~~~=~~~~~~~~~~~~
~,,,.===============~~~~
~,,B.~~~~~~~~~~~~~=~.,~~
~~,..~~~~~~~~~~~~~==,.~~
~~~~~~~~~~~~~=======~,,~
~~~~~~~~~~~~~=~~~~~~~~~~
~~~~~~~=========~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=~~~~~~~=~~~~~~~~
~~~~~~~=========~~~~~~~~
~~~~~~~~~~~=~~~==,,,~~~~
~~~~~~~~~~~=~~~~~,.,,~~~
~~~.B~~~~~~=~~~~~,,.,,~~
~~.,.============,,,,.~~
~~~~~~~~=~~~~~~~~,,.,~~~
~~~~~~~~=~~~~~~~~~~~~~~~
TTsstssrrrssssstssssTTTT
TTstsssrrrsssstsssstssTT
TTssstsrrrssssssssstssTT
TTTTsssrrrSsssstssssTTTT
TTTTTTsrrrsTTTTTTTTTTTTT
TTTTTTTrrrTTTTTTTTTTTTTT
TTTTTTTrrrTTTTTTTTTTTTTT
'''.strip('\n').split('\n')
H, W = len(KARTE), 24
SICHER = 7                       # oben und unten nur Fennhusen-Metatiles
assert all(len(r) == W for r in KARTE), [(i, len(r)) for i, r in enumerate(KARTE) if len(r) != W]
assert KARTE[0][15:18] == 'rrr' and KARTE[H - 1][7:10] == 'rrr'
for y in list(range(SICHER)) + list(range(H - SICHER, H)):
    assert not set(KARTE[y]) & set('~=.bB'), ('Sicherheitszone', y, KARTE[y])

LAND = set('.,bBstTHSr')
def at(x, y):
    if x < 0 or x >= W: return '~'
    return KARTE[min(max(y, 0), H - 1)][x]
def wasserartig(k): return k in '~='
def bodenart(k): return 'gras' if k in '.,bB' else 'boden'

# ---------------------------------------------------------------- Tileset kopieren
QUELLE = root + '/data/tilesets/secondary/fennhusen'
ZIEL = root + '/data/tilesets/secondary/irrlichtmoor'
os.makedirs(ZIEL + '/palettes', exist_ok=True)
for i in range(16): shutil.copy(QUELLE + '/palettes/%02d.pal' % i, ZIEL + '/palettes/%02d.pal' % i)
def lies_pal(p): return [tuple(map(int, l.split())) for l in open(p).read().split('\n')[3:19]]
def schreib_pal(p, farben):
    open(p, 'w').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in farben))
GEN = root + '/data/tilesets/primary/general'
P4 = lies_pal(GEN + '/palettes/04.pal'); P2 = lies_pal(GEN + '/palettes/02.pal')
P8 = lies_pal(QUELLE + '/palettes/08.pal')
# Palette 10: Moorwasser
def hell(c): return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
DUNKEL, LICHT = (20, 16, 10), (104, 86, 52)
P10 = list(P4)
for i in [2] + list(range(6, 15)):
    t = min(max((hell(P4[i]) - 60) / 170.0, 0), 1)
    P10[i] = tuple(int(DUNKEL[k] + t * (LICHT[k] - DUNKEL[k])) for k in range(3))
schreib_pal(ZIEL + '/palettes/10.pal', P10)
# Palette 11: Moorland
GR1, GR2, GR3, GR4 = 1, 2, 3, 4          # Gras dunkelst .. hell
MU1, MU2, MU3 = 5, 6, 7                  # Schlamm
HO1, HO2, HO3 = 8, 9, 10                 # Bohlen
BO = [11, 12, 13, 14]                    # Boden von Fennhusen (Palette 8, Index 10-13)
UMRISS = 15
P11 = [(0, 0, 0), (22, 50, 22), (42, 88, 36), (66, 118, 46), (108, 150, 64),
       (30, 22, 14), (50, 36, 24), (76, 56, 36),
       (66, 42, 24), (132, 92, 52), (176, 132, 80),
       P8[10], P8[11], P8[12], P8[13], (20, 30, 18)]
schreib_pal(ZIEL + '/palettes/11.pal', P11)

# Kacheln
alt = Image.open(QUELLE + '/tiles.png'); assert alt.mode == 'P'
gtiles = Image.open(GEN + '/tiles.png')
ALT_N = (alt.width // 8) * (alt.height // 8)
def kachel_g(i):                         # 8x8 Pixel aus General
    w = gtiles.width // 8; px = gtiles.load()
    return [[px[(i % w) * 8 + x, (i // w) * 8 + y] for x in range(8)] for y in range(8)]
def kachel_s(i):                         # 8x8 Pixel aus Fennhusen (lokaler Index)
    w = alt.width // 8; px = alt.load()
    return [[px[(i % w) * 8 + x, (i // w) * 8 + y] for x in range(8)] for y in range(8)]
neu = []; kidx = {}
def kachel(pix):                         # liefert globalen Kachelindex (512 + lokal)
    key = tuple(tuple(r) for r in pix)
    if key not in kidx:
        kidx[key] = ALT_N + len(neu); neu.append(key)
    return 512 + kidx[key]
def flip(e, h, v): return e | (0x400 if h else 0) | (0x800 if v else 0)
def meta16(pix16):                       # 16x16 Indexbild -> 4 Kachelindizes
    return [kachel([r[qx * 8:qx * 8 + 8] for r in pix16[qy * 8:qy * 8 + 8]]) for qy in range(2) for qx in range(2)]

# Grundmuster: Gras (General 0x001: Kacheln 2,3,3,2) und hohes Gras (0x00D: 16,17,32,33), umgefaerbt
def umfaerben(t, tab): return [[tab.get(c, c) for c in r] for r in t]
GRAS_TAB = {13: GR3, 14: GR2}
HOCH_TAB = {4: GR1, 12: GR4, 13: GR3, 15: GR2}
g2, g3 = umfaerben(kachel_g(2), GRAS_TAB), umfaerben(kachel_g(3), GRAS_TAB)
GRAS16 = [g2[y] + g3[y] for y in range(8)] + [g3[y] + g2[y] for y in range(8)]
h = [umfaerben(kachel_g(i), HOCH_TAB) for i in (16, 17, 32, 33)]
HOCH16 = [h[0][y] + h[1][y] for y in range(8)] + [h[2][y] + h[3][y] for y in range(8)]
s1, s2 = kachel_s(1), kachel_s(2)        # Fennhusen-Boden 0x279 = Kacheln 513,514,514,513 (Palette 8)
BODEN_TAB = {10: BO[0], 11: BO[1], 12: BO[2], 13: BO[3]}
s1, s2 = umfaerben(s1, BODEN_TAB), umfaerben(s2, BODEN_TAB)
BODEN16 = [s1[y] + s2[y] for y in range(8)] + [s2[y] + s1[y] for y in range(8)]

import random
def busch(grund):
    rnd = random.Random(7); p = [r[:] for r in grund]
    for y in range(16):
        for x in range(16):
            d = math.hypot((x - 7.5) / 7.2, (y - 8.5) / 6.6)
            if d < 1.0:
                c = GR2 if d > 0.78 else (GR3 if (x - y) > 2 and d < 0.6 else UMRISS if rnd.random() < 0.08 else GR2)
                if y < 7 and x < 9 and d < 0.7: c = GR4 if rnd.random() < 0.5 else GR3
                if d > 0.9: c = UMRISS
                p[y][x] = c
            elif 1.0 <= d < 1.15 and y > 9: p[y][x] = GR1      # Schatten
    return p
def buckel(grund):
    p = [r[:] for r in grund]
    for (x, y, c) in [(6, 9, HO3), (7, 8, HO3), (8, 7, HO2), (9, 8, HO3), (10, 9, HO2), (5, 10, GR4),
                      (11, 10, GR4), (7, 10, GR4), (9, 10, GR4), (8, 9, GR4), (6, 11, GR1), (7, 11, GR1),
                      (8, 11, GR1), (9, 11, GR1), (10, 11, GR1), (3, 4, GR4), (4, 3, HO3), (12, 4, GR4),
                      (13, 3, HO2)]:
        p[y][x] = c
    return p

# Uferlinie: Landmaske pixelweise weichzeichnen (Scheibe, Radius 5) -> runde Ecken, Schlammrand im Wasser.
import numpy as np
FEST = set('THSrt')                      # Felder, die so bleiben, wie sie sind (Fennhusen-Metatiles)
def fest(x, y): return KARTE[y][x] in FEST or y < SICHER or y >= H - SICHER
TEXTUR = {'.': GRAS16, ',': HOCH16, 'b': buckel(GRAS16), 'B': busch(GRAS16), 's': BODEN16}
L = np.zeros((H * 16, W * 16))
for y in range(H):
    for x in range(W):
        if KARTE[y][x] in LAND: L[y * 16:y * 16 + 16, x * 16:x * 16 + 16] = 1
R = 5; Lp = np.pad(L, R, mode='edge'); Lp[:, :R] = 0; Lp[:, -R:] = 0
S = np.zeros_like(L); n = 0
for dy in range(-R, R + 1):
    for dx in range(-R, R + 1):
        if dx * dx + dy * dy <= R * R + 1:
            S += Lp[R + dy:R + dy + H * 16, R + dx:R + dx + W * 16]; n += 1
S /= n
YY, XX = np.mgrid[0:H * 16, 0:W * 16]
NOISE = ((((XX % 16) * 7 + (YY % 16) * 13) % 5) - 2) * 0.03
def ufer_bild(x, y):
    """16x16 Bild der oberen Ebene fuer ein Feld (0 = Wasser sichtbar) oder None, wenn das Feld voll Land ist."""
    k = KARTE[y][x]
    if k in LAND:
        tex = TEXTUR[k]
    else:
        nb = [KARTE[y + dy][x + dx] for dx in (-1, 0, 1) for dy in (-1, 0, 1)
              if 0 <= x + dx < W and 0 <= y + dy < H and KARTE[y + dy][x + dx] in LAND]
        g = sum(1 for c in nb if c in '.,bB'); tex = GRAS16 if g * 2 > len(nb) else BODEN16
        if tex is GRAS16 and nb and all(c == ',' for c in nb if c in '.,bB'): tex = GRAS16
    p = [[0] * 16 for _ in range(16)]; voll = True
    for py in range(16):
        for qx in range(16):
            X, Y = x * 16 + qx, y * 16 + py
            v, t = S[Y, X], 0.5 + NOISE[Y, X]
            if v >= t:
                c = tex[py][qx]
                if v < t + 0.12: c = GR2 if c in (GR3, GR4) else (BO[3] if c in BO else c)
                p[py][qx] = c
            else:
                voll = False
                if v >= t - 0.12: p[py][qx] = MU3
                elif v >= t - 0.22: p[py][qx] = MU2
                elif v >= t - 0.30: p[py][qx] = MU1
    if k in LAND and voll: return None
    return p

def bohlen(x, y, p):
    nb = {k: (at(x + dx, y + dy) == '=' or at(x + dx, y + dy) in 'srt.,b') for k, (dx, dy) in
          dict(N=(0, -1), S=(0, 1), W=(-1, 0), E=(1, 0)).items()}
    senk = nb['N'] or nb['S'] or not (nb['W'] or nb['E'])
    for py in range(16):
        for qx in range(16):
            mitte = 2 <= qx <= 13 and 2 <= py <= 13
            arm_v = 2 <= qx <= 13 and ((py < 2 and nb['N']) or (py > 13 and nb['S']))
            arm_h = 2 <= py <= 13 and ((qx < 2 and nb['W']) or (qx > 13 and nb['E']))
            if not (mitte or arm_v or arm_h): continue
            vertikal = arm_v or (mitte and senk)          # Planken quer zur Laufrichtung
            if vertikal: rand = qx in (2, 13) and not arm_h; b = py % 4
            else: rand = py in (2, 13) and not arm_v; b = qx % 4
            c = HO1 if (rand or b == 0) else (HO3 if b == 1 else HO2)
            if not rand and b == 2 and (qx * 3 + py * 5) % 11 == 0: c = HO1        # Astloch
            p[py][qx] = c
    return p

MT_NEU = []; ATTR_NEU = []; mt_idx = {}
ALT_MT = open(QUELLE + '/metatiles.bin', 'rb').read(); ALT_AT = open(QUELLE + '/metatile_attributes.bin', 'rb').read()
ALT_M = len(ALT_MT) // 16; assert ALT_M == 411, ALT_M
WASSER_UNTEN = [0xA1C6, 0xA1C7, 0xA1C7, 0xA1C6]          # Kacheln 454/455 aus General mit Palette 10
def metatile(unten, oben, attr):
    key = (tuple(unten), tuple(oben), attr)
    if key not in mt_idx:
        mt_idx[key] = 0x200 + ALT_M + len(MT_NEU); MT_NEU.append(list(unten) + list(oben)); ATTR_NEU.append(attr)
    return mt_idx[key]
def pal11(ts): return [t | 0xB000 for t in ts]
LEER = [0, 0, 0, 0]
MOORWASSER = metatile(WASSER_UNTEN, LEER, 0x1015)
GRAS = metatile(pal11(meta16(GRAS16)), LEER, 0x0000)
HOCHGRAS = metatile(pal11(meta16(HOCH16)), LEER, 0x0002)
BUSCH = metatile(pal11(meta16(busch(GRAS16))), LEER, 0x0000)
BUCKEL = metatile(pal11(meta16(buckel(GRAS16))), LEER, 0x0000)

M = {}
def put(x, y, m, c=1, z=3): M[x, y] = [m, c, z]
for y in range(H):
    for x in range(W):
        k = KARTE[y][x]
        if k in '~=':
            oben = ufer_bild(x, y) if k == '~' else None      # Bohlen ohne Uferrand (spart Metatiles)
            oben = oben or [[0] * 16 for _ in range(16)]
            if k == '=': oben = bohlen(x, y, oben)
            if any(any(r) for r in oben):
                m = metatile(WASSER_UNTEN, pal11(meta16(oben)), 0x1000 if k == '=' else 0x1015)
            else: m = MOORWASSER
            put(x, y, m, 0 if k == '=' else 1, 3)     # Wasser mit Kollision, Hoehe 3 (Lichter ansprechbar)
        elif not fest(x, y) and ufer_bild(x, y) is not None:     # Land am Ufer mit runden Ecken
            attr = {',': 0x1002}.get(k, 0x1000)
            put(x, y, metatile(WASSER_UNTEN, pal11(meta16(ufer_bild(x, y))), attr), 1 if k == 'B' else 0)
        elif k == 'T':
            put(x, y, baeume.zweibreit(x, y, lambda a, b: 0 <= a < W and (b < 0 or b >= H or at(a, b) == 'T')))
        elif k == '.': put(x, y, GRAS, 0)
        elif k == ',': put(x, y, HOCHGRAS if SICHER <= y < H - SICHER else 0x00D, 0)
        elif k == 'b': put(x, y, BUCKEL, 0)
        elif k == 'B': put(x, y, BUSCH, 1)
        elif k == 't': put(x, y, 0x29F, 0)
        elif k == 'S': put(x, y, 0x003)
        elif k == 'r': put(x, y, 0x2F1, 0)
        else: put(x, y, 0x279, 0)                       # s, H (Grund unter der Huette)
HUETTE = (10, 16)
HAUS = [[0x322, 0x323, 0x323, 0x324], [0x285, 0x286, 0x286, 0x287], [0x28D, 0x29D, 0x29E, 0x28F], [0x295, 0x2A5, 0x2A6, 0x297]]
for j, r in enumerate(HAUS):
    for i, m in enumerate(r): put(HUETTE[0] + i, HUETTE[1] + j, m, 1, 0)
TUER = (HUETTE[0] + 1, HUETTE[1] + 3)
for y in list(range(SICHER)) + list(range(H - SICHER, H)):
    for x in range(W): assert M[x, y][0] < 0x200 + ALT_M, ('neues Metatile am Kartenrand', x, y)

# schreiben
n_neu = len(neu); n_ges = ALT_N + n_neu
zeilen = (n_ges + 15) // 16
img = Image.new('P', (128, zeilen * 8)); img.putpalette(alt.getpalette())
img.paste(alt, (0, 0)); px = img.load()
for j, t in enumerate(neu):
    i = ALT_N + j
    for yy in range(8):
        for xx in range(8): px[(i % 16) * 8 + xx, (i // 16) * 8 + yy] = t[yy][xx]
img.save(ZIEL + '/tiles.png')
assert n_ges <= 512, n_ges
if ALT_M + len(MT_NEU) > 512:
    from collections import Counter; print(Counter(KARTE[y][x] for (x, y), v in M.items() if v[0] >= 0x200 + ALT_M and v[0] == min(xx[0] for (a, b), xx in M.items() if xx[0] == v[0]) and (x, y) == min(((a, b) for (a, b), xx in M.items() if xx[0] == v[0]), key=lambda q: (q[1], q[0]))))
    raise SystemExit(ALT_M + len(MT_NEU))
open(ZIEL + '/metatiles.bin', 'wb').write(ALT_MT + b''.join(struct.pack('<8H', *m) for m in MT_NEU))
open(ZIEL + '/metatile_attributes.bin', 'wb').write(ALT_AT + b''.join(struct.pack('<H', a) for a in ATTR_NEU))
d = root + '/data/layouts/Irrlichtmoor'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[MOORWASSER | 0x400 | 0x1000] * 4))
print('Irrlichtmoor', W, 'x', H, 'Kacheln', n_ges, '(-num_tiles', n_ges, ') Metatiles neu', len(MT_NEU), 'Huettentuer', TUER)
