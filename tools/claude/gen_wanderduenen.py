# Erzeugt data/layouts/Wanderduenen/{map,border}.bin fuer v2.5.1: die WANDERDUENEN noerdlich von
# WATTENHAVEN, ein Ausschnitt der Wueste von Route 111 (General + Mauville, x 15-39, y 37-91):
# Mirage Tower entfernt, die Ruine (Huegel mit Eingang) aus y 84-87 in die Mitte versetzt, unten eine
# Felsreihe. Links (x 0, y 8-9) mit WATTENHAVEN verbunden (dort y 16-17, Versatz 8).
# usage: gen_wanderduenen.py ROOT
import sys, struct, os
root = sys.argv[1]
SW, X0, Y0, W, H = 40, 15, 37, 25, 55
src = open(root + '/data/layouts/Route111/map.bin', 'rb').read()
def r111(x, y): return struct.unpack_from('<H', src, (y * SW + x) * 2)[0]
M = [[r111(X0 + x, Y0 + y) for x in range(W)] for y in range(H)]
def attr(mid):                                   # Kollision/Ebene einer Kachel wie in Route 111
    for i in range(len(src) // 2):
        v = struct.unpack_from('<H', src, i * 2)[0]
        if v & 0x3FF == mid: return v & ~0x3FF
    raise SystemExit('Metatile %X fehlt' % mid)
def put(x, y, mid, a=None): M[y - Y0][x - X0] = mid | (attr(mid) if a is None else a)
# Mirage Tower (18-20, 53-58) -> Sand
for y in range(53, 57):
    for x in range(18, 21): put(x, y, 0x251)
for x in range(18, 21): put(x, 57, 0x259); put(x, 58, 0x121)
# Ruine: Huegel (27-31, 84-87) nach (25-29, 57-60), alte Stelle wird heller Sand
for dy in range(4):
    for dx in range(5): M[57 + dy - Y0][25 + dx - X0] = r111(27 + dx, 84 + dy)
for y in range(84, 88):
    for x in range(27, 32): put(x, y, 0x121)
# Felsreihe unten (y 90-91) schliesst die Karte ab
for x in range(X0, X0 + W - 1):
    l = (x - X0) % 2
    put(x, 90, 0x0A3 + l); put(x, 91, 0x0AB + l)
# Links (x 0-7, y 0-20) nur General-Kacheln: Am Kartenuebergang zeichnet das Spiel die Nachbarkarte mit
# den Tilesets der aktuellen Karte (WATTENHAVEN: Slateport). Heller Sand, Felsen aus General, an x 8 Kante.
for y in range(Y0, Y0 + 21):
    for x in range(X0, X0 + 8):
        v = M[y - Y0][x - X0] & 0x3FF
        if y == Y0: put(x, y, 0x091)
        elif v not in (0x0E2,): put(x, y, 0x121)
    v = M[y - Y0][X0 + 8 - X0] & 0x3FF
    kante = {0x251: 0x250, 0x259: 0x258, 0x249: 0x248}
    if v in kante: put(X0 + 8, y, kante[v])
put(X0, Y0 + 1, 0x0E2)   # Stein: von (0,1) aus waere sonst die Ecke des TAUCHERHAUSES zu sehen
for (x, y), m in {(3, 5): 0x0A3, (4, 5): 0x0A4, (3, 6): 0x0AB, (4, 6): 0x0AC}.items(): put(X0 + x, Y0 + y, m)
assert all(M[y][x] & 0x3FF < 0x200 for y in range(21) for x in range(8)), 'Uebergang nur General'
out = root + '/data/layouts/Wanderduenen/'
open(out + 'map.bin', 'wb').write(b''.join(struct.pack('<H', v) for r in M for v in r))
b = open(root + '/data/layouts/Route111/border.bin', 'rb').read()
open(out + 'border.bin', 'wb').write(b)
print('Ruinentuer lokal', 27 - X0, 60 - Y0)
