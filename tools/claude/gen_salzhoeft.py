# Erzeugt Tileset "salzhoeft" und data/layouts/Salzhoeft/{map,border}.bin (v1.8; seit v2.2 oben Weg x 21-22 zur Windheide).
# Das Tileset ist eine Kopie von gTileset_Fennhusen (gleiche Kacheln und Metatile-Nummern, darum passt der
# Kartenuebergang zum Irrlichtmoor ohne General-Beschraenkung), Palette 12 ersetzt (die Moorkapelle kommt hier
# nicht vor). Angehaengt: selbst gezeichnetes Gradierwerk mit Siedefeuer (aus und brennend), Siedehaus,
# Lagerhaus, Kisten und Salzsaecke. Vorher muss gen_fennhusen.py gelaufen sein (es liest dessen Ausgabe).
# usage: gen_salzhoeft.py ROOT
import sys, struct, os, shutil, math
from PIL import Image
root = sys.argv[1]
SRC = root + '/data/tilesets/secondary/fennhusen'
OUT = root + '/data/tilesets/secondary/salzhoeft'

# T Wald  . Boden  , hohes Gras  = Weg  ~ Moorwasser  K Kiste  s Salzsack  S Schild  (Gebaeude werden aufgestempelt)
KARTE = '''
TTTTTTTTTTTTTTTTTTTTT==T
TTTTTTTTTTTTTTTTTTTTT==T
TT...................==T
TT...................==T
TT...................==T
TT...................==T
TT...................==T
TT.KsK...........sKs.==T
TT=====================T
TT.......==...........TT
TT.......==...........TT
TT.......==...........TT
TT.......==..........STT
TT.......==...........TT
TT====================TT
TT.......==...........TT
TT.......==...........TT
TT.......==...........TT
TT.......==...........TT
TT====================TT
TT,,,,,,,,,,,,.===,,,,TT
TT,,,,,,,,,,,S.===,,,,TT
TTT,,,,,,,,,,,.===,,,TTT
TTTTTTTTTTTTTT.===.TTTTT
TTTTTTTTTTTTTT.===.TTTTT
~~~~~~~~~~~~~~.===.~~~~~
~~~~~~~~~~~~~~~===~~~~~~
~~~~~~~~~~~~~~~===~~~~~~
~~~~~~~~~~~~~~~===~~~~~~
~~~~~~~~~~~~~~~===~~~~~~
~~~~~~~~~~~~~~~===~~~~~~
~~~~~~~~~~~~~~~===~~~~~~
'''.strip('\n').split('\n')
H, W = len(KARTE), len(KARTE[0])
assert all(len(r) == W for r in KARTE), [(i, len(r)) for i, r in enumerate(KARTE) if len(r) != W]
GRADIERWERK, LAGERHAUS, SIEDEHAUS, CENTER, LADEN = (3, 2), (3, 10), (15, 9), (3, 15), (12, 15)
def at(x, y):
    if y >= H: return KARTE[H - 1][min(max(x, 0), W - 1)]
    return KARTE[max(y, 0)][min(max(x, 0), W - 1)]
M = {}
def put(x, y, m, c=1, z=3): M[x, y] = [m, c, z]
for y in range(H):
    for x in range(W):
        k = KARTE[y][x]
        if k == 'T':
            o, u = at(x, y - 1) == 'T' and y > 0, at(x, y + 1) == 'T'
            l = (x % 2 == 0)
            m = (0x26B if l else 0x26C) if o and u else (0x206 if l else 0x207) if u else (0x273 if l else 0x274)
            if y == 0 and not u: m = 0x273 if l else 0x274
            put(x, y, m, 1, 3)
        elif k == '~': put(x, y, 0x170, 1, 3)               # Moorwasser wie im Irrlichtmoor
        elif k == ',': put(x, y, 0x00D, 0)                  # hohes Gras (General)
        elif k == 'S': put(x, y, 0x003)
        elif k == '=':
            if y >= 25: put(x, y, 0x2F1, 0); continue       # Bohlenweg wie im Moor (Kartenuebergang)
            p = lambda c: c == '='
            N, S, L, R = not p(at(x, y - 1)), not p(at(x, y + 1)), not p(at(x - 1, y)), not p(at(x + 1, y))
            if y == 0: N = False
            m = 0x2E8 if N and L else 0x2EA if N and R else 0x2E9 if N else 0x2F8 if S and L else 0x2FA if S and R else 0x2F9 if S \
                else 0x2F0 if L else 0x2F2 if R else 0x2F1
            put(x, y, m, 0)
        else: put(x, y, 0x279, 0)
