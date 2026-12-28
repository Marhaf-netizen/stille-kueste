#!/usr/bin/env python3
"""v2.5.5 (Wunsch des Nutzers): Südrand von ANKERBRÜCK und Nordrand des KLIPPENPFADS weicher.
Statt eines Felsgrats (0x173) zwischen Wasser und Wiese ein Ufer mit Grasrand (0x002, Ecke 0x0D3),
links und rechts statt Felswänden (0x17A/0x17C) Wiese mit Uferkante im Wasser (0x03C links, 0x190 rechts).
Nur Metatiles aus General (Kartenübergang). Aufruf: fix_ankerbrueck_sued.py ROOT (einmalig)."""
import struct, sys
root = sys.argv[1]
def lade(p, w, h):
    return p, w, list(struct.unpack(f'<{w*h}H', open(p, 'rb').read()))
def setze(k, x, y, mid, coll):
    p, w, v = k; v[y*w+x] = mid | (coll << 10)
def sichere(k):
    p, w, v = k; open(p, 'wb').write(struct.pack(f'<{len(v)}H', *v))
A = lade(root + '/data/layouts/Ankerbrueck/map.bin', 32, 39)
K = lade(root + '/data/layouts/Klippenpfad/map.bin', 20, 46)
# Ankerbrück, Zeile 31: Ufer mit Grasrand statt Felsgrat, Brücke (10-11) bleibt
setze(A, 0, 31, 0x178, 1); setze(A, 1, 31, 0x0D3, 0)
for x in list(range(2, 10)) + [12, 13]: setze(A, x, 31, 0x002, 0)
setze(A, 14, 31, 0x190, 1)
# links: Wiese bis ans Wasser (Zeilen 32-33), Berg darunter mit Wand ins Wasser
for y in (32, 33): setze(A, 0, y, 0x178, 1)
setze(A, 0, 35, 0x17A, 1)
# rechts: Wiese bis ans Wasser statt Felswand
for y in range(32, 39):
    setze(A, 13, y, 0x001, 0); setze(A, 14, y, 0x190, 1)
# Klippenpfad oben rechts weiter so bis zum Berg
for y in range(0, 5):
    setze(K, 13, y, 0x001, 0); setze(K, 14, y, 0x190, 1)
sichere(A); sichere(K)
