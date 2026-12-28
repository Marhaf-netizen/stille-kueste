#!/usr/bin/env python3
"""Zeichen der TIEFE (v2.5.3): ein T als Dreizack-Anker, der unten in Wellen auslaeuft.

Aufruf: gen_tiefe_zeichen.py ROOT [VORSCHAU.png]
Schreibt graphics/battle_transitions/tiefe.png (Kacheln), tiefe.bin (Tilemap 32x32,
Palette 15, Spiegelungen) und tiefe.pal (kalte Farben der Kutten). Die Vorschau zeigt
das Zeichen gross in den Spielfarben.
"""
import math, struct, sys
from PIL import Image, ImageDraw

S = 4                      # Ueberabtastung
W, H = 240, 160            # Bildschirm

PAL = [(0, 0, 0), (12, 18, 30), (40, 56, 78), (78, 100, 124), (128, 152, 172)] + \
      [(0, 0, 0)] * 10 + [(206, 222, 232)]


def zeichne_maske():
    im = Image.new('L', (W * S, H * S), 0)
    d = ImageDraw.Draw(im)
    def P(pts):
        d.polygon([(x * S, y * S) for x, y in pts], fill=255)
    cx = 120
    # Querbalken des T
    P([(58, 20), (182, 20), (176, 34), (64, 34)])
    # Zinken: aussen und Mitte (Dreizack)
    P([(58, 20), (60, 4), (70, 14), (72, 20)])
    P([(182, 20), (180, 4), (170, 14), (168, 20)])
    P([(cx - 9, 20), (cx, 0), (cx + 9, 20)])
    # Schaft
    P([(cx - 9, 34), (cx + 9, 34), (cx + 8, 118), (cx, 128), (cx - 8, 118)])
    # Ankerarme als Wellenkaemme: dicker Bogen
    for t in range(0, 181):
        a = math.radians(t)
        x = cx + 58 * math.cos(a)
        y = 74 + 40 * math.sin(a)
        r = 6.5 if 12 < t < 168 else 6.5 - (12 - min(t, 180 - t)) * 0.2
        d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    # Enden der Arme rollen sich nach innen ein wie brechende Wellen
    for sgn in (-1, 1):
        for t in range(0, 200):
            a = math.radians(t)
            x = cx + sgn * (58 - 10 + 10 * math.cos(a))
            y = 74 - 10 * math.sin(a)
            r = 6 - t * 0.022
            d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    # zwei Wellenlinien unten
    for y0, x0, x1, amp in ((134, 54, 186, 5), (148, 76, 164, 4)):
        for i in range((x1 - x0) * 4):
            x = x0 + i / 4
            y = y0 + amp * math.sin((x - x0) / 11.0 * math.pi)
            r = 3.6 if y0 == 138 else 3.0
            d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=255)
    return im.resize((W, H), Image.BOX)


def indexbild(mask):
    out = Image.new('P', (W, H), 0)
    out.putpalette(sum(PAL, ()))
    px = mask.load(); o = out.load()
    for y in range(H):
        for x in range(W):
            v = px[x, y]
            if v < 40: continue
            o[x, y] = 15 if v > 200 else 4 if v > 140 else 3 if v > 90 else 2
    # dunkle Kontur aussen, damit das Zeichen auf Hellem steht
    src = out.copy().load()
    for y in range(H):
        for x in range(W):
            if src[x, y] == 0 and any(0 <= x + dx < W and 0 <= y + dy < H and src[x + dx, y + dy] in (15, 4)
                                      for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                o[x, y] = 1
    return out


def kacheln(img):
    px = img.load()
    def tile(tx, ty, flip=False):
        return tuple(px[tx * 8 + (7 - x if flip else x), ty * 8 + y] for y in range(8) for x in range(8))
    tiles = [tuple([0] * 64)]
    lookup = {tiles[0]: (0, 0)}
    tmap = [0] * 1024
    for ty in range(20):
        for tx in range(30):
            t = tile(tx, ty)
            if t in lookup:
                idx, fl = lookup[t]
            else:
                tf = tile(tx, ty, True)
                if tf in lookup:
                    idx, fl = lookup[tf][0], 1 - lookup[tf][1]
                else:
                    idx, fl = len(tiles), 0
                    tiles.append(t); lookup[t] = (idx, 0)
                    lookup.setdefault(tf, (idx, 1))
            tmap[ty * 32 + tx] = 0 if idx == 0 else (idx | (fl << 10) | (15 << 12))
    return tiles, tmap


def main():
    root = sys.argv[1]
    img = indexbild(zeichne_maske())
    tiles, tmap = kacheln(img)
    assert len(tiles) <= 256, len(tiles)
    rows = (len(tiles) + 7) // 8
    ts = Image.new('P', (64, rows * 8), 0); ts.putpalette(sum(PAL, ()))
    for i, t in enumerate(tiles):
        for j, v in enumerate(t):
            ts.putpixel(((i % 8) * 8 + j % 8, (i // 8) * 8 + j // 8), v)
    base = f'{root}/graphics/battle_transitions/tiefe'
    ts.save(base + '.png')
    open(base + '.bin', 'wb').write(struct.pack('<1024H', *tmap))
    with open(base + '.pal', 'w', newline='\r\n') as f:
        f.write('JASC-PAL\n0100\n16\n' + ''.join('%d %d %d\n' % c for c in PAL))
    print(len(tiles), 'Kacheln')
    if len(sys.argv) > 2:
        bg = Image.new('RGB', (W, H), (20, 28, 40))
        ip = img.load(); bp = bg.load()
        for y in range(H):
            for x in range(W):
                if ip[x, y]: bp[x, y] = PAL[ip[x, y]]
        bg.resize((W * 3, H * 3), Image.NEAREST).save(sys.argv[2])


if __name__ == '__main__':
    main()
