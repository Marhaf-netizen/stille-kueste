# v2.5.13.8: Wasser und Wasserfall im Stil der METEORFAELLE fuer die SALZGROTTE (Wunsch des Nutzers, 30.12.2026).
# Haengt an gTileset_Cave_Frlg Metatiles an, die aus dem Smaragd-Primaer-Tileset gTileset_General kopiert sind
# (so sehen Wasser und Wasserfaelle in den Meteorfaellen aus):
#   Kacheln 260-271: Uferrand (Smaragd-Palette 3, Farben auf die Hoehlenpalette 8 umgelegt)
#   Kacheln 272-301: Wasser (Smaragd-Kacheln 432-461, Palette 7 = Smaragd-Palette 4), animiert
#   Kacheln 302-307: Wasserfall (Smaragd-Kacheln 496-501, Palette 7), animiert
# Die Animation macht TilesetAnim_CaveFrlg in src/tileset_anims.c mit den Smaragd-Bildern (gleiche Kachel-Reihenfolge).
# Laeuft mehrfach ohne Schaden (schneidet vorher auf den Stand nach gen_schrift_salz.py: 162 Metatiles, 260 Kacheln).
# Reihenfolge: gen_schrift_salz.py, dann dieses Skript, dann gen_salzgrotte.py.
# usage: gen_meteor_salz.py ROOT
import sys, struct
from PIL import Image
root = sys.argv[1]
T = root + '/data/tilesets/secondary/cave_frlg'
G = root + '/data/tilesets/primary/general'
PRIM = 640
ALT_M, ALT_T = 162, 260
RAND_T = [48, 51, 109, 110, 124, 125, 126, 127, 140, 143, 156, 159]
S_RAND, S_WASSER, S_FALL = 260, 272, 302

def pal(p):
    return [tuple(map(int, l.split())) for l in open(p).read().split('\n')[3:19] if l.strip()]
img = Image.open(T + '/tiles.png'); ppal = img.getpalette()
def kachel(im, i): return [im.getpixel((i % 16 * 8 + x, i // 16 * 8 + y)) for y in range(8) for x in range(8)]
px = [kachel(img, i) for i in range(ALT_T)]
gim = Image.open(G + '/tiles.png')
p3, p8 = pal(G + '/palettes/03.pal'), pal(T + '/palettes/08.pal')
def naechste(c):
    return min(range(1, 16), key=lambda k: sum((a - b) ** 2 for a, b in zip(c, p8[k])) if p8[k] != (255, 0, 255) else 1e9)
umleg = [0] + [naechste(p3[i]) for i in range(1, 16)]
for t in RAND_T: px.append([umleg[c] for c in kachel(gim, t)])
for t in range(432, 462): px.append(kachel(gim, t))
for t in range(496, 502): px.append(kachel(gim, t))
assert len(px) == 308

def um(v):                                  # Smaragd-Eintrag -> Eintrag im Hoehlen-Tileset
    t, fl, p = v & 0x3FF, v & 0xC00, v >> 12
    if t == 0 and p == 0: return 0
    if 432 <= t < 462: n = S_WASSER + t - 432
    elif 496 <= t < 502: n = S_FALL + t - 496
    else: n = S_RAND + RAND_T.index(t)
    return (PRIM + n) | fl | ({4: 7, 3: 8}[p] << 12)
gm = open(G + '/metatiles.bin', 'rb').read()
def em(i): return [um(v) for v in struct.unpack_from('<8H', gm, i * 16)]
def vflip_oben(i):                          # Uferrand unten: obere Ebene gespiegelt, Wasser unverändert
    m = em(i); w = em(0x170)
    o = m[4:]; o = [o[2], o[3], o[0], o[1]]
    return w[:4] + [(v ^ 0x800) if v else 0 for v in o]
WASSER, KULISSE = 0x22000410, 0x20000000
NEU = [  # (Name, Metatile, Attribut)
    ('wasser', em(0x170), WASSER), ('rand_ol', em(0x180), WASSER), ('rand_o', em(0x189), WASSER),
    ('rand_or', em(0x181), WASSER), ('rand_l', em(0x190), WASSER), ('rand_r', em(0x192), WASSER),
    ('rand_ul', vflip_oben(0x180), WASSER), ('rand_u', vflip_oben(0x189), WASSER), ('rand_ur', vflip_oben(0x181), WASSER),
    ('ecke_l', em(0x179), WASSER), ('ecke_r', em(0x178), WASSER),
    ('fall_ol', em(0xBB), KULISSE), ('fall_o', em(0xB3), KULISSE), ('fall_or', em(0xBC), KULISSE),
    ('fall', em(0xB9), KULISSE), ('fall_u', em(0x4C), KULISSE), ('gischt', em(0x54), WASSER),
    ('innen_l', em(0x198), WASSER), ('innen_r', em(0x19a), WASSER),
]
mb = open(T + '/metatiles.bin', 'rb').read()[:ALT_M * 16]
ab = open(T + '/metatile_attributes.bin', 'rb').read()[:ALT_M * 4]
for n, (name, m, a) in enumerate(NEU):
    mb += struct.pack('<8H', *m); ab += struct.pack('<I', a)
    print('0x%X %s' % (PRIM + ALT_M + n, name))
h = (len(px) + 15) // 16
t = Image.new('P', (128, h * 8)); t.putpalette(ppal)
for i, d in enumerate(px):
    s = Image.new('P', (8, 8)); s.putdata(d); t.paste(s, (i % 16 * 8, i // 16 * 8))
t.save(T + '/tiles.png', bits=4)
open(T + '/metatiles.bin', 'wb').write(mb)
open(T + '/metatile_attributes.bin', 'wb').write(ab)
# Palette 7 (bisher unbenutzt) = Wasserpalette aus Smaragd
open(T + '/palettes/07.pal', 'wb').write(open(G + '/palettes/04.pal', 'rb').read())
