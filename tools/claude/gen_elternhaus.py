# gen_elternhaus.py ROOT  (v2.3.10)
# Baut das Elternhaus in Grauwasser mit Treppe (LAYOUT_GRAUWASSER_ELTERNHAUS, aus House4)
# und das Zimmer des Spielers (LAYOUT_GRAUWASSER_ZIMMER, aus dem Zimmer in Wurzelheim)
# und malt das Bild an der Wand zu einem Foto vom Vater auf dem Boot um
# (Kacheln 0x169/0x16A/0x179/0x17A in gTileset_BrendansMaysHouse, nur dort benutzt).
# Darf wiederholt laufen.
import sys, os, json, struct, shutil
from PIL import Image

root = sys.argv[1]
J = root + '/data/layouts/layouts.json'

def lies(pfad):
    b = open(root + '/' + pfad, 'rb').read()
    return list(struct.unpack('<%dH' % (len(b) // 2), b))

def schreib(pfad, v):
    os.makedirs(os.path.dirname(root + '/' + pfad), exist_ok=True)
    open(root + '/' + pfad, 'wb').write(struct.pack('<%dH' % len(v), *v))

# --- Erdgeschoss: House4 mit Treppe oben rechts (wie im Motel von Seegrasulb) ---
W = 10
v = lies('data/layouts/House4/map.bin')
def put(x, y, m): v[y * W + x] = m
put(6, 0, 0x0612); put(7, 0, 0x0661); put(8, 0, 0x0614)
put(6, 1, 0x061A); put(7, 1, 0x020B); put(8, 1, 0x061C)   # Treppe (7,1), Kommode weg
put(8, 2, 0x3221)                                          # Fuss der Kommode -> Boden
schreib('data/layouts/GrauwasserElternhaus/map.bin', v)
shutil.copy(root + '/data/layouts/House4/border.bin', root + '/data/layouts/GrauwasserElternhaus/border.bin')

# --- Obergeschoss: Zimmer aus Wurzelheim, statt GameCube ein Fenster zum Meer ---
W = 9
v = lies('data/layouts/LittlerootTown_BrendansHouse_2F/map.bin')
put(3, 0, 0x061E); put(3, 1, 0x0626); put(3, 2, 0x3278)                     # Fenster wie im Erdgeschoss Wurzelheim
schreib('data/layouts/GrauwasserZimmer/map.bin', v)
shutil.copy(root + '/data/layouts/LittlerootTown_BrendansHouse_2F/border.bin', root + '/data/layouts/GrauwasserZimmer/border.bin')

# --- layouts.json ---
d = json.load(open(J))
neu = [('LAYOUT_GRAUWASSER_ELTERNHAUS', 'GrauwasserElternhaus', 10, 9, 'gTileset_Building', 'gTileset_GenericBuilding'),
       ('LAYOUT_GRAUWASSER_ZIMMER', 'GrauwasserZimmer', 9, 8, 'gTileset_Building', 'gTileset_BrendansMaysHouse')]
ids = [l.get('id') for l in d['layouts']]
for lid, name, w, h, p, s in neu:
    if lid in ids: continue
    d['layouts'].append({'id': lid, 'name': name + '_Layout', 'width': w, 'height': h,
        'primary_tileset': p, 'secondary_tileset': s,
        'border_filepath': 'data/layouts/%s/border.bin' % name,
        'blockdata_filepath': 'data/layouts/%s/map.bin' % name, 'layout_version': 'emerald'})
open(J, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')

# --- Foto: Vater auf dem Boot (Innenflaeche 11x6 Pixel, Rahmen bleibt) ---
# Farben Palette 6: 1 dunkel, 4 weiss, 7/8 braun, a/b/c blau (dunkel..hell)
P = root + '/data/tilesets/secondary/brendans_mays_house/tiles.png'
im = Image.open(P)
bild = ['cccccc1cccc',
        'ccc1cc14ccc',
        'ccc1cc144cc',
        'bb8888888bb',
        'bbb77777bbb',
        'bbbbbbbbbbb']
w = im.width // 8
def setz(px, py, c):                     # px,py im 16x16-Bild (Kacheln 0x169 0x16A / 0x179 0x17A ab Zeile 0 von 0x169)
    t = (0x169 if py < 8 else 0x179) + (px // 8)
    im.putpixel(((t % w) * 8 + px % 8, (t // w) * 8 + py % 8), c)
for y, zeile in enumerate(bild):
    for x, c in enumerate(zeile):
        setz(2 + x, 4 + y, int(c, 16))
im.save(P, bits=4)
print('ok')
