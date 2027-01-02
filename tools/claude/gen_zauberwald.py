# 02.01.2027 (Wunsch des Nutzers): FEENWALD als Zauberwald, abgesetzt vom BLÜTENPFAD.
# Erzeugt das Tileset gTileset_Zauberwald (data/tilesets/secondary/zauberwald, neu aufgebaut) und
# data/layouts/Feenwald/{map,border}.bin.
#  - Bäume: die großen General-Bäume (0x1D4 ...) mit Palette 12 in Lila statt Rosa.
#  - Wiese: eigene Metatiles mit Palette 9 (helleres, silbriges Grün) für Gras, hohes Gras, Blumen und die
#    Übergänge unter den Bäumen; Blumen weiß (Palette 8), rosa (10), lila (11).
#  - Pilzkreise (Feenringe) und leuchtende Pilze am Waldrand (Palette 7), funkelnde Lichter auf der Wiese
#    (Palette 7, Kacheln 0-1 des Secondary, Animation anim/funkeln/0-3.png in src/tileset_anims.c).
#  - Oben die Szene mit Fluss, Felswand (Kalkstein mit Moos und Efeu, Palette 6), Wasserfall (General, animiert),
#    Teich mit grasigem Ufer und dem flachen, moosigen MEW-STEIN im Teich (Felder (19-20, 9-10), Nachspiel N8).
#    Die Szene ist Pixel für Pixel gemalt: Wasser bleibt unten (General-Wasser, animiert), Ufer und Fels liegen
#    in der oberen Ebene darüber.
#  - Die linken 8 Spalten nur General-Metatiles (Kartenübergang zum BLÜTENPFAD, dessen rechte 8 Spalten
#    ebenfalls nur General sind): dazwischen liegt ein grüner Waldsaum.
# usage: gen_zauberwald.py ROOT [VORSCHAU.png]
import sys, struct, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
from PIL import Image
root = sys.argv[1]
VORSCHAU = sys.argv[2] if len(sys.argv) > 2 else None
ZIEL = root + '/data/tilesets/secondary/zauberwald'
GEN = root + '/data/tilesets/primary/general'
os.makedirs(ZIEL + '/palettes', exist_ok=True); os.makedirs(ZIEL + '/anim/funkeln', exist_ok=True)

def lies_pal(p): return [tuple(map(int, l.split())) for l in open(p).read().split('\n')[3:19]]
def schreib_pal(p, farben):
    open(p, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % tuple(c) for c in farben))
def hell(c): return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
def verlauf(t, a, b): return tuple(int(a[k] + t * (b[k] - a[k])) for k in range(3))

# ---------------------------------------------------------------- Paletten
P2 = lies_pal(GEN + '/palettes/02.pal')
WIESE = {13: (112, 188, 166), 14: (62, 150, 124), 12: (196, 230, 216), 15: (78, 148, 128), 4: (34, 70, 64)}
P9 = list(P2)
for i, c in WIESE.items(): P9[i] = c
def blumenpal(a, b, c):
    p = list(P9); p[9], p[10], p[11] = a, b, c; return p
P8 = blumenpal((244, 246, 255), (160, 184, 232), (255, 255, 255))      # weiß-blau
P10 = blumenpal((246, 120, 186), (200, 70, 140), (255, 214, 236))      # rosa
P11 = blumenpal((160, 120, 240), (110, 80, 200), (222, 208, 255))      # lila
R12 = lies_pal(root + '/data/tilesets/secondary/rustboro/palettes/12.pal')
P12 = list(R12)
gruen = [2, 3, 4, 5, 6, 7, 8, 9, 10]
hs = [hell(R12[i]) for i in gruen]; lo, hi = min(hs), max(hs)
for i in gruen:
    t = (hell(R12[i]) - lo) / (hi - lo)
    P12[i] = verlauf(t ** 0.75, (66, 34, 112), (228, 208, 255))
P12[1], P12[15] = WIESE[13], WIESE[15]                                    # Gras um den Stamm
# Palette 6: Fels, Moos, Ufer
P6 = [(0, 0, 0), (34, 28, 46), (74, 70, 92), (110, 106, 130), (148, 146, 168), (190, 190, 206),
      (40, 92, 76), (70, 136, 108), (124, 186, 146), WIESE[13], WIESE[15], WIESE[12],
      (234, 242, 255), (150, 196, 232), (204, 156, 244), (134, 88, 196)]
