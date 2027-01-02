# Regionskarte „Die Stille Küste“ (v2.3.11) im Stil der Smaragd-Karte.
# Erzeugt aus den Listen unten:
#   graphics/pokenav/region_map/map.png, map.bin, map.pal   (Wandkarte, Flugkarte, PokéNav)
#   graphics/pokedex/region_map.png, region_map.bin, region_map.pal   (Gebietsanzeige im Pokédex)
#   src/data/region_map/region_map_layout.h   (Raster 28×15: welches MAPSEC liegt auf welchem Feld)
#   src/data/region_map/region_map_sections.json   (x, y, Breite, Höhe der eigenen MAPSECs)
#   und die Kachelzahl (-num_tiles) in src/region_map.c
# Gebaute Orte und Routen haben ein MAPSEC (Cursor zeigt den Namen), geplante sind nur gezeichnet
# (grauer Ring, gepunkteter Weg) und liegen auf MAPSEC_NONE.
# Neuer Ort in einem späteren Paket: in ORTE bzw. ROUTEN das MAPSEC eintragen (statt None),
# Skript laufen lassen, neu bauen. Für Flugziele zusätzlich FLAG_VISITED_* setzen (siehe SPIELBIBEL).
# usage: gen_regionskarte.py [ROOT] [--vorschau OUT.png]
import sys, os, json, re, math, random
from PIL import Image

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else \
    os.path.abspath(os.path.dirname(__file__) + '/../..')
VORSCHAU = sys.argv[sys.argv.index('--vorschau') + 1] if '--vorschau' in sys.argv else None
GW, GH = 28, 15            # Raster (Felder), Feld (c, r) liegt auf Kachel (c + 1, r + 2)
TW, TH = 30, 20            # sichtbare Kacheln
W, H = TW * 8, TH * 8
MAXTILES = 250             # affine Karte: höchstens 256 Kacheln (8bpp, ab Zeichenblock 2)

# Palette (Index in der Karte; im Speicher ab Farbe 112). 1–28 wie in Smaragd, 29–31 neu.
PAL = [(0, 0, 0), (156, 213, 255), (164, 180, 255), (123, 180, 213), (74, 156, 230), (41, 131, 230),
       (65, 106, 205), (0, 115, 172), (32, 74, 197), (0, 57, 139), (213, 255, 123), (172, 238, 49),
       (98, 213, 0), (57, 172, 8), (0, 115, 0), (205, 205, 148), (0, 0, 0), (255, 255, 255),
       (238, 230, 172), (238, 230, 115), (238, 189, 57), (246, 213, 82), (230, 164, 0), (255, 172, 16),
       (255, 57, 16), (246, 0, 0), (148, 0, 0), (205, 205, 205), (98, 98, 98),
       (139, 131, 74), (172, 131, 164), (189, 106, 65)]
SEE1, SEE2 = 1, 2
GRUEN = [14, 13, 12, 11, 10]           # Höhenstufen, unten nach oben
WEG = {0: 22, 1: 20, 2: 20, 3: 21, 4: 21}  # Route über Höhenstufe
SAND, SAND2, WEISS, GRAU, DGRAU, SCHWARZ = 15, 18, 17, 27, 28, 16
MOOR, HEIDE, GLUT = 29, 30, 31

# Küste: Feldspalte, ab der in Zeile r Land beginnt (Meer im Westen)
KUESTE = {-2: 12, -1: 11.6, 0: 11.4, 1: 11.0, 2: 11.2, 3: 16.0, 4: 16.0, 5: 15.4, 6: 14.4, 7: 13.4,
          8: 12.4, 9: 11.2, 10: 10.5, 11: 9.6, 12: 8.8, 13: 8.6, 14: 8.0, 15: 7.6, 16: 7.4, 17: 7.2}
KLIPPEN = [(10.5, 13.6), (2.6, 5.6)]   # Zeilenbereiche mit Steilküste (grauer Rand)
INSELN = [((3, 1), (1.0, 0.75)), ((1, 9), (0.6, 0.45)), ((4, 12), (0.5, 0.4))]   # Tiefholm, zwei Klippen im Meer

