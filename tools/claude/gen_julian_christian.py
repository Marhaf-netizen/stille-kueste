#!/usr/bin/env python3
"""v2.3.18: Aussehen von ASS-TRAINER JULIAN und TISCHTENNISSPIELER CHRISTIAN.

JULIAN (frei erfunden): umgefärbter Ass-Trainer aus Smaragd, blonde Haare und
eine waldgrüne Jacke (passend zu seinen BAUZ).
  Kampfbild:  graphics/trainers/front_pics/cooltrainer_m.png -> julian.png
  Figur:      graphics/object_events/pics/people/man_3.png   -> julian.png
              (Palette NPC_GREEN: Haare 5-7 gelb, Jacke 8-10 grün)

CHRISTIAN (frei erfunden, kein Vorbild einer bekannten Figur): umgefärbter
Läufer (Triathlet) aus Smaragd, braune Haare, grünes Trikot, rote Hose und ein
roter Tischtennisschläger mit Holzgriff in der rechten Hand.
  Kampfbild:  graphics/trainers/front_pics/running_triathlete_m.png -> tischtennis.png
  Figur:      graphics/object_events/pics/people/running_triathlete_m.png -> tischtennis.png
              (Palette NPC_3: Haare 12/13, Trikot 8-10 grün, Hose 5-7, Schläger 11)

Aufruf: python3 tools/claude/gen_julian_christian.py [ROOT] [--vorschau OUT.png]
"""
import os
import sys
from PIL import Image

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'
P = lambda *t: os.path.join(ROOT, *t)


def setze_farben(im, farben):
    pal = im.getpalette()[:48]
    for i, rgb in farben.items():
        pal[i * 3:i * 3 + 3] = list(rgb)
    im.putpalette(pal)


# ---------------------------------------------------------------- JULIAN
def julian_kampfbild():
    im = Image.open(P('graphics/trainers/front_pics/cooltrainer_m.png'))
    neu = im.copy()
    # Haare (9-11, grün) werden blond; Anzug (5-8, rot) wird waldgrün.
    # Der Ball in der Hand behält Rot: seine roten Pixel auf die Hautschatten-
    # farbe 4 bzw. Umriss legen wäre falsch, daher bekommt er Gold (12/13).
    for y in range(10, 22):
        for x in range(33, 45):
            p = neu.getpixel((x, y))
            if p in (5, 6):
                neu.putpixel((x, y), 13)
            elif p in (7, 8):
                neu.putpixel((x, y), 13)
    setze_farben(neu, {
        9: (152, 112, 24),     # Haare dunkel
        10: (255, 232, 128),   # Haare hell
        11: (224, 184, 64),    # Haare
        5: (144, 208, 104),    # Jacke hell
        6: (88, 168, 72),      # Jacke
        7: (48, 120, 56),      # Jacke Schatten
        8: (24, 72, 32),       # Jacke dunkel
    })
    neu.save(P('graphics/trainers/front_pics/julian.png'))
    return neu


def julian_figur():
    im = Image.open(P('graphics/object_events/pics/people/man_3.png'))
    neu = im.copy()
    w = neu.size[0]
    for x in range(w):
        for y in range(32):
            p = neu.getpixel((x, y))
            # Haare 5-7 bleiben (gelb in NPC_GREEN), Jacke 8-10 wird grün,
            # Hose und Schuhe (11-13, rosa in NPC_GREEN) werden dunkel oliv.
            q = {11: 6, 12: 7, 13: 7}.get(p, p)
            neu.putpixel((x, y), q)
    neu.save(P('graphics/object_events/pics/people/julian.png'))
    return neu


# ---------------------------------------------------------------- CHRISTIAN
def christian_kampfbild():
    im = Image.open(P('graphics/trainers/front_pics/running_triathlete_m.png'))
    neu = im.copy()
    # Haare (Zeilen 3-11, Farben 5-8) braun; Sportbrille (Zeilen 12-13) dunkel
    for y in range(0, 14):
        for x in range(64):
            p = neu.getpixel((x, y))
            if y <= 11:
                q = {5: 10, 6: 4, 7: 4, 8: 8}.get(p, p)
            else:
                q = {6: 8, 7: 8}.get(p, p)
            neu.putpixel((x, y), q)
    # Schläger in der rechten Hand (im Bild rechts): Holzgriff und rotes Blatt
    O, R, RH, H = 15, 13, 12, 10
    griff = [(45, 30), (46, 29), (47, 28), (48, 27)]
    for x, y in griff:
        neu.putpixel((x, y), H)
        for dx, dy in ((0, -1), (1, 0)):
            if neu.getpixel((x + dx, y + dy)) == 0:
                neu.putpixel((x + dx, y + dy), O)
    cx, cy, r = 52, 22, 5
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            d = (x - cx) ** 2 + (y - cy) ** 2
            if d <= r * r:
                hell = (x - cx) + (y - cy) < -3
                neu.putpixel((x, y), RH if hell else R)
            elif d <= (r + 1) ** 2 and neu.getpixel((x, y)) == 0:
                neu.putpixel((x, y), O)
    setze_farben(neu, {
        5: (112, 200, 120),    # Trikot hell
        6: (56, 152, 88),      # Trikot
        7: (32, 96, 56),       # Trikot Schatten
        10: (176, 120, 72),    # Haare / Griff
    })
    neu.save(P('graphics/trainers/front_pics/tischtennis.png'))
    return neu


