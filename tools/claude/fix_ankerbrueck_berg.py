#!/usr/bin/env python3
"""v2.5.7 (Wunsch des Nutzers): Berg links unten in ANKERBRÜCK sauber, Nahtstelle zum KLIPPENPFAD.
Ankerbrück Zeilen 34-38: Spalte 0 Ufer (0x178) statt Wasser-Bergwand (0x172/0x17A), der Berg beginnt in
Spalte 1 mit eigener Kante (0x068/0x070); Zeile 35 innen ohne zweite Oberkante (0x071 statt 0x069),
rechts nur eine Wand (Spalte 8: 0x06A/0x072, Spalte 7 innen). Klippenpfad Zeilen 0-1 passend dazu.
Nur Metatiles aus General. Aufruf: fix_ankerbrueck_berg.py ROOT (einmalig)."""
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
for y in range(34, 39):
    setze(A, 0, y, 0x178, 1)
    setze(A, 1, y, 0x068 if y == 34 else 0x070, 1)
    for x in range(2, 8): setze(A, x, y, 0x069 if y == 34 else 0x071, 1)
    setze(A, 8, y, 0x06A if y == 34 else 0x072, 1)
# Klippenpfad: Felswand des Bergs bis Spalte 8, links Ufer
setze(K, 0, 0, 0x178, 1); setze(K, 1, 0, 0x07B, 1)
setze(K, 7, 0, 0x07C, 1); setze(K, 8, 0, 0x07D, 1)
# darunter beginnt die Wand des schmalen Grats direkt unter der Felswand
setze(K, 0, 1, 0x172, 1); setze(K, 1, 1, 0x06D, 1)
setze(K, 0, 2, 0x17A, 1); setze(K, 1, 2, 0x075, 1)
sichere(A); sichere(K)