# Palette 7: Pilze und Funkeln
P7 = [(0, 0, 0), (40, 30, 52), (238, 232, 222), (190, 180, 170), (196, 112, 232), (130, 60, 172),
      (244, 204, 255), (104, 232, 222), (36, 160, 164), (214, 255, 250), (255, 255, 255), (255, 240, 168),
      (232, 204, 255), (170, 150, 220), WIESE[13], WIESE[15]]
LEER = [(0, 0, 0)] * 16
PALS = {6: P6, 7: P7, 8: P8, 9: P9, 10: P10, 11: P11, 12: P12}
for i in range(16): schreib_pal(ZIEL + '/palettes/%02d.pal' % i, PALS.get(i, P9 if i < 13 else LEER))

# ---------------------------------------------------------------- Kacheln und Metatiles
GMT = open(GEN + '/metatiles.bin', 'rb').read(); GAT = open(GEN + '/metatile_attributes.bin', 'rb').read()
def gmeta(m): return list(struct.unpack_from('<8H', GMT, 16 * m)), struct.unpack_from('<H', GAT, 2 * m)[0]
kacheln = []; nr = {}
def flip(t, h, v): return tuple(t[(7 - y if v else y) * 8 + (7 - x if h else x)] for y in range(8) for x in range(8))
def kachel(t, fest=False):
    """8x8 (Palettenindizes) -> Eintrag ohne Palette; leere Kachel = 0 (Primär-Kachel 0, durchsichtig)."""
    if not fest and not any(t): return 0
    if not fest:
        for h in (0, 1):
            for v in (0, 1):
                f = flip(t, h, v)
                if f in nr: return nr[f] | h << 10 | v << 11
    i = 512 + len(kacheln); kacheln.append(t)
    if not fest: nr[t] = i
    return i
FUNKEL_A, FUNKEL_B = kachel((0,) * 64, True), kachel((0,) * 64, True)   # 512, 513: Animation
MT, AT = [], []
def meta(eintraege, attr):
    MT.append(list(eintraege)); AT.append(attr); return 0x200 + len(MT) - 1
def umfaerben(m, unten=None, oben=None):
    e, a = gmeta(m)
    if unten is not None: e[:4] = [(x & 0x0FFF) | unten << 12 for x in e[:4]]
    if oben is not None: e[4:] = [(x & 0x0FFF) | oben << 12 if x & 0x3FF else x for x in e[4:]]
    return meta(e, a)
GRAS = umfaerben(0x001, unten=9)
HOCH = umfaerben(0x00D, unten=9)
BAUM_GRAS = {0x1CE: umfaerben(0x1CE, unten=9), 0x1CF: umfaerben(0x1CF, unten=9),
             0x1C6: umfaerben(0x1C6, unten=9), 0x1C7: umfaerben(0x1C7, unten=9)}
BLUME = {'w': umfaerben(0x004, 9, 8), 'p': umfaerben(0x004, 9, 10), 'v': umfaerben(0x004, 9, 11)}
WIESE_UNTEN = [(x & 0x0FFF) | 9 << 12 for x in gmeta(0x001)[0][:4]]
WASSER_UNTEN = gmeta(0x170)[0][:4]
def mit_oben(bild, pal, unten, attr):
    """bild: 16x16 Palettenindizes (0 = durchsichtig) -> Metatile mit eigener oberer Ebene."""
    oben = []
    for ky in (0, 8):
        for kx in (0, 8):
            t = tuple(bild[ky + y][kx + x] for y in range(8) for x in range(8))
            k = kachel(t); oben.append(k | pal << 12 if k else 0)
    return meta(unten + oben, attr)
# Weg mit Pfeil-Warp am Kartenrand (NEBELGANG): 98 = MB_EAST_ARROW_WARP, 99 = MB_WEST_ARROW_WARP
PFEIL = {(r, m): meta(gmeta(m)[0], 98 if r == 'O' else 99) for r in 'OW' for m in (0x119, 0x129)}
# Blumentor an den Wegenden (tools/claude/tor.py): Girlande über den Warp-Feldern, Pfosten darüber und darunter
import tor
TB = tor.bilder()
TOR = {(r, m): mit_oben(TB['girlande_oben' if m == 0x119 else 'girlande_unten'], 10, gmeta(m)[0][:4], 98 if r == 'O' else 99)
       for r in 'OW' for m in (0x119, 0x129)}
