# Entwurf der Regionskarte „Die Stille Küste“ (Grundlage für v2.3.11, gemeinsam mit dem Nutzer verbessern).
# Zeichnet alle gebauten und geplanten Orte und Routen nach SPIELBIBEL.md / SPIELBIBEL_VOLL.md.
# Gebaut = kräftig mit Rahmen, geplant = blass und gestrichelt. Leuchtfeuer = Flammensymbol.
# usage: gen_karte_entwurf.py [OUT.png]   (Standard: docs/karte/entwurf.png)
import sys, os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.abspath(os.path.dirname(__file__) + '/../..')
OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT + '/docs/karte/entwurf.png'
W, H = 1000, 1400
F = '/usr/share/fonts/truetype/dejavu/'
font = lambda n, s: ImageFont.truetype(F + n, s)
TITEL, ORT, KLEIN, MINI = font('DejaVuSerif-Bold.ttf', 40), font('DejaVuSans-Bold.ttf', 17), font('DejaVuSans.ttf', 13), font('DejaVuSans.ttf', 11)

MEER, MEER2, WATT = (52, 74, 96), (70, 96, 120), (122, 128, 110)
LAND, LAND2 = (176, 166, 128), (150, 142, 104)
TEXT, PLAN = (30, 28, 24), (110, 104, 90)
FEUER = (255, 170, 40)

# Küstenlinie (Meer im Westen), von Nord nach Süd: (x, y)
kueste = [(330, 0), (300, 90), (360, 170), (330, 260), (390, 330), (420, 420), (440, 520),
          (500, 600), (470, 690), (430, 780), (400, 860), (380, 950), (340, 1040), (330, 1130),
          (290, 1210), (300, 1290), (280, 1400)]
# Orte: Name, (x, y), Art, gebaut?, Akt, Leuchtfeuer, Notiz
orte = [
    ('GRAUWASSER', (430, 1290), 'Dorf', True, 'Demo', None, 'Elternhaus, Steg'),
    ('ANKERBRÜCK', (450, 1010), 'Hafenstadt', True, 'Demo', 'Leuchtturm (EDDA)', 'Labor, Arena 1'),
    ('FENNHUSEN', (560, 800), 'Moordorf', True, 'Akt 1', 'Moorlaterne (HANNE)', 'Arena 2'),
    ('SALZHÖFT', (640, 560), 'Salzwerk', True, 'Akt 1', 'Siedefeuer (BERTOLD)', 'Arena 3'),
    ('FUNKHÖHE', (560, 330), 'Klippe', True, 'Akt 2', 'Funkfeuer (ILKA)', 'Arena 4'),
    ('WATTENHAVEN', (365, 300), 'Hafen am Watt', False, 'Akt 2', None, 'Gezeitenuhr'),
    ('RUNGHOLT', (150, 420), 'versunkene Stadt', False, 'Akt 2', 'Glockenlicht (SMILLA)', 'nur bei Ebbe'),
    ('KLOSTER STILLWASSER', (820, 400), 'Kloster', False, 'Akt 2', 'Klosterlicht (AGNES)', 'Arena 6'),
    ('KRÄHENKAI', (400, 140), 'Schmugglerhafen', False, 'Akt 3', 'Hafenfeuer', 'Arena 7'),
    ('KAP NORDFEUER', (620, 60), 'Kap mit Turm', False, 'Akt 3', 'Nordfeuer (GUNNAR)', 'Arena 8'),
    ('LINDENHAG', (860, 900), 'Baumdorf', False, 'frei', None, 'Waldvolk, Prüfung'),
    ('TIEFHOLM', (120, 120), 'Tempelinsel', False, 'Akt 3', None, 'Tempel der TIEFE'),
]
# Routen: Name, Punkte, gebaut?, Wasser?
routen = [
    ('KLIPPENPFAD', [(430, 1270), (420, 1160), (440, 1030)], True, False),
    ('DEICHWEG', [(450, 990), (500, 900), (550, 815)], True, False),
    ('IRRLICHTMOOR', [(565, 785), (610, 690), (635, 575)], True, False),
    ('WINDHEIDE', [(640, 545), (600, 440), (565, 345)], True, False),
    ('Seeweg (Lapras)', [(540, 320), (450, 300), (380, 300)], False, True),
    ('Watt bei Ebbe', [(355, 310), (250, 360), (160, 410)], False, True),
    ('Weg zum Kloster', [(580, 335), (700, 360), (805, 395)], False, False),
    ('Weg nach Norden', [(560, 310), (480, 220), (410, 150)], False, False),
    ('Kapweg', [(415, 130), (520, 90), (610, 65)], False, False),
    ('Abzweigung (Uhlenwald)', [(510, 900), (640, 930), (845, 905)], False, False),
    ('Überfahrt', [(390, 140), (260, 120), (135, 120)], False, True),
    ('Rundweg übers Meer (mit VM Surfer, v3.0.1)', [(150, 440), (170, 640), (230, 850), (250, 1050), (270, 1230), (400, 1290)], False, True),
]
# Gebiete ohne eigenen Ort (Fläche): Name, Mitte, Radius, gebaut?, Farbe
gebiete = [
    ('GRAUWASSER-STRAND', (340, 1320), 40, True, (214, 196, 140)),
    ('NEBELGROTTE', (380, 1150), 26, True, (110, 104, 96)),
    ('', (650, 700), 70, True, (120, 128, 90)),
    ('WANDERDÜNEN', (330, 220), 45, False, (222, 200, 140)),
    ('GLUTMOOR', (780, 690), 55, False, (150, 80, 60)),
    ('UHLENWALD', (740, 960), 60, False, (80, 120, 70)),
    ('SCHNEEHEIDE', (760, 90), 70, False, (226, 234, 240)),
]

