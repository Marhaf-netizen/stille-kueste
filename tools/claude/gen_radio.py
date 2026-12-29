#!/usr/bin/env python3
"""v2.5.10: Radio statt Fernseher im Zimmer des Spielers (LAYOUT_GRAUWASSER_ZIMMER).

Zeichnet ein altes Röhrenradio auf einem kleinen Tisch in freie Kacheln von
gTileset_BrendansMaysHouse (Palette 7, Holz und Bernstein) und legt vier neue
Metatiles hinten an:
  0x2C4  Radio oben, Skala leuchtet   (4,0)
  0x2C5  Radio oben, Skala dunkel     (zum Flackern per setmetatile)
  0x2C6  Radio unten und Tisch        (4,1)
  0x2C7  Tischbeine                   (4,2)
Darf nur einmal laufen (prüft die Zahl der Metatiles).
Aufruf: gen_radio.py ROOT
"""
import struct, sys
from PIL import Image

root = sys.argv[1] if len(sys.argv) > 1 else '.'
T = root + '/data/tilesets/secondary/brendans_mays_house/'
LAY = root + '/data/layouts/GrauwasserZimmer/map.bin'
ALT = 196

art = [
    '....11111111....',
    '..118888888811..',
    '.1888CCCCCC8881.',
    '.18DDDDD8111181.',
    '.18D1D1D81BBA81.',
    '.18DDDDD81BA981.',
    '.18D1D1D81A9981.',
    '.18DDDDD8111181.',
    '.18888888888881.',
    '.18828888828881.',
    '.11111111111111.',
    '1CCCCCCCCCCCCCC1',
    '1DDDDDDDDDDDDDD1',
    '1111111111111111',
    '.1D1888888881D1.',
    '.1D1111111111D1.',
    '.1D1........1D1.',
    '.1D1........1D1.',
    '.1D1........1D1.',
    '.1D1........1D1.',
    '.1D1........1D1.',
    '.1D1........1D1.',
    '.1D1........1D1.',
    '.1D1........1D1.',
    '.1D1........1D1.',
    '.111........111.',
    '..22........22..',
    '................',
    '................',
    '................',
    '................',
    '................',
]
assert all(len(z) == 16 for z in art), [len(z) for z in art]
dunkel = [z.replace('B', '3').replace('A', '2').replace('9', '2') for z in art]

mt = open(T + 'metatiles.bin', 'rb').read()
if len(mt) // 16 != ALT:
    print('schon angewendet'); sys.exit(0)
E = list(struct.unpack('<%dH' % (len(mt) // 2), mt))
im = Image.open(T + 'tiles.png')
w = im.width // 8
benutzt = set((x & 0x3ff) - 0x200 for x in E if (x & 0x3ff) >= 0x200)
def leer(t):
    return all(im.getpixel(((t % w) * 8 + i, (t // w) * 8 + j)) == 0 for i in range(8) for j in range(8))
frei = [t for t in range(1, (im.width // 8) * (im.height // 8)) if t not in benutzt and leer(t)]

def kachel(bild, x0, y0):
    t = frei.pop(0)
    for j in range(8):
        for i in range(8):
            c = bild[y0 + j][x0 + i]
            im.putpixel(((t % w) * 8 + i, (t // w) * 8 + j), 0 if c == '.' else int(c, 16))
    return 0x7000 | (0x200 + t)          # Palette 7

oben_l, oben_r = kachel(art, 0, 0), kachel(art, 8, 0)
oben_r_d = kachel(dunkel, 8, 0)
mitte = [kachel(art, 0, 8), kachel(art, 8, 8), kachel(art, 0, 16), kachel(art, 8, 16)]
unten = [kachel(art, 0, 24), kachel(art, 8, 24)]
im.save(T + 'tiles.png', bits=4)

def mtile(i): return E[(i - 0x200) * 8:(i - 0x200) * 8 + 8]
E += mtile(0x256)[:4] + [0, 0, oben_l, oben_r]
E += mtile(0x256)[:4] + [0, 0, oben_l, oben_r_d]
E += mtile(0x213)[:4] + mitte
E += mtile(0x25D)[:4] + unten + [0, 0]
open(T + 'metatiles.bin', 'wb').write(struct.pack('<%dH' % len(E), *E))

a = open(T + 'metatile_attributes.bin', 'rb').read()
A = list(struct.unpack('<%dH' % (len(a) // 2), a))
A += [A[0x56], A[0x56], 0, A[0x5D]]
open(T + 'metatile_attributes.bin', 'wb').write(struct.pack('<%dH' % len(A), *A))

m = open(LAY, 'rb').read()
v = list(struct.unpack('<%dH' % (len(m) // 2), m))
W = 9
v[0 * W + 4] = (v[0 * W + 4] & 0xFC00) | 0x2C4
v[1 * W + 4] = (v[1 * W + 4] & 0xFC00) | 0x2C6
v[2 * W + 4] = (v[2 * W + 4] & 0xFC00) | 0x2C7
open(LAY, 'wb').write(struct.pack('<%dH' % len(v), *v))
print('ok')