# Orte: Name, Feld, Art (arena / ort / insel), MAPSEC oder None (geplant)
ORTE = [
    ('GRAUWASSER', (10, 14), 'ort', 'MAPSEC_DEWFORD_TOWN'),
    ('ANKERBRÜCK', (10, 11), 'arena', 'MAPSEC_SLATEPORT_CITY'),
    ('FENNHUSEN', (13, 8), 'arena', 'MAPSEC_FALLARBOR_TOWN'),
    ('SALZHÖFT', (16, 6), 'arena', 'MAPSEC_VERDANTURF_TOWN'),
    ('FUNKHÖHE', (16, 3), 'arena', 'MAPSEC_FORTREE_CITY'),
    ('WATTENHAVEN', (13, 2), 'ort', 'MAPSEC_MOSSDEEP_CITY'),   # v2.5, Hafen am Watt
    ('RUNGHOLT', (7, 4), 'arena', 'MAPSEC_SOOTOPOLIS_CITY'),   # v2.6, versunkene Stadt im Watt
    ('KLOSTER STILLWASSER', (22, 3), 'arena', 'MAPSEC_LILYCOVE_CITY'),   # v2.8, Name im Spiel STILLWASSER
    ('KRÄHENKAI', (12, 1), 'arena', None),
    ('KAP NORDFEUER', (17, 0), 'arena', None),
    ('LINDENHAG', (20, 11), 'ort', 'MAPSEC_ROUTE_120'),   # v2.3.14, Baumdorf hinter dem Uhlenwald
    ('TIEFHOLM', (3, 1), 'insel', None),
]
# Routen und Gebiete mit Feldern: Name, Felder, MAPSEC oder None, Art (weg / wasser / strand / hoehle)
ROUTEN = [
    ('GRAUWASSER-STRAND', [(8, 14), (9, 14)], 'MAPSEC_ROUTE_106', 'strand'),
    ('KLIPPENPFAD', [(10, 13), (10, 12)], 'MAPSEC_ROUTE_107', 'weg'),
    ('NEBELGROTTE', [(9, 12)], 'MAPSEC_GRANITE_CAVE', 'hoehle'),
    ('DEICHWEG', [(11, 11), (12, 11), (13, 11), (13, 10), (13, 9)], 'MAPSEC_ROUTE_108', 'weg'),
    ('IRRLICHTMOOR', [(14, 8), (15, 8), (16, 8), (16, 7)], 'MAPSEC_ROUTE_113', 'weg'),
    ('WINDHEIDE', [(16, 5)], 'MAPSEC_ROUTE_119', 'weg'),
    ('SALZGROTTE', [(16, 4)], 'MAPSEC_RUSTURF_TUNNEL', 'hoehle'),   # v2.5.13.2, zwischen Windheide und Funkhoehe
    ('WÜNSCHELWALD', [(c, 11) for c in range(14, 20)], 'MAPSEC_PETALBURG_WOODS', 'weg'),   # v2.3.13
    ('BLÜTENPFAD', [(14, 9), (15, 9), (16, 9)], 'MAPSEC_ROUTE_117', 'weg'),   # v2.5.17, östlich von Fennhusen
    ('FEENWALD', [(17, 9)], 'MAPSEC_ROUTE_116', 'weg'),   # v2.5.17
    ('SEEWEG', [(15, 3), (14, 3), (13, 3)], 'MAPSEC_ROUTE_105', 'wasser'),   # v2.4, mit KLIPPs LAPRAS
    ('WANDERDÜNEN', [(14, 2), (15, 2)], 'MAPSEC_ROUTE_111', 'strand'),   # v2.5.1, oestlich von Wattenhaven
    ('KLOSTERWEG', [(17, 3), (18, 3), (19, 3), (20, 3), (21, 3)], 'MAPSEC_ROUTE_121', 'weg'),   # v2.8, östlich der FUNKHÖHE
    # geplant
    ('Watt bei Ebbe', [(13, 3), (12, 3), (11, 3), (10, 3), (9, 3), (8, 3), (8, 4), (7, 4)], None, 'wasser'),
    ('Weg nach Norden', [(16, 3), (16, 2), (16, 1), (15, 1), (14, 1), (13, 1), (12, 1)], None, 'weg'),
    ('Kapweg', [(16, 1), (17, 1), (17, 0)], None, 'weg'),
    ('Überfahrt', [(12, 1), (11, 1), (10, 1), (9, 1), (8, 1), (7, 1), (6, 1), (5, 1), (4, 1), (3, 1)], None, 'wasser'),
    ('Rundweg übers Meer', [(7, 4)] + [(7, r) for r in range(5, 15)] + [(8, 14)], None, 'wasser'),
]
# Landschaften (Fläche, mit unruhigem Rand): Art, Mitte (Feld), Radien (Felder)
GEBIETE = [
    ('moor', (14.5, 8.2), (2.6, 1.6)),        # Irrlichtmoor um Fennhusen
    ('salz', (17.4, 6.0), (1.3, 0.9)),        # Salzwiese bei Salzhöft
    ('heide', (17.6, 4.2), (1.6, 1.4)),       # Windheide
    ('wald', (18.5, 11.0), (3.4, 1.7)),       # Uhlenwald (v2.3.13) bis vor Lindenhag
    ('glut', (20.5, 7.8), (1.8, 1.3)),        # Glutmoor (geplant)
    ('schnee', (22.0, 0.6), (3.2, 1.6)),      # Schneeheide (geplant)
    ('duene', (14.9, 1.9), (1.4, 0.8)),       # Wanderdünen (v2.5.1, östlich von Wattenhaven)
    ('watt', (9.0, 3.6), (4.6, 1.5)),         # Watt vor Wattenhaven und Rungholt (geplant)
]

