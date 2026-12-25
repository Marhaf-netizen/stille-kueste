# v2.3.8/v2.3.9: Keller unter HINNERKs Apotheke in Fennhusen (Labor, seit der Kellerszene die BASIS des Spielers).
# Linker Teil (x 0-20) wie v2.3.8: Werft von Graphitport (SlateportCity_SternsShipyard_1F, General + Facility),
# Treppe nach (8-10, 0-2), zwei Kaefige aus dem Gelaender der Werft, Gitter (6, 9-10) zum Nebenraum.
# v2.3.9: rechts angebaut ein Laborsaal (x 21-40) im Stil des Aqua-Verstecks, Durchgang in der Trennwand (21, 5-6).
# Darin zwei BRUTSAEULEN (Glas mit gruener Fluessigkeit, Pokemon als Figur dahinter), Konsole, ERMITTLUNGSWAND,
# abgehoertes FUNKGERAET, ANALYSEGERAET, WESENSUMFORMER (bis zum Einbau ein leerer Sockel), Sockel fuer den
# FAEHIGKEITSWANDLER und Kabel fuer den KAMPFSIMULATOR.
# Weil Facility voll ist, bekommt der Keller ein eigenes Tileset gTileset_Basis: eine Kopie von Facility mit
# denselben Metatile-Nummern fuer alles, was der Keller nutzt; nicht genutzte Metatiles und Kacheln werden fuer
# die selbst gezeichneten Teile frei gemacht (Palette 12).
# Schreibt data/layouts/HinnerkKeller/{map,border}.bin und data/tilesets/secondary/basis/.
# usage: gen_hinnerk_keller.py ROOT [VORSCHAU.png]
import sys, struct, os, shutil
from PIL import Image
root = sys.argv[1]
SRC = root + '/data/layouts/SlateportCity_SternsShipyard_1F/'
OUT = root + '/data/layouts/HinnerkKeller/'
FAC = root + '/data/tilesets/secondary/facility'
TS = root + '/data/tilesets/secondary/basis'
W0, H = 21, 15
W = 41
v0 = list(struct.unpack(f'<{W0*H}H', open(SRC + 'map.bin', 'rb').read()))
v = [0] * (W * H)
for y in range(H):
    for x in range(W0): v[y * W + x] = v0[y * W0 + x]
def put(x, y, m, c, z=None):
    if z is None: z = 0 if c else 3
    v[y * W + x] = m | (c << 10) | (z << 12)
def put0(x, y, m, c): v[y * W + x] = m | (c << 10) | (v[y * W + x] & 0xF000)   # Hoehe behalten (linker Teil)
# ---------------------------------------------------------------- linker Teil (v2.3.8)
for x in (2, 3, 4): put0(x, 0, 0x219, 1); put0(x, 1, 0x221, 1)
put0(2, 2, 0x204, 0); put0(4, 2, 0x204, 0)
for i, x in enumerate((8, 9, 10)):
    put0(x, 0, 0x2B3 + i, 1); put0(x, 1, 0x2BB + i, 0 if x == 9 else 1)
put0(8, 2, 0x229, 0); put0(9, 2, 0x229, 0); put0(10, 2, 0x229, 0)
put0(2, 14, 0x202, 0); put0(3, 14, 0x202, 0)
def kaefig(x0, y0):
    for i, m in enumerate((0x250, 0x251, 0x252)): put0(x0 + i, y0, m, 1)
    put0(x0, y0 + 1, 0x260, 1); put0(x0 + 1, y0 + 1, 0x229, 0); put0(x0 + 2, y0 + 1, 0x28D, 1)
    for i, m in enumerate((0x268, 0x269, 0x26A)): put0(x0 + i, y0 + 2, m, 1)
for x, y in ((19, 5), (20, 5), (19, 6), (20, 6)): put0(x, y, 0x229, 0)
kaefig(18, 2); kaefig(18, 7)
for y in (10, 11, 12): put0(14, y, 0x228, 0)
put0(6, 9, 0x260, 1); put0(6, 10, 0x260, 1)
# ---------------------------------------------------------------- rechter Teil: Laborsaal (v2.3.9)
# rechte Spalte des alten Kellers (x 20) zu Boden, wo sie ins Leere lief
for y in (10, 11, 12, 13, 14):
    if (v[y * W + 20] & 0x3FF) in (0x21F, 0x227, 0x22F, 0x237): put0(20, y, 0x229, 0)
