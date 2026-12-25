#!/usr/bin/env python3
"""Titelbildschirm „Silent Coast“: Nachtmeer mit schwarzem Lugia und Schriftzug.

Aufruf: python3 tools/claude/gen_titel.py ROOT [--vorschau OUT.png]

Erzeugt
  graphics/title_screen/lugia.png  (BG0-Tiles, 4bpp, Palette 14)
  graphics/title_screen/lugia.bin  (Tilemap 32x32, Palette 14)
  graphics/title_screen/silent_coast.png (Versions-Banner, 128x32, ersetzt „EMERALD VERSION“)
und schreibt die BG-Palette 14 nach graphics/title_screen/rayquaza_and_clouds.pal.

Palette 14: 0 durchsichtig, 2 und 12 Nebel (benutzt von clouds.png),
15 wird im Spiel als rotes Pulsieren animiert (Augen und Maul des Lugia).
Das Lugia ist das Kampfbild aus graphics/pokemon/lugia/anim_front.png,
doppelt vergrößert und dunkel umgefärbt (wie in SPIELBIBEL_VOLL: schwarz-violett,
helle Bauchplatten, rote Augen).
"""
import sys, struct, random
from PIL import Image, ImageDraw, ImageFont

ROOT = sys.argv[1]
GFX = ROOT + '/graphics/title_screen/'

PAL = [
    (0, 0, 0),        # 0 durchsichtig / Hintergrund
    (8, 8, 24),       # 1 Himmel ganz oben
    (56, 64, 96),     # 2 Nebel dunkel (clouds.png)
    (16, 16, 40),     # 3 Himmel Mitte
    (32, 32, 64),     # 4 Himmel am Horizont
    (8, 16, 32),      # 5 Meer
    (48, 72, 104),    # 6 Wellenkamm
    (0, 0, 8),        # 7 Lugia Umriss
    (40, 24, 56),     # 8 Lugia dunkel
    (56, 40, 80),     # 9 Lugia Körper
    (96, 72, 128),    # 10 Lugia Glanz
    (208, 200, 224),  # 11 Bauchplatten hell, Sterne, Leuchtturmlicht
    (120, 128, 160),  # 12 Nebel hell (clouds.png)
    (152, 144, 184),  # 13 Bauchplatten
    (64, 248, 120),   # 14 grünes Licht
    (248, 40, 40),    # 15 Augen (im Spiel animiert)
]
# Quellindex des Lugia-Kampfbilds -> Index in PAL
LUGIA = {0: 0, 4: 7, 3: 10, 5: 9, 8: 9, 10: 9, 1: 8, 2: 8, 6: 8,
         11: 11, 14: 13, 7: 13, 9: 13, 15: 7, 12: 8, 13: 7}
AUGE = [(14, 43), (15, 43)]          # Pixel im Kampfbild, die rot glühen

W, H = 240, 160
HORIZONT = 104
img = [[0] * 256 for _ in range(256)]

# Himmel: Bänder mit geordnetem Dither, je Kachelzeile gleich (spart Tiles)
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
def band(y):
    t = y / HORIZONT                     # 0 oben, 1 Horizont
    if t < 0.5:
        a, b, f = 1, 3, t / 0.5
    else:
        a, b, f = 3, 4, (t - 0.5) / 0.5
    return a, b, f
