# v2.5.1: DUENENRUINE (Layout der Wuestenruine aus Smaragd, LAYOUT_DESERT_RUINS). Zwei weitere Tafeln
# mit der SCHRIFT DER ALTEN links und rechts der Pforte: (5,20) und (11,20) werden Punktschrift-Wand
# (METATILE_Cave_SealedChamberBraille_Mid 0x235, fest). Darf wiederholt laufen.
# usage: gen_duenenruine.py ROOT
import sys, struct
p = sys.argv[1] + '/data/layouts/DesertRuins/map.bin'
b = bytearray(open(p, 'rb').read()); W = 17
for x, y in ((5, 20), (11, 20)):
    v = struct.unpack_from('<H', b, (y * W + x) * 2)[0]
    struct.pack_into('<H', b, (y * W + x) * 2, (v & ~0x3FF) | 0x235)
open(p, 'wb').write(b)