img = Image.new('RGB', (W, H), MEER)
d = ImageDraw.Draw(img)
random.seed(4)
for _ in range(900):                                   # Wellen
    x, y = random.randrange(W), random.randrange(H)
    d.arc((x, y, x + 18, y + 8), 200, 340, fill=MEER2)
land = kueste + [(W, H), (W, 0)]
d.polygon(land, fill=LAND)
# Watt vor Wattenhaven und Rungholt
d.ellipse((90, 240, 330, 500), fill=WATT)
d.polygon(land, fill=LAND)
for _ in range(500):                                   # Struktur im Land
    x, y = random.randrange(W), random.randrange(H)
    if img.getpixel((x, y)) == LAND: d.point((x, y), fill=LAND2)
d.line(kueste, fill=(230, 222, 190), width=4)
# Tiefholm
d.ellipse((70, 85, 175, 155), fill=LAND2, outline=(60, 50, 40), width=2)

def gestrichelt(pts, farbe, breite, strich=12, luecke=8):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        lang = math.hypot(x2 - x1, y2 - y1); t = 0
        while t < lang:
            a, b = t / lang, min(t + strich, lang) / lang
            d.line((x1 + (x2 - x1) * a, y1 + (y2 - y1) * a, x1 + (x2 - x1) * b, y1 + (y2 - y1) * b), fill=farbe, width=breite)
            t += strich + luecke

