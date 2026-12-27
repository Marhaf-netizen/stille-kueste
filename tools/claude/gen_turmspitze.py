# Erzeugt die Turmspitze des Leuchtturms (v2.4.3, vorher v1.0 aus Ankerbrueck-Metatiles):
# eigenes Tileset data/tilesets/secondary/turmspitze und data/layouts/Leuchtturmspitze/{map,border}.bin.
# Runde Galerie mit Eisengelaender um die Laterne (Glashaus mit grosser Linse, rote Kuppel,
# Windfahne), darunter der rot-weisse Turmschaft, ringsum das Meer (animiertes Wasser aus
# gTileset_General). Die ganze Spitze wird als ein Bild gemalt und in Kacheln zerlegt; sie ist
# links-rechts symmetrisch um die Mitte der Spalte 13, damit gespiegelte Kacheln doppelt zaehlen.
# Feste Orte (Skripte in data/maps/Leuchtturmspitze): Laternentuer (13,9) = Ankunft/Warp 0,
# Laterne (13,8), Galerie begehbar innerhalb von 68 px um die Mitte (216,132).
# usage: gen_turmspitze.py ROOT [VORSCHAU.png]
import sys, struct, os, math
from PIL import Image
root = sys.argv[1]
OUT = root + '/data/tilesets/secondary/turmspitze'
GEN = root + '/data/tilesets/primary/general'
W, H = 30, 20
CX, CY = 216, 132                     # Mitte von Galerie und Laterne (Pixel)
RO, RF = 80, 76                       # Aussenkante der Galerie, Rand des Bodens
TUER = (13, 9)
PAL = [(123, 180, 189), (24, 26, 38), (52, 58, 78), (92, 100, 124), (98, 106, 124), (128, 136, 152),
       (160, 168, 182), (232, 234, 238), (180, 184, 196), (186, 52, 52), (118, 30, 40), (34, 52, 74),
       (70, 104, 132), (250, 214, 96), (255, 250, 214), (204, 138, 58)]
K, IR, IL, FD, FL, FH, WH, WS, RE, RD, GD, GL, LY, LW, BR = range(1, 16)
PW, PH = W * 16, H * 16
low = [[0] * PW for _ in range(PH)]
up = [[0] * PW for _ in range(PH)]

def setp(img, x, y, c):
    if 0 <= x < PW and 0 <= y < PH: img[y][x] = c
def sym(img, dx, y, c):               # symmetrisch um die Achse x = CX (Pixel CX-1-dx und CX+dx)
    setp(img, CX + dx, y, c); setp(img, CX - 1 - dx, y, c)
def dist(x, y): return math.hypot(x + 0.5 - CX, y + 0.5 - CY)

