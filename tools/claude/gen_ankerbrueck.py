# Erzeugt Tileset "ankerbrueck" (Auswahl aus slateport plus selbst gezeichneter Leuchtturm)
# und data/layouts/Ankerbrueck/{map,border}.bin. Metatile-Nummern bleiben wie in Slateport,
# damit Tuer-Animationen (src/field_door.c) weiter passen; der Leuchtturm haengt hinten an.
# usage: gen_ankerbrueck.py ROOT
import sys, struct, os, math
from PIL import Image
root = sys.argv[1]
SRC = root + '/data/tilesets/secondary/slateport'
OUT = root + '/data/tilesets/secondary/ankerbrueck'
W, H = 32, 39

# ---------------------------------------------------------------- Karte: Flaechen malen
# ~ Wasser  g Gras  p Pflasterweg  q Kai und Bruecke (mit Mauer zum Wasser)  T Wald
G = [['~'] * W for _ in range(H)]
def rect(x0, y0, x1, y1, k):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): G[y][x] = k
rect(1, 0, 18, 24, 'g')
rect(1, 0, 18, 5, 'T'); rect(1, 0, 2, 24, 'T'); rect(3, 6, 3, 7, 'T')
rect(8, 0, 12, 5, 'g'); rect(9, 0, 11, 21, 'p')        # Strasse nach Norden (gesperrt)
rect(4, 10, 18, 11, 'p'); rect(4, 17, 11, 18, 'p'); rect(9, 18, 18, 20, 'p')
rect(19, 7, 21, 24, 'q'); rect(3, 22, 21, 24, 'q')     # Kai
rect(22, 12, 22, 16, 'q'); rect(23, 8, 29, 16, 'q')    # Landzunge mit Leuchtturm
rect(9, 25, 12, 30, 'q')                               # die Ankerbruecke
# v2.4: Statt des Zauns ist am Nordende (x 8-12, y 7-8, zwischen Center und Haus) Wasser; darin der
# alte Steg (x 9-11, begehbar nur x 10). Bis Stand 15 setzt ON_LOAD den Steg unter Wasser.
rect(8, 7, 12, 8, '~'); rect(9, 7, 11, 8, 'q')
SOUTH = 31                                             # ab hier Klippen wie im Klippenpfad

def at(x, y): return G[min(max(y, 0), H - 1)][min(max(x, 0), W - 1)]
M = {}                                                 # (x,y) -> [Metatile, Kollision, Ebene]
for y in range(SOUTH):
    for x in range(W):
        k = G[y][x]; n, s, w, e = at(x, y-1), at(x, y+1), at(x-1, y), at(x+1, y)
        if y == SOUTH - 1 and k == 'q': s = 'q'
        if k == '~':
            L = lambda c: c != '~'
            m = 0x188 if L(n) and L(w) else 0x18A if L(n) and L(e) else 0x189 if L(n) else 0x190 if L(w) else 0x192 if L(e) \
                else 0x198 if L(at(x-1, y-1)) else 0x19A if L(at(x+1, y-1)) else 0x170
            M[x, y] = [m, 1, 1]
        elif k == 'g': M[x, y] = [0x002 if n == '~' else 0x001, 0, 3]
        elif k == 'T': M[x, y] = [0x0C6 if s == 'T' else 0x016, 1, 0]
        elif k == 'p':
            f = lambda c: c in 'gT'
            N, S, L, R = f(n), f(s), f(w), f(e)
            m = 0x208 if N and L else 0x20A if N and R else 0x209 if N else 0x218 if S and L else 0x21A if S and R else 0x219 if S \
                else 0x210 if L else 0x212 if R else 0x232 if f(at(x-1, y+1)) else 0x233 if f(at(x+1, y+1)) \
                else 0x23A if f(at(x-1, y-1)) else 0x23B if f(at(x+1, y-1)) else 0x211
            M[x, y] = [m, 0, 3]
        elif k == 'q':
            N, S, L, R = n == '~', s == '~', w == '~', e == '~'
            gN, gS, gL, gR = (c in 'gT' for c in (n, s, w, e))
            m, c = 0x202, 1
            if N: m = 0x255 if L else 0x24D if R else 0x245
            elif S: m = 0x2FE if L else 0x2FF if R else 0x25D
            elif L: m = 0x234
            elif R: m = 0x23C
            else:
                c = 0
                if gN: m = 0x33B if gL else 0x33D if gR else 0x33C
                elif gS: m = 0x34B if gL else 0x34D if gR else 0x34C
                elif gL: m = 0x343
                elif gR: m = 0x345
            M[x, y] = [m, c, 3]

