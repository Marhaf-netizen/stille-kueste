# Erzeugt data/layouts/Leuchtturmspitze/{map,border}.bin (v1.0): Galerie oben auf dem Leuchtturm.
# Benutzt nur Metatiles, die schon im Tileset gTileset_Ankerbrueck stecken (Kai, Wasser und
# die obere Haelfte des gezeichneten Leuchtturms); das Tileset selbst bleibt unveraendert.
# usage: gen_turmspitze.py ROOT
import sys, struct, os
root = sys.argv[1]
W, H = 26, 14
TS = root + '/data/tilesets/secondary/ankerbrueck/metatiles.bin'
AB = root + '/data/layouts/Ankerbrueck/map.bin'

# ~ Wasser (tief unten)  q Galerie  L Laterne (aus der Ankerbrueck-Karte, (24..28, 5..7))
G = [['~'] * W for _ in range(H)]
for y in range(3, 9):
    for x in range(6, 15): G[y][x] = 'q'
LX, LY = 8, 0                                          # Laterne oben links
TUER = (10, 2)                                         # Ausgang der Laterne = Ankunftsort
ab = struct.unpack('<%dH' % (32 * 39), open(AB, 'rb').read())
lantern = {(LX + i, LY + j): ab[(5 + j) * 32 + 24 + i] & 0x3FF for i in range(5) for j in range(3)}

def at(x, y):
    if not (0 <= x < W and 0 <= y < H): return '~'
    return G[y][x]
M = {}
for y in range(H):
    for x in range(W):
        k = G[y][x]; n, s, w, e = at(x, y-1), at(x, y+1), at(x-1, y), at(x+1, y)
        if k == '~':
            L = lambda c: c != '~'
            m = 0x188 if L(n) and L(w) else 0x18A if L(n) and L(e) else 0x189 if L(n) else 0x190 if L(w) else 0x192 if L(e) \
                else 0x198 if L(at(x-1, y-1)) else 0x19A if L(at(x+1, y-1)) else 0x170
            M[x, y] = [m, 1, 1]
        else:                                          # wie 'q' in gen_ankerbrueck.py
            N, S, Lw, R = n == '~', s == '~', w == '~', e == '~'
            m, c = 0x202, 1
            if N: m = 0x255 if Lw else 0x24D if R else 0x245
            elif S: m = 0x2FE if Lw else 0x2FF if R else 0x25D
            elif Lw: m = 0x234
            elif R: m = 0x23C
            else: c = 0
            M[x, y] = [m, c, 3]
for (x, y), m in lantern.items():
    if m: M[x, y] = [m, 0 if (x, y) == TUER else 1, 3 if (x, y) == TUER else 0]
for x, y in ((6, 3), (14, 3), (6, 8), (14, 8)): M[x, y] = [0x32D, 1, 3]   # Poller an den Ecken
# Die oberste Galeriezeile liegt direkt unter der Laterne: dort begehbar machen (ausser Ecken)
for x in range(7, 14): M[x, 3] = [0x202, 0, 3]

# Pruefen, dass jedes Metatile im Tileset wirklich gezeichnet ist
mts = list(struct.iter_unpack('<8H', open(TS, 'rb').read()))
for (x, y), (m, c, z) in M.items():
    if m >= 512: assert any(mts[m - 512]), ('leeres Metatile', hex(m), (x, y))
d = root + '/data/layouts/Leuchtturmspitze'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12) for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x170 | 0x400 | 0x1000] * 4))
print('Karte', W, H, 'Laterne', {k: hex(v) for k, v in lantern.items() if v})
