#!/usr/bin/env python3
"""Aufräumen: deutsche Beschriftungen in Grafiken (Laden „GELD“).
Kleine 5-Pixel-Schrift im Stil der Originalgrafik: Füllfarben oben/mitte/unten, Umriss, Schatten.
usage: gen_beschriftung.py ROOT
"""
import sys
from PIL import Image
root = sys.argv[1]
F = {  # 5 Zeilen, '#' = Pixel
 'G': ['.###', '#...', '#.##', '#..#', '.###'], 'E': ['####', '#...', '###.', '#...', '####'],
 'L': ['#...', '#...', '#...', '#...', '####'], 'D': ['###.', '#..#', '#..#', '#..#', '###.'],
}
def schreibe(img, text, x0, y0, farben, umriss, schatten):
    w, h = img.size; pix = set(); x = x0
    for ch in text:
        for r, zeile in enumerate(F[ch]):
            for c, z in enumerate(zeile):
                if z == '#': pix.add((x + c, y0 + r))
        x += len(F[ch][0]) + 1
    for (px, py) in pix:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                q = (px + dx, py + dy)
                if q not in pix and 0 <= q[0] < w and 0 <= q[1] < h: img.putpixel(q, umriss)
    for (px, py) in pix:
        q = (px + 1, py + 1)
        if q not in pix and img.getpixel(q) == 0: img.putpixel(q, schatten)
    for (px, py) in pix: img.putpixel((px, py), farben[min(py - y0, 4)])
p = root + '/graphics/shop/money.png'
im = Image.open(p); neu = Image.new('P', im.size, 0); neu.putpalette(im.getpalette())
schreibe(neu, 'GELD', 5, 4, [14, 14, 12, 12, 13], 6, 2)
neu.save(p, bits=4, transparency=None) if False else neu.save(p)
print('GELD geschrieben')

# ---------------------------------------------------------------- Texte in der Spielschrift (FONT_NORMAL)
import re
FONT = Image.open(root + '/graphics/fonts/latin_normal.png')
_f = open(root + '/src/fonts.c').read()
GW = [int(x) for x in re.findall(r'\d+', re.search(r'gFontNormalLatinGlyphWidths\[\] = \{([^}]*)\}', _f).group(1))]
CM = {}
for l in open(root + '/charmap.txt', encoding='utf-8'):
    mm = re.match(r"'(.)'\s*=\s*([0-9A-F]{2})\s*$", l)
    if mm and mm.group(1) not in CM: CM[mm.group(1)] = int(mm.group(2), 16)
