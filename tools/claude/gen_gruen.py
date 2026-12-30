# v2.4.4: Mehr Gruen auf den Aussenkarten.
# Haengt die "Greenery Tiles" (Kunst FM und Zeikaro, Port Rahtak) und zwei Kacheln von Oomer
# (Beerenbusch, Felsen) als zusaetzliche Metatiles an Secondary-Tilesets an und stempelt sie
# an festen Stellen auf die eigenen Karten (Liste STEMPEL unten).
#
# Reihenfolge: NACH den Generatoren der Tilesets (gen_salzhoeft.py) und der Karten
# (gen_windheide.py, gen_deichweg.py, gen_uhlenwald.py, gen_strand_baeume.py ...) laufen lassen.
# Das Skript ist wiederholbar: eigene Metatiles (erkennbar an Palette PAL in der oberen Ebene)
# werden vor dem Anhaengen entfernt, gestempelte Felder ueberschrieben.
#
# Jedes Objekt besteht aus Feldern zu 16x16: unten der Boden (untere Ebene des angegebenen
# Boden-Metatiles), darueber die Grafik (Palette PAL, Ebene "covered", also unter dem Spieler).
# Feste Objekte bekommen Kollision 1. Geprueft wird: Boden stimmt, Abstand zu Kartenuebergaengen
# (dort werden die Nachbarkarten mit dem eigenen Tileset gezeichnet), und dass kein vorher
# erreichbares Feld unerreichbar wird.
# usage: gen_gruen.py ROOT [--vorschau OUT.png]
import sys, os, json, struct
from PIL import Image

root = sys.argv[1]
HIER = os.path.dirname(os.path.abspath(__file__))
QUELLEN = HIER + '/quellen/gruen'
PAL = 11                     # in Dewford und Salzhoeft frei (12 sind die grossen Baeume von LeoB)
TILESETS = ['dewford', 'salzhoeft']
RAND = 8                     # Abstand zu Kanten mit Kartenuebergang links/rechts (Felder)
ANIM = {'dewford': (170, 176)}   # Fahne (src/tileset_anims.c)
RAND_V = 6                   # oben/unten

GRAS, SAND, WEG = 0x001, 0x124, 0x121

# Name: (Bild, x, y, Breite, Hoehe in Feldern, fest)
OBJEKTE = {
    'laubbaum':   ('rahtak', 16, 0, 3, 3, True),
    'tanne':      ('rahtak', 0, 64, 2, 3, True),
    'tanne2':     ('rahtak', 32, 64, 2, 3, True),
    'tanne3':     ('rahtak', 0, 224, 2, 3, True),
    'taennchen':  ('rahtak', 64, 48, 1, 2, True),
    'taennchen2': ('rahtak', 80, 48, 1, 2, True),
    'palme':      ('rahtak', 0, 128, 2, 3, True),
    'busch':      ('rahtak', 64, 32, 1, 1, True),
    'buesche':    ('rahtak', 0, 48, 1, 1, True),
    'farn':       ('rahtak', 32, 160, 1, 1, False),
    'blumen':     ('rahtak', 112, 80, 1, 1, False),
    'kraut':      ('rahtak', 112, 48, 1, 1, False),
    'beeren':     ('oomer_busch', 0, 0, 1, 1, True),
    'felsen':     ('oomer_felsen', 0, 0, 1, 1, True),
}