# ---------------------------------------------------------------- Suedufer: gleiche Regeln wie gen_klippenpfad.py
Z = [[0] * W for _ in range(H)]
def hoch(x0, y0, x1, y1, z):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): Z[y][x] = z
hoch(0, SOUTH, 13, H - 1, 3); hoch(0, SOUTH + 3, 8, H - 1, 4); hoch(0, SOUTH + 4, 7, H - 1, 5)
EDGE = {'g': (0x070, 0x072, 0x078, 0x079, 0x07A, 0x068, 0x069, 0x06A),
        'w': (0x17A, 0x17C, 0x182, 0x079, 0x184, 0x172, 0x173, 0x174)}
zz = lambda x, y: 0 if x < 0 or y < SOUTH else Z[min(y, H - 1)][min(x, W - 1)]
for y in range(SOUTH, H):
    for x in range(W):
        z = Z[y][x]
        if z == 0: M[x, y] = [0x170, 1, 1]; continue
        n, w, e = zz(x, y-1) < z, zz(x-1, y) < z, zz(x+1, y) < z
        E = EDGE['g' if z > 3 and not (w and x == 0) else 'w']
        if n or w or e: m, c = (E[5] if w else E[7] if e else E[6]) if n else (E[0] if w else E[1]), 1
        else: m, c = (0x001, 0) if z == 3 else (0x071, 1)
        M[x, y] = [m, c, 3]
def put(x, y, m, c=1, z=3): M[x, y] = [m, c, z]
for x in (10, 11): put(x, SOUTH, 0x202, 0)             # Bruecke muendet auf die Klippe
for i, x in enumerate((10, 11)):                       # Sandweg
    for y in range(SOUTH + 1, H): put(x, y, 0x118 + 2 * i if y == SOUTH + 1 else 0x128 + 2 * i if y == H - 1 else 0x120 + 2 * i, 0)

# ---------------------------------------------------------------- Gebaeude und Kleinteile
def stamp(x, y, rows, free=()):
    for j, r in enumerate(rows):
        for i, m in enumerate(r):
            if m is not None: put(x + i, y + j, m, 0 if m in free else 1, 0)
r4 = lambda a: list(range(a, a + 4))
stamp(4, 6, [r4(0x048), r4(0x050), r4(0x058), r4(0x060)], {0x061})                                  # Pokemon-Center
stamp(4, 13, [[0x028, 0x029, 0x029, 0x02B], r4(0x030), r4(0x038), [0x060, 0x041, 0x042, 0x043]], {0x041})   # Laden
stamp(13, 6, [[0x2C0, 0x2C1, 0x2C1, 0x2C2], [0x2C8, 0x2C9, 0x2C9, 0x2CA], [0x2D0, 0x2D4, 0x2D1, 0x2D2], [0x020, 0x2DC, 0x013, 0x022]], {0x2DC})
stamp(13, 13, [[0x310, 0x311, 0x312, 0x2FB, 0x313, 0x314], [0x318, 0x319, 0x31A, 0x303, 0x31B, 0x31C],
               [0x320, 0x321, 0x322, 0x322, 0x323, 0x324], [0x328, 0x329, 0x32A, 0x32A, 0x32B, 0x32C],
               [0x330, 0x331, 0x332, 0x332, 0x333, 0x334]], {0x32A, 0x332})                          # Institut
for x in (15, 16): M[x, 17][2] = 3                     # Stufen vor dem Institut
for x in (8, 12): put(x, 7, 0x189, 1, 1); put(x, 8, 0x170, 1, 1)      # v2.4: keine Absperrung; schmales Wasser neben dem Steg
# dazwischen setzt Ankerbrueck_OnLoad bis Story 15 per setmetatile (seit v1.4 ist die Strasse offen)
for y in range(7):                                     # Sandweg aus General: vom Deichweg aus sichtbar (Kartenuebergang)
    for i, x in enumerate((9, 10, 11)): put(x, y, 0x120 + i, 0, 3)
for x, y in ((8, 9), (12, 16), (8, 20), (12, 13)): put(x, y, 0x003)                                 # Schilder: Norden, Institut, Stadt
put(12, 13, 0x243)
for x, y in ((12, 14), (12, 12), (3, 13), (3, 14), (3, 15), (17, 8), (17, 7), (18, 8), (18, 7)): put(x, y, 0x243)
for x, y in ((13, 12), (14, 12), (17, 12), (18, 12), (4, 20), (5, 20), (6, 20), (4, 12), (7, 12)): put(x, y, 0x004, 0)
for x, y, m in ((19, 8, 0x33E), (20, 8, 0x33F), (20, 9, 0x20C), (15, 23, 0x21B), (16, 23, 0x20C)):   # v2.5.20: Kisten (4-5, 22-23) weg
    put(x, y, m)
