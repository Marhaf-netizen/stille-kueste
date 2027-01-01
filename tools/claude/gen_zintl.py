#!/usr/bin/env python3
"""v2.5.19: Aussehen von HERRN ZINTL (Lehrer in WATTENHAVEN): Wissenschaftler aus Feuerrot mit Glatze.
  Kampfbild: graphics/trainers/front_pics/scientist_frlg.png -> zintl.png
             (Haare 6/7/a und Glanz d in Zeilen 4-11 werden Haut 1/2/3, oben ein Umriss)
  Figur:     graphics/object_events/pics/people/scientist.png -> zintl.png (Palette NPC_WHITE)
             (Haare 5/6/7 in Zeilen 11-21 jedes Bildes werden Haut 1/2/3, oben ein Umriss)
Aufruf: python3 tools/claude/gen_zintl.py [ROOT] [--vorschau OUT.png]
"""
import os, sys
from PIL import Image
ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'
P = lambda *t: os.path.join(ROOT, *t)

def glatze(im, x0, x1, y0, y1, tab, umriss=15):
    neu = im.copy()
    for x in range(x0, x1):
        oben = True
        for y in range(y0, y1 + 1):
            p = neu.getpixel((x, y))
            if p == 0: continue
            if oben:
                oben = False
                if p in tab: neu.putpixel((x, y), umriss); continue
            if p in tab: neu.putpixel((x, y), tab[p])
    return neu

kb = Image.open(P('graphics/trainers/front_pics/scientist_frlg.png'))
kb = glatze(kb, 22, 44, 4, 11, {6: 1, 7: 2, 0xa: 3, 0xd: 1})
kb.save(P('graphics/trainers/front_pics/zintl.png'))
ow = Image.open(P('graphics/object_events/pics/people/scientist.png'))
for f in range(ow.size[0] // 16):
    teil = ow.crop((f * 16, 0, f * 16 + 16, 32))
    hinten = not any(teil.getpixel((x, y)) == 0xE for x in range(16) for y in range(14, 21))   # Rückansicht: keine Augen
    teil = glatze(teil, 0, 16, 10, 21 if hinten else 18, {5: 1, 6: 2, 7: 3})
    ow.paste(teil, (f * 16, 0))
ow.save(P('graphics/object_events/pics/people/zintl.png'))
if '--vorschau' in sys.argv:
    out = sys.argv[sys.argv.index('--vorschau') + 1]
    pal = [tuple(map(int, l.split())) for l in open(P('graphics/object_events/palettes/npc_white.pal')).read().split('\n')[3:19]]
    o = ow.copy(); o.putpalette(sum(pal, ()))
    a = kb.convert('RGBA').resize((256, 256), Image.NEAREST); b = o.convert('RGBA').resize((o.size[0] * 4, 128), Image.NEAREST)
    c = Image.new('RGBA', (256 + b.size[0], 256), (255, 255, 255, 255)); c.paste(a, (0, 0)); c.paste(b, (256, 0)); c.save(out)
print('ZINTL: zintl.png (Kampfbild und Figur)')
