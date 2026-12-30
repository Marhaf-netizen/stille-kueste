# Erzeugt data/layouts/Funkhoehe/{map,border}.bin (v2.2): Station auf der Klippe, General + Fortree.
# Die Funkstation ist das Wetterinstitut von Route 119 (aus deren map.bin aufgestempelt, Hoehe 4 -> 3),
# Center und Laden sind General-Metatiles wie in Baumhausen. Meer im Westen, Land eine Stufe hoeher.
# Die untersten 8 Zeilen bestehen nur aus General-Metatiles (Kartenuebergang zur Windheide, Weg x 10-12, Versatz 0).
# v2.4: Weg links bis an die LANDESTELLE (x 3, y 14-15) verlaengert, dort geht es aufs Meer (SEEWEG).
# v2.5.13.2: Unten kein Kartenuebergang mehr zur Windheide, sondern der Ausgang der SALZGROTTE: Felshuegel H
# (x 9-13, y 17-20, wie der der Wuestenruine) mit dem Eingang (11,20), davor ein Sandweg um den Huegel herum
# (x 8 und 14, y 16-21, unten Zeile 21) zurueck auf den Weg nach oben.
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
~~~.,,,,=======.,,,,..TT
~~~.,,,,=HHHHH=.,,,,..TT
~~~.,,,,=HHHHH=.,,,,.TTT
~~~~.,,,=HHHHH=.,,,,.TTT
~~~~....=HHHHH=......TTT
~~~~TTTT=======TTTTTTTTT
'''.strip('\n').split('\n')
KARTE = [r[:24] for r in KARTE]
H, W = len(KARTE), 24
for y in range(1, 9): KARTE[y] = KARTE[y][:21] + 'TTT'
# v2.5.13.1 (Wunsch des Nutzers, 30.12.2026): kleiner Strand s (x 1-3, y 9-13) unter der Klippe links vom Center,
# Treppe hinunter (2-3, 8) von einem Klippenvorsprung (x 2-3, y 6-8) aus.
def setze(x, y, c):
    KARTE[y] = KARTE[y][:x] + c + KARTE[y][x + 1:]
for y in (6, 7, 8):
    for x in (2, 3): setze(x, y, '.')
for y in range(9, 14):
    for x in (1, 2, 3): setze(x, y, 's')
TREPPE = ((2, 8), (3, 8))
assert all(len(r) == W for r in KARTE), [(i, len(r)) for i, r in enumerate(KARTE) if len(r) != W]
STATION, CENTER, LADEN = (6, 1), (6, 10), (16, 10)     # v2.5.13.1: Center von x 3 auf x 5 (stand auf der Uferkante); v2.5.13.4: auf x 6, eine Reihe Gras zur Klippe     # Station 11 x 8, Tuer bei (11, 7)

def at(x, y):
    if x < 0: return '~'
    if x >= W: return 'T'
    if y >= H: return 'T'
    if y < 0: return 'T'
    return KARTE[y][x]
wasser = lambda x, y: at(x, y) == '~'
sand = lambda x, y: at(x, y) == 's'
unten = lambda x, y: at(x, y) in '~s'
def baum(x, y):   # v2.4.2: Baum, der auch als Baum gezeichnet wird (nicht Uferkante)
    return at(x, y) == 'T' and not any(wasser(x + a, y + b) for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0), (-1, 1), (1, 1)))
M = {}
EW = (0x17A, 0x17C, 0x182, 0x079, 0x184, 0x172, 0x173, 0x174)
ES = (0x088, 0x08A, 0x090, 0x091, 0x092, 0x080, 0x081, 0x082)   # v2.5.13.1: Kante zum Strand (wie am Klippenpfad)
for y in range(H):
    for x in range(W):
        k = KARTE[y][x]
        if k == '~':
            sn, sw_, se, snw, sne = sand(x, y - 1), sand(x - 1, y), sand(x + 1, y), sand(x - 1, y - 1), sand(x + 1, y - 1)
            if sn or sw_ or se or snw or sne:              # Wasser am Strand (Kanten wie im Watt bei Ebbe)
                m = 0x146 if sn and sw_ else 0x145 if sn and se else 0x12C if sn else (0x125 if snw else 0x11D) if sw_ \
                    else (0x123 if sne else 0x11B) if se else 0x12D if snw else 0x12B
                M[x, y] = [m, 0, 1]; continue
            M[x, y] = [0x170, 0, 1]; continue
        if k == 's':
            M[x, y] = [0x11C if not sand(x, y - 1) else 0x124, 0, 3]; continue
        if (x, y) in TREPPE: M[x, y] = [0x0AF if (x, y) == TREPPE[0] else 0x0CF, 0, 3]; continue
        n, s, w, e = unten(x, y - 1), unten(x, y + 1), unten(x - 1, y), unten(x + 1, y)
        if n or s or w or e:
            nb = (x, y + 1) if s else (x - 1, y) if w else (x + 1, y) if e else (x, y - 1)
            E = EW if wasser(*nb) else ES
            m = (E[2] if w else E[4] if e else E[3]) if s else (E[5] if w else E[7] if e else E[6]) if n else (E[0] if w else E[1])
            M[x, y] = [m, 1, 3]; continue
        if wasser(x - 1, y + 1): M[x, y] = [0x089, 1, 3]; continue
        if wasser(x + 1, y + 1): M[x, y] = [0x074, 1, 3]; continue
        if sand(x - 1, y + 1): M[x, y] = [0x08B, 1, 3]; continue
        if sand(x + 1, y + 1): M[x, y] = [0x083, 1, 3]; continue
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

# v2.5.13.4: Klippen- und Felskacheln unter dem Dach der Station entfernt danach tools/claude/freistellen.py.
r4 = lambda a: list(range(a, a + 4))
def stamp(x, y, rows, free=()):
    for j, r in enumerate(rows):
        for i, m in enumerate(r): M[x + i, y + j] = [m, 0 if m in free else 1, 0]
stamp(*CENTER, [r4(0x048), r4(0x050), r4(0x058), r4(0x060)], {0x061})
stamp(*LADEN, [[0x028, 0x029, 0x029, 0x02B], r4(0x030), r4(0x038), [0x060, 0x041, 0x042, 0x043]], {0x041})

# v2.5.13.2: Felshuegel mit dem Ausgang der SALZGROTTE (5 x 4, aus Route 111 um die Wuestenruine)
HUEGEL = [[0x121, 0x080, 0x081, 0x0A4, 0x121], [0x080, 0x073, 0x071, 0x075, 0x0A4],
          [0x088, 0x07B, 0x064, 0x07D, 0x08A], [0x090, 0x079, 0x0A7, 0x079, 0x092]]
for j, r in enumerate(HUEGEL):
    for i, m in enumerate(r):
        M[9 + i, 17 + j] = [m, 0 if m in (0x121, 0x0A7) else 1, 3 if m in (0x121, 0x0A7) else 0]
assert all(M[x, y][0] < 0x200 for y in range(H - 8, H) for x in range(W))
tuer = (sx + 5, sy + 6)
print('Stationstuer', tuer, 'Metatile 0x%03X' % M[tuer][0], 'Kollision', M[tuer][1], '| Center-Tuer', (CENTER[0] + 1, CENTER[1] + 3),
      '| Laden-Tuer', (LADEN[0] + 1, LADEN[1] + 3))
d = root + '/data/layouts/Funkhoehe'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x0C6 | 0x400 | 0x3000] * 4))
print('Funkhoehe', W, 'x', H)
