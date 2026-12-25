#!/usr/bin/env python3
# Die Stille Kueste (v2.3.7): Tasche VERMISST im Beutel.
# Zeichnet in das sechste Bild (frueher Beeren-Tasche) von graphics/bag/bag_male.png und
# bag_female.png einen Zettel, der aus der Seitentasche ragt. Die Bilder sind 64x384, je Bild
# 64x64; Bild 6 beginnt bei y = 320. Farben aus der Beutel-Palette: 13 dunkelgrau (Rand),
# 14 weiss (Papier), 12 hellgrau (Schrift). Darf mehrfach laufen (vorher Original aus git holen:
# git checkout graphics/bag/bag_male.png graphics/bag/bag_female.png).
# usage: gen_vermisst_tasche.py ROOT [VORSCHAU.png]
import sys
from PIL import Image

ZETTEL = [            # . = unveraendert, R Rand, W Papier, S Schrift
    '.RRRR..',
    'RWWWWR.',
    'RWSSWWR',
    'RWWWWWR',
    'RWSSSWR',
    'RWWWWWR',
    '.RWSSWR',
    '.RWWWWR',
]
FARBE = {'R': 13, 'W': 14, 'S': 12}

def zeichne(pfad, x0, y0):
    im = Image.open(pfad)
    assert im.mode == 'P' and im.size == (64, 384), pfad
    px = im.load()
    for dy, zeile in enumerate(ZETTEL):
        for dx, c in enumerate(zeile):
            if c in FARBE:
                px[x0 + dx, y0 + dy] = FARBE[c]
    im.save(pfad)
    return im

root = sys.argv[1]
bilder = [zeichne(f'{root}/graphics/bag/bag_male.png', 52, 320 + 28),
          zeichne(f'{root}/graphics/bag/bag_female.png', 54, 320 + 33)]
if len(sys.argv) > 2:
    v = Image.new('RGB', (128, 64))
    for i, im in enumerate(bilder):
        v.paste(im.convert('RGB').crop((0, 320, 64, 384)), (64 * i, 0))
    v.resize((512, 256), Image.NEAREST).save(sys.argv[2])
