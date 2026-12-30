# v2.5.13.2: SALZGROTTE zwischen WINDHEIDE und FUNKHOEHE (Wunsch des Nutzers, 30.12.2026, im Stil des Mondbergs).
# Alle vier Ebenen sind Layouts im Format von Feuerrot (Tilesets gTileset_General_Frlg + gTileset_Cave_Frlg) mit
# "layout_version": "frlg_hoenn": tools/mapjson baut solche Layouts auch im Smaragd-Build (sonst nur in Feuerrot).
#   1F, B1F: Kopien von LAYOUT_MT_MOON_1F / _B1F (Mondberg), unveraendert.
#   B2F: Kopie von LAYOUT_MT_MOON_B2F mit einem Leiterloch (Metatile wie die Loecher in MT_MOON_1F) unten links
#        in der Ecke des aeusseren Gangs (8,38): hinunter nach B3F.
#   B3F (ILKAs Kohlenstollen): Kopie der Siegesstrasse 1F aus Feuerrot (x 0-23, y 0-21), deren Ausgang unten
#        (11,20)/(10-12,21) zugemauert wird; die Leiter (3,2) fuehrt hinauf nach B2F.
# Erzeugt data/layouts/Salzgrotte{1F,B1F,B2F,B3F}/{map,border}.bin und traegt LAYOUT_SALZGROTTE_* in layouts.json ein.
# usage: gen_salzgrotte.py ROOT
import sys, os, json, struct
root = sys.argv[1]
lj = root + '/data/layouts/layouts.json'
d = json.load(open(lj))
def layout(lid): return [l for l in d['layouts'] if l.get('id') == lid][0]
def lies(l): return open(root + '/' + l['blockdata_filepath'], 'rb').read()
def rand(l): return open(root + '/' + l['border_filepath'], 'rb').read()
def schreibe(name, W, H, blocks, border):
    out = root + '/data/layouts/Salzgrotte' + name; os.makedirs(out, exist_ok=True)
    open(out + '/map.bin', 'wb').write(bytes(blocks))
    open(out + '/border.bin', 'wb').write(border)
    e = {'id': 'LAYOUT_SALZGROTTE_' + name, 'name': 'Salzgrotte%s_Layout' % name, 'width': W, 'height': H,
         'border_width': 2, 'border_height': 2,
         'primary_tileset': 'gTileset_General_Frlg', 'secondary_tileset': 'gTileset_Cave_Frlg',
         'border_filepath': 'data/layouts/Salzgrotte%s/border.bin' % name,
         'blockdata_filepath': 'data/layouts/Salzgrotte%s/map.bin' % name, 'layout_version': 'frlg_hoenn'}
    alt = [i for i, l in enumerate(d['layouts']) if l.get('id') == e['id']]
    if alt: d['layouts'][alt[0]] = e
    else: d['layouts'].append(e)
    print(e['id'], W, 'x', H)

mm1, mmb1, mmb2 = layout('LAYOUT_MT_MOON_1F'), layout('LAYOUT_MT_MOON_B1F'), layout('LAYOUT_MT_MOON_B2F')
schreibe('1F', mm1['width'], mm1['height'], lies(mm1), rand(mm1))
schreibe('B1F', mmb1['width'], mmb1['height'], lies(mmb1), rand(mmb1))
loch = struct.unpack_from('<H', lies(mm1), (6 * mm1['width'] + 5) * 2)[0]
b2 = bytearray(lies(mmb2)); struct.pack_into('<H', b2, (38 * mmb2['width'] + 8) * 2, loch)
schreibe('B2F', mmb2['width'], mmb2['height'], b2, rand(mmb2))

src = layout('LAYOUT_VICTORY_ROAD_1F_FRLG'); b = lies(src); SW = src['width']
W, H = 24, 22
M = [[struct.unpack_from('<H', b, (y * SW + x) * 2)[0] for x in range(W)] for y in range(H)]
mt = lambda m, c, z: m | c << 10 | z << 12
M[20][11] = mt(0x281, 0, 3)                         # Pfeil-Ausgang -> Boden
for x in (10, 11, 12): M[21][x] = mt(0x289, 1, 3)   # Oeffnung unten -> Felswand
schreibe('B3F', W, H, b''.join(struct.pack('<H', v) for r in M for v in r), rand(src))
open(lj, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
