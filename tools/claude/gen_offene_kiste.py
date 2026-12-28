#!/usr/bin/env python3
"""v2.5.6: offene Kiste mit Taucherhelm und Kette (16x16) als Figur auf der Kiste (1,6) im
LAGERHAUS von SALZHÖFT, damit man sie findet. Palette NPC_4 (Haut-/Kupfertöne 1-4, Blau 5-6,
Dunkel 7, Grau 11-13, Weiß 14, Schwarz 15). Ausgabe: graphics/object_events/pics/misc/offene_kiste.png
Aufruf: python3 tools/claude/gen_offene_kiste.py [ROOT] [--vorschau OUT.png]"""
import os, sys, math
from PIL import Image
ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'
B = [[0] * 16 for _ in range(16)]
def p(x, y, c):
    if 0 <= x < 16 and 0 <= y < 16: B[y][x] = c
# Kiste: Holzrand, dunkles Inneres
for y in range(3, 16):
    for x in range(0, 16):
        rand = x in (0, 15) or y in (3, 15)
        innen_rand = x in (1, 14) or y in (4, 14)
        p(x, y, 15 if rand else (4 if innen_rand else 7))
# Deckel schräg nach oben aufgeklappt (Bretter)
for x in range(1, 15):
    p(x, 0, 15); p(x, 1, 3 if x % 4 else 4); p(x, 2, 2 if x % 4 else 4)
p(0, 1, 15); p(15, 1, 15); p(0, 2, 15); p(15, 2, 15)
# Taucherhelm (Kupfer) mit Sichtfenster im Messingrahmen und Kragen mit Bolzen
for y in range(5, 13):
    for x in range(2, 12):
        d = math.hypot(x - 6.5, (y - 8.8) * 1.1)
        if d <= 4.6: p(x, y, 15 if d > 3.8 else (2 if (x < 6 and y < 8) else (4 if x > 9 or y > 11 else 3)))
for y in range(7, 11):
    for x in range(5, 9):
        p(x, y, 12 if x in (5, 8) or y in (7, 10) else 6)
p(6, 8, 5); p(7, 9, 13)                          # Glas mit Spiegelung
p(3, 7, 1)                                       # Glanz auf dem Kupfer
for x in range(3, 11): p(x, 13, 11 if x % 2 else 13)   # Kragen
p(2, 13, 15); p(11, 13, 15)
# Kette über den rechten Rand
for i, (x, y) in enumerate([(12, 5), (13, 6), (12, 7), (13, 8), (12, 9), (13, 10), (12, 11), (13, 12), (14, 13), (15, 14)]):
    p(x, y, 11 if i % 2 == 0 else 12)
    p(x + (1 if i % 2 == 0 else -1), y, 13)
im = Image.new('P', (16, 16))
pal = []
for l in open(os.path.join(ROOT, 'graphics/object_events/palettes/npc_4.pal')).read().split('\n')[3:19]:
    pal += [int(v) for v in l.split()]
im.putpalette(pal)
im.putdata([c for r in B for c in r])
im.save(os.path.join(ROOT, 'graphics/object_events/pics/misc/offene_kiste.png'))
if '--vorschau' in sys.argv:
    im.convert('RGB').resize((160, 160), Image.NEAREST).save(sys.argv[sys.argv.index('--vorschau') + 1])
