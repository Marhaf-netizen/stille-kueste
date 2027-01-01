# v2.5.13.7: Wand mit der SCHRIFT DER ALTEN (Punktschrift) fuer die SALZGROTTE.
# Haengt an gTileset_Cave_Frlg ein Metatile an: Kopie der Felswand 0x299 mit eingemeisselten Punkten
# auf der oberen Ebene (zwei Punkt-Zellen nebeneinander, dunkle Mulden mit hellem Rand). Laeuft mehrfach ohne Schaden:
# das Metatile sitzt immer auf Platz 161 (0x321), die vier Kacheln auf den Plaetzen 256-259.
# usage: gen_schrift_salz.py ROOT [--vorschau OUT.png]
import sys, struct
from PIL import Image
root = sys.argv[1]
T = root + '/data/tilesets/secondary/cave_frlg'
PRIM_T, PRIM_M = 640, 640                  # FRLG: Kacheln und Metatiles im Primaer-Tileset
ALT_M, ALT_T = 161, 256                     # Stand vor v2.5.13.7
VORLAGE = 0x299
NEU = PRIM_M + ALT_M                        # 0x321

img = Image.open(T + '/tiles.png'); pal = img.getpalette()
def kachel(i): return [img.getpixel((i % 16 * 8 + x, i // 16 * 8 + y)) for y in range(8) for x in range(8)]
px = [kachel(i) for i in range(ALT_T)]
mb = open(T + '/metatiles.bin', 'rb').read()[:ALT_M * 16]
ab = open(T + '/metatile_attributes.bin', 'rb').read()[:ALT_M * 4]   # FRLG: 4 Byte je Metatile
vor = list(struct.unpack_from('<8H', mb, (VORLAGE - PRIM_M) * 16))
att = struct.unpack_from('<I', ab, (VORLAGE - PRIM_M) * 4)[0]

# Punkte: Zelle 2 breit x 3 hoch, Muster je Zelle (1 = Punkt)
ZELLEN = [((3, 2), '101110'), ((9, 2), '110101')]
LICHT, HELL, SCHATTEN, TIEF = 9, 10, 14, 5   # eingemeisselt: dunkle Mulde, heller Rand unten rechts
PLATTE, RAND = 11, 13
feld = [[0] * 16 for _ in range(16)]
prim = Image.open(root + '/data/tilesets/primary/general_frlg/tiles.png')
def kachel_p(i):
    if i >= PRIM_T: return kachel(i - PRIM_T)
    return [prim.getpixel((i % 16 * 8 + x, i // 16 * 8 + y)) for y in range(8) for x in range(8)]
unten = vor[4:]                             # obere Ebene (die Felswand): oben links, oben rechts, unten links, unten rechts
for k, v in enumerate(unten):
    d = kachel_p(v & 0x3FF)
    ox, oy = k % 2 * 8, k // 2 * 8
    for y in range(8):
        for x in range(8): feld[oy + y][ox + x] = d[y * 8 + x]
for y in range(1, 15):                      # glatt geschliffene Platte im Fels
    for x in range(1, 16):
        feld[y][x] = RAND if y in (1, 14) or x in (1, 15) else PLATTE
for (zx, zy), muster in ZELLEN:
    for i, b in enumerate(muster):
        if b != '1': continue
        x, y = zx + i % 2 * 3, zy + i // 2 * 4
        if y + 2 >= 16: continue
        feld[y][x] = TIEF; feld[y][x + 1] = SCHATTEN; feld[y + 1][x] = SCHATTEN; feld[y + 1][x + 1] = SCHATTEN
        feld[y + 2][x + 1] = HELL; feld[y + 2][x + 2] = LICHT
neu = []
for k in range(4):
    ox, oy = k % 2 * 8, k // 2 * 8
    px.append([feld[oy + y][ox + x] for y in range(8) for x in range(8)])
    neu.append(PRIM_T + len(px) - 1 | (unten[k] & 0xF000))
mt = vor[:4] + neu

h = (len(px) + 15) // 16
t = Image.new('P', (128, h * 8)); t.putpalette(pal)
for i, d in enumerate(px):
    s = Image.new('P', (8, 8)); s.putdata(d); t.paste(s, (i % 16 * 8, i // 16 * 8))
t.save(T + '/tiles.png', bits=4)
open(T + '/metatiles.bin', 'wb').write(mb + struct.pack('<8H', *mt))
open(T + '/metatile_attributes.bin', 'wb').write(ab + struct.pack('<I', att))
print('Schriftwand SALZGROTTE: Metatile 0x%X' % NEU)
if '--vorschau' in sys.argv:
    def farbe(i): return tuple(pal[i * 3:i * 3 + 3])
    p8 = [tuple(map(int, l.split())) for l in open(T + '/palettes/08.pal').read().split('\n')[3:19]]
    v = Image.new('RGB', (32, 16))
    for y in range(16):
        for x in range(16):
            v.putpixel((x, y), p8[feld[y][x]])
    d0 = [[0] * 16 for _ in range(16)]
    for k, vv in enumerate(unten):
        d = kachel_p(vv & 0x3FF)
        for y in range(8):
            for x in range(8): v.putpixel((16 + k % 2 * 8 + x, k // 2 * 8 + y), p8[d[y * 8 + x]])
    v.resize((256, 128), Image.NEAREST).save(sys.argv[sys.argv.index('--vorschau') + 1])