PFOSTEN_O, PFOSTEN_U = mit_oben(TB['pfosten_oben'], 10, WIESE_UNTEN, 0x1000), mit_oben(TB['pfosten_unten'], 10, WIESE_UNTEN, 0x1000)
SCHILD = {r: mit_oben(tor.schild(r == 'W'), 10, WIESE_UNTEN, 0x1000) for r in 'OW'}
def tor_setzen(K, x, y, r):
    """Tor am Kartenrand x, Weg in den Zeilen y und y+1, Richtung r ('W' = Ausgang links, 'O' = rechts)."""
    K[x, y], K[x, y + 1] = TOR[r, 0x119], TOR[r, 0x129]
    K[x, y - 1], K[x, y + 2] = PFOSTEN_O | C, PFOSTEN_U | C
    K[x + (1 if r == 'W' else -1), y - 1] = SCHILD[r] | C
FUNKELN = [meta(WIESE_UNTEN + [FUNKEL_A | 7 << 12, 0, 0, FUNKEL_B | 7 << 12], 0x1000),
           meta(WIESE_UNTEN + [0, FUNKEL_B | 7 << 12, FUNKEL_A | 7 << 12, 0], 0x1000)]

# Funkeln: 4 Bilder je Kachel (Stern wächst und vergeht), B läuft zwei Bilder versetzt
def stern(r, farbe):
    t = [[0] * 8 for _ in range(8)]
    if r == 0: return t
    cx, cy = 3, 4
    for d in range(-r, r + 1):
        for x, y in ((cx + d, cy), (cx, cy + d)):
            if 0 <= x < 8 and 0 <= y < 8: t[y][x] = 10 if abs(d) == 0 else farbe
    if r >= 2:
        for x, y in ((cx - 1, cy - 1), (cx + 1, cy - 1), (cx - 1, cy + 1), (cx + 1, cy + 1)): t[y][x] = 12
    return t
RADIEN = [0, 1, 3, 2]
for f in range(4):
    a, b = stern(RADIEN[f], 11), stern(RADIEN[(f + 2) % 4], 12)
    im = Image.new('P', (16, 8)); im.putpalette([v for c in P7 for v in c])
    im.putdata([(a if x < 8 else b)[y][x % 8] for y in range(8) for x in range(16)])
    im.save(ZIEL + '/anim/funkeln/%d.png' % f, bits=4)

# Pilze (16x16, Palette 7)
def pilz(bild, x, y, gross, farbe):
    """Pilz mit Hut oben links (x, y); farbe = (hell, mittel, dunkel)."""
    h, m, d = farbe
    w = 5 if gross else 3
    for i in range(w):
        bild[y][x + i] = 1
    for i in range(w + 2):
        bild[y + 1][x - 1 + i] = 1 if i in (0, w + 1) else (h if i == 1 else m)
    for i in range(w + 2):
        bild[y + 2][x - 1 + i] = 1 if i in (0, w + 1) else d
    bild[y + 1][x - 1 + 2] = 2 if gross else bild[y + 1][x - 1 + 2]        # Punkt auf dem Hut
    sx = x + w // 2
    for j in (3, 4) if gross else (3,):
        bild[y + j][sx] = 2; bild[y + j][sx + 1 if gross else sx] = 3 if gross else 2
    bild[y + (5 if gross else 4)][sx - 1] = 1; bild[y + (5 if gross else 4)][sx + (2 if gross else 1)] = 1
def leer16(): return [[0] * 16 for _ in range(16)]
LILA, TUERKIS = (6, 4, 5), (9, 7, 8)
p1 = leer16(); pilz(p1, 3, 5, True, LILA); pilz(p1, 10, 8, False, LILA)
p2 = leer16(); pilz(p2, 8, 4, False, LILA); pilz(p2, 4, 9, False, LILA); pilz(p2, 11, 10, False, LILA)
p3 = leer16(); pilz(p3, 4, 4, True, TUERKIS); pilz(p3, 10, 7, False, TUERKIS); pilz(p3, 2, 10, False, TUERKIS)
for b in (p3,):                                                            # Leuchtschein
    for y in range(16):
        for x in range(16):
            if b[y][x] == 0 and any(0 <= x + dx < 16 and 0 <= y + dy < 16 and b[y + dy][x + dx] in (7, 9)
                                    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))) and (x + y) % 2:
                b[y][x] = 9
