# Erzeugt data/layouts/Windheide/{map,border}.bin (v2.2): Route von Salzhoeft nach Norden zur Funkhoehe.
# Tilesets General + gTileset_Salzhoeft: Die untersten Zeilen (ab UNTEN) nehmen Wald, Boden und Bohlenweg von
# Salzhoeft, damit der Kartenuebergang dort stimmt (der verbundene Teil von Salzhoeft wird mit dem Tileset dieser
# Karte gezeichnet und umgekehrt). Alles darueber besteht nur aus General-Metatiles, damit der Uebergang oben zur
# Funkhoehe (General + Fortree) passt. Land liegt eine Stufe ueber dem Meer; die Kante setzt das Skript wie am Deichweg.
# Unten muendet der Weg bei x 21-22 in Salzhoeft, oben bei x 10-12 in die Funkhoehe (beide Versatz 0).
# v2.3.12: links eine Nische (7-9,16) hinter einem rissigen Felsen (9,16, ZERTRUEMMERER), rechts eine Nische (20-22,10 und 21,9)
# hinter einem Findling (20,10, STAERKE: zweimal nach rechts schieben); Objekte in map.json.
# v2.5.13.2: Oben kein Kartenuebergang mehr zur Funkhoehe, sondern der Eingang der SALZGROTTE: kleiner Felshuegel
# H (x 9-13, y 0-3) wie der der Wuestenruine (Route 111, General-Metatiles) auf Sand, Eingang (11,3) = Warp in map.json.
# usage: gen_windheide.py ROOT
import sys, struct, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
root = sys.argv[1]
# ~ Meer  . Heide  , hohes Gras  = Weg  T Baum  S Schild
KARTE = '''
~~~~~~TTTHHHHHTTTTTTTTTT
~~~~~~TT=HHHHH=TTTTTTTTT
~~~~~~.T=HHHHH=.,,,,TTTT
~~~~~~..=HHHHH=.,,,,,TTT
~~~~~~,,..===...,,,,TTTT
~~~~~~,,,.===......TTTTT
~~~~~~,,,.===S.....TTTTT
~~~~~~....======...TTTTT
~~~~~~.......===...TTTTT
~~~~~~~......===....T.TT
~~~~~~~..,,,,===.......T
~~~~~~~..,,,,===,,,,,TTT
~~~~~~~..,,,,===,,,,,TTT
~~~~~~~......===,,,,,TTT
~~~~~~~TT....===.....TTT
~~~~~~T.T....===....TTTT
~~~~~~T...=======...TTTT
~~~~~~TTTT===TTTTT..TTTT
~~~~~~~.TT===TTTTT..TTTT
~~~~~~~...===TTTT,,,TTTT
~~~~~~~,,,===TTTT,,,,TTT
~~~~~~~,,,===.....,,,TTT
~~~~~~~,,,===.........TT
~~~~~~~...==========..TT
~~~~~~~~..........===.TT
~~~~~~~~...,,,,...===.TT
~~~~~~~~...,,,,...===.TT
~~~~~~~~...,,,,...===.TT
~~~~~~~~..........===.TT
~~~~~~~~TTTT......===.TT
~~~~~~~TTTTT......===.TT
~~~~~~~TT,,,,.....===.TT
~~~~~~~TT,,,,,....===.TT
~~~~~~~TT,,,,,....===.TT
~~~~~~~TT.........===.TT
~~~~~~~TTTT.......===.TT
~~~~~~TTTTTT.......====T
~~~~~~TTTTTT.........==T
TTTTTTTTTTTTTTTTTTTTT==T
TTTTTTTTTTTTTTTTTTTTT==T
TTTTTTTTTTTTTTTTTTTTT==T
TTTTTTTTTTTTTTTTTTTTT==T
TTTTTTTTTTTTTTTTTTTTT==T
TTTTTTTTTTTTTTTTTTTTT==T
'''.strip('\n').split('\n')
H, W = len(KARTE), len(KARTE[0])
assert all(len(r) == W for r in KARTE), [(i, len(r)) for i, r in enumerate(KARTE) if len(r) != W]
UNTEN = 38                                            # ab hier Metatiles aus Salzhoeft

def at(x, y):
    if x < 0: return '~' if y < UNTEN else 'T'
    if x >= W: return 'T'
    if y >= H: return '=' if x in (21, 22) else 'T'
    if y < 0: return 'T'
    return KARTE[y][x]
wasser = lambda x, y: at(x, y) == '~'
def baum(x, y):   # v2.4.2: Baum, der auch als Baum gezeichnet wird (nicht Uferkante)
    return at(x, y) == 'T' and y < UNTEN and not any(wasser(x + a, y + b) for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0), (-1, 1), (1, 1)))
M = {}
EW = (0x17A, 0x17C, 0x182, 0x079, 0x184, 0x172, 0x173, 0x174)   # Kante zum Wasser: L R UL U UR OL O OR
for y in range(H):
    for x in range(W):
        k = KARTE[y][x]
        if y >= UNTEN:                                # Salzhoeft-Stil (Wald, Bohlen-/Sandweg wie dort)
            if k == 'T':
                m = baeume.zweibreit(x, y, lambda a, b: 0 <= a < W and b >= UNTEN and at(a, b) == 'T')   # v2.4.2
                M[x, y] = [m, 1, 3]
            else:
                L, R = at(x - 1, y) != '=', at(x + 1, y) != '='
                M[x, y] = [0x2F0 if L else 0x2F2 if R else 0x2F1, 0, 3]
            continue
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
# v2.5.13: HARDERs Huette (4 x 4, Haus wie in Fennhusen, gleiche Metatile-Nummern im Salzhoeft-Tileset) im Gras
# rechts vom Weg; Tuer (17,14) begehbar, Warp in map.json nach MAP_WINDHEIDE_HUETTE. Weit weg von beiden
# Kartenuebergaengen, darum duerfen hier Secondary-Metatiles stehen.
HUETTE = (16, 11)
HAUS = [[0x322, 0x323, 0x323, 0x324], [0x285, 0x286, 0x286, 0x287], [0x28D, 0x29D, 0x29E, 0x28F], [0x295, 0x2A5, 0x2A6, 0x297]]
for j, r in enumerate(HAUS):
    for i, m in enumerate(r):
        M[HUETTE[0] + i, HUETTE[1] + j] = [m, 0 if m == 0x2A5 else 1, 0]
huette = lambda x, y: HUETTE[0] <= x < HUETTE[0] + 4 and HUETTE[1] <= y < HUETTE[1] + 4
# v2.5.13.2: Felshuegel mit dem Eingang der SALZGROTTE (5 x 4, aus Route 111 um die Wuestenruine)
HUEGEL = [[0x121, 0x080, 0x081, 0x0A4, 0x121], [0x080, 0x073, 0x071, 0x075, 0x0A4],
          [0x088, 0x07B, 0x064, 0x07D, 0x08A], [0x090, 0x079, 0x0A7, 0x079, 0x092]]
for j, r in enumerate(HUEGEL):
    for i, m in enumerate(r):
        M[9 + i, j] = [m, 0 if m in (0x121, 0x0A7) else 1, 3 if m in (0x121, 0x0A7) else 0]
assert all(M[x, y][0] < 0x200 for y in range(8) for x in range(W))
assert all(M[x, y][0] < 0x200 or y >= UNTEN or huette(x, y) for y in range(H) for x in range(W))

d = root + '/data/layouts/Windheide'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x0C6 | 0x400 | 0x3000] * 4))
print('Windheide', W, 'x', H)
