# Erzeugt data/layouts/Deichweg/{map,border}.bin (General + Dewford, seit v2.4.4; vorher Mauville) aus der ASCII-Karte unten.
# Land liegt eine Stufe ueber dem Meer; die Kante zum Wasser (der Deich) setzt das Skript.
# Der Sandweg muendet unten bei x 9-11 auf die Strasse von Ankerbrueck (Verbindung mit Versatz 0).
# v2.3.12: unten rechts eine zugewachsene Lichtung (x 14-16, y 40-41); Gestruepp (ZERSCHNEIDER) auf (13,40) in map.json.
# v2.3.13: Abzweigung nach Osten in den Uhlenwald (Sandweg y 27-28 bis x 20, Wiese bis zum Rand, Schild (11,26));
#          rechts mit MAP_UHLENWALD verbunden (Versatz 1).
# usage: gen_deichweg.py ROOT
import sys, struct, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
root = sys.argv[1]
# ~ Meer  . Gras  , hohes Gras  = Sandweg  T Baum  f Blumen  S Schild  P Weide (Zaun am Rand)
KARTE = '''
~~~~~..===..TTTTTTTTTTTT
~~~~~..===..TTTTTTTTTTTT
~~~~~..===...,,,,TTTTTTT
~~~~~..===...,,,,,..TTTT
~~~~~..===..,,,,,,...TTT
~~~~~..===..,,,,,....TTT
~~~~~..===S.....f....TTT
~~~~~..===..........fTTT
~~~~~..===...........TTT
~~~~~..===...........TTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===..PPPPPPPPPPTT
~~~~~..===.SPPPPPPPPPPTT
~~~~~..==============...
~~~~~..==============...
~~~~~..===..,,,,,,...TTT
~~~~~..===..,,,,,,..TTTT
~~~~~..===..........TTTT
~~~~~..=====....f..TTTTT
~~~~~..=====......TTTTTT
~~~~~,,..===......TTTTTT
~~~~~,,..===......TTTTTT
~~~~~,,,.===.......TTTTT
~~~~~,,,.===.......TTTTT
~~~~~~..T===.TTTTTT.....
~~~~~~TTT===.TTTTTT~~~~~
~TTTTTTT.===....TTT~~~~~
~TTTTTTT.===T...TTT~~~~~
~TTTTTTT.===TTTTTTT~~~~~
~TTTTTTT.===.TTTTTT~~~~~
'''.strip('\n').split('\n')
H, W = len(KARTE), len(KARTE[0])
assert all(len(r) == W for r in KARTE), [len(r) for r in KARTE]
PEN = (12, 10, 21, 26)                                # Zaun um die Weide (x0, y0, x1, y1)
GATE = [(12, 17), (12, 18)]                           # Tor im Westzaun

def at(x, y):
    if x < 0: return '~'
    if y >= H: return '=' if 9 <= x <= 11 else KARTE[H - 1][min(x, W - 1)]
    if y < 0: return '=' if 7 <= x <= 9 else KARTE[0][min(x, W - 1)]
    return KARTE[y][min(x, W - 1)]
wasser = lambda x, y: at(x, y) == '~'
def baum(x, y):   # v2.4.2: Baum, der auch als Baum gezeichnet wird (nicht Deichkante)
    return at(x, y) == 'T' and not any(wasser(x + a, y + b) for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0), (-1, 1), (1, 1)))
M = {}
EW = (0x17A, 0x17C, 0x182, 0x079, 0x184, 0x172, 0x173, 0x174)   # Kante zum Wasser: L R UL U UR OL O OR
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
        elif k == 'f': M[x, y] = [0x004, 0, 3]
        elif k == 'S': M[x, y] = [0x003, 1, 3]
        elif k == '=':
            p = lambda c: c == '='
            N, S, L, R = not p(at(x, y - 1)), not p(at(x, y + 1)), not p(at(x - 1, y)), not p(at(x + 1, y))
            m = 0x118 if N and L else 0x11A if N and R else 0x119 if N else 0x128 if S and L else 0x12A if S and R else 0x129 if S \
                else 0x120 if L else 0x122 if R else 0x121
            M[x, y] = [m, 0, 3]
        else: M[x, y] = [0x001, 0, 3]                 # Gras, auch innen auf der Weide
x0, y0, x1, y1 = PEN
for x in range(x0, x1 + 1):
    M[x, y0] = [0x138 if x == x0 else 0x13A if x == x1 else 0x149, 1, 3]
    M[x, y1] = [0x148 if x == x0 else 0x14A if x == x1 else 0x149, 1, 3]
for y in range(y0 + 1, y1):
    M[x0, y] = [0x140, 1, 3]; M[x1, y] = [0x142, 1, 3]
for x, y in GATE: M[x, y] = [0x001, 0, 3]
for x, y in ((14, 21), (15, 21), (16, 22), (15, 22), (19, 23), (18, 23), (19, 24), (14, 24), (15, 24)): M[x, y] = [0x00D, 0, 3]  # Gras auf der Weide

d = root + '/data/layouts/Deichweg'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x1170 | 0x400] * 4))
print('Deichweg', W, 'x', H)
