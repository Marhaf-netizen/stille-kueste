#!/usr/bin/env python3
"""v2.3.5.1: deutsche Beschriftungen im Lagersystem des PCs (graphics/pokemon_storage/menu.png).
POKéMON-DATEN (oben links, farbig und grau über die Palette), BOX SCHLIESSEN (normal und grau),
POKéMON-TEAM (Knopf unten) und ZURÜCK (im Team-Fenster).
Die Felder werden über die Tilemaps zusammengesetzt, geleert, neu beschriftet und in die Kacheln
zurückgeschrieben. Darf beliebig oft laufen.
usage: gen_pc_beschriftung.py ROOT [VORSCHAU.png]
"""
import struct
import sys
from PIL import Image

root = sys.argv[1]
R = root + '/graphics/pokemon_storage/'

# Schrift 3x7 wie in gen_beschriftung2.py, ergänzt um X und é (klein, mit Akzent)
S7 = {
 'A': ['.#.', '#.#', '#.#', '###', '#.#', '#.#', '#.#'],
 'B': ['##.', '#.#', '#.#', '##.', '#.#', '#.#', '##.'],
 'C': ['.##', '#..', '#..', '#..', '#..', '#..', '.##'],
 'D': ['##.', '#.#', '#.#', '#.#', '#.#', '#.#', '##.'],
 'E': ['###', '#..', '#..', '##.', '#..', '#..', '###'],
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
 'X': ['#.#', '#.#', '#.#', '.#.', '#.#', '#.#', '#.#'],
 'Z': ['###', '..#', '..#', '.#.', '#..', '#..', '###'],
 'Ü': ['#.#', '...', '#.#', '#.#', '#.#', '#.#', '###'],
 'é': ['..#', '...', '.#.', '#.#', '###', '#..', '.##'],
 '-': ['..', '..', '..', '##', '..', '..', '..'],
 ' ': ['.', '.'] + ['.'] * 5,
}


def textmaske(text):
    """Liste der Pixel (x, y) relativ zum Textanfang und Breite."""
    px, x = [], 0
    for i, ch in enumerate(text):
        g = S7[ch]
        for y, z in enumerate(g):
            for dx, c in enumerate(z):
                if c == '#':
                    px.append((x + dx, y))
        x += len(g[0]) + 1
    return px, x - 1


menu = Image.open(R + 'menu.png')
pal = menu.getpalette()


def lies_tm(name):
    d = open(R + name, 'rb').read()
    return struct.unpack('<%dH' % (len(d) // 2), d)


def zusammensetzen(tm, w, h):
    feld = Image.new('P', (w * 8, h * 8))
    feld.putpalette(pal)
    for i in range(w * h):
        t = (tm[i] & 0x3ff) - 0x100
        assert 0 <= t < 144 and not tm[i] & 0xc00
        feld.paste(menu.crop(((t % 16) * 8, (t // 16) * 8, (t % 16) * 8 + 8, (t // 16) * 8 + 8)),
                   ((i % w) * 8, (i // w) * 8))
    return feld


def zurueck(feld, tm, w, h):
    for i in range(w * h):
        t = (tm[i] & 0x3ff) - 0x100
        menu.paste(feld.crop(((i % w) * 8, (i // w) * 8, (i % w) * 8 + 8, (i // w) * 8 + 8)),
                   ((t % 16) * 8, (t // 16) * 8))


def setze(feld, x, y, v):
    feld.putpixel((x, y), (feld.getpixel((x, y)) & 0xf0) | v)


def leeren(feld, x0, y0, x1, y1, v):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            setze(feld, x, y, v)


def schatten_text(feld, text, mitte_x, y0, farbe, schatten=None):
    px, w = textmaske(text)
    x0 = mitte_x - (w + (1 if schatten is not None else 0)) // 2
    s = set(px)
    if schatten is not None:
        for (x, y) in px:
            for d in ((1, 0), (0, 1), (1, 1)):
                q = (x + d[0], y + d[1])
                if q not in s:
                    setze(feld, x0 + q[0], y0 + q[1], schatten)
    for (x, y) in px:
        setze(feld, x0 + x, y0 + y, farbe)
    return x0, w


# ---------------------------------------------------------------- POKéMON-DATEN
tm = lies_tm('pkmn_data.bin')[:16]  # obere Hälfte; die graue nutzt dieselben Kacheln
f = zusammensetzen(tm, 8, 2)
leeren(f, 0, 4, 63, 13, 2)
px, w = textmaske('POKéMON-DATEN')
x0 = (64 - w) // 2
assert x0 >= 2, w
s = set(px)
for (x, y) in px:  # Umriss (8er-Nachbarschaft)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if (x + dx, y + dy) not in s:
                setze(f, x0 + x + dx, 5 + y + dy, 3)
for (x, y) in px:  # Füllung mit Verlauf wie im Original
    setze(f, x0 + x, 5 + y, 0xe if y < 3 else (0xa if y < 5 else 5))
zurueck(f, tm, 8, 2)

# ---------------------------------------------------------------- BOX SCHLIESSEN
tm = lies_tm('close_box_button.bin')
f = zusammensetzen(tm, 9, 4)
leeren(f, 4, 4, 67, 12, 8)
leeren(f, 4, 20, 67, 28, 8)
x0, w = schatten_text(f, 'BOX SCHLIESSEN', 36, 5, 0xe, 9)
assert x0 >= 5 and x0 + w + 1 <= 66, (x0, w)
schatten_text(f, 'BOX SCHLIESSEN', 36, 21, 9)
zurueck(f, tm, 9, 4)

# ---------------------------------------------------------------- POKéMON-TEAM und ZURÜCK
tm = lies_tm('party_menu.bin')
f = zusammensetzen(tm, 12, 22)
leeren(f, 5, 164, 66, 171, 0xe)
x0, w = schatten_text(f, 'POKéMON-TEAM', 36, 164, 8, 7)
assert x0 >= 5 and x0 + w + 1 <= 66, (x0, w)
leeren(f, 57, 140, 86, 147, 6)
x0, w = schatten_text(f, 'ZURÜCK', 72, 140, 8, 7)
assert x0 >= 58 and x0 + w + 1 <= 85, (x0, w)
zurueck(f, tm, 12, 22)

menu.save(R + 'menu.png')

if len(sys.argv) > 2:  # Vorschau der drei Felder
    teile = [zusammensetzen(lies_tm('pkmn_data.bin')[:16], 8, 2),
             zusammensetzen(lies_tm('close_box_button.bin'), 9, 4),
             zusammensetzen(lies_tm('party_menu.bin'), 12, 22).crop((0, 128, 96, 176))]
    h = sum(t.height for t in teile)
    v = Image.new('P', (96, h))
    v.putpalette(pal)
    y = 0
    for t in teile:
        v.paste(t, (0, y))
        y += t.height
    v.resize((96 * 5, h * 5), Image.NEAREST).save(sys.argv[2])