r4 = lambda a: list(range(a, a + 4))
def stamp(x, y, rows, free=()):
    for j, r in enumerate(rows):
        for i, m in enumerate(r):
            if m is not None: put(x + i, y + j, m, 0 if m in free else 1, 0)
stamp(*CENTER, [r4(0x2A0), r4(0x050), r4(0x058), [0x2A9, 0x061, 0x062, 0x2AA]], {0x061})
stamp(*LADEN, [[0x2BB, 0x2A8, 0x2A8, 0x2BC], r4(0x030), r4(0x038), [0x2A9, 0x041, 0x042, 0x2AB]], {0x041})

# ---------------------------------------------------------------- Palette 12 und Zeichnungen
PAL = [(115,197,164), (34,30,36), (196,150,96), (150,104,64), (100,68,44), (52,58,46), (88,96,70), (236,236,228),
       (184,188,190), (168,82,60), (116,54,44), (104,108,122), (70,72,88), (44,44,58), (255,226,120), (230,118,46)]
K, WL, WM, WD, BD, BM, SW, SG, ZR, ZD, DA, DD, FE, FG, FO = range(1, 16)
def h(*a):                                            # fester Pseudo-Zufall (gut gemischt)
    v = 0x9E3779B9
    for x in a:
        v ^= (x + 0x7F4A7C15 + (v << 6) + (v >> 2)) & 0xFFFFFFFF
        v = (v * 0x85EBCA6B) & 0xFFFFFFFF; v ^= v >> 13; v = (v * 0xC2B2AE35) & 0xFFFFFFFF; v ^= v >> 16
    return v % 1000
def leinwand(w, hh): return [[0] * w for _ in range(hh)]

