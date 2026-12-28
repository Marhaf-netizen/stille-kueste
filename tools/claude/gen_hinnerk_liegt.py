#!/usr/bin/env python3
"""HINNERK am Boden (v2.5.5): das Forscherbild (scientist_1.png, Bild 0, vorn) um 90 Grad
gedreht, Kopf nach rechts, auf 32x32 wie old_man_lying_down; Palette NPC_3 wie SCIENTIST_1.
Aufruf: gen_hinnerk_liegt.py ROOT [VORSCHAU.png]"""
import sys
from PIL import Image
root = sys.argv[1]
sc = Image.open(root + '/graphics/object_events/pics/people/scientist_1.png')
fig = sc.crop((0, 0, 16, 32))
bbox = fig.point(lambda v: 255 if v else 0).getbbox()
fig = fig.crop(bbox).transpose(Image.Transpose.ROTATE_270)      # im Uhrzeigersinn: Kopf rechts
out = Image.new('P', (32, 32), 0); out.putpalette(sc.getpalette())
out.paste(fig, ((32 - fig.width) // 2, 32 - fig.height - 1))
out.save(root + '/graphics/object_events/pics/people/hinnerk_liegt.png')
if len(sys.argv) > 2:
    out.convert('RGB').resize((256, 256), Image.NEAREST).save(sys.argv[2])
