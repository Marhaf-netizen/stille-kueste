# Erzeugt Tileset "leuchtturm" (Kopie von rustboro_gym, kalt umgefaerbt, plus selbst gezeichnete
# Spiegel, Lichtstrahlen, Lampe, Gitter, Faesser, Treppe) und data/layouts/Leuchtturm/{map,border}.bin.
# Feste Metatile-Nummern (src/leuchtturm.c verlaesst sich darauf):
#   0x240+Maske Strahl auf Boden, 0x250+Maske Spiegel "/", 0x260+Maske Spiegel "\"
#   (Maske: 1 Nord, 2 Ost, 4 Sued, 8 West), 0x270 Gitter zu, 0x271 Gitter offen,
#   0x272 Lampe, 0x273 Fass, 0x274 Treppe zur Laterne
# usage: gen_leuchtturm.py ROOT
import sys, struct, os, math
from PIL import Image
root = sys.argv[1]
SRC = root + '/data/tilesets/secondary/rustboro_gym'
OUT = root + '/data/tilesets/secondary/leuchtturm'
W, H = 13, 19

# ---------------------------------------------------------------- Raetsel (gleich wie in src/leuchtturm.c)
LAMP, GATE = (0, 13), (6, 6)
# v2.4.3: elf Spiegel, fuenf Faesser; Spiegel 0 wird zweimal getroffen, 8-10 sind Irrwege
MIRRORS = [(5, 13), (3, 9), (9, 9), (9, 11), (5, 11), (5, 15), (3, 15), (6, 13), (6, 15), (5, 17), (9, 17)]
BARRELS = [(11, 17), (7, 14), (2, 12), (10, 7), (2, 7)]
STATUES = [2, 10]
START, LOESUNG = 0x6BB, 0x044                          # wie SPIEGEL_START / SPIEGEL_LOESUNG

def strahl(zustand):                                   # wie VerfolgeStrahl in src/leuchtturm.c
    blk = set(BARRELS) | {(x, y) for x in STATUES for y in (16, 17)}
    x, y = LAMP; dx, dy = 1, 0; weg = []
    for _ in range(200):
        x += dx; y += dy
        if (x, y) == GATE: return True, weg
        if not (1 <= x <= 11 and 7 <= y <= 17) or (x, y) in blk: return False, weg
        if (x, y) in MIRRORS:
            i = MIRRORS.index((x, y)); weg.append(i)
            dx, dy = (dy, dx) if zustand >> i & 1 else (-dy, -dx)
    return False, weg
loesungen = [z for z in range(1 << len(MIRRORS)) if strahl(z)[0]]
benutzt = sorted(set(strahl(LOESUNG)[1]))
assert {z & sum(1 << i for i in benutzt) for z in loesungen} == {LOESUNG, LOESUNG | 1}, loesungen
assert not strahl(START)[0]
print('Raetsel: Loesungen', len(loesungen), 'von', 1 << len(MIRRORS), 'Weg', strahl(LOESUNG)[1],
      'Umstellungen ab Start', bin((START ^ LOESUNG) & sum(1 << i for i in benutzt)).count('1'))
if '--pruefen' in sys.argv: sys.exit()

# ---------------------------------------------------------------- Karte
M = {}
def put(x, y, m, c=None, z=None):
    if c is None: c = 1 if m in SOLID else 0
    if z is None: z = 0 if c else 3
    M[x, y] = (m, c, z)
SOLID = {0x205, 0x206, 0x207, 0x208, 0x20C, 0x20D, 0x20E, 0x20F, 0x210, 0x214, 0x215, 0x217, 0x21D, 0x21F,
         0x220, 0x221, 0x222, 0x223, 0x224, 0x225, 0x226, 0x227, 0x228, 0x229, 0x22A, 0x22B, 0x231}
for y in range(H):
    for x in range(W): put(x, y, 0x201)
for x in range(W):
    put(x, 0, 0x206)
    put(x, 1, 0x20E)
put(6, 1, 0x274, 0, 3)                                  # Treppe zur Laterne (v1.0 begehbar)
row2 = [0x215, 0x202, 0x203, 0x203, 0x208, 0x209, 0x20A, 0x20B, 0x20C, 0x203, 0x203, 0x203, 0x217]
row3 = [0x216, 0x201, 0x201, 0x201, 0x210, 0x211, 0x212, 0x213, 0x214, 0x201, 0x201, 0x201, 0x201]
for x in range(W): put(x, 2, row2[x]); put(x, 3, row3[x])
for x in range(W):                                     # Mauer mit Gitter, Zeilen 5 und 6
    put(x, 5, 0x222 if x == 5 else 0x220 if x == 7 else 0x201 if x == 6 else 0x221)
    put(x, 6, 0x22A if x == 5 else 0x228 if x == 7 else 0x229)
