# Erzeugt data/layouts/Seeweg/{map,border}.bin (v2.4): Wasserroute von der Funkhoehe nach Norden
# Richtung Wattenhaven, nur mit KLIPPs Leih-LAPRAS befahrbar. Grundlage ist Route 105 aus Smaragd
# (General + Dewford, 40 x 80, unerreichbar): offenes Meer mit Felsen und Sandbaenken.
# Aenderungen: Die Inselhoehle (Kuppel bei x 7-11, y 17-21) wird zu Meer; im Osten (x >= 34,
# y 0-58) liegt die Kueste mit grossen Baeumen hinter den Felsnadeln (Stil wie oben rechts in Route 105).
# Rechts unten (y 58-79) schliesst die Funkhoehe an (deren Meerstreifen x 0-2, Versatz 58).
# Seit v2.5.13.3 unten links ein Riff am Westrand mit der Durchfahrt (0-1, 65-67), seit v2.5.13.6 auch am Suedrand.
# usage: gen_seeweg.py ROOT
import sys, struct, os
root = sys.argv[1]
W, H = 40, 80
src = open(root + '/data/layouts/Route105/map.bin', 'rb').read()
M = {}
for y in range(H):
    for x in range(W):
        v = struct.unpack_from('<H', src, (y * W + x) * 2)[0]
        M[x, y] = [v & 0x3FF, v >> 10 & 3, v >> 12]
MEER = [0x170, 0, 1]

# Inselhoehle mit Sandbank entfernen
for y in range(14, 25):
    for x in range(4, 15):
        M[x, y] = list(MEER)

# Zwei kleine Felsen weg, damit man von der Funkhoehe (rechts unten) an den Felsnadeln vorbei
# aufs offene Meer kommt: (32-33, 58-59) und (31-32, 75-76)
for x0, y0 in ((32, 58), (31, 75)):
    for j in (0, 1):
        for i in (0, 1):
            M[x0 + i, y0 + j] = list(MEER)

# Halbe Felsen (2 x 2: 0x150 0x151 / 0x158 0x159 und 0x175 0x176 / 0x17D 0x17E) am Rand der geloeschten Flaeche ebenfalls zu Meer
TEIL = {b + i + 8 * j: (i, j, b) for b in (0x150, 0x175) for i in (0, 1) for j in (0, 1)}
for _ in range(3):
    for (x, y), v in list(M.items()):
        if v[0] in TEIL:
            dx, dy, b = TEIL[v[0]]; ox, oy = x - dx, y - dy
            ganz = all(M.get((ox + i, oy + j), [0])[0] == b + i + 8 * j for i in (0, 1) for j in (0, 1))
            if not ganz: M[x, y] = list(MEER)

# Steilkueste im Osten wie oben rechts in Route 105: Uferkante 0x17A bei x 34, dahinter grosse
# Baeume aus 2 x 2 Metatiles (0x1D4/0x1D5 Krone, 0x1DC/0x1DD Stamm; unterste Reihe 0x1E4/0x1E5),
# unten (y 58) die Suedkante 0x079 mit der Ecke 0x182. Felsen davor (x 29-33) bleiben aus Route 105.
for y in range(0, 59):
    for x in range(34, W):
        if y == 58:
            M[x, y] = [0x182 if x == 34 else 0x079, 1, 0]
        elif x == 34:
            M[x, y] = [0x17A, 1, 0]
        else:
            links = (x - 35) % 2 == 0
            if y % 2 == 0: m = 0x1D4 if links else 0x1D5
            elif y == 57: m = 0x1E4 if links else 0x1E5
            else: m = 0x1DC if links else 0x1DD
            M[x, y] = [m, 1, 0]

# v2.5.13.3 (Wunsch des Nutzers): Der Westrand unten links (x 0-1, y 63-79) war offenes Wasser bis an den
# Kartenrand. Jetzt schliesst ein Riff aus Felsen ihn ab; frei bleibt nur die Durchfahrt (0-1, 65-67) nach
# Westen (spaeter RUNGHOLT), in der bis zum Ruinenraetsel drei WAILMER liegen (Figuren in map.json).
FELS = ((0x150, 0x151, 0x158, 0x159), (0x175, 0x176, 0x17D, 0x17E))
for k, y0 in enumerate((63, 68, 70, 72, 74, 76, 78)):
    f = FELS[k % 2]
    for j in (0, 1):
        for i in (0, 1):
            M[i, y0 + j] = [f[i + 2 * j], 1, 1]
# v2.5.13.6 (Entscheidung des Nutzers, 30.12.2026): auch der Suedrand (y 78-79) bekommt ein Riff; die Luecken bei
# x 28 und x 39 schliessen Felsen eine Reihe hoeher (27-28 und 38-39, y 76-77).
SUED = [(x, 78) for x in (2, 4, 6, 8, 10, 14, 16, 18, 20, 22, 24, 26, 31, 33, 35, 37)] + [(27, 76), (38, 76)]
for k, (x0, y0) in enumerate(SUED):
    f = FELS[k % 2]
    for j in (0, 1):
        for i in (0, 1):
            M[x0 + i, y0 + j] = [f[i + 2 * j], 1, 1]
# Damit die Bucht unten links mit der Durchfahrt vom Meer aus erreichbar bleibt, faellt der Fels (8-9, 64-65) weg.
for j in (0, 1):
    for i in (0, 1):
        M[8 + i, 64 + j] = list(MEER)
DURCHFAHRT = [(x, y) for x in (0, 1) for y in (65, 66, 67)]
assert all(M[c][1] == 0 for c in DURCHFAHRT)

d = root + '/data/layouts/Seeweg'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x170 | 0x1000] * 4))
print('Seeweg', W, 'x', H)