put0(20, 0, 0x219, 1); put0(20, 1, 0x221, 1)
for y in range(H):                      # Trennwand mit Durchgang (21, 5-6)
    m = {0: 0x211, 4: 0x220, 7: 0x211}.get(y, 0x20A)
    if y in (5, 6): put(21, y, 0x229, 0)
    else: put(21, y, m, 1)
    put(40, y, 0x211 if y == 0 else 0x20A, 1)
for x in range(22, 40):
    put(x, 0, 0x219, 1); put(x, 1, 0x221, 1)
    for y in range(2, H): put(x, y, 0x229 if (y == 2 or x == 22) else 0x228, 0)
def maschine(x, y):                     # Maschine aus dem Aqua-Versteck, 2 breit (oben y, Koerper y+1..y+2)
    put(x, y, 0x282, 0); put(x + 1, y, 0x283, 0)
    put(x, y + 1, 0x288, 1); put(x + 1, y + 1, 0x289, 1)
    put(x, y + 2, 0x290, 1); put(x + 1, y + 2, 0x291, 1)
    put(x, y + 3, 0x22A, 0); put(x + 1, y + 3, 0x22A, 0)
    put(x + 2, y + 1, 0x2A1, 0); put(x + 2, y + 2, 0x2A1, 0); put(x + 2, y + 3, 0x2A9, 0)
SAEULE1, SAEULE2, KONSOLE, WAND, FUNK = 24, 30, 28, 34, 37
ANALYSE, UMFORMER, WANDLER, SIMULATOR = 24, 29, 33, 36       # x der Geraete in Zeile 7-9
maschine(ANALYSE, 7)
put(ANALYSE + 3, 8, 0x230, 1); put(ANALYSE + 3, 9, 0x238, 1)  # Pult neben dem Analysegeraet
put(KONSOLE, 1, 0x232, 1); put(KONSOLE, 2, 0x23A, 1)          # Konsole der Brutsaeulen an der Wand
for i, m in enumerate((0x230, 0x231, 0x232)): put(FUNK + i, 1, m, 1)
for i, m in enumerate((0x238, 0x239, 0x23A)): put(FUNK + i, 2, m, 1)
for x, y in ((23, 13), (39, 13), (39, 6)): put(x, y, 0x2DF, 1)  # Lampen
put(23, 4, 0x2DF, 1)

