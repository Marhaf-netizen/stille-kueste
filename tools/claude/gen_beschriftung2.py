#!/usr/bin/env python3
"""Aufräumen 2: deutsche Beschriftungen in Grafiken.
Bericht (Seitentitel, EP), Trainerpass (TRAINERPASS, ORDEN), Pokédex (GESEHEN, GEFANGEN,
SUCHE, MENÜ) und die Typ-Symbole. Das Skript löscht jeweils die alten Schriftpixel in
einem Feld und schreibt neu, darf also beliebig oft laufen.
usage: gen_beschriftung2.py ROOT
"""
import sys
from PIL import Image

root = sys.argv[1]

# ---------------------------------------------------------------- Schrift 3x7 (Umlaute mit Punkten in Zeile 0)
S7 = {
 'A': ['.#.', '#.#', '#.#', '###', '#.#', '#.#', '#.#'],
 'B': ['##.', '#.#', '#.#', '##.', '#.#', '#.#', '##.'],
 'C': ['.##', '#..', '#..', '#..', '#..', '#..', '.##'],
 'D': ['##.', '#.#', '#.#', '#.#', '#.#', '#.#', '##.'],
 'E': ['###', '#..', '#..', '##.', '#..', '#..', '###'],
 'F': ['###', '#..', '#..', '##.', '#..', '#..', '#..'],
 'G': ['.##', '#..', '#..', '#.#', '#.#', '#.#', '.##'],
 'H': ['#.#', '#.#', '#.#', '###', '#.#', '#.#', '#.#'],
 'I': ['#', '#', '#', '#', '#', '#', '#'],
 'K': ['#.#', '#.#', '##.', '#..', '##.', '#.#', '#.#'],
 'L': ['#..', '#..', '#..', '#..', '#..', '#..', '###'],
 'M': ['#...#', '##.##', '#.#.#', '#.#.#', '#...#', '#...#', '#...#'],
 'N': ['#..#', '##.#', '##.#', '#.##', '#.##', '#..#', '#..#'],
 'O': ['.#.', '#.#', '#.#', '#.#', '#.#', '#.#', '.#.'],
 'P': ['##.', '#.#', '#.#', '##.', '#..', '#..', '#..'],
 'R': ['##.', '#.#', '#.#', '##.', '#.#', '#.#', '#.#'],
 'S': ['.##', '#..', '#..', '.#.', '..#', '..#', '##.'],
 'T': ['###', '.#.', '.#.', '.#.', '.#.', '.#.', '.#.'],
 'U': ['#.#', '#.#', '#.#', '#.#', '#.#', '#.#', '###'],
 'W': ['#...#', '#...#', '#...#', '#.#.#', '#.#.#', '##.##', '#...#'],
 'Y': ['#.#', '#.#', '#.#', '.#.', '.#.', '.#.', '.#.'],
 'Z': ['###', '..#', '..#', '.#.', '#..', '#..', '###'],
 'Ä': ['#.#', '...', '.#.', '#.#', '###', '#.#', '#.#'],
 'Ö': ['#.#', '...', '.#.', '#.#', '#.#', '#.#', '.#.'],
 'Ü': ['#.#', '...', '#.#', '#.#', '#.#', '#.#', '###'],
 '-': ['..', '..', '..', '##', '..', '..', '..'],
 '?': ['##.', '..#', '..#', '.#.', '.#.', '...', '.#.'],
 ' ': ['.', '.', '.', '.', '.', '.', '.'],
}


def breit(g):
    """3 Pixel breite Glyphe auf 5 Pixel ziehen (Mittelspalte dreifach), 4 breite auf 5."""
    w = len(g[0])
    if w == 3:
        return [z[0] + z[1] * 3 + z[2] for z in g]
    if w == 4:
        return [z[0] + z[1] * 2 + z[2:] for z in g]
    return g