PILZE = [mit_oben(p, 7, WIESE_UNTEN, 0x1000) for p in (p1, p2)]
LEUCHTPILZ = mit_oben(p3, 7, WIESE_UNTEN, 0x1000)
# Feenring 3x3 Felder: kleine Pilze im Kreis
ring = [[0] * 48 for _ in range(48)]
for k in range(10):
    w = 2 * math.pi * k / 10 + 0.3
    x, y = int(24 + 17 * math.cos(w)) - 1, int(23 + 15 * math.sin(w)) - 2
    klein = [[0] * 6 for _ in range(7)]
    tmp = leer16(); pilz(tmp, 4, 4, k % 3 == 0, LILA if k % 4 else TUERKIS)
    for yy in range(16):
        for xx in range(16):
            if tmp[yy][xx] and 0 <= y + yy - 4 < 48 and 0 <= x + xx - 4 < 48: ring[y + yy - 4][x + xx - 4] = tmp[yy][xx]
RING = {}
for cy in range(3):
    for cx in range(3):
        RING[cx, cy] = mit_oben([r[cx * 16:cx * 16 + 16] for r in ring[cy * 16:cy * 16 + 16]], 7, WIESE_UNTEN, 0x1000)

# ---------------------------------------------------------------- Karte: Blöcke (wie gen_feenwald.py)
# T lila Baum, . Wiese, , hohes Gras, S Szene (gemalt, Felder siehe unten)
FEEN = '''
TTTTTTTTTSSTTTTTTTTT
TTTTTTTTTSSTTTTTTTTT
TTTTTSSSSSSSSSSTTTTT
TTTTTSSSSSSSSSSTTTTT
TTTT.SSSSSSSSSS.TTTT
TTTT.SSSSSSSSSS..TTT
TTTT.SSSSSSSSSS..TTT
TTTT....T..T....TTTT
TTTT,,........,,,TTT
TTTT,,..TTTT..,,,,TT
TTTT,..TTTTTT...,,TT
.TTT...TT..TT.....TT
====........,,,...TT
.,,.,,,TT..TT,,,..TT
TTTT,,,,....,,,,.TTT
TTTT,,,,TTTT,,,,TTTT
TTTTT..TTTTTT..TTTTT
TTTTTTTTTTTTTTTTTTTT
'''.strip('\n').split('\n')
BH, BW = len(FEEN), len(FEEN[0]); W, H = 2 * BW, 2 * BH
GENERAL_BIS = 0   # seit 02.01.2027 kein Kartenübergang mehr zum BLÜTENPFAD, sondern der NEBELGANG (Warps)
def blk(bx, by):
    if bx < 0 or by < 0 or bx >= BW or by >= BH: return 'T'
    return FEEN[by][bx]
