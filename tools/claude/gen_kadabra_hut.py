#!/usr/bin/env python3
"""v2.3.16: KADABRA mit Hexenhut (Form SPECIES_KADABRA_HUT, nur für den DUELLANTEN).

Erzeugt aus graphics/pokemon/kadabra/anim_front.png das Kampfbild von vorn
graphics/pokemon/kadabra/hut/anim_front.png samt normal.pal und shiny.pal.
Der Hut ist selbst gezeichnet (spitzer Hexenhut mit Krempe, Spitze nach
rechts geknickt, rotes Band mit goldener Schnalle). Die Rückansicht bleibt
die normale von KADABRA.

Farbindizes: 2 (hellgrau) wird zu 3 (grau), 10 (creme) zu 1 (weiß);
frei werden 2, 6, 10 für die Hutfarben.
Aufruf: python3 tools/claude/gen_kadabra_hut.py [ROOT] [--vorschau OUT.png]
"""
import os
import sys
from PIL import Image

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'
SRC = os.path.join(ROOT, 'graphics/pokemon/kadabra')
DST = os.path.join(SRC, 'hut')

O, S, M, H, R, G = 15, 6, 2, 10, 5, 12   # Umriss, Schatten, Grund, Licht, Band, Schnalle

# Hut in Koordinaten des ersten Bildes (x, y). Bild 2 ist 1 Pixel tiefer.
# Kegel: Zeile -> (links, rechts) inklusive
KEGEL = {
    0: (37, 38),
    1: (33, 38),
    2: (31, 36),
    3: (29, 34),
    4: (28, 33),
    5: (27, 33),
    6: (26, 33),
    7: (25, 33),
    8: (25, 33),
    9: (24, 33),
    10: (23, 34),
    11: (22, 34),
    12: (21, 35),
}
BAND = (10, 11)          # Zeilen des roten Bands
KREMPE = {13: (16, 40), 14: (14, 42), 15: (16, 40)}


def hut_pixel():
    px = {}
    vorher = None
    for y, (l, r) in sorted(KEGEL.items()):
        # Umriss ohne Lücken an der Schräge: bis an die Kante der Zeile darüber
        links = set(range(l, max(l, vorher[0] - 1) + 1)) if vorher else set()
        rechts = set(range(min(r, vorher[1] + 1), r + 1)) if vorher else set()
        links.add(l)
        rechts.add(r)
        for x in range(l, r + 1):
            if y == 0 or x in links or x in rechts:
                c = O
            elif y in BAND:
                c = R
            elif x <= l + 2:
                c = H
            elif x >= r - 2:
                c = S
            else:
                c = M
            px[(x, y)] = c
        vorher = (l, r)
    # Schnalle im Band
    for y in BAND:
        px[(28, y)] = G
        px[(29, y)] = G
    # Krempe: oben hell, Mitte Grund, unten Schatten, außen Umriss
    for y, (l, r) in KREMPE.items():
        for x in range(l, r + 1):
            if x in (l, r) or y == 15:
                c = O
            elif y == 13:
                c = H if x < 26 else M
            else:
                c = S if x > 30 else M
            px[(x, y)] = c
    for x in range(17, 40):      # Unterkante der Krempe zusätzlich dunkel
        if (x, 15) in px:
            px[(x, 15)] = O
    for x in (16, 40):           # Ecken oben runden
        px[(x, 13)] = O
    px[(14, 14)] = O
    px[(42, 14)] = O
    return px


def schreibe_pal(pfad, farben):
    with open(pfad, 'w', newline='\r\n') as f:
        f.write('JASC-PAL\n0100\n16\n')
        for r, g, b in farben:
            f.write(f'{r} {g} {b}\n')


def lies_pal(pfad):
    zeilen = open(pfad).read().split()
    werte = list(map(int, zeilen[3:3 + 48]))
    return [tuple(werte[i:i + 3]) for i in range(0, 48, 3)]


def main():
    os.makedirs(DST, exist_ok=True)
    im = Image.open(os.path.join(SRC, 'anim_front.png'))
    neu = im.copy()
    w, h = neu.size
    for y in range(h):
        for x in range(w):
            p = neu.getpixel((x, y))
            if p == 2:
                neu.putpixel((x, y), 3)
            elif p == 10:
                neu.putpixel((x, y), 1)
    px = hut_pixel()
    for off in (0, 65):
        for (x, y), c in px.items():
            neu.putpixel((x, y + off), c)
    normal = lies_pal(os.path.join(SRC, 'normal.pal'))
    shiny = lies_pal(os.path.join(SRC, 'shiny.pal'))
    normal[2], normal[6], normal[10] = (104, 64, 160), (64, 40, 104), (160, 120, 208)
    shiny[2], shiny[6], shiny[10] = (56, 88, 168), (32, 48, 104), (112, 144, 216)
    flach = [v for f in normal for v in f]
    neu.putpalette(flach)
    neu.save(os.path.join(DST, 'anim_front.png'))
    schreibe_pal(os.path.join(DST, 'normal.pal'), normal)
    schreibe_pal(os.path.join(DST, 'shiny.pal'), shiny)
    if '--vorschau' in sys.argv:
        out = sys.argv[sys.argv.index('--vorschau') + 1]
        a = im.convert('RGB').crop((0, 0, 64, 64)).resize((256, 256), Image.NEAREST)
        b = neu.convert('RGB').crop((0, 0, 64, 64)).resize((256, 256), Image.NEAREST)
        c = neu.convert('RGB').crop((0, 64, 64, 128)).resize((256, 256), Image.NEAREST)
        v = Image.new('RGB', (776, 256))
        v.paste(a, (0, 0)); v.paste(b, (260, 0)); v.paste(c, (520, 0))
        v.save(out)
    print('Kadabra mit Hut geschrieben:', DST)


if __name__ == '__main__':
    main()
