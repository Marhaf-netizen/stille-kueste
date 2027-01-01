# v2.5.13.4 (Wunsch des Nutzers, 30.12.2026): Gebaeude sauber freistellen.
# Viele aufgestempelte Gebaeude (Center, Laden, Haeuser, Funkstation) haben in der unteren Ebene (Boden)
# andere Kacheln als der Boden ringsum: Gras unter Daechern auf Sand, Klippe oder Fels hinter dem Dach.
# Wo die obere Ebene durchsichtig ist, sah man diese Kacheln. Dieses Skript ersetzt in den Gebaeudefeldern
# jeden solchen Bodenviertel durch das passende Viertel des naechsten freien Bodenfelds ausserhalb des Gebaeudes
# und haengt die sauberen Metatiles hinten an die Secondary der Karte an (die Originale bleiben, andere Karten
# benutzen sie weiter). Ersetzt werden nur Kacheln aus der Liste GRUND (Gras, Klippe, Fels, flacher Sand), nie
# Gebaeudekacheln; als Vorbild dient das naechste begehbare leere Feld (ohne Kollision, also kein Baum/Fels).
#
# Wiederholbar: tools/claude/freistellen.json merkt sich je Tileset die Zahl der Metatiles vorher und je neuem
# Metatile das Original. Jeder Lauf setzt erst alles zurueck (Karten auf die Originale, Tileset gekuerzt) und
# rechnet dann neu. Reihenfolge beim Neuerzeugen: Tileset- und Kartengeneratoren, gen_gruen.py, ZULETZT dieses.
# usage: freistellen.py ROOT [--zurueck]   (--zurueck: nur zuruecksetzen)
import sys, os, json, struct
from PIL import Image
root = sys.argv[1]; NUR_ZURUECK = '--zurueck' in sys.argv
STAND = root + '/tools/claude/freistellen.json'

# Gebaeude je Layout: (x, y, Breite, Hoehe)
GEBAEUDE = {
    'LAYOUT_FUNKHOEHE': [(6, 1, 11, 8), (6, 10, 4, 4), (16, 10, 4, 4)],              # Station, Center, Laden
    'LAYOUT_GRAUWASSER': [(1, 7, 4, 4), (7, 5, 4, 4), (16, 11, 4, 4), (6, 13, 4, 4)],  # Center, drei Haeuser
    'LAYOUT_ANKERBRUECK': [(4, 6, 4, 4), (4, 13, 4, 4), (13, 6, 4, 4), (13, 13, 6, 5), (4, 19, 4, 4)],  # Center, Laden, Haus, Institut, Fahrradladen (v2.5.20)
    'LAYOUT_FENNHUSEN': [(2, 4, 4, 4), (2, 12, 4, 4), (13, 12, 4, 4), (18, 12, 4, 4), (16, 18, 4, 4)],  # Center, Laden, zwei Haeuser, MOOR-SAFARI (v2.5.21)
    'LAYOUT_SALZHOEFT': [(3, 15, 4, 4), (12, 15, 4, 4)],                               # Center, Laden
    'LAYOUT_WATTENHAVEN': [(20, 3, 4, 4), (25, 3, 4, 4), (30, 3, 4, 4), (29, 13, 4, 4), (27, 20, 4, 4), (35, 3, 4, 4)],  # Center, Laden, Taucher, Fischer, Pflegestation (v2.5.14)
    'LAYOUT_WATTENHAVEN_EBBE': [(20, 3, 4, 4), (25, 3, 4, 4), (30, 3, 4, 4), (29, 13, 4, 4), (27, 20, 4, 4), (35, 3, 4, 4)],
    'LAYOUT_WINDHEIDE': [(16, 11, 4, 4)],                                              # Glutstube
}

# Kacheln (Nummer ohne Palette/Spiegelung), die als falscher Boden unter Gebaeuden vorkommen
GRUND_GENERAL = {0x002, 0x003,                                            # Gras
                 0x080, 0x081, 0x086, 0x090, 0x091, 0x092, 0x093, 0x096, 0x097, 0x098, 0x099,   # Klippe
                 0x04E, 0x04F, 0x05E, 0x05F}                               # Fels
GRUND = {'gTileset_Fennhusen': {0x227, 0x228, 0x229, 0x22A},              # dunkler Fels hinter dem Center-Dach
         'gTileset_Salzhoeft': {0x227, 0x228, 0x229, 0x22A},
         'gTileset_Dewford': {0x360, 0x361, 0x370, 0x371, 0x01E}}          # flacher Sand, Grasrest am Dach

