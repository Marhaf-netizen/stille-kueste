#!/usr/bin/env python3
"""v2.3.17: KRABBY und KINGLER mit Kerbe (Formen SPECIES_KRABBY_KERBE, SPECIES_KINGLER_KERBE).

Das POKéMON des Vaters hat eine Kerbe in der linken Schere (aus Sicht des
POKéMON; von vorn also rechts im Bild, von hinten links). Dieses Skript schneidet
die Kerbe in die Smaragd-Bilder von KRABBY und KINGLER und schreibt sie nach
graphics/pokemon/<art>/kerbe/: Kampfbild von vorn (beide Bilder der Animation),
Rückansicht, Symbol (beide Bilder) und Figur auf der Karte (alle 8 Bilder).
Paletten (normal und schillernd) bleiben die von KRABBY und KINGLER.

Große Bilder: keilförmiger Schnitt (V) von außen in die Schere, Rand in der
dunkelsten Umrissfarbe. Kleine Bilder (Symbol, Figur): ein Pixel Schnitt, der
Pixel dahinter wird Umriss.
Aufruf: python3 tools/claude/gen_kerbe.py [ROOT] [--vorschau OUT.png]
"""
import math
import os
import sys
from PIL import Image

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'

# Je Datei: Umrissfarbe und Liste von Schnitten.
# ('v', (x, y), (dx, dy), tiefe): Keil ab Punkt (knapp außerhalb der Schere) in Richtung d.
# ('p', (x, y), (x2, y2)): Pixel (x, y) wird durchsichtig, (x2, y2) wird Umriss.
KERBEN = {
    'krabby': {
        'anim_front.png': (15, [('v', (48, 22), (1, 1), 4.6), ('v', (45, 82), (1, 1), 4.6)]),
        'back.png': (15, [('v', (17, 17), (1, 1), 5.0)]),
        'icon.png': (15, [('p', (29, 17), (28, 17)), ('p', (28, 17), (27, 17)),
                                ('p', (28, 48), (27, 48)), ('p', (27, 48), (26, 48))]),
        'overworld.png': (2, [
            ('p', (16, 16), (16, 17)), ('p', (48, 15), (48, 16)),
            ('p', (79, 15), (79, 16)), ('p', (111, 16), (111, 17)),
            ('p', (137, 19), (137, 20)), ('p', (169, 18), (169, 19)),
            ('p', (213, 18), (213, 19)), ('p', (245, 19), (245, 20)),
        ]),
    },
    'kingler': {
        'anim_front.png': (14, [('v', (63, 19), (-1, 0), 4.6), ('v', (57, 68), (-1, 0), 4.6)]),
        'back.png': (14, [('v', (12, 13), (1, 1), 5.6)]),
        'icon.png': (15, [('p', (28, 26), (27, 26)), ('p', (27, 26), (26, 26)),
                                ('p', (27, 58), (26, 58)), ('p', (26, 58), (25, 58))]),
        'overworld.png': (1, [
            ('p', (12, 8), (12, 9)), ('p', (44, 7), (44, 8)),
            ('p', (83, 6), (83, 7)), ('p', (115, 7), (115, 8)),
            ('p', (134, 9), (134, 10)), ('p', (166, 8), (166, 9)),
            ('p', (217, 9), (217, 10)), ('p', (250, 8), (250, 9)),
        ]),
    },
}


def keil(im, p, d, tiefe, umriss):
    px, py = p
    dx, dy = d
    n = math.hypot(dx, dy)
    dx, dy = dx / n, dy / n
    weg = set()
    for y in range(py - 6, py + 7):
        for x in range(px - 6, px + 7):
            if not (0 <= x < im.width and 0 <= y < im.height):
                continue
            u = (x - px) * dx + (y - py) * dy
            v = -(x - px) * dy + (y - py) * dx
            if 0 <= u < tiefe and abs(v) <= (tiefe - u) * 0.55 + 0.25:
                if im.getpixel((x, y)) != 0:
                    weg.add((x, y))
    for q in weg:
        im.putpixel(q, 0)
    for (x, y) in weg:
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if (nx, ny) in weg or not (0 <= nx < im.width and 0 <= ny < im.height):
                continue
            if im.getpixel((nx, ny)) != 0:
                im.putpixel((nx, ny), umriss)
    return len(weg)


def main():
    vorschau = []
    for art, dateien in KERBEN.items():
        src = os.path.join(ROOT, 'graphics/pokemon', art)
        dst = os.path.join(src, 'kerbe')
        os.makedirs(dst, exist_ok=True)
        for datei, (umriss, schnitte) in dateien.items():
            im = Image.open(os.path.join(src, datei))
            alt = im.copy()
            for s in schnitte:
                if s[0] == 'v':
                    if keil(im, s[1], s[2], s[3], umriss) == 0:
                        print('WARNUNG: leerer Keil', art, datei, s)
                else:
                    if im.getpixel(s[1]) == 0:
                        print('WARNUNG: Pixel schon leer', art, datei, s)
                    im.putpixel(s[1], 0)
                    im.putpixel(s[2], umriss)
            im.save(os.path.join(dst, datei))
            vorschau.append((alt, im))
    if '--vorschau' in sys.argv:
        out = sys.argv[sys.argv.index('--vorschau') + 1]
        z = 4
        breite = max(a.width for a, _ in vorschau) * 2 * z + 12
        hoehe = sum(a.height * z + 6 for a, _ in vorschau)
        v = Image.new('RGB', (breite, hoehe), (40, 40, 40))
        y = 0
        for a, b in vorschau:
            for i, bild in enumerate((a, b)):
                maske = Image.new('L', bild.size)
                maske.putdata([0 if c == 0 else 255 for c in bild.get_flattened_data()])
                hg = Image.new('RGB', bild.size, (120, 200, 200))
                hg.paste(bild.convert('RGB'), (0, 0), maske)
                hg = hg.resize((bild.width * z, bild.height * z), Image.NEAREST)
                v.paste(hg, (i * (a.width * z + 12), y))
            y += a.height * z + 6
        v.save(out)
    print('Kerbe geschrieben')


if __name__ == '__main__':
    main()
