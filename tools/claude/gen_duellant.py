#!/usr/bin/env python3
"""v2.3.16: Aussehen des DUELLANTEN (frei erfunden, kein Vorbild einer bekannten Figur).

Kampfbild: aus graphics/trainers/front_pics/cooltrainer_m.png umgefärbt
(langer dunkelblauer Mantel, dunkle Hose, braune Haare, goldene Säume),
der Ball in der erhobenen Hand wird ein Fächer Spielkarten, am linken
Unterarm sitzt eine goldene Kartenablage. Ausgabe:
graphics/trainers/front_pics/duellant.png

Figur auf der Karte: aus graphics/object_events/pics/people/cool_trainer_m.png
umgefärbt (gleiche Farben). Ausgabe:
graphics/object_events/pics/people/duellant.png und .pal
Aufruf: python3 tools/claude/gen_duellant.py [ROOT] [--vorschau OUT.png]
"""
import os
import sys
from PIL import Image

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'

# Neue Farben (Index: RGB). Haut (1-4) und Weiß bleiben.
FARBEN = {
    5: (120, 128, 208),   # Mantel hell
    6: (80, 88, 176),     # Mantel
    7: (48, 56, 128),     # Mantel Schatten
    8: (32, 32, 80),      # Mantel dunkel
    9: (40, 28, 32),      # Haare dunkel
    10: (120, 80, 56),    # Haare hell
    11: (80, 52, 40),     # Haare
    12: (248, 224, 120),  # Gold hell
    13: (200, 160, 48),   # Gold
}
O, W, GH, G, MH, M, MS, MD = 15, 14, 12, 13, 5, 6, 7, 8

# Fächer aus vier Karten über der erhobenen Hand (x, y oben links), je 5x7
KARTEN = [(33, 12), (36, 9), (39, 8), (42, 10)]


def karte(px, x0, y0):
    for y in range(y0, y0 + 8):
        for x in range(x0, x0 + 5):
            rand = x in (x0, x0 + 4) or y in (y0, y0 + 7)
            px[(x, y)] = O if rand else W
    # Rückseite mit Muster: goldene Raute
    px[(x0 + 2, y0 + 2)] = G
    px[(x0 + 1, y0 + 3)] = G
    px[(x0 + 3, y0 + 3)] = G
    px[(x0 + 2, y0 + 4)] = GH
    px[(x0 + 2, y0 + 5)] = G


def kampfbild():
    im = Image.open(os.path.join(ROOT, 'graphics/trainers/front_pics/cooltrainer_m.png'))
    neu = im.copy()
    # Ball entfernen (alte Pixel um die Hand)
    for y in range(16, 19):
        for x in range(35, 43):
            neu.putpixel((x, y), 0)
    px = {}
    for x0, y0 in KARTEN:
        karte(px, x0, y0)
    # Hand, die die Karten hält (Haut)
    for (x, y), c in {(37, 17): 3, (38, 17): 2, (39, 17): 2, (40, 17): 3,
                      (36, 18): O, (37, 18): 2, (38, 18): 1, (39, 18): 2,
                      (40, 18): 3, (41, 18): O, (37, 16): 2, (38, 16): 2,
                      (39, 16): 2, (40, 16): 3}.items():
        px[(x, y)] = c
    # Kartenablage am linken Unterarm: goldene Platte mit dunklem Feld
    for y in range(27, 33):
        for x in range(18, 27):
            rand = x in (18, 26) or y in (27, 32)
            px[(x, y)] = O if rand else (GH if y == 28 else G)
    for x in range(20, 25):
        px[(x, 30)] = MD
    # Langer Mantel: Schöße links und rechts neben den Beinen bis Zeile 55
    for y in range(34, 57):
        links = 20 - (y - 34) // 5
        for x in range(links, 25):
            if (x, y) in px or neu.getpixel((x, y)) != 0:
                continue
            px[(x, y)] = O if x == links or y == 56 else (MH if x == links + 1 else M)
    for y in range(40, 57):
        rechts = 42 + (y - 40) // 5
        for x in range(37, rechts + 1):
            if (x, y) in px or neu.getpixel((x, y)) != 0:
                continue
            px[(x, y)] = O if x == rechts or y == 56 else MS
    for (x, y), c in px.items():
        neu.putpixel((x, y), c)
    # Hose dunkler als der Mantel: unterhalb Zeile 38 innerhalb der Beine
    for y in range(38, 59):
        for x in range(23, 42):
            p = neu.getpixel((x, y))
            if p == 6:
                neu.putpixel((x, y), 7)
            elif p == 5:
                neu.putpixel((x, y), 6)
            elif p == 7:
                neu.putpixel((x, y), 8)
    pal = im.getpalette()[:48]
    for i, rgb in FARBEN.items():
        pal[i * 3:i * 3 + 3] = list(rgb)
    neu.putpalette(pal)
    neu.save(os.path.join(ROOT, 'graphics/trainers/front_pics/duellant.png'))
    return neu


def figur():
    """Figur auf der Karte mit der Palette NPC_BLUE (16x32, 10 Bilder)."""
    im = Image.open(os.path.join(ROOT, 'graphics/object_events/pics/people/cooltrainer_m.png'))
    neu = im.copy()
    for f in range(10):
        for y in range(32):
            for x in range(16):
                p = neu.getpixel((f * 16 + x, y))
                if y < 22:
                    # Haare braun statt blau
                    q = {8: 7, 9: 4, 10: 13}.get(p, p)
                else:
                    # Mantel blau statt rot, Hose und Hemd dunkel
                    q = {11: 9, 12: 10, 10: 13}.get(p, p)
                neu.putpixel((f * 16 + x, y), q)
    # Langer Mantel: Schöße außen über der Hose (Bilder nach unten/oben)
    for f in (0, 1, 3, 4):
        for y in (26, 27, 28):
            for x in (3, 4, 11, 12):
                if neu.getpixel((f * 16 + x, y)) not in (0, 15):
                    neu.putpixel((f * 16 + x, y), 9 if x in (4, 11) else 10)
    # Spielkarten in der linken Hand (Bilder nach unten): weiß mit Umriss
    for f in (0, 3, 4):
        for (x, y), c in {(1, 21): 15, (2, 21): 15, (3, 21): 15,
                          (0, 22): 15, (1, 22): 14, (2, 22): 14, (3, 22): 15,
                          (0, 23): 15, (1, 23): 14, (2, 23): 6, (3, 23): 15}.items():
            neu.putpixel((f * 16 + x, y), c)
    neu.save(os.path.join(ROOT, 'graphics/object_events/pics/people/duellant.png'))
    return neu


def main():
    neu = kampfbild()
    ow = figur()
    ow.convert('RGB').resize((1280, 256), Image.NEAREST).save('/tmp/claude-0/w/ow_neu.png') if '--vorschau' in sys.argv else None
    if '--vorschau' in sys.argv:
        out = sys.argv[sys.argv.index('--vorschau') + 1]
        a = Image.open(os.path.join(ROOT, 'graphics/trainers/front_pics/cooltrainer_m.png')).convert('RGB').resize((256, 256), Image.NEAREST)
        b = neu.convert('RGB').resize((256, 256), Image.NEAREST)
        v = Image.new('RGB', (516, 256))
        v.paste(a, (0, 0)); v.paste(b, (260, 0))
        v.save(out)
    print('Duellant geschrieben')


if __name__ == '__main__':
    main()