layouts = {l['id']: l for l in json.load(open(root + '/data/layouts/layouts.json'))['layouts'] if l.get('id')}
def tsdir(sym):
    import re
    name = re.sub(r'(?<!^)([A-Z])', r'_\1', sym.replace('gTileset_', '')).lower()
    for base in ('primary', 'secondary'):
        d = root + '/data/tilesets/%s/%s' % (base, name)
        if os.path.isdir(d): return d
    raise SystemExit('Tileset nicht gefunden: ' + sym)
def lies(d):
    mt = open(d + '/metatiles.bin', 'rb').read(); at = open(d + '/metatile_attributes.bin', 'rb').read()
    return [list(struct.unpack_from('<8H', mt, i * 16)) for i in range(len(mt) // 16)], \
           [struct.unpack_from('<H', at, i * 2)[0] for i in range(len(at) // 2)]
def schreib(d, e, a):
    with open(d + '/metatiles.bin', 'wb') as f:
        for x in e: f.write(struct.pack('<8H', *x))
    with open(d + '/metatile_attributes.bin', 'wb') as f:
        for x in a: f.write(struct.pack('<H', x))
def karte(lid):
    L = layouts[lid]; p = root + '/' + L['blockdata_filepath']
    b = open(p, 'rb').read(); return p, L['width'], L['height'], list(struct.unpack('<%dH' % (len(b) // 2), b))

stand = json.load(open(STAND)) if os.path.exists(STAND) else {}
# ---- zuruecksetzen
for ts, s in stand.items():
    d = tsdir(ts); e, a = lies(d); basis = s['basis']
    orig = {basis + 0x200 + i: o for i, o in enumerate(s['original'])}
    for lid, Ld in layouts.items():
        if Ld.get('secondary_tileset') != ts or 'blockdata_filepath' not in Ld: continue
        p, w, h, M = karte(lid)
        neu = [(v & ~0x3FF) | orig[v & 0x3FF] if (v & 0x3FF) in orig else v for v in M]
        if neu != M: open(p, 'wb').write(struct.pack('<%dH' % len(neu), *neu))
    if len(e) > basis: schreib(d, e[:basis], a[:basis])
stand = {}
if NUR_ZURUECK:
    if os.path.exists(STAND): os.remove(STAND)
    print('zurueckgesetzt'); sys.exit(0)

# ---- Kacheln und Bodenkacheln
class TS:
    def __init__(self, lid):
        L = layouts[lid]; self.pd, self.sd = tsdir(L['primary_tileset']), tsdir(L['secondary_tileset'])
        self.P = lies(self.pd); self.S = lies(self.sd)
        self.pim, self.sim = Image.open(self.pd + '/tiles.png'), Image.open(self.sd + '/tiles.png')
        def pals(d): return [[tuple(map(int, l.split())) for l in open(d + '/palettes/%02d.pal' % i).read().split('\n')[3:19] if l.strip()] for i in range(16)]
        pp, sp = pals(self.pd), pals(self.sd); self.pal = pp[:6] + sp[6:13] + pp[13:]
    def entry(self, m): return (self.P[0] if m < 0x200 else self.S[0])[m if m < 0x200 else m - 0x200]
    def pix(self, v, layer):
        i = v & 0x3FF; im = self.pim if i < 512 else self.sim; i = i if i < 512 else i - 512
        w = im.width // 8
        if i >= w * (im.height // 8): return [None if layer else (0, 0, 0)] * 64
        t = im.crop(((i % w) * 8, (i // w) * 8, (i % w) * 8 + 8, (i // w) * 8 + 8))
        if v & 0x400: t = t.transpose(Image.FLIP_LEFT_RIGHT)
        if v & 0x800: t = t.transpose(Image.FLIP_TOP_BOTTOM)
        pal = self.pal[(v >> 12) & 15]
        return [None if (c == 0 and layer) else pal[c] for c in (t.get_flattened_data() if hasattr(t, "get_flattened_data") else t.getdata())]
    def bodenkacheln(self):
        alle = self.P[0] + self.S[0]
        oben = {t & 0x3FF for e in alle for t in e[4:]} - {0}
        leer = [e for e in alle if all((t & 0x3FF) == 0 for t in e[4:])]
        return {t & 0x3FF for e in leer for t in e[:4]} - oben
def wasser(ts, m):               # Verhalten (untere 8 Bit der Attribute): MB_POND_WATER .. MB_UNUSED_SOOTOPOLIS_DEEP_WATER_2, FAST/CYCLING_ROAD_WATER
    a = (ts.P[1] if m < 0x200 else ts.S[1])[m if m < 0x200 else m - 0x200] & 0xFF
    return 0x10 <= a <= 0x1A or a in (0x2C, 0x2D)
def leer(ts, m): return all((t & 0x3FF) == 0 for t in ts.entry(m)[4:])

for lid, rects in GEBAEUDE.items():
    ts = TS(lid); sym = layouts[lid]['secondary_tileset']; boden = GRUND_GENERAL | GRUND.get(layouts[lid]['secondary_tileset'], set())
    s = stand.setdefault(sym, {'basis': len(ts.S[0]), 'original': []})
    p, w, h, M = karte(lid)
    drin = {(x + i, y + j) for x, y, bw, bh in rects for i in range(bw) for j in range(bh)}
    def ring(x, y, bw, bh):       # begehbare Felder (kein Wasser) im Ring um das Gebaeude
        r = []
        for yy in range(y - 1, y + bh + 1):
            for xx in range(x - 1, x + bw + 1):
                if not (0 <= xx < w and 0 <= yy < h) or (xx, yy) in drin: continue
                v = M[yy * w + xx]; m = v & 0x3FF
                if (v >> 10) & 3 or wasser(ts, m): continue
                r.append((xx, yy, m))
        return r
    def vorbild(rg, cx, cy, k):   # naechstes Ringfeld zur Mitte des Viertels k; bei Gleichstand das seitliche
        px, py = cx * 16 + 4 + 8 * (k % 2), cy * 16 + 4 + 8 * (k // 2)
        def d(c):
            dx = max(c[0] * 16 - px, 0, px - (c[0] * 16 + 15)); dy = max(c[1] * 16 - py, 0, py - (c[1] * 16 + 15))
            return (dx * dx + dy * dy, dy)
        return min(rg, key=d)[2] if rg else None
    geaendert = 0
    for x, y, bw, bh in rects:
        rg = ring(x, y, bw, bh)
        if not rg: continue
        # Gras am Gebaeude bleibt, wenn im Ring Gras liegt (Rasenstreifen am Weg sieht gewollt aus)
        gras_da = any((t & 0x3FF) in (2, 3) for c in rg for t in ts.entry(c[2])[:4])
        for j in range(bh):
            for i in range(bw):
                cx, cy = x + i, y + j; v = M[cy * w + cx]; m = v & 0x3FF; e = list(ts.entry(m))
                if leer(ts, m): continue
                neu = list(e)
                for k in range(4):
                    if (e[k] & 0x3FF) not in boden: continue
                    re_ = ts.entry(vorbild(rg, cx, cy, k))
                    oben = ts.pix(e[4 + k], 1)
                    if all(c is not None for c in oben): continue       # ganz verdeckt
                    if (e[k] & 0x3FF) in (2, 3) and (gras_da or (re_[k] & 0x3FF) in (2, 3)): continue   # Gras bleibt Gras
                    if ts.pix(e[k], 0) != ts.pix(re_[k], 0):
                        if '-v' in sys.argv: print('  ', lid, (cx, cy), k, '%03X' % m, 'unten %03x -> %03x' % (e[k] & 0x3FF, re_[k] & 0x3FF), 'oben %03x' % (e[4 + k] & 0x3FF))
                        neu[k] = re_[k]
                if neu == e: continue
                attr = (ts.P[1] if m < 0x200 else ts.S[1])[m if m < 0x200 else m - 0x200]
                for n in range(s['basis'], len(ts.S[0])):              # schon angelegt?
                    if ts.S[0][n] == neu and ts.S[1][n] == attr and s['original'][n - s['basis']] == m: nm = 0x200 + n; break
                else:
                    assert len(ts.S[0]) < 512, sym + ': Secondary voll'
                    ts.S[0].append(neu); ts.S[1].append(attr); s['original'].append(m); nm = 0x200 + len(ts.S[0]) - 1
                M[cy * w + cx] = (v & ~0x3FF) | nm; geaendert += 1
    open(p, 'wb').write(struct.pack('<%dH' % len(M), *M))
    schreib(ts.sd, ts.S[0], ts.S[1])
    print('%-24s %2d Felder freigestellt, %s jetzt %d Metatiles (%d neu)' % (lid, geaendert, sym, len(ts.S[0]), len(ts.S[0]) - s['basis']))
json.dump(stand, open(STAND, 'w'), indent=1)
# Fuer src/fieldmap.c: ab welchem Metatile die freigestellten Kopien je Secondary liegen. Ein alter Spielstand
# legt beim Laden den gespeicherten Kartenausschnitt zurueck; auf diesen Feldern bleibt die neue Karte.
with open(root + '/include/freistellen.h', 'w') as f:
    f.write('// Erzeugt von tools/claude/freistellen.py (v2.5.13.4), nicht von Hand aendern.\n')
    for ts_, st in sorted(stand.items()):
        if st['original']: f.write('extern const struct Tileset %s;\n' % ts_)
    f.write('static const struct { const struct Tileset *ts; u16 erstes; } sFreigestellt[] = {\n')
    for ts_, st in sorted(stand.items()):
        if st['original']: f.write('    {&%s, 0x%03X},\n' % (ts_, 0x200 + st['basis']))
    f.write('    {NULL, 0},\n};\n')
