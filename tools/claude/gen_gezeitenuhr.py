#!/usr/bin/env python3
"""v2.5: GEZEITENUHR auf dem Platz in WATTENHAVEN als Figur (16x32), Palette NPC_1
(Blau 8-10, Braun 11-13, Weiß 14, Schwarz 15). Oben ein rundes Zifferblatt mit Wellen in der
unteren Hälfte und einem Zeiger, darunter ein Holzpfahl auf einem Steinsockel. Ausgabe:
graphics/object_events/pics/misc/gezeitenuhr.png
Aufruf: python3 tools/claude/gen_gezeitenuhr.py [ROOT] [--vorschau OUT.png]"""
import os, sys
from PIL import Image
ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'
B = [[0] * 16 for _ in range(32)]
def p(x, y, c):
    if 0 <= x < 16 and 0 <= y < 32: B[y][x] = c
cx, cy = 7.5, 8.0
for y in range(16):                               # Zifferblatt mit Rand
    for x in range(16):
        d = ((x - cx) ** 2 + (y - cy) ** 2) ** .5
        if d <= 7.6:
            if d > 6.6: p(x, y, 15)
            elif d > 5.4: p(x, y, 12 if y > cy else 11)
            elif y >= 9: p(x, y, 9 if (x + (y - 9) * 2) % 6 < 3 and y == 9 else 8 if y < 12 else 9)
            else: p(x, y, 14)
for x in range(3, 13):                            # Wellenkante
    if x % 3 == 0: p(x, 9, 14)
for i in range(4): p(8 + i // 2, 7 - i, 15)       # Zeiger
p(7, 8, 15); p(8, 8, 15)
for x, y in ((7, 3), (12, 8), (3, 8)): p(x, y, 10)   # Striche
for y in range(16, 28):                           # Pfahl
    for x in range(6, 10):
        p(x, y, 15 if x in (6, 9) else 11 if x == 7 else 12)
for y in (19, 24): p(7, y, 13); p(8, y, 13)
for y in range(27, 32):                           # Sockel
    for x in range(3, 13):
        rand = x in (3, 12) or y in (27, 31)
        p(x, y, 15 if rand else 13 if (x + y) % 4 == 0 else 12)
im = Image.new('P', (16, 32))
pal = []
for l in open(os.path.join(ROOT, 'graphics/object_events/palettes/npc_1.pal')).read().split('\n')[3:19]:
    pal += [int(v) for v in l.split()]
im.putpalette(pal)
im.putdata([c for r in B for c in r])
im.save(os.path.join(ROOT, 'graphics/object_events/pics/misc/gezeitenuhr.png'))
if '--vorschau' in sys.argv:
    im.convert('RGB').resize((128, 256), Image.NEAREST).save(sys.argv[sys.argv.index('--vorschau') + 1])