S7B = {k: breit(v) for k, v in S7.items()}
S7B.update({  # 5x7 von Hand, wo das Ziehen nicht gut aussieht
 'A': ['.###.', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
 'B': ['####.', '#...#', '#...#', '####.', '#...#', '#...#', '####.'],
 'C': ['.####', '#....', '#....', '#....', '#....', '#....', '.####'],
 'D': ['####.', '#...#', '#...#', '#...#', '#...#', '#...#', '####.'],
 'E': ['#####', '#....', '#....', '####.', '#....', '#....', '#####'],
 'F': ['#####', '#....', '#....', '####.', '#....', '#....', '#....'],
 'G': ['.####', '#....', '#....', '#..##', '#...#', '#...#', '.####'],
 'I': ['#####', '..#..', '..#..', '..#..', '..#..', '..#..', '#####'],
 'K': ['#...#', '#..#.', '#.#..', '##...', '#.#..', '#..#.', '#...#'],
 'L': ['#....', '#....', '#....', '#....', '#....', '#....', '#####'],
 'N': ['#...#', '##..#', '#.#.#', '#.#.#', '#..##', '#...#', '#...#'],
 'O': ['.###.', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
 'P': ['####.', '#...#', '#...#', '####.', '#....', '#....', '#....'],
 'R': ['####.', '#...#', '#...#', '####.', '#..#.', '#...#', '#...#'],
 'S': ['.####', '#....', '#....', '.###.', '....#', '....#', '####.'],
 'T': ['#####', '..#..', '..#..', '..#..', '..#..', '..#..', '..#..'],
 'U': ['#...#', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
 'Z': ['#####', '....#', '...#.', '..#..', '.#...', '#....', '#####'],
 'Ä': ['.#.#.', '.....', '.###.', '#...#', '#####', '#...#', '#...#'],
 '-': ['...', '...', '...', '###', '...', '...', '...'],
})


def textbreite(font, t):
    return sum(len(font[c][0]) + 1 for c in t) - 1


def male(img, font, t, x, y, fill, schatten, schattenfrei=None):
    """Text mit Schatten rechts, unten und schräg; gibt die Pixelmenge zurück."""
    pix = set()
    for c in t:
        g = font[c]
        for r, z in enumerate(g):
            for k, ch in enumerate(z):
                if ch == '#':
                    pix.add((x + k, y + r))
        x += len(g[0]) + 1
    w, h = img.size
    for (px, py) in pix:
        for q in ((px + 1, py), (px, py + 1), (px + 1, py + 1)):
            if q not in pix and 0 <= q[0] < w and 0 <= q[1] < h:
                if schattenfrei is None or schattenfrei(q):
                    img.putpixel(q, schatten)
    for q in pix:
        img.putpixel(q, fill)
    return pix


def loesche(img, box, weg, bg):
    """Alle Pixel mit unterem Nibble in weg im Feld durch bg ersetzen (oberes Nibble bleibt)."""
    x0, y0, x1, y1 = box
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            v = img.getpixel((x, y))
            if v & 15 in weg:
                img.putpixel((x, y), (v & 0xF0) | bg)


# ---------------------------------------------------------------- Bericht
p = root + '/graphics/summary_screen/tiles.png'
im = Image.open(p)
# (Tile-Nummer, Anzahl Tiles, Text); Feld beginnt bei Tile-Nummer, 8 Pixel hoch
BERICHT = [
    (128, 8, 'PROFIL'), (137, 7, 'ITEM'), (144, 9, 'FÄHIGKEIT'), (153, 7, 'BÄNDER'),
    (169, 7, 'WERTE'), (176, 9, 'ZUSTAND'), (185, 7, 'EP'), (192, 8, 'ATTACKEN'),
    (202, 6, 'EFFEKT'), (208, 10, 'BESCHREIBUNG'), (224, 9, 'TRAINER-MEMO'),
]
for t0, n, txt in BERICHT:
    x0, y0 = t0 % 16 * 8, t0 // 16 * 8
    x1, y1 = x0 + n * 8 - 1, y0 + 7
    # Hintergrund = häufigstes Nibble im Feld außer Schrift (2, 6)
    zaehl = {}
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            v = im.getpixel((x, y))
            if v & 15 not in (2, 6):
                zaehl[v] = zaehl.get(v, 0) + 1
    bgv = max(zaehl, key=zaehl.get)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if im.getpixel((x, y)) & 15 in (2, 6):
                im.putpixel((x, y), bgv)
    # Feldanfang: erste Hintergrundspalte (rechte Felder haben links 2 Pixel Rand)
    xs = x0 + 2
    w = textbreite(S7B, txt) + 1
    assert xs + w - 1 <= x1, (txt, w, x1 - xs + 1)
    male(im, S7B, txt, xs, y0, 0x02, 0x06, lambda q: q[1] <= y1)
# „EXP“ über dem Balken → „EP“ (3x5, oben 0x27, unten 0x28, Grund 0x2f)
for y in range(49, 54):
    for x in range(2, 14):
        im.putpixel((x, y), 0x2f)
KL = {'E': ['###', '#..', '###', '#..', '###'], 'P': ['###', '#.#', '###', '#..', '#..']}
x = 2
for c in 'EP':
    for r, z in enumerate(KL[c]):
        for k, ch in enumerate(z):
            if ch == '#':
                im.putpixel((x + k, 49 + r), 0x27 if r < 3 else 0x28)
    x += 4
im.save(p)
print('Bericht beschriftet')

# ---------------------------------------------------------------- Typ-Symbole (32x16)
TYPEN = {
    'normal': 'NORMAL', 'fight': 'KAMPF', 'flying': 'FLUG', 'poison': 'GIFT', 'ground': 'BODEN',
    'rock': 'GESTEIN', 'bug': 'KÄFER', 'ghost': 'GEIST', 'steel': 'STAHL', 'fire': 'FEUER',
    'water': 'WASSER', 'grass': 'PFLANZE', 'electric': 'ELEKTRO', 'psychic': 'PSYCHO',
    'ice': 'EIS', 'dragon': 'DRACHE', 'dark': 'UNLICHT', 'fairy': 'FEE', 'stellar': 'STELLAR',
}
for datei, txt in TYPEN.items():
    p = root + '/graphics/types/%s.png' % datei
    im = Image.open(p)
    bg = im.getpixel((5, 3))
    for y in range(4, 12):
        for x in range(1, 31):
            if im.getpixel((x, y)) in (14, 15):
                im.putpixel((x, y), bg)
    w = textbreite(S7, txt) + 1
    assert w <= 30, (txt, w)
    male(im, S7, txt, 1 + (30 - w) // 2, 4, 15, 14)
    im.save(p)
print('Typ-Symbole beschriftet')

# ---------------------------------------------------------------- Trainerpass (fette Schrift, 6 hoch)
S6 = {
 'T': ['#####', '..#..', '..#..', '..#..', '..#..', '..#..'],
 'R': ['###.', '#..#', '#..#', '###.', '#.#.', '#..#'],
 'A': ['.##.', '#..#', '#..#', '####', '#..#', '#..#'],
 'I': ['###', '.#.', '.#.', '.#.', '.#.', '###'],
 'N': ['#..#', '##.#', '#.##', '#..#', '#..#', '#..#'],
 'E': ['####', '#...', '###.', '#...', '#...', '####'],
 'P': ['###.', '#..#', '#..#', '###.', '#...', '#...'],
 'S': ['.###', '#...', '.##.', '...#', '...#', '###.'],
 'O': ['.##.', '#..#', '#..#', '#..#', '#..#', '.##.'],
 'D': ['###.', '#..#', '#..#', '#..#', '#..#', '###.'],
}
S6F = {}
for k, g in S6.items():
    w = len(g[0]) + 1
    S6F[k] = [''.join('#' if (x < w - 1 and z[x] == '#') or (x > 0 and z[x - 1] == '#') else '.'
                      for x in range(w)) for z in g]
S6F['N'] = ['##..##', '###.##', '######', '##.###', '##..##', '##..##']


def fett(img, t, x, y, fill):
    for c in t:
        for r, z in enumerate(S6F[c]):
            for k, ch in enumerate(z):
                if ch == '#':
                    img.putpixel((x + k, y + r), fill)
        x += len(S6F[c][0]) + 1


p = root + '/graphics/trainer_card/tiles.png'
im = Image.open(p)
for y in range(67, 77):          # Banner: Grund d, Schrift f, Schatten 8
    for x in range(0, 92):
        if im.getpixel((x, y)) in (0xf, 0x8):
            im.putpixel((x, y), 0xd)
w = sum(len(S6F[c][0]) + 1 for c in 'TRAINERPASS') - 1
fett(im, 'TRAINERPASS', 2 + (88 - w) // 2, 69, 0xf)
for y in range(1, 7):            # Orden-Feld: Grund a, Schrift 1
    for x in range(49, 90):
        if im.getpixel((x, y)) == 0x1:
            im.putpixel((x, y), 0xa)
w = sum(len(S6F[c][0]) + 1 for c in 'ORDEN') - 1
fett(im, 'ORDEN', 49 + (41 - w) // 2, 1, 0x1)
im.save(p)
print('Trainerpass beschriftet')

# ---------------------------------------------------------------- Pokédex-Sprites (interface.png, 4 Tiles breit)
p = root + '/graphics/pokedex/interface.png'
im = Image.open(p)


def sprite_lesen(t0, w, h):
    out = Image.new('P', (w, h))
    out.putpalette(im.getpalette())
    tw = w // 8
    for i in range(tw * (h // 8)):
        k = t0 + i
        out.paste(im.crop((k % 4 * 8, k // 4 * 8, k % 4 * 8 + 8, k // 4 * 8 + 8)), (i % tw * 8, i // tw * 8))
    return out


def sprite_schreiben(s, t0):
    w, h = s.size
    tw = w // 8
    for i in range(tw * (h // 8)):
        k = t0 + i
        im.paste(s.crop((i % tw * 8, i // tw * 8, i % tw * 8 + 8, i // tw * 8 + 8)), (k % 4 * 8, k // 4 * 8))


for t0, txt in ((64, 'GESEHEN'), (96, 'GEFANGEN')):
    s = sprite_lesen(t0, 64, 32)
    loesche(s, (0, 0, 46, 13), (1, 15), 0)
    w = textbreite(S7, txt) + 1
    male(s, S7, txt, 46 - w, 6, 1, 15)
    sprite_schreiben(s, t0)
for t0, txt in ((40, 'SUCHE'), (56, 'MENÜ')):
    s = sprite_lesen(t0, 32, 16)
    loesche(s, (0, 0, 31, 15), (1, 15), 0)
    male(s, S7, txt, 0, 4, 1, 15)
    sprite_schreiben(s, t0)
im.save(p)
print('Pokédex beschriftet')

# ---------------------------------------------------------------- Pokédex-Suche (Knöpfe, je 40 Pixel breit)
p = root + '/graphics/pokedex/search_menu.png'
im = Image.open(p)
KNOEPFE = [(16, ['MODUS', 'ORDNUNG', 'NAME']), (32, ['FARBE', 'TYP', 'ZURÜCK']),
           (48, ['OK', 'WECHSEL', 'SUCHE'])]
for y0, texte in KNOEPFE:
    ty = y0 + 4
    for i, txt in enumerate(texte):
        x0 = i * 40 + 4
        bg = im.getpixel((x0 + 2, ty - 1)) & 15
        schatten = 0xb if bg == 0xa else 0x9
        for y in range(ty, ty + 8):
            for x in range(x0 - 1, x0 + 35):
                v = im.getpixel((x, y))
                if v & 15 in (4, 9, 0xb):
                    im.putpixel((x, y), (v & 0xF0) | bg)
        w = textbreite(S7, txt) + 1
        assert w <= 32, (txt, w)
        male(im, S7, txt, x0 + (32 - w) // 2, ty, 4, schatten)
im.save(p)
print('Pokédex-Suche beschriftet')
