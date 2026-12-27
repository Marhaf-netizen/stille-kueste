#!/usr/bin/env python3
"""v2.4: KLIPPs Seekarte der acht Leuchtfeuer, flach auf dem Tisch im Labor (Figur 32x16,
Palette NPC_1: Papier 1/2, Rand 4, Meer 8/9, rotes Feuer 6, Schwarz 15). Meer links (Westen),
Küste rechts, acht Türme an der Küste, zwei brennen (rot), sechs sind schwarz durchgestrichen.
Ausgabe: graphics/object_events/pics/misc/seekarte.png
Aufruf: python3 tools/claude/gen_seekarte.py [ROOT] [--vorschau OUT.png]"""
import os, sys
from PIL import Image
ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'
W, H = 32, 16
B = [[0] * W for _ in range(H)]
def p(x, y, c):
    if 0 <= x < W and 0 <= y < H: B[y][x] = c
# Papier mit Rand (leicht schräg liegende Ecken)
for y in range(2, 15):
    for x in range(1, 31):
        rand = x in (1, 30) or y in (2, 14)
        p(x, y, 4 if rand else (2 if (x + y) % 7 == 0 else 1))
# Küste: Meer links bis zur Küstenlinie
kueste = [14, 13, 13, 12, 12, 13, 14, 15, 16, 16, 17, 17]   # je Zeile 3..14
for y in range(3, 14):
    k = kueste[y - 3]
    for x in range(2, k):
        p(x, y, 9 if (x * 3 + y) % 9 == 0 else 8)
    p(k, y, 4)
# Insel im Meer
p(5, 5, 4); p(6, 5, 4); p(5, 6, 2)
# acht Türme an der Küste (von unten nach oben), zwei brennen (Ankerbrück unten, Kap oben)
tuerme = [(kueste[y - 3] + 2, y) for y in (13, 12, 11, 9, 8, 6, 5, 3)]
for i, (x, y) in enumerate(tuerme):
    if i in (0, 7):
        p(x, y, 6); p(x + 1, y, 6)
    else:
        p(x, y, 15); p(x + 1, y - 1 if y > 3 else y, 15)
# Bleistiftnotizen auf dem Land
for x in range(22, 28): p(x, 5, 4)
for x in range(21, 26): p(x, 8, 4)
for x in range(23, 29): p(x, 11, 4)
im = Image.new('P', (W, H))
pal = []
for l in open(os.path.join(ROOT, 'graphics/object_events/palettes/npc_1.pal')).read().split('\n')[3:19]:
    pal += [int(v) for v in l.split()]
im.putpalette(pal)
im.putdata([c for r in B for c in r])
im.save(os.path.join(ROOT, 'graphics/object_events/pics/misc/seekarte.png'))
if '--vorschau' in sys.argv:
    im.convert('RGB').resize((W * 8, H * 8), Image.NEAREST).save(sys.argv[sys.argv.index('--vorschau') + 1])
print('Seekarte geschrieben')
