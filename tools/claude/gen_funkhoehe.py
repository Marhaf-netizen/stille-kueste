# Erzeugt data/layouts/Funkhoehe/{map,border}.bin (v2.2): Station auf der Klippe, General + Fortree.
# Die Funkstation ist das Wetterinstitut von Route 119 (aus deren map.bin aufgestempelt, Hoehe 4 -> 3),
# Center und Laden sind General-Metatiles wie in Baumhausen. Meer im Westen, Land eine Stufe hoeher.
# Die untersten 8 Zeilen bestehen nur aus General-Metatiles (Kartenuebergang zur Windheide, Weg x 10-12, Versatz 0).
# v2.4: Weg links bis an die LANDESTELLE (x 3, y 14-15) verlaengert, dort geht es aufs Meer (SEEWEG).
# usage: gen_funkhoehe.py ROOT
import sys, struct, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
root = sys.argv[1]
# ~ Meer  . Gras  , hohes Gras  = Weg  T Baum  S Schild  F Zaun (Holz)  (Gebaeude werden aufgestempelt)
KARTE = '''
~~~~TTTTTTTTTTTTTTTTTTTT
~~~.......................
~~~.......................
~~~.......................
~~~.......................
~~~.......................
~~~.......................
~~~.......................
~~~.......................
~~~.......===.........TT
~~~.......===.........TT
~~~.......===.........TT
~~~.......===.........TT
~~~.......===.........TT
~~~.================..TT
~~~.......===.S.......TT
~~~.,,,,..===...,,,,..TT
~~~.,,,,..===...,,,,..TT
~~~.,,,,..===...,,,,.TTT
~~~~.,,,..===...,,,,.TTT
~~~~......===........TTT
~~~~TTTTTT===TTTTTTTTTTT
'''.strip('\n').split('\n')
KARTE = [r[:24] for r in KARTE]
H, W = len(KARTE), 24
for y in range(1, 9): KARTE[y] = KARTE[y][:21] + 'TTT'
assert all(len(r) == W for r in KARTE), [(i, len(r)) for i, r in enumerate(KARTE) if len(r) != W]
STATION, CENTER, LADEN = (6, 1), (3, 10), (16, 10)     # Station 11 x 8, Tuer bei (11, 7)

def at(x, y):
    if x < 0: return '~'
    if x >= W: return 'T'
    if y >= H: return '=' if 10 <= x <= 12 else 'T'
    if y < 0: return 'T'
    return KARTE[y][x]
wasser = lambda x, y: at(x, y) == '~'
def baum(x, y):   # v2.4.2: Baum, der auch als Baum gezeichnet wird (nicht Uferkante)
    return at(x, y) == 'T' and not any(wasser(x + a, y + b) for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0), (-1, 1), (1, 1)))
M = {}
EW = (0x17A, 0x17C, 0x182, 0x079, 0x184, 0x172, 0x173, 0x174)
for y in range(H):
    for x in range(W):
        k = KARTE[y][x]
        if k == '~': M[x, y] = [0x170, 0, 1]; continue
        n, s, w, e = wasser(x, y - 1), wasser(x, y + 1), wasser(x - 1, y), wasser(x + 1, y)
        if n or s or w or e:
            m = (EW[2] if w else EW[4] if e else EW[3]) if s else (EW[5] if w else EW[7] if e else EW[6]) if n else (EW[0] if w else EW[1])
            M[x, y] = [m, 1, 3]; continue
        if wasser(x - 1, y + 1): M[x, y] = [0x089, 1, 3]; continue
        if wasser(x + 1, y + 1): M[x, y] = [0x074, 1, 3]; continue
        if k == 'T': M[x, y] = [baeume.general(x, y, baum(x, y - 1), baum(x, y + 1)), 1, 3]   # v2.4.2
        elif k == ',': M[x, y] = [0x00D, 0, 3]
        elif k == 'S': M[x, y] = [0x003, 1, 3]
        elif k == '=':
            p = lambda c: c == '='
            N, S, L, R = not p(at(x, y - 1)), not p(at(x, y + 1)), not p(at(x - 1, y)), not p(at(x + 1, y))
            m = 0x118 if N and L else 0x11A if N and R else 0x119 if N else 0x128 if S and L else 0x12A if S and R else 0x129 if S \
                else 0x120 if L else 0x122 if R else 0x121
            M[x, y] = [m, 0, 3]
        else: M[x, y] = [0x001, 0, 3]

# v2.4: LANDESTELLE links am Weg (x 3, y 14-15): statt der Klippenkante offenes Wasser (Hoehe 1),
# damit man mit KLIPPs LAPRAS von (4, 14) aus aufs Meer surfen und wieder anlegen kann.
for ly in (14, 15):
    M[3, ly] = [0x170, 0, 1]

# Wetterinstitut von Route 119 (x 1-11, y 26-33) als Funkstation; Baeume und Kanten dort werden zu Gras
src = open(root + '/data/layouts/Route119/map.bin', 'rb').read()
def r119(x, y): return struct.unpack_from('<H', src, (y * 40 + x) * 2)[0]
sx, sy = STATION
for j in range(8):
    for i in range(11):
        v = r119(1 + i, 26 + j); m, c, z = v & 0x3FF, v >> 10 & 3, v >> 12
        if m < 0x200 and m not in (0x003,): m, c, z = 0x001, 0, 3       # Gras statt Baum/Klippe (Schild bleibt)
        if z == 4: z = 3
        M[sx + i, sy + j] = [m, c, z]
r4 = lambda a: list(range(a, a + 4))
def stamp(x, y, rows, free=()):
    for j, r in enumerate(rows):
        for i, m in enumerate(r): M[x + i, y + j] = [m, 0 if m in free else 1, 0]
stamp(*CENTER, [r4(0x048), r4(0x050), r4(0x058), r4(0x060)], {0x061})
stamp(*LADEN, [[0x028, 0x029, 0x029, 0x02B], r4(0x030), r4(0x038), [0x060, 0x041, 0x042, 0x043]], {0x041})

assert all(M[x, y][0] < 0x200 for y in range(H - 8, H) for x in range(W))
tuer = (sx + 5, sy + 6)
print('Stationstuer', tuer, 'Metatile 0x%03X' % M[tuer][0], 'Kollision', M[tuer][1], '| Center-Tuer', (CENTER[0] + 1, CENTER[1] + 3),
      '| Laden-Tuer', (LADEN[0] + 1, LADEN[1] + 3))
d = root + '/data/layouts/Funkhoehe'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x0C6 | 0x400 | 0x3000] * 4))
print('Funkhoehe', W, 'x', H)
