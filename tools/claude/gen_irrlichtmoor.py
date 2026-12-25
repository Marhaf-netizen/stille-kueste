# Erzeugt data/layouts/Irrlichtmoor/{map,border}.bin (General + gTileset_Fennhusen, dieselben Metatiles wie Fennhusen).
# Unten ist die Karte mit Fennhusen verbunden (Weg x 7-9, Versatz 0). Der Bohlenweg (x 11) fuehrt durch drei
# Gabelungen; in jeder ist nur ein Zweig sicher, auf den anderen liegt ein Trigger "Graben" (in map.json).
# Oben die Huette der TIEFE (Tuer = Warp in MAP_IRRLICHTMOOR_VERSTECK); seit v1.8 fuehrt rechts daneben
# ein Bohlenweg (x 15-17) nach Salzhoeft (Verbindung oben, Versatz 0).
# v2.3.12: unten rechts die alte Torfinsel (x 19-22, y 39-40) mit Bohlen (17-18,40); Gestruepp (ZERSCHNEIDER) auf (18,40) in map.json.
# usage: gen_irrlichtmoor.py ROOT
import sys, struct, os
root = sys.argv[1]
# ~ Moorwasser  . Moorboden  , hohes Gras  b Bulten  f Kraut  = Bohlenweg  T Wald  S Schild  H Huette
OBEN = '''
~~~~~~~~~~~~~~~===~~~~~~
~~~~~~~~~~~~~~~===~~~~~~
~~~~~~...bHHHH.b..~~~~~~
~~~~~.....HHHH......~~~~
~~~~~..,,.HHHH...,,.~~~~
~~~~~.,,,.HHHH..,,,.~~~~
~~~~~~.,,..=....,,.~~~~~
~~~~~~~....=.....~~~~~~~
~~~~~~~~~..=..~~~~~~~~~~
~~~~~~~~~~~=~~~~~~~~~~~~
'''
UNTEN = '''
~~~~~~~~~..=..~~~~~....~
~~~~~~,,,..=..,,,==....~
~~~~~,,,,..=...,,,,~~~~~
~~~~,,,,b..=..b.,,,,~~~~
~~~.,,,....=......,,.~~~
TT..,,,=====.....,,,..TT
TT.,,,.===....b..,,,.TTT
TT..,,.===..........TTTT
TTT....===.....b..TTTTTT
TTTTTTT===S.TTTTTTTTTTTT
TTTTTTT===TTTTTTTTTTTTTT
'''
W = 24
GABELN = [(10, 17, (5, 11, 17)), (20, 27, (7, 15)), (30, 37, (7, 15))]   # (Balken oben, Balken unten, Zweige)
rows = OBEN.strip('\n').split('\n')
y = len(rows)
for top, bot, xs in GABELN:
    while y < top: rows.append('~' * 11 + '=' + '~' * 12); y += 1
    for yy in range(top, bot + 1):
        r = ['~'] * W
        if yy in (top, bot):
            for x in range(xs[0], xs[-1] + 1): r[x] = '='
        else:
            for x in xs: r[x] = '='
        rows.append(''.join(r)); y += 1
rows.append('~' * 11 + '=' + '~' * 12)
rows += UNTEN.strip('\n').split('\n')
KARTE = rows
H = len(KARTE)
assert all(len(r) == W for r in KARTE), [(i, len(r)) for i, r in enumerate(KARTE) if len(r) != W]

def at(x, y): return KARTE[min(max(y, 0), H - 1)][min(max(x, 0), W - 1)]
M = {}
def put(x, y, m, c=1, z=3): M[x, y] = [m, c, z]
for y in range(H):
    for x in range(W):
        k = KARTE[y][x]
        if k == '~': put(x, y, 0x170, 1, 3)                       # Wasser, nicht begehbar; Hoehe 3, damit man die Lichter ansprechen kann
        elif k == 'T':
            o, u = at(x, y - 1) == 'T', at(x, y + 1) == 'T' or y == H - 1
            l = x % 2 == 0
            put(x, y, (0x26B if l else 0x26C) if o and u else (0x206 if l else 0x207) if u else (0x273 if l else 0x274))
        elif k == ',': put(x, y, 0x00D, 0)                        # hohes Gras (General)
        elif k == 'b': put(x, y, 0x29F, 0)
        elif k == 'f': put(x, y, 0x2A7, 0)
        elif k == 'S': put(x, y, 0x003)
        elif k == '=': put(x, y, 0x2F1, 0)
        else: put(x, y, 0x279, 0)
HUETTE = (10, 2)
HAUS = [[0x322, 0x323, 0x323, 0x324], [0x285, 0x286, 0x286, 0x287], [0x28D, 0x29D, 0x29E, 0x28F], [0x295, 0x2A5, 0x2A6, 0x297]]
for j, r in enumerate(HAUS):
    for i, m in enumerate(r): put(HUETTE[0] + i, HUETTE[1] + j, m, 1, 0)
print('Huettentuer', (HUETTE[0] + 1, HUETTE[1] + 3))
for top, bot, xs in GABELN: print('Gabel', top, bot, 'Zweige x', xs)

d = root + '/data/layouts/Irrlichtmoor'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x170 | 0x400 | 0x1000] * 4))
print('Irrlichtmoor', W, 'x', H)