# (Layout, Objekt, x, y, Boden) – x, y = linke obere Ecke in Feldern
STEMPEL = [
    # Grauwasser-Strand: Palme und Buesche im Sand (MARINs Weg in Zeile 9 bleibt frei)
    ('LAYOUT_GRAUWASSER_STRAND', 'palme', 6, 11, SAND),
    ('LAYOUT_GRAUWASSER_STRAND', 'beeren', 9, 5, SAND),
    ('LAYOUT_GRAUWASSER_STRAND', 'kraut', 8, 12, SAND),
    ('LAYOUT_GRAUWASSER_STRAND', 'kraut', 11, 7, SAND),
    # Deichweg: Laubbaum, Tanne, Felsen und Blumen
    ('LAYOUT_DEICHWEG', 'laubbaum', 13, 6, GRAS),
    ('LAYOUT_DEICHWEG', 'blumen', 11, 21, GRAS),
    ('LAYOUT_DEICHWEG', 'blumen', 10, 23, GRAS),
    ('LAYOUT_DEICHWEG', 'kraut', 11, 14, GRAS),
    ('LAYOUT_DEICHWEG', 'tanne', 14, 34, GRAS),
    ('LAYOUT_DEICHWEG', 'felsen', 13, 37, GRAS),
    ('LAYOUT_DEICHWEG', 'blumen', 12, 33, GRAS),
    # Windheide: Felsen, Taennchen, Buesche, Blumen
    ('LAYOUT_WINDHEIDE', 'felsen', 9, 8, GRAS),
    ('LAYOUT_WINDHEIDE', 'taennchen', 18, 14, GRAS),
    ('LAYOUT_WINDHEIDE', 'blumen', 9, 24, GRAS),
    ('LAYOUT_WINDHEIDE', 'blumen', 16, 25, GRAS),
    ('LAYOUT_WINDHEIDE', 'kraut', 12, 30, GRAS),
    ('LAYOUT_WINDHEIDE', 'taennchen2', 16, 34, GRAS),
    ('LAYOUT_WINDHEIDE', 'buesche', 13, 35, GRAS),
    # Uhlenwald: Farn und Blumen in den Lichtungen, eine Tanne am Rand
    ('LAYOUT_UHLENWALD', 'tanne3', 12, 4, GRAS),
    ('LAYOUT_UHLENWALD', 'farn', 14, 7, GRAS),
    ('LAYOUT_UHLENWALD', 'farn', 22, 10, GRAS),
    ('LAYOUT_UHLENWALD', 'farn', 18, 2, GRAS),
    ('LAYOUT_UHLENWALD', 'farn', 25, 9, GRAS),
    ('LAYOUT_UHLENWALD', 'kraut', 9, 26, GRAS),
]


def quelle(name):
    if name == 'rahtak':
        return Image.open(QUELLEN + '/greenery_rahtak.png')
    return Image.open(QUELLEN + '/%s.png' % name)


def lies_pal(datei):
    z = open(datei).read().split('\n')[3:19]
    return [tuple(map(int, l.split())) for l in z if l.strip()]


def schreib_pal(datei, farben):
    with open(datei, 'w', newline='\r\n') as f:
        f.write('JASC-PAL\n0100\n16\n')
        for c in farben: f.write('%d %d %d\n' % c)


def kacheln(objekt):
    """Liefert {(dx, dy): [4 Kacheln als Tupel von 64 Indizes]} fuer ein Objekt."""
    bild, x0, y0, w, h, _ = OBJEKTE[objekt]
    im = quelle(bild); px = im.load()
    teile = {}
    for dy in range(h):
        for dx in range(w):
            vier = []
            for ty in range(2):
                for tx in range(2):
                    bx, by = x0 + dx * 16 + tx * 8, y0 + dy * 16 + ty * 8
                    vier.append(tuple(px[bx + i, by + j] for j in range(8) for i in range(8)))
            teile[(dx, dy)] = vier
    return teile


def flips(t):
    rows = [t[i * 8:i * 8 + 8] for i in range(8)]
    h = tuple(v for r in rows for v in r[::-1])
    v = tuple(v for r in rows[::-1] for v in r)
    hv = tuple(v for r in rows[::-1] for v in r[::-1])
    return [(t, 0), (h, 0x400), (v, 0x800), (hv, 0xC00)]


# ---------------------------------------------------------------- Tilesets
# v2.5.13.4: freigestellte Gebaeude-Metatiles (freistellen.py) haengen hinter dem Gruen; erst zuruecksetzen,
# danach muss freistellen.py wieder laufen (Reihenfolge: ... gen_gruen.py, zuletzt freistellen.py)
if os.path.exists(root + '/tools/claude/freistellen.json'):
    import subprocess
    subprocess.run([sys.executable, root + '/tools/claude/freistellen.py', root, '--zurueck'], check=True)
general_mt = open(root + '/data/tilesets/primary/general/metatiles.bin', 'rb').read()
general_attr = open(root + '/data/tilesets/primary/general/metatile_attributes.bin', 'rb').read()
rahtak_pal = [tuple(quelle('rahtak').getpalette()[i * 3:i * 3 + 3]) for i in range(16)]

layouts = json.load(open(root + '/data/layouts/layouts.json'))['layouts']
L = {l['id']: l for l in layouts if l.get('id')}
benoetigt = {}  # tileset -> set((objekt, boden))
for lid, obj, x, y, boden in STEMPEL:
    ts = L[lid]['secondary_tileset'].replace('gTileset_', '').lower()
    assert ts in TILESETS, (lid, ts)
    benoetigt.setdefault(ts, set()).add((obj, boden))