baum = lambda bx, by: blk(bx, by) == 'T'
M = {}
C = 1 << 10
for by in range(BH):
    for bx in range(BW):
        x, y = 2 * bx, 2 * by; k = blk(bx, by)
        gen = x < GENERAL_BIS
        if k == 'T' and gen:
            for dx in (0, 1):
                for dy in (0, 1):
                    xx, yy = x + dx, y + dy
                    ob = yy == 0 or blk(bx, (yy - 1) // 2) == 'T'
                    un = yy == H - 1 or blk(bx, (yy + 1) // 2) == 'T'
                    M[xx, yy] = baeume.general(xx, yy, ob, un) | C
        elif k == 'T':
            fo, fu, fl, fr = not baum(bx, by - 1), not baum(bx, by + 1), not baum(bx - 1, by), not baum(bx + 1, by)
            M[x, y] = (0x1D6 if fo and fl else 0x1D4) | C
            M[x + 1, y] = (0x1D7 if fo and fr else 0x1D5) | C
            if fu:
                M[x, y + 1] = (0x1E6 if fl else 0x1E4) | C; M[x + 1, y + 1] = (0x1E7 if fr else 0x1E5) | C
            else:
                M[x, y + 1], M[x + 1, y + 1] = 0x1DC | C, 0x1DD | C
        elif k == '=':                                # Waldweg durch den grünen Saum zum BLÜTENPFAD
            for dx in (0, 1):
                M[x + dx, y] = 0x119; M[x + dx, y + 1] = 0x129
            if bx == 3: M[x + 1, y], M[x + 1, y + 1] = 0x11A, 0x12A
        else:
            for dx in (0, 1):
                for dy in (0, 1):
                    M[x + dx, y + dy] = (0x00D if k == ',' else 0x001) if gen else (HOCH if k == ',' else GRAS)
            if baum(bx, by + 1) and k != 'S' and not gen:
                M[x, y + 1], M[x + 1, y + 1] = (BAUM_GRAS[0x1C6], BAUM_GRAS[0x1C7]) if k == ',' else (BAUM_GRAS[0x1CE], BAUM_GRAS[0x1CF])
tor_setzen(M, 0, 24, 'W')                                          # Warp in den NEBELGANG, Schild (1,23)
SZENE = {(x, y) for y in range(H) for x in range(W) if blk(x // 2, y // 2) == 'S'}

# ---------------------------------------------------------------- Szene malen (Felder x 10-29, y 0-13)
random.seed(8)
X0, Y0, SW, SH = 10, 0, 20, 14
PW, PH = SW * 16, SH * 16
def rausch(seed, n):
    r = random.Random(seed); g = [r.random() for _ in range(n + 3)]
    def f(t):
        i = int(t); u = t - i; u = u * u * (3 - 2 * u)
        return g[i % n] * (1 - u) + g[(i + 1) % n] * u
    return f
N1, N2, N3, N4 = rausch(1, 64), rausch(2, 64), rausch(3, 64), rausch(4, 64)
FALL = (18, 21)                              # Wasserfall/Fluss x 18-21 (General-Metatiles)
def px_abs(px, py): return X0 * 16 + px, Y0 * 16 + py
# Fluss (Zeilen 0-3): Wasser zwischen zwei Ufern
def fluss(ax, ay):
    if ay >= 4 * 16: return False
    l = 18 * 16 + 3 + 3 * N1(ay / 9.0); r = 22 * 16 - 4 - 3 * N2(ay / 9.0)
    return l <= ax < r
# Felswand (Zeilen 4-7), Silhouette
def fels(ax, ay):
    top = 4 * 16 + 2 + 9 * N1(ax / 9.0) + rund(ax)
    bot = 8 * 16 - 1 + 3 * N2(ax / 7.0)
    links = 10 * 16 + 6 - 5 * ((ay - 4 * 16) / 64.0) + 3 * N3(ay / 6.0)
    rechts = 30 * 16 - 6 + 5 * ((ay - 4 * 16) / 64.0) - 3 * N4(ay / 6.0)
    return top <= ay < bot and links <= ax < rechts
def rund(ax):                                  # Ecken oben abrunden
    d = min(ax - 10 * 16, 30 * 16 - ax)
    return max(0, 22 - d) ** 2 / 24.0
# Teich: untere Hälfte einer Ellipse unter der Wand
TX, TY, RX, RY = 20 * 16, 8 * 16 - 8, 7.6 * 16, 4.0 * 16
def teich(ax, ay):
    if ay < 7 * 16 + 10: return False
    d = ((ax - TX) / (RX * (1 + 0.04 * (N3(ax / 8.0) - .5)))) ** 2 + ((ay - TY) / RY) ** 2
    return d <= 1.0
def teich_d(ax, ay): return ((ax - TX) / RX) ** 2 + ((ay - TY) / RY) ** 2
# MEW-STEIN (Felder 19-20, 9-10)
SX, SY, SRX, SRY = 20 * 16, 10 * 16 - 1, 17, 10
def stein(ax, ay): return ((ax - SX) / SRX) ** 2 + ((ay - SY) / SRY) ** 2 <= 1.0
# Felsstruktur: Steine aus Zellen (Voronoi), Moos oben, Efeu hängt von der Kante
pkte = [(random.uniform(9 * 16, 31 * 16), random.uniform(3.5 * 16, 8.5 * 16)) for _ in range(120)]
def felsfarbe(ax, ay):
    ds = sorted(((ax - x) ** 2 + ((ay - y) * 1.5) ** 2, i) for i, (x, y) in enumerate(pkte))[:2]
    (d1, i1), (d2, _) = ds
    rand = math.sqrt(d2) - math.sqrt(d1)
    if rand < 1.2: return 1 if rand < 0.6 else 2
    cx, cy = pkte[i1]
    hoehe = (cy - ay) + (cx - ax) * 0.3                   # Licht von oben links
    c = 3 if hoehe < -3 else 4 if hoehe < 4 else 5
    top = 4 * 16 + 2 + 9 * N1(ax / 9.0) + rund(ax)
    moos = N4(ax / 5.0) * 10 + N2(ay / 4.0) * 6
    if ay - top < moos - 4 or (hoehe > 5 and (ax * 7 + ay * 3) % 11 < 3 and ay < 7 * 16):
        return 8 if c == 5 else 7 if c == 4 else 6
    return c
efeu = {}
for k in range(26):
    x = int(random.uniform(10.5 * 16, 29.5 * 16))
    if FALL[0] * 16 - 6 <= x < FALL[1] * 16 + 22: continue
    laenge = int(random.uniform(6, 30)); efeu[x] = laenge
bild = [[None] * PW for _ in range(PH)]       # None = durchsichtig (unten Wiese bzw. Wasser)
wasser = [[False] * PW for _ in range(PH)]
def ist_fall(ax, ay): return FALL[0] <= ax // 16 < FALL[1] and 4 * 16 <= ay < 8 * 16
for py in range(PH):                          # 1. Durchgang: Wasser
    for px in range(PW):
        ax, ay = px_abs(px, py)
        if ist_fall(ax, ay): continue
        wasser[py][px] = fluss(ax, ay) or (teich(ax, ay) and not stein(ax, ay))
def nass(px, py):
    if 0 <= px < PW and 0 <= py < PH: return wasser[py][px] or ist_fall(*px_abs(px, py)) and teich(*px_abs(px, py))
    return False
for py in range(PH):                          # 2. Durchgang: malen
    for px in range(PW):
        ax, ay = px_abs(px, py)
        if ist_fall(ax, ay): continue
        if wasser[py][px]:
            if teich(ax, ay) and teich_d(ax, ay) > 0.9: bild[py][px] = 13                  # heller Saum
            if fels(ax, ay - 2) and not fels(ax, ay): bild[py][px] = 12                    # Gischt am Fuß
            if FALL[0] * 16 - 4 <= ax < FALL[1] * 16 + 4 and 8 * 16 <= ay < 8 * 16 + 12:             # Gischt unter dem Fall
                r = N3(ax / 3.0) * 8 + N1(ay / 2.0) * 5
                if ay < 8 * 16 + r: bild[py][px] = 12 if (ax + 2 * ay) % 5 else 13
            elif stein(ax, ay - 2) or stein(ax + 2, ay) or stein(ax - 2, ay) or stein(ax, ay + 2):
                bild[py][px] = 13 if (ax + ay) % 2 else None                                # Kräusel um den Stein
            continue
        if stein(ax, ay):
            d = ((ax - SX) / SRX) ** 2 + ((ay - SY) / SRY) ** 2
            obere = ay < SY - 1
            bild[py][px] = 1 if d > 0.78 else (5 if obere and d < 0.08 else 8 if obere and d < 0.4 else 7 if obere else 2 if d > 0.6 else 3 if d > 0.4 else 4)
            continue
        if fels(ax, ay):
            c = felsfarbe(ax, ay)
            if not fels(ax, ay - 1) or not fels(ax, ay + 1) or not fels(ax - 1, ay) or not fels(ax + 1, ay): c = 1
            for ex, l in efeu.items():
                top = 4 * 16 + 2 + 9 * N1(ex / 9.0) + rund(ex)
                dx = ax - ex - int(round(1.5 * math.sin(ay / 3.0)))
                if ay - top < l and dx == 0: c = 7 if (ay // 2) % 3 else 8
                elif ay - top < l and abs(dx) == 1 and ay % 4 == 0: c = 14 if ay % 8 == 0 else 6
            bild[py][px] = c
            continue
        if any(nass(px + dx, py + dy) for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))):
            bild[py][px] = 10                                             # dunkle Uferlinie
        elif fels(ax, ay - 1) or fels(ax, ay - 2):
            bild[py][px] = 10                                             # Schatten unter der Wand
        elif fels(ax + 1, ay) or fels(ax - 1, ay) or fels(ax, ay + 1):
            bild[py][px] = 6 if (ax + ay) % 2 else 10                     # Grasbüschel an der Wand
# Gras über Wasser mit dem Muster der Wiese (General-Kacheln 2 und 3, Farben 13 -> 9, 14 -> 10)
_gt = Image.open(GEN + '/tiles.png'); _gw = _gt.width // 8; _gp = _gt.load()
GRASMUSTER = {t: [{13: 9, 14: 10}.get(_gp[(t % _gw) * 8 + x, (t // _gw) * 8 + y], 9) for y in range(8) for x in range(8)] for t in (2, 3)}
# Zellen erzeugen
for (x, y) in sorted(SZENE):
    if FALL[0] <= x < FALL[1] and 4 <= y <= 7:
        if y == 4: M[x, y] = (0x0BB if x == FALL[0] else 0x0B3) | C
        elif y < 8: M[x, y] = 0x0B9 | C
        else: M[x, y] = [0x02C, 0x034, 0x034, 0x03C][x - FALL[0]] | C
        continue
    px0, py0 = (x - X0) * 16, (y - Y0) * 16
    nass = sum(wasser[py0 + j][px0 + i] for j in range(16) for i in range(16))
    fest = sum(bild[py0 + j][px0 + i] is not None and not wasser[py0 + j][px0 + i] and
               (fels(*px_abs(px0 + i, py0 + j)) or stein(*px_abs(px0 + i, py0 + j))) for j in range(16) for i in range(16))
    if nass == 0 and all(bild[py0 + j][px0 + i] is None for j in range(16) for i in range(16)):
        if y % 2 and baum(x // 2, y // 2 + 1):           # Krone des Baums darunter ragt ins Feld (02.01.2027)
            M[x, y] = BAUM_GRAS[0x1CE if x % 2 == 0 else 0x1CF]; continue
        M[x, y] = GRAS; continue
    b = [[bild[py0 + j][px0 + i] or 0 for i in range(16)] for j in range(16)]
    if nass:                                              # Gras über dem Wasser muss deckend sein
        for j in range(16):
            for i in range(16):
                if not wasser[py0 + j][px0 + i] and b[j][i] == 0:
                    b[j][i] = GRASMUSTER[[2, 3, 3, 2][(j >= 8) * 2 + (i >= 8)]][(j % 8) * 8 + i % 8]
    unten = WASSER_UNTEN if nass else WIESE_UNTEN
    m = mit_oben(b, 6, unten, 0x1000)
    M[x, y] = m | (C if nass > 70 or fest > 70 else 0)

# ---------------------------------------------------------------- Blumen, Pilze, Funkeln
def ringplatz(x, y): return all((x + i, y + j) in M and M[x + i, y + j] == GRAS and (x + i, y + j) not in SZENE for i in range(3) for j in range(3))
RINGE = []
for (x, y) in ((24, 13), (12, 21), (30, 22), (17, 28)):
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (2, 0), (-2, 0)):
        if ringplatz(x + dx, y + dy):
            RINGE.append((x + dx, y + dy))
            for i in range(3):
                for j in range(3): M[x + dx + i, y + dy + j] = RING[i, j]
            break
rnd = random.Random(9)
frei = lambda x, y: (x, y) in M and M[x, y] in (GRAS, 0x001) and (x, y) not in SZENE
for y in range(H):
    for x in range(W):
        if frei(x, y) and rnd.random() < 0.22:
            M[x, y] = 0x004 if x < GENERAL_BIS else BLUME['wpv'[rnd.randrange(3)]]
LEUCHT = []
for y in range(1, H):                                     # leuchtende Pilze unter den Bäumen am Waldrand
    for x in range(GENERAL_BIS, W):
        if M.get((x, y)) in (GRAS, BLUME['w'], BLUME['p'], BLUME['v']) and (M[x, y - 1] & 0x3FF) in (0x1E4, 0x1E5, 0x1E6, 0x1E7) \
                and (x * 7 + y * 5) % 3 == 0:
            M[x, y] = LEUCHTPILZ; LEUCHT.append((x, y))
for y in range(H):
    for x in range(GENERAL_BIS, W):
        if M.get((x, y)) in (BLUME['w'], BLUME['p'], BLUME['v'], GRAS) and (x, y) not in SZENE and rnd.random() < 0.05:
            M[x, y] = PILZE[rnd.randrange(2)] if rnd.random() < 0.4 else FUNKELN[rnd.randrange(2)]

for y in range(H):
    for x in range(GENERAL_BIS): assert M[x, y] & 0x3FF < 0x200, ('Rand nicht General', x, y)
assert len(kacheln) <= 512 and len(MT) <= 512, (len(kacheln), len(MT))
# ---------------------------------------------------------------- Dateien
def pal_flat(p): return [v for c in p for v in c]
t = Image.new('P', (128, max(8, (len(kacheln) + 15) // 16 * 8))); t.putpalette(pal_flat(P6))
for i, d in enumerate(kacheln):
    s = Image.new('P', (8, 8)); s.putdata(d); t.paste(s, (i % 16 * 8, i // 16 * 8))
t.save(ZIEL + '/tiles.png', bits=4)
open(ZIEL + '/metatiles.bin', 'wb').write(b''.join(struct.pack('<8H', *m) for m in MT))
open(ZIEL + '/metatile_attributes.bin', 'wb').write(struct.pack('<%dH' % len(AT), *AT))
d = root + '/data/layouts/Feenwald'
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y] | 3 << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[v | 0x400 | 0x3000 for v in (0x1D4, 0x1D5, 0x1DC, 0x1DD)]))
# ---------------------------------------------------------------- NEBELGANG (20 x 10, eigenes Tileset)
# Kurzer neblig-dämmriger Gang zwischen BLÜTENPFAD (links) und FEENWALD (rechts), nur über Warps (Pfeil-Wege
# an beiden Enden), damit jede Karte ihre eigenen Farben behält. gTileset_Nebelgang = gTileset_Zauberwald
# mit malvenfarbenen Bäumen (zwischen Rosa und Lila) und einer Wiese zwischen Grün und Silbergrün.
import shutil
NZ = root + '/data/tilesets/secondary/nebelgang'
if os.path.isdir(NZ): shutil.rmtree(NZ)
shutil.copytree(ZIEL, NZ)
def mix(a, b, t=0.5): return tuple(int(a[k] + t * (b[k] - a[k])) for k in range(3))
WIESE2 = {i: mix(P2[i], c) for i, c in WIESE.items()}
for i, pal in ((8, P8), (9, P9), (10, P10), (11, P11), (6, P6), (7, P7)):
    q = list(pal)
    for k, c in WIESE2.items():
        if pal in (P6,):
            continue
        if i == 7: continue
        q[k] = c
    if i == 6: q[9], q[10], q[11] = WIESE2[13], WIESE2[15], WIESE2[12]
    if i == 7: q[14], q[15] = WIESE2[13], WIESE2[15]
    schreib_pal(NZ + '/palettes/%02d.pal' % i, q)
N12 = list(R12)
for i in gruen:
    t = (hell(R12[i]) - lo) / (hi - lo)
    N12[i] = verlauf(t ** 0.72, (110, 44, 112), (244, 212, 244))
N12[1], N12[15] = WIESE2[13], WIESE2[15]
schreib_pal(NZ + '/palettes/12.pal', N12)
GANG = [
    'TTTTTTTTTT',
    '..,,.TT...',
    '==========',
    '.,,..,.,,.',
    'TTTTTTTTTT']
GW, GH = 20, 10
def gblk(bx, by):
    if bx < 0 or bx >= 10: return '='  if 0 <= by < 5 and GANG[by][0] == '=' else 'T'
    if by < 0 or by >= 5: return 'T'
    return GANG[by][bx]
G = {}
for by in range(5):
    for bx in range(10):
        x, y = 2 * bx, 2 * by; k = gblk(bx, by)
        gb = lambda a, b: gblk(a, b) == 'T'
        if k == 'T':
            fo, fu, fl, fr = not gb(bx, by - 1), not gb(bx, by + 1), not gb(bx - 1, by), not gb(bx + 1, by)
            G[x, y] = (0x1D6 if fo and fl else 0x1D4) | C; G[x + 1, y] = (0x1D7 if fo and fr else 0x1D5) | C
            if fu: G[x, y + 1] = (0x1E6 if fl else 0x1E4) | C; G[x + 1, y + 1] = (0x1E7 if fr else 0x1E5) | C
            else: G[x, y + 1], G[x + 1, y + 1] = 0x1DC | C, 0x1DD | C
        elif k == '=':
            for dx in (0, 1): G[x + dx, y] = 0x119; G[x + dx, y + 1] = 0x129
        else:
            for dx in (0, 1):
                for dy in (0, 1): G[x + dx, y + dy] = HOCH if k == ',' else GRAS
            if gb(bx, by + 1): G[x, y + 1], G[x + 1, y + 1] = (BAUM_GRAS[0x1C6], BAUM_GRAS[0x1C7]) if k == ',' else (BAUM_GRAS[0x1CE], BAUM_GRAS[0x1CF])
tor_setzen(G, 0, 4, 'W'); tor_setzen(G, GW - 1, 4, 'O')         # Schilder (1,3) und (18,3)
for (x, y), m in ((( 5, 2), FUNKELN[0]), ((15, 3), FUNKELN[1]), ((3, 7), LEUCHTPILZ), ((14, 7), PILZE[0]),
                  ((8, 3), BLUME['v']), ((12, 6), FUNKELN[0]), ((2, 6), BLUME['p']), ((17, 6), FUNKELN[1])):
    if G[x, y] == GRAS: G[x, y] = m
d = root + '/data/layouts/Nebelgang'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', G[x, y] | 3 << 12) for y in range(GH) for x in range(GW)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[v | 0x400 | 0x3000 for v in (0x1D4, 0x1D5, 0x1DC, 0x1DD)]))
print('Nebelgang', GW, 'x', GH, 'Warps links (0,4-5), rechts (19,4-5)')
print('Zauberwald: Kacheln', len(kacheln), 'Metatiles', len(MT), 'Ringe', RINGE, 'Leuchtpilze', len(LEUCHT),
      'MEW-Stein Felder (19-20, 9-10)')
