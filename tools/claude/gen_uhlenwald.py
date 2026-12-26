# Erzeugt data/layouts/Uhlenwald/{map,border}.bin (v2.3.13): alter, nebliger Wald oestlich vom Deichweg.
# Vorbild Bluetenburgwald (PetalburgWoods): grosse Baeume aus General (2x2 Metatiles), keine Pfade, hohes Gras.
# Nur General-Metatiles, damit der Kartenuebergang zum Deichweg (General + Mauville) in beide Richtungen stimmt.
# Die Karte ist aus Bloecken zu 2x2 Feldern gebaut (BLOECKE): T = Baum, . = Wiese, , = hohes Gras.
# Darueber liegen einzelne Felder (FELDER): f = Blumen, L = Felskante (nur nach Sueden springbar).
# Links (x 0-1, y 26-27) Verbindung zum Deichweg (Versatz 1: Deichweg-Zeile = Zeile hier + 1),
# rechts (x 38-39, y 6-7) der Weg ins Baumdorf LINDENHAG (seit v2.3.14 offen, Verbindung rechts, Versatz 0).
# SICHTLOCH: Lichtung oben (x 12-25, y 2-11) mit dem alten Uhlenbaum (18-19, 6-7); Felskante (16-17, 12).
# usage: gen_uhlenwald.py ROOT
import sys, struct, os
root = sys.argv[1]
BLOECKE = '''
TTTTTTTTTTTTTTTTTTTT
TTTTTTT.....TTTTTTTT
TTTTTT.......TTTTTTT
TTTTTT...T..........
TTTTTT.......T..TTTT
TTTTTT.......T..TTTT
TTTTTTTT.TTTTT..TTTT
TT...TTT.TTTTT,,TTTT
TT...........,,,TTTT
TT..TTTT.TTTT,,,,TTT
TTTTTTTT.TTTT,,,,TTT
TTT,,,,..TTTTT,,,,TT
TTT,,,,,.TTTTTT,,,TT
......,,,,TTTTTT..TT
TTT,,,,,,.TTTTTT..TT
TTTT,,,,TTTTTTTT..TT
TTTTTTTTTTTTTTTT..TT
TTTTTTTTTTTTTTTTTTTT
'''.strip('\n').split('\n')
BH, BW = len(BLOECKE), len(BLOECKE[0])
assert all(len(r) == BW for r in BLOECKE)
W, H = 2 * BW, 2 * BH
FELDER = {}
for x, y in ((14, 3), (15, 4), (22, 3), (23, 4), (13, 8), (14, 9), (21, 9), (22, 8), (24, 6), (16, 5), (21, 5),
             (17, 10), (20, 10)):
    FELDER[x, y] = 'f'
for x in (16, 17): FELDER[x, 12] = 'L'

def blk(bx, by):
    if bx < 0 or by < 0 or bx >= BW or by >= BH: return 'T'
    return BLOECKE[by][bx]
def baum(bx, by): return blk(bx, by) == 'T'

M = {}
for by in range(BH):
    for bx in range(BW):
        x, y = 2 * bx, 2 * by
        k = blk(bx, by)
        if k == 'T':
            frei_o, frei_u, frei_l, frei_r = not baum(bx, by - 1), not baum(bx, by + 1), not baum(bx - 1, by), not baum(bx + 1, by)
            M[x, y] = 0x1D6 if frei_o and frei_l else 0x1D4
            M[x + 1, y] = 0x1D7 if frei_o and frei_r else 0x1D5
            if frei_u:
                M[x, y + 1] = 0x1E6 if frei_l else 0x1E4
                M[x + 1, y + 1] = 0x1E7 if frei_r else 0x1E5
            else:
                M[x, y + 1], M[x + 1, y + 1] = 0x1DC, 0x1DD
            for dx in (0, 1):
                for dy in (0, 1): M[x + dx, y + dy] |= 1 << 10   # Kollision
        else:
            g = 0x00D if k == ',' else 0x001
            for dx in (0, 1):
                for dy in (0, 1): M[x + dx, y + dy] = g
            if baum(bx, by + 1):                          # Kronen des Baums darunter ragen in die untere Zeile
                M[x, y + 1] = 0x1C6 if k == ',' else 0x1CE
                M[x + 1, y + 1] = 0x1C7 if k == ',' else 0x1CF
for (x, y), k in FELDER.items():
    assert not M[x, y] & 0xC00, ('Feld auf Baum', x, y)
    if k == 'f': M[x, y] = 0x004
    elif k == 'L':
        l, r = FELDER.get((x - 1, y)) == 'L', FELDER.get((x + 1, y)) == 'L'
        M[x, y] = 0x087 if l and r else 0x0D6 if l else 0x0D5 if r else 0x087
        M[x, y] |= 1 << 10                            # Kollision wie im Bluetenburgwald; Sprung ueber das Verhalten
d = root + '/data/layouts/Uhlenwald'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y] | 3 << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(open(root + '/data/layouts/PetalburgWoods/border.bin', 'rb').read())
print('Uhlenwald', W, 'x', H)
