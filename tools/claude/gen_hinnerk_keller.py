# v2.3.8: Keller unter HINNERKs Apotheke in Fennhusen (Labor, spaeter die BASIS des Spielers).
# Grundlage ist die Werft von Graphitport (SlateportCity_SternsShipyard_1F, General + Facility):
# Treppe von links oben nach (8-10, 0-2) verlegt, Ausgangsmatte unten entfernt, zwei Kaefige aus
# dem Gelaender der Werft (Obergeschoss) rechts gebaut, Gitter im Durchgang (6, 9-10) zum Nebenraum.
# Schreibt data/layouts/HinnerkKeller/{map,border}.bin. usage: gen_hinnerk_keller.py ROOT
import sys, struct, os
root = sys.argv[1]
SRC = root + '/data/layouts/SlateportCity_SternsShipyard_1F/'
OUT = root + '/data/layouts/HinnerkKeller/'
W, H = 21, 15
v = list(struct.unpack(f'<{W*H}H', open(SRC + 'map.bin', 'rb').read()))
def put(x, y, m, c): v[y * W + x] = m | (c << 10)
# alte Treppe links oben zu Wand
for x in (2, 3, 4): put(x, 0, 0x219, 1); put(x, 1, 0x221, 1)
put(2, 2, 0x204, 0); put(4, 2, 0x204, 0)
# neue Treppe (Warp auf 9,1) statt des Plakats
for i, x in enumerate((8, 9, 10)):
    put(x, 0, 0x2B3 + i, 1); put(x, 1, 0x2BB + i, 0 if x == 9 else 1)
put(8, 2, 0x229, 0); put(9, 2, 0x229, 0); put(10, 2, 0x229, 0)
# Ausgangsmatte weg
put(2, 14, 0x202, 0); put(3, 14, 0x202, 0)
# Kaefige: Gelaender 250/251/252 oben, 260/28D Seiten, 268/269/26A unten, innen Boden 229
def kaefig(x0, y0):
    for i, m in enumerate((0x250, 0x251, 0x252)): put(x0 + i, y0, m, 1)
    put(x0, y0 + 1, 0x260, 1); put(x0 + 1, y0 + 1, 0x229, 0); put(x0 + 2, y0 + 1, 0x28D, 1)
    for i, m in enumerate((0x268, 0x269, 0x26A)): put(x0 + i, y0 + 2, m, 1)
for x, y in ((19, 5), (20, 5), (19, 6), (20, 6)): put(x, y, 0x229, 0)   # Kistenstapel dazwischen weg
kaefig(18, 2); kaefig(18, 7)
# Geruest (14,10-12) weg: es wuerde den Spieler in der Szene verdecken
for y in (10, 11, 12): put(14, y, 0x228, 0)
# Gitter vor dem Nebenraum
put(6, 9, 0x260, 1); put(6, 10, 0x260, 1)
os.makedirs(OUT, exist_ok=True)
open(OUT + 'map.bin', 'wb').write(struct.pack(f'<{W*H}H', *v))
open(OUT + 'border.bin', 'wb').write(open(SRC + 'border.bin', 'rb').read())
print('Kaefige offen: setmetatile 19, 4, 0x229, FALSE / 19, 9, 0x229, FALSE; Gitter offen: 6, 9, 0x212 / 6, 10, 0x208')