# ---------------------------------------------------------------- Rauschen
random.seed(11)
def rauschfeld(gitter, seed):
    rnd = random.Random(seed); gw, gh = W // gitter + 3, H // gitter + 3
    g = [[rnd.random() for _ in range(gw)] for _ in range(gh)]
    def f(x, y):
        fx, fy = x / gitter, y / gitter; ix, iy = int(fx), int(fy); tx, ty = fx - ix, fy - iy
        tx, ty = tx * tx * (3 - 2 * tx), ty * ty * (3 - 2 * ty)
        a = g[iy][ix] * (1 - tx) + g[iy][ix + 1] * tx; b = g[iy + 1][ix] * (1 - tx) + g[iy + 1][ix + 1] * tx
        return a * (1 - ty) + b * ty
    return f
N1, N2, N3 = rauschfeld(12, 1), rauschfeld(28, 2), rauschfeld(6, 3)

def zelle(px, py): return px / 8 - 1, py / 8 - 2        # Pixel -> Feldkoordinaten (Ecke)
def kueste(r):
    r0 = math.floor(r); t = r - r0
    a, b = KUESTE.get(r0, KUESTE[max(min(r0, 17), -2)]), KUESTE.get(r0 + 1, KUESTE[max(min(r0 + 1, 17), -2)])
    t = t * t * (3 - 2 * t)
    return a * (1 - t) + b * t

# ---------------------------------------------------------------- Land und Höhe
land = [[False] * W for _ in range(H)]
for py in range(H):
    for px in range(W):
        cx, cy = zelle(px + 0.5, py + 0.5)
        k = kueste(cy - 0.5) + (N1(px, py) - 0.5) * 0.9 + (N3(px, py) - 0.5) * 0.35
        l = cx >= k
        for (ix, iy), (rx, ry) in INSELN:
            dx, dy = (cx - ix - 0.5) / rx, (cy - iy - 0.5) / ry
            if dx * dx + dy * dy + (N3(px, py) - 0.5) * 0.5 < 1: l = True
        land[py][px] = l
# Felder, die Land sein müssen (Orte, Landrouten), und Wasserwege, die Meer sein müssen
for name, (c, r), art, ms in ORTE:
    if art == 'insel': continue
    for py in range((r + 2) * 8 + 1, (r + 3) * 8 - 1):
        for px in range((c + 1) * 8 + 1, (c + 2) * 8 - 1): land[py][px] = True
for name, felder, ms, art in ROUTEN:
    if art in ('weg', 'strand', 'hoehle'):
        for c, r in felder:
            for py in range((r + 2) * 8, (r + 3) * 8):
                for px in range((c + 1) * 8, (c + 2) * 8): land[py][px] = True
# Abstand zum Meer (Pixel), für die Höhenstufen
INF = 999
dist = [[0 if not land[y][x] else INF for x in range(W)] for y in range(H)]
for _ in range(2):
    for y in range(H):
        for x in range(W):
            if dist[y][x]:
                if y: dist[y][x] = min(dist[y][x], dist[y - 1][x] + 1)
                if x: dist[y][x] = min(dist[y][x], dist[y][x - 1] + 1)
    for y in range(H - 1, -1, -1):
        for x in range(W - 1, -1, -1):
            if dist[y][x]:
                if y < H - 1: dist[y][x] = min(dist[y][x], dist[y + 1][x] + 1)
                if x < W - 1: dist[y][x] = min(dist[y][x], dist[y][x + 1] + 1)