put(*GATE, 0x270, 1, 0)
for y in range(7, H):
    put(0, y, 0x223); put(W - 1, y, 0x222)
put(0, 5, 0x220); put(W - 1, 5, 0x222)
put(*LAMP, 0x272, 1, 0)
for x, y in MIRRORS: put(x, y, 0x250, 1, 0)
for x, y in BARRELS: put(x, y, 0x273, 1, 0)
for x in STATUES: put(x, 16, 0x21E, 0, 3); put(x, 17, 0x226, 1, 0)
put(6, 18, 0x006, 0, 3); put(7, 18, 0x007, 0, 3)

# ---------------------------------------------------------------- Farben
def readpal(p): return [tuple(map(int, l.split())) for l in open(p).read().split('\n')[3:19]]
pals = [readpal(SRC + '/palettes/%02d.pal' % i) for i in range(16)]
p6 = pals[6]                                           # kalter Stein statt Sandstein und Rosa
p6[6:9] = [(150, 156, 172), (172, 178, 194), (196, 202, 214)]
p6[9:12] = [(70, 78, 104), (96, 106, 134), (128, 138, 164)]
p6[12:16] = [(112, 118, 144), (128, 134, 156), (140, 146, 168), (156, 162, 184)]
pals[7][12:16] = [(70, 78, 104), (96, 106, 134), (128, 138, 164), (150, 160, 184)]
pals[8] = [(123, 180, 189), (24, 24, 36), (255, 255, 240), (255, 246, 190), (250, 214, 100), (230, 150, 60),
           (228, 236, 246), (164, 180, 204), (96, 108, 138), (92, 60, 40), (140, 96, 58), (186, 138, 82),
           (176, 182, 196), (140, 150, 176), (84, 92, 120), (110, 190, 230)]
K, WH, PA, YE, OR, S1, S2, S3, W1, W2, W3, ST1, ST2, ST3, GL = range(1, 16)

# ---------------------------------------------------------------- Zeichnen (16x16, Palette 8)
def canvas(): return [[0] * 16 for _ in range(16)]
BEAM = {4: PA, 5: YE, 6: WH, 7: WH, 8: WH, 9: WH, 10: YE, 11: PA}
def beam(c, mask, cut=8):
    for i in range(16):
        for j, col in BEAM.items():
            if mask & 1 and i < cut: c[i][j] = col
            if mask & 4 and i >= 16 - cut: c[i][j] = col
            if mask & 8 and i < cut: c[j][i] = col
            if mask & 2 and i >= 16 - cut: c[j][i] = col
    if mask in (1, 2, 4, 8) and cut == 8:              # Ende eines Strahls: runder Abschluss
        for y in range(16):
            for x in range(16):
                if (x - 7.5) ** 2 + (y - 7.5) ** 2 < 14: c[y][x] = c[y][x] or YE
def disc(c, cx, cy, r, col, rim=None):
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if d <= r: c[y][x] = rim if rim and d > r - 1.1 else col
def mirror(mask, slash):
    c = canvas()
    disc(c, 7.5, 9.5, 6.4, ST2, K)                     # Drehscheibe
    disc(c, 7.5, 9.5, 4.0, ST1)
    beam(c, mask)
    for y in range(16):
        for x in range(16):
            d = (x + y - 15) if slash else (x - y)
            along = (x - y) if slash else (x + y - 15)
            if abs(along) > 10: continue
            if abs(d) <= 1 and abs(along) < 10: c[y][x] = S1 if d == 0 else S2 if (d < 0) == slash else S3
            elif abs(d) <= 2: c[y][x] = K
    return c
def gate(open_):
    c = canvas()
    if open_:
        beam(c, 4, 9); disc(c, 7.5, 7.5, 4.2, YE, OR); disc(c, 7.5, 7.5, 2.2, WH)
        return c
    for y in range(1, 16):
        for x in range(1, 15):
            c[y][x] = K if y in (1, 15) or x in (1, 14) else K if x % 4 == 2 else S3 if x % 4 == 3 else 0
    disc(c, 7.5, 7.5, 4.2, GL, K); disc(c, 6.5, 6.5, 1.3, WH)
    return c
