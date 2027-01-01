# v2.5.14: Die falsche Pflegestation in WATTENHAVEN (Wunsch des Nutzers, 29.12.2026).
# Erzeugt data/layouts/Pflegestation/{map,border}.bin (11x18, gTileset_Building + gTileset_OceanicMuseum, Kacheln
# aus dem Meeresmuseum von Graphitport) und traegt LAYOUT_PFLEGESTATION in layouts.json ein.
#   Hinterraum (y 0-7): drei enge Glasbecken (x 2, 5, 8; y 3-5) fuer SCHIGGY, HYDROPI und PLINFA,
#                       Ausgangsmatte (3,7) zurueck in den Vorraum.
#   Trennwand (y 8-9) mit der dunklen Tuer (3,9) in den Hinterraum (Kollision, bis die Razzia sie oeffnet;
#                       das Skript setzt dann 0x20E ohne Kollision) und einem grossen Schaubecken (8-9, 8-10).
#   Vorraum (y 10-17):  Tresen (6-9, 12-13) mit KNUDSEN dahinter (7,12), Ausgangsmatte (5-6,17) nach WATTENHAVEN.
# usage: gen_pflegestation.py ROOT
import sys, os, json, struct
root = sys.argv[1]
W, H = 11, 18
M = [[0x201] * W for _ in range(H)]
K = [[0] * W for _ in range(H)]                # Kollision
def put(x, y, m, c=0): M[y][x] = m; K[y][x] = c
for x in range(W):
    put(x, 0, 0x204, 1); put(x, 1, 0x20C, 1); put(x, 2, 0x202)
    put(x, 8, 0x204, 1); put(x, 9, 0x20C, 1); put(x, 10, 0x202)
for y in list(range(3, 8)) + list(range(11, 18)): put(0, y, 0x202)
for x in (2, 5, 8):                            # enge Becken im Hinterraum
    put(x, 3, 0x221, 1); put(x, 4, 0x229, 1); put(x, 5, 0x203)
    put(x + 1, 4, 0x243); put(x + 1, 5, 0x24B)
put(3, 7, 0x20A)                               # Matte zurueck in den Vorraum
put(3, 8, 0x206, 1); put(3, 9, 0x20E, 1)       # Tuer zum Hinterraum (zu)
put(8, 8, 0x226, 1); put(9, 8, 0x227, 1); put(8, 9, 0x22E, 1); put(9, 9, 0x22F, 1)   # Schaubecken
put(8, 10, 0x236); put(9, 10, 0x237)
for i, m in enumerate((0x222, 0x223, 0x223, 0x224)): put(6 + i, 12, m, 1)           # Tresen
for i, m in enumerate((0x255, 0x248, 0x249, 0x256)): put(6 + i, 13, m, 1)
put(5, 12, 0x201); put(10, 13, 0x243); put(10, 14, 0x24B)
put(5, 17, 0x20A); put(6, 17, 0x20B)           # Ausgangsmatte
out = root + '/data/layouts/Pflegestation'; os.makedirs(out, exist_ok=True)
open(out + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[y][x] | K[y][x] << 10 | 3 << 12) for y in range(H) for x in range(W)))
open(out + '/border.bin', 'wb').write(struct.pack('<4H', *[0x001] * 4))   # wie im Meeresmuseum (schwarz)
lj = root + '/data/layouts/layouts.json'; d = json.load(open(lj))
e = {'id': 'LAYOUT_PFLEGESTATION', 'name': 'Pflegestation_Layout', 'width': W, 'height': H,
     'primary_tileset': 'gTileset_Building', 'secondary_tileset': 'gTileset_OceanicMuseum',
     'border_filepath': 'data/layouts/Pflegestation/border.bin', 'blockdata_filepath': 'data/layouts/Pflegestation/map.bin', 'layout_version': 'emerald'}
alt = [i for i, l in enumerate(d['layouts']) if l.get('id') == e['id']]
if alt: d['layouts'][alt[0]] = e
else: d['layouts'].append(e)
open(lj, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
print('LAYOUT_PFLEGESTATION', W, 'x', H)
