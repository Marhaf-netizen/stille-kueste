#!/usr/bin/env python3
"""v2.5.19: Aussehen von HERRN ZINTL (Lehrer in WATTENHAVEN): Wissenschaftler aus Feuerrot mit Glatze.
Seit 02.01.2027 (Wunsch des Nutzers): echte Glatze statt umgefärbter Frisur und ohne Brille.
  Kampfbild: graphics/trainers/front_pics/scientist_frlg.png -> zintl.png
             Kopf oben neu als runde Kuppel (Umriss, Haut hell/mittel/dunkel nach Lage, Glanzpunkt),
             Haare an den Seiten werden Haut, die Brille (Zeilen 12-13) wird Haut mit zwei Augen.
  Figur:     graphics/object_events/pics/people/scientist.png -> zintl.png (Palette NPC_WHITE)
             Haare 5/6/7 und Brille (Zeile 19) werden Haut, schattiert nach Lage im Kopf, oben ein Umriss.
Aufruf: python3 tools/claude/gen_zintl.py [ROOT] [--vorschau OUT.png]
"""
import os, sys, math
from PIL import Image
ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else '.'
P = lambda *t: os.path.join(ROOT, *t)

# ---------------------------------------------------------------- Kampfbild (64x64, Palette des Bildes)
# Farben: 1/2/3 Haut hell/mittel/dunkel, 4 Dunkelbraun, e Weiß, f Schwarz
kb = Image.open(P('graphics/trainers/front_pics/scientist_frlg.png'))
px = kb.load()
HAAR = {6, 7, 0xa}
CX, TOP, UNTEN, R = 32.5, 4.6, 11.5, 7.4
def kuppel(x, y):
    t = (UNTEN - y) / (UNTEN - TOP)
    if t > 1: return False
    return abs(x + 0.5 - CX) <= R * math.sqrt(max(0.0, 1 - t * t))
for y in range(2, 12):
    for x in range(22, 44):
        innen = kuppel(x, y)
        if not innen:
            if px[x, y] in HAAR or px[x, y] in (0xd, 0xf) and y < 11: px[x, y] = 0
            continue
        rand = not kuppel(x, y - 1) or not kuppel(x - 1, y) or not kuppel(x + 1, y)
        if rand: px[x, y] = 0xf; continue
        d = math.hypot(x - 29.5, (y - 6.5) * 1.3)              # Licht von oben links
        px[x, y] = 1 if d < 3.6 else 2 if d < 7.4 else 3
for x, y in ((29, 6), (30, 6), (29, 7)): px[x, y] = 0xe          # Glanz auf der Glatze
for x, y in ((28, 7), (31, 6), (28, 8)): px[x, y] = 1
# Seitenhaare neben dem Gesicht (Zeilen 11-16) werden Haut bzw. Umriss
for y in range(11, 17):
    for x in range(22, 44):
        if px[x, y] in HAAR:
            links = x < CX
            px[x, y] = 0xf if (px[x - 1, y] == 0 or px[x + 1, y] == 0) else (2 if links else 3)
# Brille (Zeilen 12-13, x 28-38) weg: Haut, darin zwei Augen, darüber Brauen
ZEILE12 = {28: 2, 29: 1, 30: 0xf, 31: 0xf, 32: 1, 33: 2, 34: 2, 35: 1, 36: 0xf, 37: 0xf, 38: 3}
ZEILE13 = {28: 2, 29: 1, 30: 4, 31: 1, 32: 1, 33: 4, 34: 1, 35: 2, 36: 4, 37: 2, 38: 3}
for x, c in ZEILE12.items(): px[x, 12] = c
for x, c in ZEILE13.items(): px[x, 13] = c
for x in (29, 30, 31, 35, 36, 37): px[x, 11] = 4                  # Brauen
for y in (11, 12, 13):                                             # Reste der Seitenhaare rechts
    if px[41, y] == 0 and px[40, y] == 0xf: px[40, y] = 0; px[39, y] = 0xf
kb.save(P('graphics/trainers/front_pics/zintl.png'))

# ---------------------------------------------------------------- Figur (16x32 je Bild)
ow = Image.open(P('graphics/object_events/pics/people/scientist.png'))
for f in range(ow.size[0] // 16):
    teil = ow.crop((f * 16, 0, f * 16 + 16, 32)); q = teil.load()
    kopf = set()
    for y in range(10, 22):
        for x in range(16):
            c = q[x, y]
            if c in (5, 6, 7) or (c == 0xe and y in (19, 20)) or (y == 19 and c == 0xf and 3 < x < 12 and q[x, 18] in (5, 6, 7, 1, 2, 3)):
                kopf.add((x, y))
    for y in range(10, 22):
        reihe = [x for x in range(16) if q[x, y] != 0]
        if not reihe: continue
        l, r = min(reihe), max(reihe)
        for x in range(16):
            if (x, y) not in kopf: continue
            oben = y == 10 or q[x, y - 1] == 0
            if oben or x in (l, r): q[x, y] = 0xf; continue
            t = (x - l) / max(1, r - l)
            q[x, y] = 1 if t < 0.4 else 2 if t < 0.72 else 3
    ow.paste(teil, (f * 16, 0))
ow.save(P('graphics/object_events/pics/people/zintl.png'))
if '--vorschau' in sys.argv:
    out = sys.argv[sys.argv.index('--vorschau') + 1]
    pal = [tuple(map(int, l.split())) for l in open(P('graphics/object_events/palettes/npc_white.pal')).read().split('\n')[3:19]]
    o = ow.copy(); o.putpalette(sum(pal, ()))
    a = kb.convert('RGBA').resize((256, 256), Image.NEAREST)
    b = o.convert('RGBA').resize((o.size[0] * 4, o.size[1] * 4), Image.NEAREST)
    c = Image.new('RGBA', (256 + b.size[0], 256), (255, 255, 255, 255)); c.paste(a, (0, 0)); c.paste(b, (256, 0)); c.save(out)
print('ZINTL: zintl.png (Kampfbild und Figur)')