stufe = [[0] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        if land[y][x]:
            d = min(dist[y][x], 60)
            h = 0.9 + min(d, 24) * 0.06 + (N2(x, y) - 0.5) * 4.2 + (N1(x, y) - 0.5) * 0.8
            s = 0 if d < 3 else max(0, min(4, int(h + 0.6)))
            stufe[y][x] = s

def in_gebiet(px, py, art):
    cx, cy = zelle(px + 0.5, py + 0.5)
    for a, (mx, my), (rx, ry) in GEBIETE:
        if a != art: continue
        dx, dy = (cx - mx) / rx, (cy - my) / ry
        if dx * dx + dy * dy + (N3(px, py) - 0.5) * 0.7 + (N1(px, py) - 0.5) * 0.4 < 1: return True
    return False

def klippe(py):
    cy = zelle(0, py + 0.5)[1]
    return any(a <= cy <= b for a, b in KLIPPEN)

# ---------------------------------------------------------------- Malen
img = [[0] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        if not land[y][x]:
            img[y][x] = SEE1 if y % 2 == 0 else SEE2
            if in_gebiet(x, y, 'watt'):
                img[y][x] = SAND if y % 2 == 0 else (3 if (x // 2 + y // 2) % 3 else SAND)
            continue
        kuestenrand = any(not land[y + dy][x + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                          if 0 <= x + dx < W and 0 <= y + dy < H)
        c = GRUEN[stufe[y][x]]
        if in_gebiet(x, y, 'moor'): c = MOOR if (x + 2 * y) % 5 else 13
        elif in_gebiet(x, y, 'salz'): c = SAND2 if (x + y) % 4 else 19
        elif in_gebiet(x, y, 'heide'): c = HEIDE if (x * 3 + y) % 7 else 12
        elif in_gebiet(x, y, 'wald'): c = 14 if ((x % 4) + (y % 4) * 2) % 5 else 13
        elif in_gebiet(x, y, 'glut'): c = GLUT if (x + y * 3) % 6 else MOOR
        elif in_gebiet(x, y, 'schnee'): c = WEISS if (x + y) % 5 else GRAU
        elif in_gebiet(x, y, 'duene'): c = SAND2 if y % 3 else SAND
        if kuestenrand: c = DGRAU if klippe(y) else 14
        img[y][x] = c

def feld_pixel(c, r):
    for py in range((r + 2) * 8, (r + 3) * 8):
        for px in range((c + 1) * 8, (c + 2) * 8): yield px, py

# gebaute Routen: ganze Felder, Farbe nach Höhenstufe (wie in Smaragd)
for name, felder, ms, art in ROUTEN:
    if not ms: continue
    for c, r in felder:
        for px, py in feld_pixel(c, r):
            if art == 'weg': img[py][px] = WEG[stufe[py][px]] if land[py][px] else 4
            elif art == 'strand': img[py][px] = SAND2 if (py % 3) else SAND
        if art == 'hoehle':   # Höhleneingang: grauer Fels mit dunkler Öffnung
            x0, y0 = (c + 1) * 8, (r + 2) * 8
            fels = ['..####..', '.######.', '###..###', '##....##', '##....##', '#......#', '........', '........']
            for j, zeile in enumerate(fels):
                for i, ch in enumerate(zeile):
                    if ch == '#': img[y0 + j][x0 + i] = GRAU if j < 2 else DGRAU
                    elif ch == '.' and 2 <= j < 6 and 1 <= i < 7: img[y0 + j][x0 + i] = SCHWARZ

# geplante Wege: gepunktet von Feldmitte zu Feldmitte
def punkt(px, py, wasser):
    for dx in range(2):
        for dy in range(2):
            x, y = px + dx, py + dy
            if 0 <= x < W and 0 <= y < H:
                img[y][x] = WEISS if not land[y][x] else SAND2
for name, felder, ms, art in ROUTEN:
    if ms: continue
    for (c1, r1), (c2, r2) in zip(felder, felder[1:]):
        x1, y1, x2, y2 = (c1 + 1) * 8 + 3, (r1 + 2) * 8 + 3, (c2 + 1) * 8 + 3, (r2 + 2) * 8 + 3
        if y1 == y2:
            for x in range(min(x1, x2), max(x1, x2) + 1, 4): punkt(x, y1, art == 'wasser')
        else:
            for y in range(min(y1, y2), max(y1, y2) + 1, 4): punkt(x1, y, art == 'wasser')

# Ortsmarken (Kugel aus Smaragd; Ecken bleiben Untergrund)
KUGEL = ['.WSSSSW.', 'WSAABBGW', 'SAWWABCG', 'SAWWABCG', 'SBAABBCG', 'SBBBBCCG', 'WSCCCCGW', '.WGGGGW.']
FARBEN = {'ort': {'A': 3, 'B': 7, 'C': 9}, 'arena': {'A': 23, 'B': 24, 'C': 26}}
for name, (c, r), art, ms in ORTE:
    x0, y0 = (c + 1) * 8, (r + 2) * 8
    for j, zeile in enumerate(KUGEL):
        for i, ch in enumerate(zeile):
            if ch == '.': continue
            if ms:
                img[y0 + j][x0 + i] = {'W': DGRAU, 'S': WEISS, 'G': GRAU}.get(ch) or FARBEN[art][ch]
            else:   # geplant: nur Umriss
                if ch in 'WSG': img[y0 + j][x0 + i] = DGRAU
                elif ch in 'AB' and (i, j) in ((2, 2), (3, 2), (2, 3), (3, 3)): img[y0 + j][x0 + i] = GRAU

# ---------------------------------------------------------------- Kacheln
kacheln, index, tmap = [], {}, [[0] * TW for _ in range(TH)]
see = tuple((SEE1 if y % 2 == 0 else SEE2) for y in range(8) for x in range(8))
kacheln.append(see); index[see] = 0
for ty in range(TH):
    for tx in range(TW):
        k = tuple(img[ty * 8 + y][tx * 8 + x] for y in range(8) for x in range(8))
        if k not in index: index[k] = len(kacheln); kacheln.append(k)
        tmap[ty][tx] = index[k]
# Zu viele Kacheln: seltene, sehr ähnliche Geländekacheln zusammenlegen (Orte, Wege, Punkte bleiben genau)
GESCHUETZT = {WEISS, SCHWARZ, 3, 7, 9, 23, 24, 26, GRAU}
def abstand(a, b): return sum(1 for u, v in zip(a, b) if u != v)
haeufig = {}
for zeile in tmap:
    for t in zeile: haeufig[t] = haeufig.get(t, 0) + 1
print('Kacheln vor dem Zusammenlegen:', len(kacheln))
ersatz = {}
aktiv = [i for i in range(len(kacheln))]
while len(aktiv) > MAXTILES - 10:
    best = None
    for i in aktiv:
        if i == 0 or GESCHUETZT & set(kacheln[i]): continue
        for j in aktiv:
            if j == i: continue
            dd = abstand(kacheln[i], kacheln[j]) * 4 + haeufig[i]
            if best is None or dd < best[0]: best = (dd, i, j)
    if best is None: break
    _, i, j = best
    ersatz[i] = j; haeufig[j] += haeufig[i]; aktiv.remove(i)
    for k, v in list(ersatz.items()):
        if v == i: ersatz[k] = j
neu = {alt: n for n, alt in enumerate(aktiv)}
for ty in range(TH):
    for tx in range(TW):
        t = tmap[ty][tx]; t = ersatz.get(t, t); tmap[ty][tx] = neu[t]
        for y in range(8):
            for x in range(8): img[ty * 8 + y][tx * 8 + x] = kacheln[t][y * 8 + x]
kacheln = [kacheln[a] for a in aktiv]
n = len(kacheln)
print('Kacheln:', n)
if n > MAXTILES: sys.exit(f'zu viele Kacheln ({n} > {MAXTILES}), Rauschen oder Gebiete verringern')

def png(pfad):
    rows = (n + 15) // 16
    im = Image.new('P', (128, rows * 8), 0)
    pal = [0] * 768
    for i, (r, g, b) in enumerate(PAL): pal[(112 + i) * 3:(112 + i) * 3 + 3] = [r, g, b]
    im.putpalette(pal)
    for i, k in enumerate(kacheln):
        bx, by = (i % 16) * 8, (i // 16) * 8
        for j, v in enumerate(k): im.putpixel((bx + j % 8, by + j // 8), 112 + v)
    im.save(pfad)
def jasc(pfad, anzahl):
    farben = (PAL + [(0, 0, 0)] * anzahl)[:anzahl]
    open(pfad, 'w', newline='\r\n' if b'\r\n' in open(pfad, 'rb').read() else '\n').write(
        'JASC-PAL\n0100\n%d\n' % anzahl + ''.join('%d %d %d\n' % c for c in farben))

nav = ROOT + '/graphics/pokenav/region_map/'
png(nav + 'map.png'); jasc(nav + 'map.pal', 32)
aff = bytearray(64 * 64)
for ty in range(TH):
    for tx in range(TW): aff[ty * 64 + tx] = tmap[ty][tx]
open(nav + 'map.bin', 'wb').write(aff)
dex = ROOT + '/graphics/pokedex/'
png(dex + 'region_map.png'); jasc(dex + 'region_map.pal', 48)
txt = bytearray(32 * 32 * 2)
for ty in range(TH):
    for tx in range(TW): txt[(ty * 32 + tx) * 2] = tmap[ty][tx]
open(dex + 'region_map.bin', 'wb').write(txt)

# Kachelzahl in src/region_map.c
p = ROOT + '/src/region_map.c'; s = open(p).read()
s = re.sub(r'(region_map/map\.png", "\.8bpp\.smol", "-num_tiles )\d+', r'\g<1>%d' % n, s)
s = re.sub(r'(pokedex/region_map\.png", "\.8bpp\.smol", "-num_tiles )\d+', r'\g<1>%d' % n, s)
open(p, 'w').write(s)

# ---------------------------------------------------------------- Raster und MAPSEC-Daten
raster = [['MAPSEC_NONE'] * GW for _ in range(GH)]
felder_von = {}
for name, (c, r), art, ms in ORTE:
    if ms: raster[r][c] = ms; felder_von.setdefault(ms, []).append((c, r))
for name, felder, ms, art in ROUTEN:
    if ms:
        for c, r in felder: raster[r][c] = ms; felder_von.setdefault(ms, []).append((c, r))
with open(ROOT + '/src/data/region_map/region_map_layout.h', 'w') as f:
    f.write('// Erzeugt von tools/claude/gen_regionskarte.py (Regionskarte der Stillen Küste), nicht von Hand ändern\n')
    f.write('static const mapsec_u8_t sRegionMap_MapSectionLayout[MAP_HEIGHT][MAP_WIDTH] = {\n')
    for zeile in raster: f.write('    {' + ', '.join(zeile) + '},\n')
    f.write('};\n')
p = ROOT + '/src/data/region_map/region_map_sections.json'
d = json.load(open(p))
for e in d['map_sections']:
    if e['id'] in felder_von:
        fs = felder_von[e['id']]
        x0, y0 = min(c for c, r in fs), min(r for c, r in fs)
        e['x'], e['y'] = x0, y0
        e['width'], e['height'] = max(c for c, r in fs) - x0 + 1, max(r for c, r in fs) - y0 + 1
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')

if VORSCHAU:   # Vorschau mit Raster und Namen der gebauten Felder (nur zum Ansehen)
    from PIL import ImageDraw
    im = Image.new('RGB', (W, H))
    for y in range(H):
        for x in range(W): im.putpixel((x, y), PAL[img[y][x]])
    im = im.resize((W * 4, H * 4), Image.NEAREST); dr = ImageDraw.Draw(im)
    for c in range(GW + 1): dr.line(((c + 1) * 32, 64, (c + 1) * 32, 64 + GH * 32), fill=(0, 0, 0))
    for r in range(GH + 1): dr.line((32, (r + 2) * 32, 32 + GW * 32, (r + 2) * 32), fill=(0, 0, 0))
    namen = {ms: n for n, f, ms, a in ROUTEN if ms}; namen.update({ms: n for n, f, a, ms in ORTE if ms})
    for ms, fs in felder_von.items():
        c, r = fs[0]; dr.text(((c + 1) * 32 + 2, (r + 2) * 32 + 2), namen[ms][:6], fill=(0, 0, 0))
    im.save(VORSCHAU)
print('fertig')
