# v2.4.1: Figuren fuer das Easter Egg "Das zurueckgelassene GLUMANDA".
# - graphics/object_events/pics/pokemon/glumanda_liegt.png: GLUMANDA liegend (Smaragd-Figur von vorn,
#   um 90 Grad gedreht, Augen zu, Prellungen, kleine blasse Schwanzflamme), Palette = Figur von GLUMANDA
#   (graphics/object_events/palettes/glumanda_liegt.pal).
# - graphics/object_events/pics/people/ulf_liegt.png: ULF in der grauen Kutte am Boden (Figur der
#   TIEFE von vorn, gedreht), Palette NPC_4 wie die Kutten.
# usage: gen_glumanda.py ROOT [--vorschau OUT.png]
import sys, os, shutil
from PIL import Image
root = sys.argv[1]
P = lambda *a: os.path.join(root, *a)

def leer(src):
    im = Image.new('P', (32, 32), 0); im.putpalette(src.getpalette()); return im

# ---------------------------------------------------------------- GLUMANDA
ow = Image.open(P('graphics/pokemon/charmander/overworld.png'))
f = ow.crop((0, 0, 32, 32)).copy()
px = f.load()
for x in (12, 18):                         # Augen zu: Lid als Strich
    px[x, 19] = 2; px[x, 20] = 1; px[x, 21] = 1
for x, y in ((15, 17), (16, 18), (13, 23), (17, 22)):   # Prellungen (dunkle Flecken)
    if px[x, y] in (2, 5): px[x, y] = 3
px[12, 15] = 1; px[13, 16] = 3            # Riss am Kopf, wo das Ohr sitzt
box = f.getbbox()
koerper = f.crop(box).transpose(Image.ROTATE_90)   # Kopf links, Fuesse rechts
g = leer(ow); w, h = koerper.size
ox, oy = 6, 31 - h
g.paste(koerper, (ox, oy))
q = g.load()
# kleine, blasse Schwanzflamme rechts hinter den Fuessen
fx, fy = ox + w, oy + h // 2 + 1
for x, y, c in ((fx - 1, fy, 3), (fx, fy, 3), (fx + 1, fy, 9), (fx + 2, fy - 1, 5), (fx + 2, fy, 5), (fx + 1, fy - 1, 9), (fx + 3, fy, 9)):
    q[x, y] = c
os.makedirs(P('graphics/object_events/pics/pokemon'), exist_ok=True)
g.save(P('graphics/object_events/pics/pokemon/glumanda_liegt.png'))
shutil.copy(P('graphics/pokemon/charmander/overworld_normal.pal'), P('graphics/object_events/palettes/glumanda_liegt.pal'))

# ---------------------------------------------------------------- ULF
aq = Image.open(P('graphics/object_events/pics/people/team_aqua/aqua_member_m.png'))
fr = aq.crop((0, 0, 16, 32)); box = fr.getbbox()
liegt = fr.crop(box).transpose(Image.ROTATE_270)   # Kopf rechts
u = leer(aq); w, h = liegt.size
u.paste(liegt, ((32 - w) // 2, 31 - h))
u.save(P('graphics/object_events/pics/people/ulf_liegt.png'))

if '--vorschau' in sys.argv:
    out = sys.argv[sys.argv.index('--vorschau') + 1]
    v = Image.new('RGB', (64, 32), (152, 208, 160))
    v.paste(g.convert('RGBA'), (0, 0), g.convert('RGBA').split()[3] if False else None)
    a = g.convert('RGB'); b = u.convert('RGB')
    v = Image.new('RGB', (64, 32)); v.paste(a, (0, 0)); v.paste(b, (32, 0))
    v.resize((384, 192), Image.NEAREST).save(out)
print('glumanda_liegt.png, ulf_liegt.png geschrieben')