for name, (x, y), r, gebaut, farbe in gebiete:
    if gebaut: d.ellipse((x - r, y - r, x + r, y + r), fill=farbe)
    else:
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple((c + l) // 2 for c, l in zip(farbe, LAND)))
    d.text((x, y + (r if name in ('NEBELGROTTE',) else 0) + 4), name, font=KLEIN if gebaut else MINI,
           fill=TEXT if gebaut else PLAN, anchor='mm')

for name, pts, gebaut, wasser in routen:
    farbe = (200, 230, 255) if wasser else (236, 222, 170)
    if gebaut:
        d.line(pts, fill=(90, 70, 40), width=9, joint='curve'); d.line(pts, fill=farbe, width=5, joint='curve')
    else:
        gestrichelt(pts, farbe, 4)
    mx, my = pts[len(pts) // 2]
    if name.startswith('Seeweg'): mx, my = 440, 272
    if name.startswith('Rundweg'): mx, my = 20, 760
    d.text((mx + 14, my), name, font=KLEIN if gebaut else MINI, fill=TEXT if gebaut else (225, 230, 235) if wasser else PLAN, anchor='lm')

def flamme(x, y, an=True):
    c = FEUER if an else (150, 140, 120)
    d.polygon([(x, y - 13), (x + 7, y), (x, y + 6), (x - 7, y)], fill=c, outline=(90, 40, 10))
    d.polygon([(x, y - 5), (x + 3, y + 1), (x, y + 4), (x - 3, y + 1)], fill=(255, 240, 160))

for name, (x, y), art, gebaut, akt, feuer, notiz in orte:
    if gebaut:
        d.rectangle((x - 13, y - 13, x + 13, y + 13), fill=(200, 60, 50), outline=(40, 20, 10), width=3)
    else:
        d.rectangle((x - 11, y - 11, x + 11, y + 11), fill=(190, 170, 150), outline=PLAN, width=2)
    if feuer: flamme(x + 24, y - 6, gebaut or name == 'KAP NORDFEUER')   # das Nordfeuer brannte nie aus
    tx = x + 36 if x < 700 else x - 20
    anc = 'lm' if x < 700 else 'rm'
    if name == 'TIEFHOLM': tx, anc = x, 'mm'; y += 50
    if name in ('RUNGHOLT', 'KLOSTER STILLWASSER', 'LINDENHAG'): tx, anc = x, 'mm'; y += 32
    d.text((tx, y - 9), name, font=ORT, fill=TEXT if gebaut else PLAN, anchor=anc)
    d.text((tx, y + 10), f'{art} · {akt}' + (f' · {notiz}' if notiz else ''), font=MINI, fill=TEXT if gebaut else PLAN, anchor=anc)

# Titel und Legende
d.rectangle((600, 1150, 985, 1385), fill=(232, 224, 196), outline=(60, 50, 40), width=2)
d.text((792, 1172), 'DIE STILLE KÜSTE', font=font('DejaVuSerif-Bold.ttf', 26), fill=TEXT, anchor='mm')
d.text((792, 1200), 'Kartenentwurf 3 · 11 Orte, 8 Arenen', font=KLEIN, fill=PLAN, anchor='mm')
ly = 1228
d.rectangle((618, ly - 9, 636, ly + 9), fill=(200, 60, 50), outline=(40, 20, 10), width=2); d.text((648, ly), 'Ort, gebaut', font=KLEIN, fill=TEXT, anchor='lm')
d.rectangle((800, ly - 8, 816, ly + 8), fill=(190, 170, 150), outline=PLAN, width=2); d.text((826, ly), 'Ort, geplant', font=KLEIN, fill=TEXT, anchor='lm')
ly += 30
d.line((612, ly, 640, ly), fill=(90, 70, 40), width=9); d.line((612, ly, 640, ly), fill=(236, 222, 170), width=5); d.text((648, ly), 'Route, gebaut', font=KLEIN, fill=TEXT, anchor='lm')
gestrichelt([(794, ly), (820, ly)], (120, 110, 80), 4, 8, 5); d.text((826, ly), 'Route, geplant', font=KLEIN, fill=TEXT, anchor='lm')
ly += 30
flamme(627, ly + 2); d.text((648, ly), 'Leuchtfeuer brennt', font=KLEIN, fill=TEXT, anchor='lm')
flamme(809, ly + 2, False); d.text((826, ly), 'noch aus', font=KLEIN, fill=TEXT, anchor='lm')
ly += 32
for z in ('Ohne Arena: Grauwasser, Wattenhaven, Lindenhag.', 'Lapras bringt dich übers Wasser, VM Surfer kommt später.',
          'Lage der geplanten Orte ist ein Vorschlag.'):
    d.text((618, ly), z, font=MINI, fill=PLAN, anchor='lm'); ly += 17
# Nordpfeil
d.polygon([(950, 40), (962, 75), (950, 68), (938, 75)], fill=TEXT); d.text((950, 90), 'N', font=ORT, fill=TEXT, anchor='mm')

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT)
print(OUT)