neue_ids = {}  # (ts, objekt, boden, dx, dy) -> metatile
for ts in TILESETS:
    d = root + '/data/tilesets/secondary/' + ts
    mt = bytearray(open(d + '/metatiles.bin', 'rb').read())
    at = bytearray(open(d + '/metatile_attributes.bin', 'rb').read())
    eintraege = [list(struct.unpack_from('<8H', mt, i * 16)) for i in range(len(mt) // 16)]
    attr = [struct.unpack_from('<H', at, i * 2)[0] for i in range(len(at) // 2)]
    # eigene Metatiles vom Ende entfernen
    while eintraege and any((t >> 12) == PAL for t in eintraege[-1][4:]):
        eintraege.pop(); attr.pop()
    assert not any((t >> 12) == PAL for e in eintraege for t in e), ts + ': Palette %d schon belegt' % PAL
    belegt = set((t & 0x3FF) - 512 for e in eintraege for t in e if (t & 0x3FF) >= 512)
    basis_tiles = max(belegt) + 1
    # freie Plaetze: erst hinter den belegten Kacheln, dann Luecken (nicht benutzte Kacheln);
    # Kacheln, die eine Animation zur Laufzeit beschreibt, bleiben gesperrt
    gesperrt = set(range(*ANIM.get(ts, (0, 0)))) | {0}
    frei = list(range(basis_tiles, 512)) + [i for i in range(basis_tiles) if i not in belegt and i not in gesperrt]
    im = Image.open(d + '/tiles.png'); W = im.size[0] // 8
    neu = []
    index = {}
    def tile_id(t):
        if not any(t): return 0, 0           # leere Kachel: Kachel 0 der Primary
        for tt, fl in flips(t):
            if tt in index: return index[tt], fl
        assert len(neu) < len(frei), f'{ts}: keine freien Kacheln mehr'
        i = 512 + frei[len(neu)]; neu.append(t); index[t] = i
        return i, 0
    for obj, boden in sorted(benoetigt.get(ts, ())):
        fest = OBJEKTE[obj][5]
        b = list(struct.unpack_from('<8H', general_mt, boden * 16))[:4]
        battr = struct.unpack_from('<H', general_attr, boden * 2)[0]
        for (dx, dy), vier in sorted(kacheln(obj).items()):
            oben = []
            for t in vier:
                i, fl = tile_id(t)
                oben.append(i | fl | (PAL << 12) if i else 0)
            neue_ids[(ts, obj, boden, dx, dy)] = 512 + len(eintraege)
            eintraege.append(b + oben)
            attr.append(0x1000 | (0 if fest else battr & 0xFF))
    assert len(eintraege) <= 512, f'{ts}: {len(eintraege)} Metatiles'
    plaetze = frei[:len(neu)]
    gesamt = max([basis_tiles] + [i + 1 for i in plaetze])
    hoehe = max(im.size[1], (gesamt + W - 1) // W * 8)
    neubild = Image.new('P', (im.size[0], hoehe), 0); neubild.putpalette(im.getpalette())
    neubild.paste(im.crop((0, 0, im.size[0], min(im.size[1], hoehe))), (0, 0))
    np_ = neubild.load()
    # Reste hinter den belegten Kacheln leeren, dann eigene Kacheln eintragen
    for i in range(basis_tiles, hoehe // 8 * W):
        for j in range(64): np_[(i % W) * 8 + j % 8, (i // W) * 8 + j // 8] = 0
    for i, t in zip(plaetze, neu):
        for j in range(64): np_[(i % W) * 8 + j % 8, (i // W) * 8 + j // 8] = t[j]
    neubild.save(d + '/tiles.png')
    with open(d + '/metatiles.bin', 'wb') as f:
        for e in eintraege: f.write(struct.pack('<8H', *e))
    with open(d + '/metatile_attributes.bin', 'wb') as f:
        for a in attr: f.write(struct.pack('<H', a))
    schreib_pal(d + '/palettes/%02d.pal' % PAL, rahtak_pal)
    print(f'{ts}: Kacheln {basis_tiles} belegt, {len(neu)} neu ({sum(1 for i in plaetze if i < basis_tiles)} in Luecken), Metatiles {len(eintraege)}')


# ---------------------------------------------------------------- Karten
def erreichbar(m, w, h, start):
    frei = lambda x, y: 0 <= x < w and 0 <= y < h and (m[y * w + x] >> 10) & 3 == 0
    seen = set(); st = [s for s in start if frei(*s)]
    seen.update(st)
    while st:
        x, y = st.pop()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if (nx, ny) not in seen and frei(nx, ny): seen.add((nx, ny)); st.append((nx, ny))
    return seen


def kartenname(lid):
    for mdir in os.listdir(root + '/data/maps'):
        p = root + '/data/maps/' + mdir + '/map.json'
        if os.path.exists(p):
            j = json.load(open(p))
            if j.get('layout') == lid: return j
    return None


fehler = []
schreiben = []
for lid in sorted(set(s[0] for s in STEMPEL)):
    l = L[lid]; w, h = l['width'], l['height']
    ts = l['secondary_tileset'].replace('gTileset_', '').lower()
    p = root + '/' + l['blockdata_filepath']
    m = list(struct.unpack(f'<{w * h}H', open(p, 'rb').read()))
    eigen = set(v for k, v in neue_ids.items() if k[0] == ts)
    j = kartenname(lid)
    kanten = set(c['direction'] for c in (j.get('connections') or [])) if j else set()
    start = [(e['x'], e['y']) for e in (j.get('warp_events') or [])] if j else []
    start += [(e['x'], e['y']) for e in (j.get('coord_events') or [])] if j else []
    # Kartenrand mit Uebergang ist auch ein Start (Wege kommen von dort)
    for x in range(w):
        if 'up' in kanten: start.append((x, 0))
        if 'down' in kanten: start.append((x, h - 1))
    for y in range(h):
        if 'left' in kanten: start.append((0, y))
        if 'right' in kanten: start.append((w - 1, y))
    vorher = erreichbar(m, w, h, start)
    figuren = [(e['x'], e['y'], e.get('trainer_type', 'TRAINER_TYPE_NONE') != 'TRAINER_TYPE_NONE')
               for e in (j.get('object_events') or [])] if j else []
    punkte = set((e['x'], e['y']) for k in ('coord_events', 'bg_events', 'warp_events') for e in (j.get(k) or [])) if j else set()
    gestempelt = set()
    for lid2, obj, x0, y0, boden in STEMPEL:
        if lid2 != lid: continue
        _, _, _, ow, oh, fest = OBJEKTE[obj]
        if ('left' in kanten and x0 < RAND) or ('right' in kanten and x0 + ow > w - RAND) or \
           ('up' in kanten and y0 < RAND_V) or ('down' in kanten and y0 + oh > h - RAND_V):
            fehler.append(f'{lid} {obj} ({x0},{y0}): zu nah am Kartenuebergang')
        for dy in range(oh):
            for dx in range(ow):
                x, y = x0 + dx, y0 + dy
                alt = m[y * w + x]
                if (alt & 0x3FF) != boden and (alt & 0x3FF) not in eigen:
                    fehler.append(f'{lid} {obj} ({x},{y}): Boden {alt & 0x3FF:#x} statt {boden:#x}')
                kol = 1 if fest else (alt >> 10) & 3
                m[y * w + x] = neue_ids[(ts, obj, boden, dx, dy)] | (kol << 10) | (alt & 0xF000)
                if (x, y) in punkte: fehler.append(f'{lid} {obj} ({x},{y}): auf einem Ereignis')
                for fx, fy, trainer in figuren:
                    if fest and abs(fx - x) + abs(fy - y) <= 2:
                        fehler.append(f'{lid} {obj} ({x},{y}): zu nah an Figur ({fx},{fy})')
                    if fest and trainer and ((fx == x and abs(fy - y) <= 6) or (fy == y and abs(fx - x) <= 6)):
                        fehler.append(f'{lid} {obj} ({x},{y}): in der Sichtlinie von ({fx},{fy})')
                if fest: gestempelt.add((x, y))
    nachher = erreichbar(m, w, h, start)
    verloren = vorher - gestempelt - nachher
    if verloren: fehler.append(f'{lid}: nicht mehr erreichbar: {sorted(verloren)[:10]}')
    schreiben.append((p, struct.pack(f'<{w * h}H', *m)))
    print(f'{lid}: {sum(1 for s in STEMPEL if s[0] == lid)} Objekte')

if not fehler:
    for p, daten in schreiben: open(p, 'wb').write(daten)
if fehler:
    print('FEHLER (Karten nicht geschrieben):'); [print('  ' + f) for f in fehler]
    sys.exit(1)