for x, y in ((21, 10), (21, 19), (14, 24), (18, 24), (24, 15), (28, 15)): put(x, y, 0x32D)          # Poller
# v2.5.20: FAHRRADLADEN von ROLF unten links (4-7, 19-22), Tuer (5,22) zum Kai; ersetzt die Blumen (4-6,20)
stamp(4, 19, [[0x2C0, 0x2C1, 0x2C1, 0x2C2], [0x2C8, 0x2C9, 0x2C9, 0x2CA], [0x2D0, 0x2D4, 0x2D1, 0x2D2], [0x020, 0x2DC, 0x013, 0x022]], {0x2DC})
def schiff(x, y): stamp(x, y, [[0x338, 0x339, 0x33A], [0x340, 0x341, 0x342], [0x348, 0x349, 0x34A]])
schiff(23, 19); schiff(26, 21); schiff(15, 26)
for i, j in ((3, 27), (29, 26), (21, 29), (1, 29)): put(i, j, 0x150, 1, 1); put(i + 1, j, 0x151, 1, 1); put(i, j + 1, 0x158, 1, 1); put(i + 1, j + 1, 0x159, 1, 1)

# ---------------------------------------------------------------- Leuchtturm 80x128
PAL = [(115,197,164), (41,41,60), (255,255,255), (222,228,238), (180,190,212), (126,136,164),
       (240,116,92), (206,66,60), (148,42,54), (255,250,200), (252,220,120), (232,164,74),
       (70,46,48), (146,96,66), (86,94,118), (152,146,160)]
K, WH, LG, MG, DG, RL, RD, RK, YB, YE, OR, DO, WO, IR, ST = range(1, 16)
LW, LH, CX = 80, 128, 39.5
px = [[0] * LW for _ in range(LH)]
def span(y, hw, f):
    for x in range(LW):
        t = (x - CX) / hw
        if abs(t) <= 1: px[y][x] = f(x, t)