def gradierwerk(brennt):                              # 18 x 5 Metatiles
    w, hh = 288, 80; px = leinwand(w, hh)
    for y in range(hh):
        for x in range(w):
            xp = x % 32
            if y < 8: continue
            if y < 14:                                 # Laufsteg oben
                px[y][x] = K if y in (8, 13) else WD if (x // 12) % 2 and y == 10 else WL if y < 11 else WM
                continue
            if y >= 72:                                # Solebecken
                px[y][x] = K if y in (72, 79) else SW if y == 73 else SG if y == 74 else WM if y < 78 else WD
                continue
            if xp < 4 or x < 6 or x >= w - 6:          # Pfosten
                px[y][x] = K if xp in (0, 3) and 6 <= x < w - 6 or x in (0, 5, w - 6, w - 1) else WM if xp == 1 or x in (1, 2, w - 5, w - 4) else WD
                continue
            if y in (40, 41):                          # Querriegel
                px[y][x] = K if y == 41 else WM; continue
            r = h(xp, y); klumpen = h(xp // 3, y // 3)  # Schwarzdorn in Buescheln, Salz rinnt in Faeden herab
            faden = h(xp, 99) < 160 and h(xp, y // 6) < 650
            salz = faden or r < (y - 30) * 6
            px[y][x] = (SW if r % 3 else SG) if salz else BM if (klumpen < 380 and r < 700) or r < 150 else BD
    for x in range(2, w - 2, 16):                      # Gelaender auf dem Steg
        for y in range(3, 8): px[y][x] = K
    for x in range(2, w - 2):
        px[3][x] = WD if px[3][x] == 0 else px[3][x]
    cx = w // 2                                        # Feuerkorb in der Mitte, x 136..151, auf einem Pfahl
    for y in range(0, 8):
        for x in range(cx - 8, cx + 8):
            d = abs(x - cx + .5)
            if y < 6 and d < 7.5 - y * .5:
                rand = d > 6.5 - y * .5 or y in (0, 5)
                if rand or (x - cx) % 3 == 0 and y > 0: px[y][x] = K
                elif brennt: px[y][x] = FG if y < 3 and d < 4 or d < 2 else FO
                else: px[y][x] = DD if (x + y) % 2 else DA
            elif y >= 6 and d < 1.5: px[y][x] = K
    return px
    return px

def siedehaus():                                      # 5 x 5 Metatiles, Tuer in Spalte 2
    w, hh = 80, 80; px = leinwand(w, hh)
    for y in range(0, 42):                             # Dach
        rand = int(max(0, 10 - y) * 0.6)
        for x in range(rand, w - rand):
            px[y][x] = K if x in (rand, w - rand - 1) or y == 0 or y == 41 else DD if y % 6 == 5 else DA if (x + (y // 6) * 5) % 10 else DD
    for y in range(0, 30):                             # Schornstein
        for x in range(54, 66):
            px[y][x] = K if x in (54, 65) or y in (0, 3) else ZD if y % 4 == 3 or (x + (y // 4) * 3) % 6 == 0 else ZR
    for y in range(42, 80):                            # Ziegelwand
        for x in range(w):
            if x in (0, w - 1) or y == 79: px[y][x] = K; continue
            px[y][x] = ZD if y % 5 == 4 or (x + (y // 5 % 2) * 4) % 8 == 0 else ZR
    for fx in (8, 60):                                 # Fenster mit schwachem Glimmen
        for y in range(50, 64):
            for x in range(fx, fx + 12):
                px[y][x] = K if x in (fx, fx + 11) or y in (50, 63) or x == fx + 6 or y == 56 else FO if y > 59 and (x + y) % 3 == 0 else FE
    for y in range(50, 80):                            # Tuer
        for x in range(32, 48):
            px[y][x] = K if x in (32, 47) or y == 50 else WD if (x - 32) % 5 == 0 or y in (58, 70) else WM
    px[65][44] = px[65][45] = SG
    return px

def lagerhaus():                                      # 5 x 4 Metatiles, Tor in Spalte 2
    w, hh = 80, 64; px = leinwand(w, hh)
    for y in range(0, 26):                             # Teerdach
        rand = int(max(0, 8 - y) * 0.8)
        for x in range(rand, w - rand):
            px[y][x] = K if x in (rand, w - rand - 1) or y in (0, 25) else DD if (x // 8) % 2 == (y // 13) % 2 and y % 13 else FE if y % 13 == 0 else DD
    for y in range(26, 64):                            # Bretterwand
        for x in range(w):
            if x in (0, w - 1) or y in (26, 63): px[y][x] = K; continue
            px[y][x] = WD if x % 5 == 0 else WM if (x // 5) % 2 else WL
    for y in range(32, 64):                            # grosses Tor (Spalten 1-3), begehbar nur Spalte 2
        for x in range(18, 62):
            if x in (18, 61) or y == 32: px[y][x] = K; continue
            d = abs((x - 18) - (y - 32) * 1.4)          # Diagonalstrebe
            px[y][x] = WD if d < 1.5 or (x - 18) % 6 == 0 else WM
    for y in range(33, 64): px[y][39] = px[y][40] = K   # Torfuge
    for y in range(29, 31):                            # Schild ohne Namen
        for x in range(30, 50): px[y][x] = SG if y == 29 else SW
    return px

def kiste():
    px = leinwand(16, 16)
    for y in range(2, 16):
        for x in range(1, 15):
            px[y][x] = K if x in (1, 14) or y in (2, 15) else WD if y in (3, 14) or x in (2, 13) or abs(x - y) < 1 or abs(x - (17 - y)) < 1 else WL
    return px
def salzsack():
    px = leinwand(16, 16)
    for y in range(1, 16):
        for x in range(16):
            d = abs(x - 7.5) / (5 + min(y, 10) * .25 if y > 3 else 2.5)
            if d <= 1: px[y][x] = K if d > .85 or y in (1, 15) else SG if x > 9 or y > 12 else SW
    for x in range(6, 10): px[3][x] = WD
    return px

# ---------------------------------------------------------------- Tileset zusammenstellen
mts = [list(t) for t in struct.iter_unpack('<8H', open(SRC + '/metatiles.bin', 'rb').read())]
att = list(struct.unpack('<%dH' % len(mts), open(SRC + '/metatile_attributes.bin', 'rb').read()))
img = Image.open(SRC + '/tiles.png'); cols = img.width // 8
tiles = [tuple(img.crop((i % cols * 8, i // cols * 8, i % cols * 8 + 8, i // cols * 8 + 8)).get_flattened_data()) for i in range(cols * (img.height // 8))]
while len(tiles) > 1 and not any(tiles[-1]): tiles.pop()
ALT = len(tiles); nr = {}
def flip(t, fh, fv): return tuple(t[(7 - y if fv else y) * 8 + (7 - x if fh else x)] for y in range(8) for x in range(8))
def tile(t):                                           # nur neue Kacheln einsortieren (Fennhusen bleibt unveraendert)
    for fh in (0, 1):
        for fv in (0, 1):
            f = flip(t, fh, fv)
            if f in nr: return nr[f] | fh << 10 | fv << 11
    nr[t] = 512 + len(tiles); tiles.append(t); return nr[t]
GRUND = mts[0x279 - 512][:4]
neu = {}                                               # Inhalt -> Metatile (doppelte Kacheln zusammenlegen)
def metatile(px, mx, my, attr=0x1000):
    ids = []
    for ty in (0, 8):
        for tx in (0, 8):
            t = tuple(px[my * 16 + ty + y][mx * 16 + tx + x] for y in range(8) for x in range(8))
            ids.append(tile(t) | 12 << 12 if any(t) else 0)
    key = (tuple(ids), attr)
    if key not in neu:
        neu[key] = 512 + len(mts); mts.append(GRUND + ids); att.append(attr)
    return neu[key]
def bau(px, x0, y0, tuer=None, tuerattr=0x1060):
    for my in range(len(px) // 16):
        for mx in range(len(px[0]) // 16):
            t = (mx, my) == tuer
            m = metatile(px, mx, my, tuerattr if t else 0x1000)
            if x0 is not None: put(x0 + mx, y0 + my, m, 1, 0)
    return x0 + tuer[0] if tuer else None, y0 + tuer[1] if tuer else None
GW_AUS = gradierwerk(False); GW_AN = gradierwerk(True)
bau(GW_AUS, *GRADIERWERK)
FEUER = {}
for mx in range(18):
    for my in range(5):
        a = metatile(GW_AUS, mx, my); b = metatile(GW_AN, mx, my)
        if a != b: FEUER[GRADIERWERK[0] + mx, GRADIERWERK[1] + my] = b
lx, ly = bau(lagerhaus(), *LAGERHAUS, tuer=(2, 3))
sx, sy = bau(siedehaus(), *SIEDEHAUS, tuer=(2, 4))
M[lx, ly][1] = 0                                       # Lagertor begehbar (bis Stand 26 per setmetatile gesperrt)
M[sx, sy][1] = 0                                       # Siedehaustür begehbar (v1.9, bis Stand 28 per setmetatile gesperrt)
KISTE, SACK = metatile(kiste(), 0, 0), metatile(salzsack(), 0, 0)
for y in range(H):
    for x in range(W):
        if KARTE[y][x] == 'K': put(x, y, KISTE, 1, 3)
        if KARTE[y][x] == 's': put(x, y, SACK, 1, 3)
print('Lagertor', (lx, ly), 'Metatile 0x%X' % M[lx, ly][0], '| Siedehaustuer', (sx, sy), 'Metatile 0x%X' % M[sx, sy][0])
print('Siedefeuer brennt (setmetatile x, y, Metatile):', ', '.join('%d,%d,0x%X' % (x, y, m) for (x, y), m in sorted(FEUER.items())))
assert len(tiles) <= 512 and len(mts) <= 512, (len(tiles), len(mts))
for (x, y), (m, c, z) in M.items():
    if y >= H - 8: assert m < 512 + 411, (x, y, hex(m))   # unten nur Metatiles, die es auch in Fennhusen gibt

# ---------------------------------------------------------------- Dateien schreiben
os.makedirs(OUT + '/palettes', exist_ok=True)
def writepal(p, cs): open(p, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in cs))
for i in range(16):
    if i == 12: writepal(OUT + '/palettes/12.pal', PAL)
    else: shutil.copy(SRC + '/palettes/%02d.pal' % i, OUT + '/palettes/%02d.pal' % i)
t = Image.new('P', (128, (len(tiles) + 15) // 16 * 8)); t.putpalette(img.getpalette())
for i, d in enumerate(tiles):
    s = Image.new('P', (8, 8)); s.putdata(d); t.paste(s, (i % 16 * 8, i // 16 * 8))
t.save(OUT + '/tiles.png', bits=4)
open(OUT + '/metatiles.bin', 'wb').write(b''.join(struct.pack('<8H', *m) for m in mts))
open(OUT + '/metatile_attributes.bin', 'wb').write(struct.pack('<%dH' % len(att), *att))
d = root + '/data/layouts/Salzhoeft'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x26B | 0x400 | 0x3000, 0x26C | 0x400 | 0x3000] * 2))
print('Kacheln', len(tiles), '(Fennhusen %d)' % ALT, 'Metatiles', len(mts), 'Karte', W, H)