for y in range(HORIZONT):
    a, b, f = band((y // 8) * 8 + 4)
    for x in range(256):
        img[y][x] = b if BAYER[y % 4][x % 4] < f * 16 else a

random.seed(43)
for _ in range(22):                      # Sterne
    x, y = random.randrange(4, W - 4), random.randrange(2, HORIZONT - 30)
    img[y][x] = 11 if random.random() < 0.4 else 13 if random.random() < 0.5 else 4

# Meer mit Wellenkämmen in Kachelmustern
for y in range(HORIZONT, 256):
    for x in range(256):
        img[y][x] = 5
WELLE = ['......##........',
         '....##..##......',
         '..............##']
for ty in range(HORIZONT // 8, 32):
    for x in range(256):
        r = (ty * 5 + x // 16) % 3
        if WELLE[r][x % 16] == '#':
            img[ty * 8 + 3][x] = 6
        if (x // 8 + ty) % 4 == 0 and x % 8 in (5, 6):
            img[ty * 8 + 7][x] = 6
for x in range(256):
    img[HORIZONT][x] = 6

# Edda's Leuchtturm links am Horizont, grünes Licht rechts mit Spiegelung
for y in range(HORIZONT - 18, HORIZONT):
    w = 1 + (y - (HORIZONT - 18)) // 7
    for x in range(22 - w, 23 + w):
        img[y][x] = 7
for x in range(20, 25):
    img[HORIZONT - 19][x] = 7
img[HORIZONT - 21][22] = 11
img[HORIZONT - 20][21] = img[HORIZONT - 20][22] = img[HORIZONT - 20][23] = 11
gx = 204
for dx, dy in ((0, -3), (-1, -2), (0, -2), (1, -2), (0, -1)):
    img[HORIZONT + dy][gx + dx] = 14
for i, y in enumerate(range(HORIZONT + 2, HORIZONT + 26, 2)):
    w = 1 if i % 3 else 2
    for x in range(gx - w // 2, gx + w - w // 2):
        img[y][x] = 14 if i < 8 else 6

# Lugia, doppelt groß, mittig über dem Meer
src = Image.open(ROOT + '/graphics/pokemon/lugia/anim_front.png').crop((0, 0, 64, 64))
px = src.load()
LX, LY = 56, 14
for y in range(64):
    for x in range(64):
        c = 15 if (x, y) in AUGE else LUGIA[px[x, y]]
        if c:
            for dy in (0, 1):
                for dx in (0, 1):
                    img[LY + y * 2 + dy][LX + x * 2 + dx] = c

# Kacheln und Tilemap (mit Spiegelung) für 32x32-Map
def tile(tx, ty):
    return tuple(tuple(img[ty * 8 + y][tx * 8:tx * 8 + 8]) for y in range(8))
tiles, index, tmap = [], {}, []
def add(t):
    for flip, tt in ((0, t), (1, tuple(r[::-1] for r in t)),
                     (2, t[::-1]), (3, tuple(r[::-1] for r in t[::-1]))):
        if tt in index:
            return index[tt] | (flip << 10)
    index[t] = len(tiles); tiles.append(t); return index[t]
add(tuple((0,) * 8 for _ in range(8)))
for ty in range(32):
    for tx in range(32):
        if tx >= 30 or ty >= 20:
            tmap.append(0xE000); continue
        tmap.append(add(tile(tx, ty)) | 0xE000)
assert len(tiles) <= 512, len(tiles)
cols = 16
sheet = Image.new('P', (cols * 8, ((len(tiles) + cols - 1) // cols) * 8), 0)
flat = [v for c in PAL for v in c]
sheet.putpalette(flat)
for i, t in enumerate(tiles):
    for y in range(8):
        for x in range(8):
            sheet.putpixel(((i % cols) * 8 + x, (i // cols) * 8 + y), t[y][x])
sheet.save(GFX + 'lugia.png')
open(GFX + 'lugia.bin', 'wb').write(struct.pack('<1024H', *tmap))

# Palette 14 = rayquaza_and_clouds.pal (pokemon_logo.gbapal hat nur 224 Farben)
open(GFX + 'rayquaza_and_clouds.pal', 'w').write(
    'JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in PAL))

# Banner „SILENT / COAST“ (128x32, zwei Sprites zu 64x32)
BPAL = [(255, 0, 255), (16, 24, 56), (40, 56, 104), (248, 248, 248),
        (200, 232, 248), (136, 200, 232), (64, 248, 120)] + [(0, 0, 0)] * 9
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
def text_mask(s, size, spacing):
    f = ImageFont.truetype(FONT, size)
    ws = [f.getbbox(ch)[2] - f.getbbox(ch)[0] for ch in s]
    wtot = sum(ws) + spacing * (len(s) - 1)
    m = Image.new('L', (wtot + 2, size + 4), 0)
    d = ImageDraw.Draw(m); x = 0
    for ch, w in zip(s, ws):
        d.text((x - f.getbbox(ch)[0], -f.getbbox(ch)[1]), ch, font=f, fill=255); x += w + spacing
    return m.crop(m.getbbox()).point(lambda v: 255 if v > 110 else 0)
ban = Image.new('P', (128, 32), 0)
ban.putpalette([v for c in BPAL for v in c])
bp = ban.load()
def place(mask, top, cx):
    mw, mh = mask.size
    x0 = cx - mw // 2
    mp = mask.load()
    inside = lambda x, y: 0 <= x < mw and 0 <= y < mh and mp[x, y]
    # Umriss 2 px dunkel, Schatten unten rechts
    for y in range(-3, mh + 3):
        for x in range(-3, mw + 3):
            X, Y = x0 + x, top + y
            if not (0 <= X < 128 and 0 <= Y < 32) or inside(x, y):
                continue
            near = any(inside(x + dx, y + dy) for dx in (-2, -1, 0, 1, 2) for dy in (-2, -1, 0, 1, 2)
                       if abs(dx) + abs(dy) <= 3)
            if near:
                bp[X, Y] = 2 if inside(x - 2, y - 2) and not inside(x + 1, y + 1) else 1
    for y in range(mh):
        for x in range(mw):
            if inside(x, y):
                f = y / max(1, mh - 1)
                bp[x0 + x, top + y] = 3 if f < 0.45 else 4 if f < 0.75 else 5
place(text_mask('SILENT', 14, 1), 2, 64)
place(text_mask('COAST', 11, 1), 19, 64)
ban.save(GFX + 'silent_coast.png')

if '--vorschau' in sys.argv:
    out = sys.argv[sys.argv.index('--vorschau') + 1]
    v = Image.new('RGB', (W, H))
    for y in range(H):
        for x in range(W):
            v.putpixel((x, y), PAL[img[y][x]])
    b = ban.convert('RGBA'); bd = b.load()
    for y in range(32):
        for x in range(128):
            if ban.getpixel((x, y)) == 0: bd[x, y] = (0, 0, 0, 0)
    v.paste(b, (66, 66), b)
    v.resize((W * 3, H * 3), Image.NEAREST).save(out)
print('Tiles:', len(tiles))

# Wasserzeichen „MARHAF GAMES 2026“ statt „© 2005 GAMEFREAK inc.“ in press_start.png
# (Kacheln 21–40 = Zeile 2 ab x 8 und die erste Kachel von Zeile 3; Sprites des Copyright-Banners)
GLYPHEN = {
    'M': '10001 11011 10101 10001 10001', 'A': '01110 10001 11111 10001 10001',
    'R': '11110 10001 11110 10010 10001', 'H': '10001 10001 11111 10001 10001',
    'F': '11111 10000 11110 10000 10000', 'G': '01111 10000 10011 10001 01111',
    'E': '11111 10000 11110 10000 11111', 'S': '01111 10000 01110 00001 11110',
    '2': '11110 00001 01110 10000 11111', '0': '01110 10011 10101 11001 01110',
    '6': '01110 10000 11110 10001 01110', ' ': '00000 00000 00000 00000 00000',
}
ps = Image.open(GFX + 'press_start.png')
pp = ps.load()
for y in range(8, 16):
    for x in range(8, 160):
        pp[x, y] = 0
for y in range(16, 24):
    for x in range(0, 8):
        pp[x, y] = 0
TEXT = 'MARHAF GAMES 2026'
breite = len(TEXT) * 6 - 1
x0 = 80 - breite // 2
koerper = set()
for i, ch in enumerate(TEXT):
    for r, zeile in enumerate(GLYPHEN[ch].split()):
        for c, b in enumerate(zeile):
            if b == '1':
                koerper.add((x0 + i * 6 + c, 9 + r))
for (x, y) in koerper:
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if (x + dx, y + dy) not in koerper:
                pp[x + dx, y + dy] = 1
for (x, y) in koerper:
    pp[x, y] = 3
ps.save(GFX + 'press_start.png')