# ---------------------------------------------------------------- Tileset gTileset_Basis
mraw = open(FAC + '/metatiles.bin', 'rb').read()
mts = [list(struct.unpack_from('<8H', mraw, i * 16)) for i in range(len(mraw) // 16)]
att = list(struct.unpack('<%dH' % len(mts), open(FAC + '/metatile_attributes.bin', 'rb').read()))
img = Image.open(FAC + '/tiles.png'); cols = img.width // 8
tiles = [list(img.crop((i % cols * 8, i // cols * 8, i % cols * 8 + 8, i // cols * 8 + 8)).get_flattened_data()) for i in range(cols * (img.height // 8))]
while len(tiles) < 512: tiles.append([0] * 64)
while len(mts) < 512 - 0: mts.append([0x1000] * 8); att.append(0)
# Metatiles, die genutzt werden: Karte, Rand, setmetatile-Ziele (Kaefige/Gitter offen, Wesensumformer)
genutzt = set(x & 0x3FF for x in v) | set(x & 0x3FF for x in struct.unpack('<4H', open(SRC + 'border.bin', 'rb').read()))
genutzt |= {0x229, 0x212, 0x208, 0x260, 0x228, 0x282, 0x283, 0x288, 0x289, 0x290, 0x291, 0x22A, 0x2A1, 0x2A9}
frei_m = [i for i in range(len(mts)) if 512 + i not in genutzt]
belegt_t = set()
for m in genutzt:
    if m >= 512:
        for t in mts[m - 512]:
            if (t & 0x3FF) >= 512: belegt_t.add((t & 0x3FF) - 512)
frei_t = [i for i in range(512) if i not in belegt_t and i != 0]
for i in frei_m: mts[i] = [0x1000] * 8; att[i] = 0
for i in frei_t: tiles[i] = [0] * 64
nr = {}
def flip(t, fh, fv): return tuple(t[(7 - y if fv else y) * 8 + (7 - x if fh else x)] for y in range(8) for x in range(8))
def tile(t):
    if not any(t): return 0
    for fh in (0, 1):
        for fv in (0, 1):
            f = flip(t, fh, fv)
            if f in nr: return nr[f] | fh << 10 | fv << 11
    i = frei_t.pop(0); tiles[i] = list(t); nr[t] = 512 + i; return nr[t]
neu = {}
def metatile(unten, oben, attr):
    key = (tuple(unten), tuple(oben), attr)
    if key not in neu:
        i = frei_m.pop(0); mts[i] = list(unten) + list(oben); att[i] = attr; neu[key] = 512 + i
    return neu[key]
def kacheln(px, mx, my):
    ids = []
    for ty in (0, 8):
        for tx in (0, 8):
            t = tuple(px[my * 16 + ty + y][mx * 16 + tx + x] for y in range(8) for x in range(8))
            ids.append(tile(t) | 12 << 12 if any(t) else 0x1000)
    return ids
def unten_von(m): return mts[m - 512][:4]

# ---------------------------------------------------------------- Palette 12 und Zeichnungen
PAL = [(115, 197, 164), (41, 41, 57), (82, 90, 115), (139, 148, 172), (197, 205, 222), (255, 255, 255),
       (16, 57, 32), (32, 98, 49), (57, 156, 74), (139, 222, 123), (205, 255, 213),
       (131, 82, 41), (189, 131, 74), (213, 32, 32), (238, 230, 189), (98, 98, 106)]
O, MD, MM, ML, WS, G0, G1, G2, G3, GL, K0, K1, RT, PA, FG = range(1, 16)
def leinwand(w, h): return [[0] * w for _ in range(h)]
def rechteck(p, x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1): p[y][x] = c
def linie(p, x0, y0, x1, y1, c):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1): p[round(y0 + (y1 - y0) * i / n)][round(x0 + (x1 - x0) * i / n)] = c

def saeule():
    """3 x 5 Metatiles: Rohr (Zeile 0), Deckel (1), Glas (2-3), Sockel (4). Liefert (unten, oben) je Zeile."""
    w = 48
    rohr = leinwand(w, 16)
    for x in range(14, 34):
        for y in range(16): rohr[y][x] = MM if 17 <= x <= 30 else MD
    for y in range(16): rohr[y][14] = O; rohr[y][33] = O; rohr[y][21] = ML; rohr[y][22] = WS
    for x in (6, 7, 40, 41):                                   # Kabel in die Decke
        for y in range(16): rohr[y][x] = O if x in (6, 41) else G1
    deckel = leinwand(w, 16)
    for y in range(16):
        for x in range(w):
            r = 2 if y < 4 else 0
            if x < r or x >= w - r: continue
            deckel[y][x] = O if y in (0, 15) or x in (r, w - 1 - r) else (ML if y < 4 else MM if y < 10 else MD)
    for x in range(14, 34):
        for y in range(0, 4): deckel[y][x] = MM if x not in (14, 33) else O
    for x in (5, 16, 31, 42): deckel[7][x] = WS; deckel[8][x] = O
    glas_u = leinwand(w, 32); glas_o = leinwand(w, 32)
    for y in range(32):
        for x in range(w):
            d = abs(x - 23.5) / 24
            glas_u[y][x] = G3 if d < .25 else G2 if d < .6 else G1 if d < .85 else G0
        glas_u[y][0] = O; glas_u[y][w - 1] = O
    for (bx, by, r) in ((12, 26, 1), (30, 20, 1), (19, 9, 1), (35, 4, 1), (9, 14, 0), (27, 29, 0), (38, 15, 0), (16, 3, 0)):
        for yy in range(by - r, by + r + 1):
            for xx in range(bx - r, bx + r + 1):
                if abs(xx - bx) + abs(yy - by) <= r: glas_u[yy][xx] = GL
    for y in range(32):                                        # Glas vorn: Raster, Glanz, Rand
        for x in range(w):
            if x in (0, w - 1): glas_o[y][x] = O
            elif x in (1, w - 2): glas_o[y][x] = ML
            elif x in (6, 7) or (x == 8 and y % 3 == 0): glas_o[y][x] = GL
            elif x == 40 and y % 2 == 0: glas_o[y][x] = WS
            elif y % 4 == 1 and x % 4 == 2: glas_o[y][x] = GL
    sockel = leinwand(w, 16)
    for y in range(16):
        for x in range(w):
            sockel[y][x] = O if y in (0, 15) or x in (0, w - 1) else (ML if y < 3 else MM if y < 9 else MD)
    for x in range(20, 28): sockel[6][x] = O; sockel[7][x] = G3 if x % 2 else GL; sockel[8][x] = O
    return rohr, deckel, glas_u, glas_o, sockel

def wand():
    """Ermittlungswand, 3 x 2 Metatiles: Korktafel mit Fotos, Zetteln und roten Faeden."""
    p = leinwand(48, 32)
    rechteck(p, 1, 1, 46, 30, O); rechteck(p, 2, 2, 45, 29, MD); rechteck(p, 3, 3, 44, 28, K1)
    for i in range(70):
        x, y = 3 + (i * 37) % 42, 3 + (i * 23) % 26
        p[y][x] = K0
    fotos = [(5, 5), (19, 4), (35, 6), (8, 17), (27, 16)]
    for fx, fy in fotos:
        rechteck(p, fx, fy, fx + 8, fy + 9, WS); rechteck(p, fx + 1, fy + 1, fx + 7, fy + 6, FG)
        rechteck(p, fx + 3, fy + 2, fx + 5, fy + 4, MD); rechteck(p, fx + 2, fy + 5, fx + 6, fy + 6, MD)
    for zx, zy in ((15, 20), (38, 18), (31, 5)):
        rechteck(p, zx, zy, zx + 5, zy + 6, PA)
        for yy in (zy + 2, zy + 4): linie(p, zx + 1, yy, zx + 4, yy, FG)
    pins = [(9, 5), (23, 4), (39, 6), (12, 17), (31, 16), (17, 20), (40, 18)]
    for a, b in ((0, 1), (1, 2), (1, 4), (0, 3), (3, 5), (4, 6), (2, 6), (4, 5)):
        linie(p, *pins[a], *pins[b], RT)
    for x, y in pins: p[y][x] = RT; p[y - 1][x] = WS
    return p

def sockel(kabel):
    """Leerer Sockel 2 x 2 Metatiles (oben drueber gezeichnet, Boden bleibt)."""
    p = leinwand(32, 32)
    rechteck(p, 2, 8, 29, 29, O); rechteck(p, 3, 9, 28, 28, MD); rechteck(p, 4, 10, 27, 27, MM)
    rechteck(p, 4, 10, 27, 11, ML)
    for x, y in ((5, 12), (26, 12), (5, 26), (26, 26)): p[y][x] = WS; p[y + 1][x] = O
    if kabel:
        for x0 in (9, 15, 21):
            pts = [(x0, 4), (x0 + 1, 10), (x0 - 1, 16), (x0 + 2, 22), (x0, 30)]
            for (a, b), (c, d) in zip(pts, pts[1:]):
                linie(p, a, b, c, d, O); linie(p, a + 1, b, c + 1, d, G1 if x0 != 15 else RT)
    else:
        rechteck(p, 11, 15, 20, 22, O); rechteck(p, 12, 16, 19, 21, MD)
        for x, y, c in ((13, 17, RT), (18, 20, G2)): p[y][x] = c
        linie(p, 20, 18, 27, 12, O); linie(p, 20, 19, 27, 13, RT)
    return p

ROHR, DECKEL, GLAS_U, GLAS_O, SOCKEL = saeule()
LEER = [0x1000] * 4
SAEULE = {}                                                    # (dx, dy) -> Metatile
for dx in range(3):
    SAEULE[dx, 0] = metatile(unten_von(0x219), kacheln(ROHR, dx, 0), 0x1000 | (att[0x219 - 512] & 0xFF))
    SAEULE[dx, 1] = metatile(unten_von(0x221), kacheln(DECKEL, dx, 0), 0x1000)
    SAEULE[dx, 2] = metatile(kacheln(GLAS_U, dx, 0), kacheln(GLAS_O, dx, 0), 0x0000)
    SAEULE[dx, 3] = metatile(kacheln(GLAS_U, dx, 1), kacheln(GLAS_O, dx, 1), 0x0000)
    SAEULE[dx, 4] = metatile(unten_von(0x228), kacheln(SOCKEL, dx, 0), 0x1000)
for x0 in (SAEULE1, SAEULE2):
    for (dx, dy), m in SAEULE.items(): put(x0 + dx, dy, m, 1)
WP = wand()
for dx in range(3):
    put(WAND + dx, 0, metatile(unten_von(0x219), kacheln(WP, dx, 0), 0x1000), 1)
    put(WAND + dx, 1, metatile(unten_von(0x221), kacheln(WP, dx, 1), 0x1000), 1)
def setze_sockel(x0, kabel):
    p = sockel(kabel); r = {}
    for dy in range(2):
        for dx in range(2):
            r[x0 + dx, 8 + dy] = metatile(unten_von(0x228), kacheln(p, dx, dy), 0x1000)
            put(x0 + dx, 8 + dy, r[x0 + dx, 8 + dy], 1)
    return r
setze_sockel(UMFORMER, False)
setze_sockel(WANDLER, False)
setze_sockel(SIMULATOR, True)
# Wesensumformer eingebaut (BENNO): Maschine statt Sockel, per setmetatile in ON_LOAD
vorher = v[:]
maschine(UMFORMER, 7)
EINBAU = [(x, y, v[y * W + x] & 0x3FF, (v[y * W + x] >> 10) & 3) for y in range(H) for x in range(W) if v[y * W + x] != vorher[y * W + x]]
v = vorher
assert not frei_m or len(frei_m) >= 0
print('Kacheln frei noch', len(frei_t), '| Metatiles frei noch', len(frei_m))
print('Wesensumformer eingebaut:')
for x, y, m, c in EINBAU: print('\tsetmetatile %d, %d, 0x%X, %s' % (x, y, m, 'TRUE' if c else 'FALSE'))
print('Kaefige offen: setmetatile 19, 4, 0x229, FALSE / 19, 9, 0x229, FALSE; Gitter offen: 6, 9, 0x212 / 6, 10, 0x208')
print('Saeulen: Mitte x %d und %d, Pokemon auf Zeile 3' % (SAEULE1 + 1, SAEULE2 + 1))

# ---------------------------------------------------------------- Dateien schreiben
os.makedirs(OUT, exist_ok=True)
open(OUT + 'map.bin', 'wb').write(struct.pack(f'<{W*H}H', *v))
open(OUT + 'border.bin', 'wb').write(open(SRC + 'border.bin', 'rb').read())
os.makedirs(TS + '/palettes', exist_ok=True)
def writepal(p, cs): open(p, 'w', newline='').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % c for c in cs))
for i in range(16):
    if i == 12: writepal(TS + '/palettes/12.pal', PAL)
    else: shutil.copy(FAC + '/palettes/%02d.pal' % i, TS + '/palettes/%02d.pal' % i)
t = Image.new('P', (128, 256)); t.putpalette(img.getpalette())
for i, d in enumerate(tiles[:512]):
    s = Image.new('P', (8, 8)); s.putdata(d); t.paste(s, (i % 16 * 8, i // 16 * 8))
t.save(TS + '/tiles.png', bits=4)
open(TS + '/metatiles.bin', 'wb').write(b''.join(struct.pack('<8H', *m) for m in mts[:512]))
open(TS + '/metatile_attributes.bin', 'wb').write(struct.pack('<%dH' % len(att[:512]), *att[:512]))
print('Karte', W, H)