CM['é'] = CM.get('é', 0x1B)
def breite(t): return sum(GW[CM[c]] for c in t)
def text(img, t, box, bg, fg, sh, oben, align='mitte', rand=0):
    """box = (x0, y0, x1, y1) wird mit bg gefuellt; oben = y der Glyphenzelle (16 hoch)."""
    x0, y0, x1, y1 = box
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): img.putpixel((x, y), bg)
    w = breite(t); x = x0 + ((x1 - x0 + 1 - w) // 2 if align == 'mitte' else 0)
    assert w <= x1 - x0 + 1, (t, w, x1 - x0 + 1)
    for c in t:
        g = CM[c]; gx, gy = g % 16 * 16, g // 16 * 16
        for yy in range(16):
            for xx in range(GW[g]):
                v = FONT.getpixel((gx + xx, gy + yy))
                if v in (1, 2) and y0 - rand <= oben + yy <= y1 and x + xx <= x1:
                    img.putpixel((x + xx, oben + yy), fg if v == 1 else sh)
        x += GW[g]

p = root + '/graphics/pokedex/menu.png'; im = Image.open(p)
f, d, c = 15, 13, 12
text(im, 'ORT', (8, 19, 50, 30), c, f, d, 18)
text(im, 'RUF', (51, 19, 84, 30), c, f, d, 18)
text(im, 'GRÖSSE', (85, 19, 127, 30), c, f, d, 18)
text(im, 'ZURÜCK', (17, 34, 58, 47), 7, 9, 5, 34, 'links')
text(im, 'ZURÜCK', (62, 35, 102, 46), 11, 15, 2, 34, rand=1)
for i, t in enumerate(['ZUR LISTE', 'ANFANG', 'ENDE']):
    text(im, t, (0, 48 + 16 * i, 71, 63 + 16 * i), 13, 9, 5, 48 + 16 * i, 'links')
for i, t in enumerate(['ZUM POKéDEX', 'SCHLIESSEN']):
    text(im, t, (0, 96 + 16 * i, 87, 111 + 16 * i), 13, 9, 5, 96 + 16 * i, 'links')
im.save(p); print('Pokédex-Menü beschriftet')

# ---------------------------------------------------------------- Leuchtorden im Trainerpass (statt Steinorden)
ORDEN = [
    '................',
    '..f....ff....f..',
    '...f..f11f..f...',
    '.....f1111f.....',
    'ff...f1ff1f...ff',
    '....ffffffff....',
    '.....f2112f.....',
    '.....f2112f.....',
    '....f344444f....',
    '.....f2112f.....',
    '....f221123f....',
    '....f344444f....',
    '...f22211233f...',
    '..f2222112333f..',
    '..ffffffffffff..',
    '................',
]
p = root + '/graphics/trainer_card/badges.png'; im = Image.open(p)
for y, z in enumerate(ORDEN):
    for x, ch in enumerate(z): im.putpixel((x, y), 0 if ch == '.' else int(ch, 16))
im.save(p); print('Leuchtorden gezeichnet')

# ---------------------------------------------------------------- Laternenorden (v1.7, statt Knöchelorden)
LATERNE = [
    '.......ff.......',
    '......f44f......',
    '.......ff.......',
    '.....ffffff.....',
    '....f344443f....',
    '....ffffffff....',
    '....fc1991cf....',
    '....fc9559cf....',
    '....fb9565bf....',
    '....fb5665bf....',
    '....fcb66bcf....',
    '....ffffffff....',
    '.....f3443f.....',
    '......ffff......',
    '................',
    '................',
]
im = Image.open(p)
for y, z in enumerate(LATERNE):
    for x, ch in enumerate(z): im.putpixel((16 + x, y), 0 if ch == '.' else int(ch, 16))
im.save(p); print('Laternenorden gezeichnet')

# ---------------------------------------------------------------- Salzorden (v1.9, statt Dynamo-Orden): Salzkristall
SALZ = [
    '................',
    '.......ff.......',
    '.....ff11ff.....',
    '...ff111111ff...',
    '..f1111111111f..',
    '..f2211111133f..',
    '..f22221133e3f..',
    '..f2222f33333f..',
    '..f2e22f33333f..',
    '..f2222f333e3f..',
    '..f2222f33333f..',
    '..f22e2f33333f..',
    '...ff22f333ff...',
    '.....ff3ff......',
    '.......f........',
    '................',
]
assert all(len(z) == 16 for z in SALZ)
im = Image.open(p)
for y, z in enumerate(SALZ):
    for x, ch in enumerate(z): im.putpixel((32 + x, y), 0 if ch == '.' else int(ch, 16))
im.save(p); print('Salzorden gezeichnet')

# ---------------------------------------------------------------- Funkorden (v2.3, statt Hitzeorden): Blitz im Ring
FUNK = [[0] * 16 for _ in range(16)]
for y in range(16):
    for x in range(16):
        d = ((x - 7.5) ** 2 + (y - 7.5) ** 2) ** 0.5
        if 5.2 <= d < 6.4: FUNK[y][x] = 7 if x + y < 15 else 8
        elif 4.4 <= d < 5.2 or 6.4 <= d < 7.4: FUNK[y][x] = 15
BLITZ = [                                              # Blitz in der Mitte (9 hell, a dunkel)
    '.........ff.....',
    '........f9f.....',
    '.......f9af.....',
    '......f9af......',
    '.....f9999f.....',
    '.....ffa9af.....',
    '.......f9f......',
    '......f9f.......',
    '......faf.......',
    '......ff........',
]
for y, z in enumerate(BLITZ):
    for x, ch in enumerate(z):
        if ch != '.': FUNK[y + 3][x] = int(ch, 16)
im = Image.open(p)
for y in range(16):
    for x in range(16): im.putpixel((48 + x, y), FUNK[y][x])
im.save(p); print('Funkorden gezeichnet')

# ---------------------------------------------------------------- Glockenorden (v2.7, statt Balance-Orden): Glocke über Wellen
GLOCKE = [
    '.......ff.......',
    '......f99f......',
    '.....ffaaff.....',
    '....f19999af....',
    '....f19999af....',
    '...f199999aaf...',
    '...f199999aaf...',
    '..f1999999aaaf..',
    '..f9999999aaaf..',
    '.ffffffffffffff.',
    '.faaaaaaaaaaaaf.',
    '.ffffff99ffffff.',
    '.......ff.......',
    '.77..77..77..77.',
    '7887788778877887',
    '8..88..88..88..8',
]
assert all(len(z) == 16 for z in GLOCKE)
im = Image.open(p)
for y, z in enumerate(GLOCKE):
    for x, ch in enumerate(z): im.putpixel((64 + x, y), 0 if ch == '.' else int(ch, 16))
im.save(p); print('Glockenorden gezeichnet')

# ---------------------------------------------------------------- Schweigeorden (v2.9, statt Federorden): Kirchenfenster mit Kerze
FENSTER = [
    '......4444......',
    '....44cccc44....',
    '...4cccbbccc4...',
    '..4ccbbbbbbcc4..',
    '..4cbbb99bbbc4..',
    '.4cbbb9aa9bbbc4.',
    '.4cbbb9aa9bbbc4.',
    '.4cbbbb99bbbbc4.',
    '.4cbbbb11bbbbc4.',
    '.4cbbbb11bbbbc4.',
    '.4cbbbb11bbbbc4.',
    '.4cbbbb11bbbbc4.',
    '.4ccccccccccccc4',
    '.43333333333333.',
    '4222222222222224',
    '.44444444444444.',
]
assert all(len(z) == 16 for z in FENSTER)
im = Image.open(p)
for y, z in enumerate(FENSTER):
    for x, ch in enumerate(z): im.putpixel((80 + x, y), 0 if ch == '.' else int(ch, 16))
im.save(p); print('Schweigeorden gezeichnet')