def christian_figur():
    im = Image.open(P('graphics/object_events/pics/people/running_triathlete_m.png'))
    neu = im.copy()
    frames = neu.size[0] // 16
    for f in range(frames):
        for y in range(32):
            for x in range(16):
                p = neu.getpixel((f * 16 + x, y))
                grenze = 20 if f in (0, 3, 4) else 22   # Hinterkopf reicht tiefer
                if y <= grenze:
                    q = {5: 12, 6: 13, 7: 13}.get(p, p)        # Haare braun
                else:
                    # Trikot grün, Hose grau-blau, Schuhe weiß
                    q = {5: 8, 6: 9, 7: 10, 8: 6, 9: 7, 10: 7,
                         11: 5, 12: 6, 13: 7}.get(p, p)
                neu.putpixel((f * 16 + x, y), q)
    # Schläger: Bilder nach unten (0, 3, 4) an der Hand links im Bild
    for f in (0, 3, 4):
        for (x, y), c in {(0, 19): 15, (1, 19): 15, (2, 19): 15,
                          (0, 20): 15, (1, 20): 11, (2, 20): 11, (3, 20): 15,
                          (0, 21): 15, (1, 21): 11, (2, 21): 11, (3, 21): 15,
                          (1, 22): 15, (2, 22): 15, (1, 23): 12}.items():
            neu.putpixel((f * 16 + x, y), c)
    # Seitenbilder (2, 7, 8, Blick nach links): Schläger vor dem Körper
    for f in (2, 7, 8):
        for (x, y), c in {(1, 20): 15, (2, 20): 15, (3, 20): 15,
                          (0, 21): 15, (1, 21): 11, (2, 21): 11, (3, 21): 11, (4, 21): 15,
                          (0, 22): 15, (1, 22): 11, (2, 22): 11, (3, 22): 11, (4, 22): 15,
                          (1, 23): 15, (2, 23): 15, (3, 23): 15, (3, 24): 12}.items():
            neu.putpixel((f * 16 + x, y), c)
    neu.save(P('graphics/object_events/pics/people/tischtennis.png'))
    return neu


def ow_vorschau(im, palpfad):
    pal = []
    for l in open(palpfad).read().split('\n')[3:19]:
        pal += [int(v) for v in l.split()]
    im = im.copy(); im.putpalette(pal)
    return im.convert('RGB')


def main():
    a = julian_kampfbild(); b = julian_figur()
    c = christian_kampfbild(); d = christian_figur()
    if '--vorschau' in sys.argv:
        out = sys.argv[sys.argv.index('--vorschau') + 1]
        v = Image.new('RGB', (4 * 196, 196 + 140), (255, 255, 255))
        for i, (n, im) in enumerate([('cooltrainer_m', None), ('julian', a),
                                     ('running_triathlete_m', None), ('tischtennis', c)]):
            if im is None:
                im = Image.open(P('graphics/trainers/front_pics', n + '.png'))
            v.paste(im.convert('RGB').resize((192, 192), Image.NEAREST), (i * 196, 0))
        bj = ow_vorschau(b, P('graphics/object_events/palettes/npc_green.pal'))
        bc = ow_vorschau(d, P('graphics/object_events/palettes/npc_3.pal'))
        v.paste(bj.crop((0, 0, 48, 32)).resize((192, 128), Image.NEAREST), (0, 200))
        v.paste(bc.crop((0, 0, 48, 32)).resize((192, 128), Image.NEAREST), (2 * 196, 200))
        v.paste(bj.crop((48, 0, 96, 32)).resize((192, 128), Image.NEAREST), (196, 200))
        v.paste(bc.crop((48, 0, 96, 32)).resize((192, 128), Image.NEAREST), (3 * 196, 200))
        v.save(out)
    print('JULIAN und CHRISTIAN geschrieben')


if __name__ == '__main__':
    main()