def lamp():
    c = canvas()
    beam(c, 2, 6)
    for y in range(3, 13):
        for x in range(1, 10):
            c[y][x] = K if y in (3, 12) or x in (1, 9) else W3 if x < 4 else PA
    for y in range(4, 12): c[y][8] = WH; c[y][7] = WH if 5 < y < 10 else YE
    return c
def barrel():
    c = canvas()
    disc(c, 7.5, 8.5, 6.6, W2, K)
    disc(c, 7.5, 8.5, 4.6, W3, W1)
    disc(c, 7.5, 8.5, 2.0, W2)
    for y in range(16):
        for x in range(16):
            if c[y][x] == W2 and (x + 1) % 4 == 0: c[y][x] = W1
    return c
def stairs():
    c = canvas()
    for y in range(2, 16):
        for x in range(2, 14):
            c[y][x] = K if x in (2, 13) or y == 2 else (ST1 if (y - 3) % 3 == 0 else ST2 if (y - 3) % 3 == 1 else ST3) if y > 5 else K
    return c

# ---------------------------------------------------------------- Tileset zusammenstellen
mts = [list(t) for t in struct.iter_unpack('<8H', open(SRC + '/metatiles.bin', 'rb').read())]
att = list(struct.unpack('<%dH' % len(mts), open(SRC + '/metatile_attributes.bin', 'rb').read()))
img = Image.open(SRC + '/tiles.png'); cols = img.width // 8
tiles = [tuple(img.crop((i % cols * 8, i // cols * 8, i % cols * 8 + 8, i // cols * 8 + 8)).getdata())
         for i in range(cols * (img.height // 8))]
def flip(t, h, v): return tuple(t[(7 - y if v else y) * 8 + (7 - x if h else x)] for y in range(8) for x in range(8))
nr = {}
for i, t in enumerate(tiles): nr.setdefault(t, 512 + i)
def tile(t):
    if not any(t): return 0
    for h in (0, 1):
        for v in (0, 1):
            f = flip(t, h, v)
            if f in nr: return nr[f] | h << 10 | v << 11
    nr[t] = 512 + len(tiles); tiles.append(t); return nr[t]
def top(c):
    ts = [tuple(c[ty + y][tx + x] for y in range(8) for x in range(8)) for ty in (0, 8) for tx in (0, 8)]
    return [tile(t) | 8 << 12 if any(t) else 0 for t in ts]
def under(m):                                          # einlagiger Untergrund
    a, b = mts[m - 512][:4], mts[m - 512][4:]
    return [q if q & 0x3FF else p for p, q in zip(a, b)]
while len(mts) < 0x40: mts.append([0] * 8); att.append(0)
FLOOR = mts[1][:4]
for mask in range(16): c = canvas(); beam(c, mask); mts.append(FLOOR + top(c)); att.append(0x1000)
for mask in range(16): mts.append(FLOOR + top(mirror(mask, True))); att.append(0x1000)
for mask in range(16): mts.append(FLOOR + top(mirror(mask, False))); att.append(0x1000)
mts.append(under(0x229) + top(gate(False))); att.append(0x1000)
mts.append(FLOOR + top(gate(True))); att.append(0x1000)
mts.append(under(0x223) + top(lamp())); att.append(0x1000)
mts.append(FLOOR + top(barrel())); att.append(0x1000)
mts.append(under(0x20E) + top(stairs())); att.append(0x1060)   # MB_NON_ANIMATED_DOOR
assert len(mts) == 0x75 and len(tiles) <= 512, (hex(len(mts)), len(tiles))

# ---------------------------------------------------------------- Dateien schreiben
os.makedirs(OUT + '/palettes', exist_ok=True)
for i in range(16):
    open(OUT + '/palettes/%02d.pal' % i, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in pals[i]))
t = Image.new('P', (128, (len(tiles) + 15) // 16 * 8)); t.putpalette(img.getpalette())
for i, d in enumerate(tiles):
    s = Image.new('P', (8, 8)); s.putdata(d); t.paste(s, (i % 16 * 8, i // 16 * 8))
t.save(OUT + '/tiles.png', bits=4)
open(OUT + '/metatiles.bin', 'wb').write(b''.join(struct.pack('<8H', *m) for m in mts))
open(OUT + '/metatile_attributes.bin', 'wb').write(struct.pack('<%dH' % len(att), *att))
d = root + '/data/layouts/Leuchtturm'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x001 | 0x400] * 4))
print('Kacheln', len(tiles), 'Metatiles', len(mts), 'Karte', W, H)