# ---------------------------------------------------------------- Turmschaft unter der Galerie
for y in range(CY, PH):
    hw = 46 - (y - CY) * 0.05
    band = ((y - 214) // 24) % 2 == 1
    for dx in range(int(hw) + 1):
        t = (dx + 0.5) / hw
        if t > 1: continue
        c = K if t > 0.96 else (RD if band else WS) if t > 0.72 else (RE if band else WH)
        if band and t <= 0.72 and dx < 6 and False: c = RE
        sym(low, dx, y, c)
for wy in (258, 306):                 # zwei kleine Fenster
    for y in range(wy, wy + 10):
        for dx in range(3):
            sym(low, dx, y, K if y in (wy, wy + 9) or dx == 2 else GD)

# ---------------------------------------------------------------- Galerie: Seitenkante (Sueden), Boden, Rand
for y in range(PH):
    for x in range(PW):
        d = dist(x, y)
        if d < RO: continue
        if y > CY - 20 and dist(x, y - 10) < RO:
            k = min(i for i in range(11) if dist(x, y - i) < RO)    # Tiefe in der Kante
            dx = abs(x + 0.5 - CX)
            c = IR if k < 8 else K
            if k <= 1: c = IL
            if k >= 3 and k < 9 and int(dx) % 12 in (5, 6): c = K          # Konsolen unter der Galerie
            low[y][x] = c
for y in range(PH):
    for x in range(PW):
        d = dist(x, y)
        if d >= RO: continue
        if d >= RO - 1: c = K
        elif d >= RF: c = IL
        elif d >= RF - 1: c = K
        else:
            dx, dy = abs(x + 0.5 - CX), y + 0.5 - CY
            a = math.degrees(math.atan2(dx, dy))                 # 0 = Sueden, 180 = Norden, symmetrisch
            n = 12 if d < 50 else 18
            seg = a * n / 180
            c = FL
            if abs(seg - round(seg)) * 180 / n * d / 57.3 < 0.6: c = FD              # radiale Fugen
            elif abs(d - 50) < 0.6 or abs(d - 34) < 0.6: c = FD                       # Ringfugen
            elif abs(d - 51.2) < 0.6 or abs(d - 35.2) < 0.6: c = FH
            elif (seg - math.floor(seg)) * 180 / n * d / 57.3 < 1.4: c = FH          # Licht an der Fuge
            elif d < 34: c = FD if (int(d) % 4 == 0) else FL                          # Riffelblech am Fuss
            if 60 < d < 70 and abs(((seg - math.floor(seg)) - 0.5)) < 0.04 and int(d) in (64, 65): c = FH
        low[y][x] = c

# ---------------------------------------------------------------- Gelaender (Pfosten und zwei Handlaeufe)
RR = 72
for y in range(PH):
    for x in range(PW):
        for lift, col in ((9, IR), (4, IR)):
            if abs(dist(x, y + lift) - RR) < 0.75 and dist(x, y) < RO:
                low[y][x] = col
        if abs(dist(x, y + 10) - RR) < 0.75 and dist(x, y) < RO and y + 10 < CY: low[y][x] = IL
for i in range(36):                   # 36 Pfosten, symmetrisch (5 Grad versetzt)
    a = math.radians(i * 10 + 5)
    px, py = CX + RR * math.sin(a), CY + RR * math.cos(a)
    for h in range(11):
        setp(low, int(px), int(py) - h, K if h in (0, 10) else IR)
        if h < 10: setp(low, int(px) + 1, int(py) - h, IL if py > CY else IR)

# ---------------------------------------------------------------- Laterne (Vorderansicht)
def lp(dx, y, c):                     # Laterne: oberhalb Zeile 7 in die obere Ebene
    sym(up if y < 112 else low, dx, y, c)
for y in range(146, 162):             # Schatten auf dem Boden
    for dx in range(36):
        if (dx / 34) ** 2 + ((y - 152) / 9) ** 2 < 1 and low[y][CX + dx] in (FL, FH): sym(low, dx, y, FD)
YB = 152
for dx in range(29):                  # Sockel: weiss mit rotem Band, unten leicht gerundet
    yb = YB + int(4 * math.sqrt(max(0, 1 - (dx / 29) ** 2)))
    for y in range(138, yb + 1):
        c = (RD if dx > 21 else RE) if y < 143 else (WS if dx > 21 else WH)
        if dx == 28 or y == yb or y == 143: c = K
        lp(dx, y, c)
for y in range(133, 139):             # Umgang um das Glashaus
    for dx in range(32):
        c = K if y in (133, 138) or dx == 31 else IL if y == 134 else IR
        lp(dx, y, c)
for y in range(104, 133):             # Glashaus mit Sprossen
    for dx in range(25):
        c = GD if dx > 18 else GL if 13 < dx < 17 else GD
        if dx in (8, 17) or y in (118,): c = IR
        if dx == 24: c = K
        lp(dx, y, c)
for y in range(104, 133):             # die grosse Linse (Ringe nach Fresnel)
    for dx in range(16):
        r = math.hypot((dx + 0.5) / 14.5, (y + 0.5 - 118) / 13.5)
        if r > 1: continue
        c = BR if r > 0.9 else LW if r < 0.22 else LY if int(r * 10) % 2 == 0 else LW
        if 0.3 < r < 0.9 and int(r * 10) % 2 == 1 and y > 122: c = LY
        lp(dx, y, c)
for y in range(100, 104):             # Kranz unter der Kuppel
    for dx in range(28):
        lp(dx, y, K if y in (100, 103) or dx == 27 else IL)
for y in range(80, 100):              # Kuppel
    t = (100 - y) / 20
    hw = 27 * math.sqrt(max(0, 1 - t * t))
    for dx in range(int(hw) + 1):
        c = RD if dx > hw * 0.75 or dx in (9, 18) else RE
        if dx >= int(hw) or y == 80: c = K
        if 3 < dx < 7 and 84 < y < 92: c = WS                       # Glanzlicht
        lp(dx, y, c)
for y in range(74, 81):               # Kugel oben
    for dx in range(4):
        if (dx + 0.5) ** 2 + (y - 77) ** 2 < 12: lp(dx, y, K if (dx + 0.5) ** 2 + (y - 77) ** 2 > 6 else BR)
for y in range(62, 74): setp(up, CX - 1, y, K); setp(up, CX, y, IR)           # Stange
for x in range(CX - 9, CX + 11): setp(up, x, 64, K)                            # Windfahne (zeigt nach Osten)
for i in range(4):
    for x in range(CX - 10, CX - 6):
        setp(up, x, 64 - i + (CX - 10 - x) // 2 + 1, IR); setp(up, x, 64 + i - (CX - 10 - x) // 2 - 1, IR)
for i in range(4): setp(up, CX + 10 - i, 64 - i // 2, K); setp(up, CX + 10 - i, 64 + i // 2, K)
for y in range(140, 158):             # Tuer im Sockel
    for dx in range(7):
        c = K if dx == 6 or y == 140 else GD if dx > 1 or y < 146 else IR
        if dx == 4 and y == 150: c = BR
        sym(low, dx, y, c)
setp(low, CX - 5, 150, GD); setp(low, CX + 4, 150, BR)

# ---------------------------------------------------------------- Kacheln und Metatiles
gm = list(struct.iter_unpack('<8H', open(GEN + '/metatiles.bin', 'rb').read()))
WASSER = list(gm[0x170][:4])          # untere Ebene des Wassers (Primaer, Palette 4)
tiles = [tuple([0] * 64)]
nr = {tiles[0]: 0}
def flip(t, h, v): return tuple(t[(7 - y if v else y) * 8 + (7 - x if h else x)] for y in range(8) for x in range(8))
def tile(t):
    if not any(t): return 0
    for h in (0, 1):
        for v in (0, 1):
            f = flip(t, h, v)
            if f in nr: return (512 + nr[f]) | h << 10 | v << 11 | 6 << 12
    nr[t] = len(tiles); tiles.append(t); return (512 + nr[t]) | 6 << 12
def cut(img, mx, my):
    return [tuple(img[my * 16 + ty + y][mx * 16 + tx + x] for y in range(8) for x in range(8)) for ty in (0, 8) for tx in (0, 8)]
mts, att, mtnr = [], [], {}
def metatile(entry, a):
    k = (tuple(entry), a)
    if k not in mtnr: mtnr[k] = 0x200 + len(mts); mts.append(entry); att.append(a)
    return mtnr[k]
def walkable(x, y):
    if (x, y) == TUER: return True
    if 11 <= x <= 15 and 7 <= y <= 9: return False
    if 12 <= x <= 14 and 5 <= y <= 6: return False      # hinter der Kuppel waere man ganz verdeckt
    return dist(x * 16 + 7.5, y * 16 + 7.5) <= 68
M = {}
for my in range(H):
    for mx in range(W):
        lo, hi = cut(low, mx, my), cut(up, mx, my)
        c = 0 if walkable(mx, my) else 1
        z = 3 if c == 0 else 0
        if not any(map(any, lo)) and not any(map(any, hi)):
            M[mx, my] = (0x170, 1, 0); continue
        if any(map(any, hi)) and not all(all(t) for t in lo):     # ueber Wasser: in die untere Ebene
            lo = [tuple(b or a for a, b in zip(ta, tb)) for ta, tb in zip(lo, hi)]; hi = [()] * 4
        if any(map(any, hi)):
            m = metatile([tile(t) for t in lo] + [tile(t) for t in hi], 0x0000)   # Kuppel ueber dem Spieler
        elif all(all(t) for t in lo):
            m = metatile([tile(t) for t in lo] + [0] * 4, 0x1000)
        else:
            m = metatile(WASSER + [tile(t) for t in lo], 0x1000)
        M[mx, my] = (m, c, z)
assert len(tiles) <= 512 and len(mts) <= 512, (len(tiles), len(mts))

# ---------------------------------------------------------------- Dateien schreiben
os.makedirs(OUT + '/palettes', exist_ok=True)
for i in range(16):
    p = PAL if i == 6 else [(0, 0, 0)] * 16
    open(OUT + '/palettes/%02d.pal' % i, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in p))
t = Image.new('P', (128, (len(tiles) + 15) // 16 * 8)); t.putpalette([v for c in PAL for v in c])
for i, d in enumerate(tiles):
    s = Image.new('P', (8, 8)); s.putdata(d); t.paste(s, (i % 16 * 8, i // 16 * 8))
t.save(OUT + '/tiles.png', bits=4)
open(OUT + '/metatiles.bin', 'wb').write(b''.join(struct.pack('<8H', *m) for m in mts))
open(OUT + '/metatile_attributes.bin', 'wb').write(struct.pack('<%dH' % len(att), *att))
d = root + '/data/layouts/Leuchtturmspitze'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x170 | 0x400] * 4))
if len(sys.argv) > 2:                 # Vorschau (Wasser einfarbig)
    v = Image.new('RGB', (PW, PH), (56, 104, 168))
    for y in range(PH):
        for x in range(PW):
            c = up[y][x] or low[y][x]
            if c: v.putpixel((x, y), PAL[c])
    v.save(sys.argv[2])
import re                            # Anzahl der Kacheln in graphics.h nachziehen
g = root + '/src/data/tilesets/graphics.h'; gs = open(g).read()
gs = re.sub(r'(turmspitze/tiles.png", ".4bpp.fastSmol", "-num_tiles )\d+', lambda m: m.group(1) + str(len(tiles)), gs)
open(g, 'w').write(gs)
print('Kacheln', len(tiles), 'Metatiles', len(mts), 'Karte', W, H)
