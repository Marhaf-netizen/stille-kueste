#!/usr/bin/env python3
"""Stille Kueste (v2.5.12): zeichnet das Item-Bild VATERS MEDAILLON (24x24, 16 Farben).
Aufruf: gen_medaillon.py ROOT [--vorschau OUT.png]
Schreibt graphics/items/icons/medaillon.png und graphics/items/icon_palettes/medaillon.pal."""
import math, sys, os
from PIL import Image

PAL = [
    (180, 180, 180),  # 0 durchsichtig
    (56, 36, 16),     # 1 Rand dunkel
    (136, 96, 32),    # 2 Gold dunkel
    (200, 156, 56),   # 3 Gold
    (240, 208, 104),  # 4 Gold hell
    (255, 244, 200),  # 5 Glanz
    (88, 88, 104),    # 6 Kette dunkel
    (168, 168, 184),  # 7 Kette hell
    (24, 48, 112),    # 8 Stein dunkel
    (56, 120, 200),   # 9 Stein
    (152, 208, 248),  # 10 Stein hell
]
PAL += [(0, 0, 0)] * (16 - len(PAL))

W = H = 24
px = [[0] * W for _ in range(H)]

def setp(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        px[y][x] = c

# Kette: zwei Straenge von der Oese schraeg nach oben, oben verbunden
def linie(x0, y0, x1, y1):
    n = max(abs(x1 - x0), abs(y1 - y0))
    for i in range(n + 1):
        x = int(round(x0 + (x1 - x0) * i / n))
        y = int(round(y0 + (y1 - y0) * i / n))
        setp(x, y, 7 if i % 2 == 0 else 6)
linie(11, 6, 6, 1)
linie(12, 6, 17, 1)
linie(7, 0, 16, 0)
# Oese
for (x, y) in [(11, 7), (12, 7), (11, 8), (12, 8)]:
    setp(x, y, 6)
setp(11, 7, 7)

# Medaillon: Kreis um (11.5, 15.5), Radius 7
cx, cy, r = 11.5, 15.5, 7.0
for y in range(H):
    for x in range(W):
        d = math.hypot(x - cx, y - cy)
        if d <= r:
            if d > r - 1.0:
                c = 1
            elif d > r - 2.2:
                # Ring, Licht von oben links
                c = 4 if (x - cx) + (y - cy) < -2 else (2 if (x - cx) + (y - cy) > 3 else 3)
            elif d > r - 3.0:
                c = 2
            else:
                c = 3
            px[y][x] = c
# Glanzpunkt oben links auf dem Ring
setp(8, 11, 5); setp(9, 10, 5); setp(7, 12, 4)
# Stein in der Mitte
for y in range(H):
    for x in range(W):
        d = math.hypot(x - cx, y - cy)
        if d <= 2.6:
            px[y][x] = 9 if d > 1.2 else 9
            if (x - cx) + (y - cy) > 1.5:
                px[y][x] = 8
setp(10, 14, 10); setp(11, 14, 10); setp(10, 15, 10)
# Kerbe unten rechts im Rand (wie in der Schere)
setp(16, 20, 1); setp(15, 20, 2); setp(16, 19, 2)

img = Image.new("P", (W, H))
flat = []
for c in PAL:
    flat += list(c)
img.putpalette(flat)
img.putdata([c for row in px for c in row])

root = sys.argv[1]
img.save(os.path.join(root, "graphics/items/icons/medaillon.png"), transparency=0)
with open(os.path.join(root, "graphics/items/icon_palettes/medaillon.pal"), "w", newline="\r\n") as f:
    f.write("JASC-PAL\n0100\n16\n")
    for c in PAL:
        f.write("%d %d %d\n" % c)
if "--vorschau" in sys.argv:
    out = sys.argv[sys.argv.index("--vorschau") + 1]
    img.convert("RGB").resize((W * 8, H * 8), Image.NEAREST).save(out)
