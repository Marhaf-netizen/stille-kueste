#!/usr/bin/env python3
"""v2.4: kleines Funkgerät (16x16) als Figur auf dem Tresen im FUNKRAUM, Palette NPC_4
(Grautöne 11-13, Blau 5, Rosa 8, Weiß 14, Schwarz 15). Ausgabe:
graphics/object_events/pics/misc/funkgeraet.png
Aufruf: python3 tools/claude/gen_funkgeraet.py [ROOT] [--vorschau OUT.png]"""
import os, sys
from PIL import Image
ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'
B = [[0] * 16 for _ in range(16)]
def p(x, y, c): B[y][x] = c
for y in range(0, 7): p(11, y, 13)               # Antenne
p(11, 0, 15)
for y in range(6, 15):                            # Gehäuse
    for x in range(2, 14):
        rand = x in (2, 13) or y in (6, 14)
        p(x, y, 15 if rand else (11 if y == 7 else 12))
for y in range(9, 13):                            # Lautsprecher
    for x in range(4, 8):
        p(x, y, 15 if (x + y) % 2 == 0 else 13)
for x in range(9, 13):                            # Anzeige
    p(x, 8, 14 if x == 9 else 5); p(x, 9, 5)
p(9, 11, 13); p(12, 11, 13); p(10, 12, 13)        # Knöpfe
p(11, 11, 8)                                      # Lämpchen
im = Image.new('P', (16, 16))
pal = []
for l in open(os.path.join(ROOT, 'graphics/object_events/palettes/npc_4.pal')).read().split('\n')[3:19]:
    pal += [int(v) for v in l.split()]
im.putpalette(pal)
im.putdata([c for r in B for c in r])
im.save(os.path.join(ROOT, 'graphics/object_events/pics/misc/funkgeraet.png'))
if '--vorschau' in sys.argv:
    im.convert('RGB').resize((128, 128), Image.NEAREST).save(sys.argv[sys.argv.index('--vorschau') + 1])
print('Funkgerät geschrieben')