def shade(t, cols): return cols[0] if t < -.35 else cols[1] if t < .25 else cols[2] if t < .68 else cols[3]
WEISS, ROT, STEIN = (WH, LG, MG, DG), (RL, RD, RD, RK), (MG, ST, DG, IR)
def rand(x, hw): return abs(x - CX) > hw - 1.2
for y in range(44, 114):                               # Schaft mit Streifen
    hw = 16.5 + (y - 44) * .115
    def f(x, t, y=y, hw=hw):
        b = int((y - 44 - 4 * math.sqrt(max(0, 1 - t * t)) + 4) // 16)
        return K if rand(x, hw) else shade(t, ROT if b % 2 else WEISS)
    span(y, hw, f)
for y in range(112, 128):                              # Sockel aus Stein
    hw = 28.5 if y < 120 else 33.5
    span(y, hw, lambda x, t, y=y, hw=hw: K if rand(x, hw) or y in (112, 127) or (y == 120 and abs(t) > .82) else
         (DG if y in (116, 120, 124) or (x + (y // 4 % 2) * 6) % 12 == 0 else shade(t, STEIN)))
for y in range(38, 46):                                # Galerie
    hw = 24.5 - max(0, y - 41) * 1.6
    span(y, hw, lambda x, t, y=y, hw=hw: K if rand(x, hw) or y in (38, 45) else shade(t, (LG, MG, DG, IR)))
for y in range(29, 38):                                # Gelaender
    span(y, 23.5, lambda x, t, y=y: IR if y in (29, 33) or int(x - CX + 60.5) % 6 == 0 or rand(x, 23.5) else 0)
for y in range(17, 38):                                # Laternenraum
    span(y, 12.5, lambda x, t, y=y: K if rand(x, 12.5) or y in (17, 36) else IR if int(abs(x - CX)) in (5,) or y == 35 else
         (YB if abs(t) < .42 and 20 < y < 33 else YE if abs(t) < .75 else OR))
for y in range(7, 18):                                 # Kuppel
    hw = 15.5 * math.sqrt(max(.02, 1 - ((17 - y) / 11) ** 2))
    span(y, hw, lambda x, t, y=y, hw=hw: K if rand(x, hw) or y == 17 else shade(t, ROT))
for y in range(2, 8): span(y, 1.5 if y not in (3, 4, 5) else 2.5, lambda x, t, y=y: K if y in (2,) or abs(t) > .7 else YE)
for y0 in (58, 88):                                    # Fenster
    for y in range(y0, y0 + 10):
        hw = 3.5 if y > y0 else 2.5
        span(y, hw, lambda x, t, y=y, hw=hw: K if rand(x, hw) or y in (y0, y0 + 9) else OR if y > y0 + 6 else YE)
for y in range(105, 128):                              # Tor
    hw = 8.5 if y > 108 else 4.5 + (y - 105) * 1.2
    span(y, hw, lambda x, t, y=y, hw=hw: K if rand(x, hw) or y == 105 or y == 127 else MG if abs(x - CX) > hw - 2.6 else
         K if abs(x - CX) < .6 else YE if 1 < abs(x - CX) < 2.6 and y in (117, 118) else DO if int(abs(x - CX)) == 4 else WO)

# ---------------------------------------------------------------- Tileset zusammenstellen
mts = [list(t) for t in struct.iter_unpack('<8H', open(SRC + '/metatiles.bin', 'rb').read())]
att = list(struct.unpack('<%dH' % len(mts), open(SRC + '/metatile_attributes.bin', 'rb').read()))
used = {m for m, _, _ in M.values() if m >= 512}
img = Image.open(SRC + '/tiles.png'); cols = img.width // 8
def src(i): return tuple(img.crop((i % cols * 8, i // cols * 8, i % cols * 8 + 8, i // cols * 8 + 8)).getdata())
tiles = [(0,) * 64]; nr = {}
def flip(t, h, v): return tuple(t[(7 - y if v else y) * 8 + (7 - x if h else x)] for y in range(8) for x in range(8))
def tile(t):                                           # Kachel einsortieren, Spiegelungen wiederverwenden
    for h in (0, 1):
        for v in (0, 1):
            f = flip(t, h, v)
            if f in nr: return nr[f] | h << 10 | v << 11
    nr[t] = 512 + len(tiles); tiles.append(t); return nr[t]
nr[tiles[0]] = 512
leer = [0] * 8
for i in range(len(mts)):
    if i + 512 not in used: mts[i] = leer; att[i] = 0; continue
    for j, v in enumerate(mts[i]):
        if v & 0x3FF >= 512:
            t = tile(src((v & 0x3FF) - 512)); mts[i][j] = t ^ (v & 0xC00) | v & 0xF000
gmt = [list(t) for t in struct.iter_unpack('<8H', open(root + '/data/tilesets/primary/general/metatiles.bin', 'rb').read())]
def grund(m):                                          # einlagiger Untergrund eines Metatiles
    t = (gmt[m] if m < 512 else mts[m - 512]); a, b = t[:4], t[4:]
    if not any(v & 0x3FF for v in b): return a
    ist = lambda v: v & 0x3FF and (v & 0x3FF) != 512
    return [q if ist(q) else p for p, q in zip(a, b)]
TX, TY = 24, 5
for my in range(8):
    for mx in range(5):
        ids = []
        for ty in (0, 8):
            for tx in (0, 8):
                t = tuple(px[my * 16 + ty + y][mx * 16 + tx + x] for y in range(8) for x in range(8))
                ids.append(tile(t) | 12 << 12 if any(t) else 0)
        if not any(ids): continue
        tuer = (mx, my) == (2, 7)
        M[TX + mx, TY + my] = [512 + len(mts), 0 if tuer else 1, 0]      # Tor seit v0.9 begehbar
        mts.append(grund(0x170 if TY + my < 8 else 0x245 if TY + my == 8 else 0x202) + ids)
        att.append(0x1000 | (att[0x32A - 512] & 0xFF if tuer else 0))
        if tuer: print('Leuchtturm-Tor: Metatile', hex(511 + len(mts)), 'bei', (TX + mx, TY + my))
assert len(tiles) <= 512 and len(mts) <= 512, (len(tiles), len(mts))

# ---------------------------------------------------------------- Dateien schreiben
os.makedirs(OUT + '/palettes', exist_ok=True)
def writepal(p, cs): open(p, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in cs))
for i in range(16):
    writepal(OUT + '/palettes/%02d.pal' % i, PAL if i == 12 else [tuple(map(int, l.split())) for l in open(SRC + '/palettes/%02d.pal' % i).read().split('\n')[3:19]])
t = Image.new('P', (128, (len(tiles) + 15) // 16 * 8)); t.putpalette(img.getpalette())
for i, d in enumerate(tiles):
    s = Image.new('P', (8, 8)); s.putdata(d); t.paste(s, (i % 16 * 8, i // 16 * 8))
t.save(OUT + '/tiles.png', bits=4)
open(OUT + '/metatiles.bin', 'wb').write(b''.join(struct.pack('<8H', *m) for m in mts))
open(OUT + '/metatile_attributes.bin', 'wb').write(struct.pack('<%dH' % len(att), *att))
d = root + '/data/layouts/Ankerbrueck'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x1170 | 0x400] * 4))
print('Kacheln', len(tiles), 'Metatiles', len(mts), 'Karte', W, H)
