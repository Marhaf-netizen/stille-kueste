#!/usr/bin/env python3
"""Einspieler „MARHAF GAMES“ (ersetzt „POWERED BY PRET x RHH“).

Aufruf: python3 tools/claude/gen_marhaf_intro.py ROOT [--vorschau OUT.png]

Erzeugt graphics/expansion_intro/marhaf.png (Kacheln, 16 Farben, Palette 0)
und graphics/expansion_intro/marhaf.bin (Tilemap 32x32).
Ein Leuchtturm am Meer; die Farben 6 (Lampe), 7 (Lichtkegel rechts),
8 (Lichtkegel links) und 9 (Schrift) setzt src/expansion_intro.c jedes Bild
neu, damit der Strahl kreist und den Schriftzug aufleuchten lässt.
"""
import sys, struct
from PIL import Image, ImageDraw, ImageFont

ROOT = sys.argv[1]
OUT = ROOT + '/graphics/expansion_intro/'
PAL = [
    (8, 8, 24),       # 0 Nachthimmel (Hintergrund)
    (8, 16, 32),      # 1 Meer
    (40, 64, 96),     # 2 Wellen
    (224, 224, 232),  # 3 Turm weiß
    (200, 40, 40),    # 4 Turm rot
    (32, 32, 40),     # 5 Galerie dunkel
    (248, 224, 136),  # 6 Lampe (animiert)
    (40, 48, 72),     # 7 Lichtkegel rechts (animiert)
    (40, 48, 72),     # 8 Lichtkegel links (animiert)
    (240, 240, 248),  # 9 MARHAF (animiert)
    (248, 216, 112),  # 10 GAMES
    (56, 56, 88),     # 11 Schatten der Schrift
    (16, 24, 48),     # 12 Horizontlinie
] + [(0, 0, 0)] * 3
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'

W, H = 240, 160
img = Image.new('P', (256, 256), 0)
img.putpalette([v for c in PAL for v in c])
d = ImageDraw.Draw(img)
TX, LAMPY, HOR = 120, 58, 94
d.polygon([(TX, LAMPY), (W, 30), (W, 86)], fill=7)
d.polygon([(TX, LAMPY), (0, 34), (0, 82)], fill=8)
d.rectangle((0, HOR, 255, 255), fill=1)
d.line((0, HOR, 255, HOR), fill=12)
for x in range(0, 256, 12):
    y = HOR + 4 + (x // 12) % 2 * 3
    d.line((x, y, x + 6, y), fill=2)
# Turm
d.polygon([(112, HOR), (128, HOR), (124, 64), (116, 64)], fill=3)
for y in (71, 81):
    d.polygon([(115 - (y - 64) // 8, y), (125 + (y - 64) // 8, y), (125 + (y + 4 - 64) // 8, y + 4), (115 - (y + 4 - 64) // 8, y + 4)], fill=4)
d.rectangle((113, 62, 127, 64), fill=5)
d.rectangle((115, 54, 125, 62), fill=5)
d.rectangle((117, 55, 123, 61), fill=6)
d.polygon([(113, 54), (127, 54), (120, 46)], fill=4)
d.point((120, 45), fill=5)

def wort(text, size, top, farbe, abstand, schwelle=120):
    f = ImageFont.truetype(FONT, size)
    m = Image.new('L', (256, size + 10), 0)
    md = ImageDraw.Draw(m)
    breiten = [md.textlength(c, font=f) for c in text]
    x = (W - (sum(breiten) + abstand * (len(text) - 1))) / 2
    for c, b in zip(text, breiten):
        md.text((x, 0), c, font=f, fill=255); x += b + abstand
    m = m.point(lambda v: 255 if v > schwelle else 0)
    bb = m.getbbox(); mp = m.load()
    for y in range(bb[1], bb[3]):
        for x in range(bb[0], bb[2]):
            if mp[x, y]:
                Y = top + y - bb[1]
                if img.getpixel((x + 1, Y + 1)) != farbe:
                    img.putpixel((x + 1, Y + 1), 11)
    for y in range(bb[1], bb[3]):
        for x in range(bb[0], bb[2]):
            if mp[x, y]:
                img.putpixel((x, top + y - bb[1]), farbe)
wort('MARHAF', 22, 110, 9, 2)
wort('GAMES', 11, 137, 10, 5, 140)

# Kacheln mit Spiegelung
px = img.load()
def tile(tx, ty):
    return tuple(tuple(px[tx * 8 + x, ty * 8 + y] for x in range(8)) for y in range(8))
tiles, index, tmap = [], {}, []
def add(t):
    for flip, tt in ((0, t), (1, tuple(r[::-1] for r in t)), (2, t[::-1]), (3, tuple(r[::-1] for r in t[::-1]))):
        if tt in index:
            return index[tt] | (flip << 10)
    index[t] = len(tiles); tiles.append(t); return index[t]
add(tuple((0,) * 8 for _ in range(8)))
for ty in range(32):
    for tx in range(32):
        tmap.append(add(tile(tx, ty)) if tx < 30 and ty < 20 else 0)
cols = 16
sheet = Image.new('P', (cols * 8, ((len(tiles) + cols - 1) // cols) * 8), 0)
sheet.putpalette([v for c in PAL for v in c])
for i, t in enumerate(tiles):
    for y in range(8):
        for x in range(8):
            sheet.putpixel(((i % cols) * 8 + x, (i // cols) * 8 + y), t[y][x])
sheet.save(OUT + 'marhaf.png')
open(OUT + 'marhaf.bin', 'wb').write(struct.pack('<1024H', *tmap))
if '--vorschau' in sys.argv:
    img.crop((0, 0, W, H)).convert('RGB').resize((W * 3, H * 3), Image.NEAREST).save(sys.argv[sys.argv.index('--vorschau') + 1])
print('Tiles:', len(tiles))
