#!/usr/bin/env python3
"""Deutsche Beschriftung der Knöpfe auf dem Namensbildschirm.

Aufruf: python3 tools/claude/gen_namensbuttons.py ROOT
Schreibt in graphics/naming_screen/: back_button.png (ZURÜCK / B-TASTE),
page_swap_upper.png (GROSS), page_swap_lower.png (klein), page_swap_others.png (andere).
Läuft auf den Originalgrafiken (Rahmen und Farben bleiben), nur die Schrift wird ersetzt.
"""
import sys
from PIL import Image

ROOT = sys.argv[1]
G = ROOT + '/graphics/naming_screen/'

F7 = {  # 3x7, Knopfaufschrift
    'Z': '111 001 001 010 100 100 111', 'U': '101 101 101 101 101 101 111',
    'R': '110 101 101 110 101 101 101', 'Ü': '101 000 101 101 101 101 111',
    'C': '011 100 100 100 100 100 011', 'K': '101 101 110 100 110 101 101',
}
F5 = {  # 3x5, Tastenhinweis
    'B': '110 101 110 101 110', '-': '000 000 111 000 000', 'T': '111 010 010 010 010',
    'A': '010 101 111 101 101', 'S': '011 100 010 001 110', 'E': '111 100 110 100 111',
}
F6 = {  # 3x6, Seiten
    'G': '011 100 100 101 101 011', 'R': '110 101 101 110 101 101',
    'O': '010 101 101 101 101 010', 'S': '011 100 010 001 001 110',
    'k': '100 100 101 110 110 101', 'l': '010 010 010 010 010 001',
    'e': '000 000 010 101 110 011', 'i': '010 000 010 010 010 010',
    'n': '000 000 110 101 101 101', 'a': '000 000 011 101 101 011',
    'd': '001 001 011 101 101 011', 'r': '000 000 101 110 100 100',
}

def schreibe(px, text, font, x0, y0, farbe, schatten=None):
    for i, ch in enumerate(text):
        for r, zeile in enumerate(font[ch].split()):
            for c, b in enumerate(zeile):
                if b == '1':
                    x, y = x0 + i * 4 + c, y0 + r
                    if schatten is not None and px[x + 1, y + 1] != farbe:
                        px[x + 1, y + 1] = schatten
                    px[x, y] = farbe

def breite(text):
    return len(text) * 4 - 1

# ZURÜCK / B-TASTE
im = Image.open(G + 'back_button.png'); px = im.load()
for y in range(5, 12):
    for x in range(7, 33):
        px[x, y] = 12
for y in range(17, 22):
    for x in range(5, 36):
        px[x, y] = 15
schreibe(px, 'ZURÜCK', F7, 20 - breite('ZURÜCK') // 2, 5, 1)
schreibe(px, 'B-TASTE', F5, 21 - breite('B-TASTE') // 2, 17, 1)
im.save(G + 'back_button.png')

# Seitenknöpfe: Hintergrund, Schatten wie im Original
for name, text, bg, sh in (('page_swap_upper', 'GROSS', 7, 6),
                           ('page_swap_lower', 'klein', 9, 8),
                           ('page_swap_others', 'andere', 11, 10)):
    im = Image.open(G + name + '.png'); px = im.load()
    for y in range(8):
        for x in range(24):
            px[x, y] = bg
    schreibe(px, text, F6, 12 - breite(text) // 2 - 1, 0, 1, sh)
    im.save(G + name + '.png')
