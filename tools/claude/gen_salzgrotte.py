# v2.5.13.2: SALZGROTTE zwischen WINDHEIDE und FUNKHOEHE (Wunsch des Nutzers, 30.12.2026, im Stil des Mondbergs).
# Alle vier Ebenen sind Layouts im Format von Feuerrot (Tilesets gTileset_General_Frlg + gTileset_Cave_Frlg) mit
# "layout_version": "frlg_hoenn": tools/mapjson baut solche Layouts auch im Smaragd-Build (sonst nur in Feuerrot).
#   1F, B1F: Kopien von LAYOUT_MT_MOON_1F / _B1F (Mondberg), unveraendert.
#   B2F: Kopie von LAYOUT_MT_MOON_B2F mit einem Leiterloch (Metatile wie die Loecher in MT_MOON_1F) unten links
#        in der Ecke des aeusseren Gangs (8,38): hinunter nach B3F.
#   B3F (ILKAs Kohlenstollen): Kopie der Siegesstrasse 1F aus Feuerrot (x 0-23, y 0-21), deren Ausgang unten
#        (11,20)/(10-12,21) zugemauert wird; die Leiter (3,2) fuehrt hinauf nach B2F.
# Erzeugt data/layouts/Salzgrotte{1F,B1F,B2F,B3F}/{map,border}.bin und traegt LAYOUT_SALZGROTTE_* in layouts.json ein.
# v2.5.13.9 (Entscheidung des Nutzers, 30.12.2026: verwinkelter, "kleiner Umbau"): auf die Kopien kommen Irrwege:
#   1F:  Felsbrocken (35-38,11) schneiden den kurzen Weg nach oben ab (jetzt ueber Zeile 13 und die rechte Spalte),
#        Felsstufe (30-32,29) nur nach Sueden, Taschen fuer ZERTRUEMMERER (Felsreihe (2-6,24), Fels-Objekt (4,24),
#        dahinter TM SCHAUFLER) und STAERKE (Felsen um (44-45,24-25), Findling (43,25)), neue Leiter (9,34) -> B1F.
#   B1F: neuer Nebenraum NR1 (x 2-12, y 22-29) mit Leiter (3,24) hinauf zur 1F (9,34), Felsstufe nach Westen
#        (Spalte x 7) und Loch (10,27) hinab nach B2F (9,13): Kreis, aber nur von B2F nach 1F (Rueckweg).
#        Wassergang NR2 unter dem Raum an der FUNKHOEHE: Ufer (36-46,6), Hoehlensee (36-46,7-11, Teich-Kacheln
#        aus gTileset_General_Frlg, surfbar), Ufer (28-46,12-13), Wand (28-35,10-11) mit dem verschlossenen
#        Hoehleneingang (29,11) als Platzhalter fuer v3.0.4. Ecke (44-46,12-13) bleibt frei fuer v2.5.13.7.
#   B2F: neue Leiter (9,13) -> B1F NR1. Die Treppen bleiben: (13-14,12) ist der einzige Weg von unten zur Leiter
#        (5,10), (38-39,18) der einzige vom Gang bei MATTIS zurueck nach oben (Kanten mit MB_IMPASSABLE_NORTH).
# usage: gen_salzgrotte.py ROOT
import sys, os, json, struct
root = sys.argv[1]
lj = root + '/data/layouts/layouts.json'
d = json.load(open(lj))
def layout(lid): return [l for l in d['layouts'] if l.get('id') == lid][0]
def lies(l): return open(root + '/' + l['blockdata_filepath'], 'rb').read()
def rand(l): return open(root + '/' + l['border_filepath'], 'rb').read()
def schreibe(name, W, H, blocks, border):
    out = root + '/data/layouts/Salzgrotte' + name; os.makedirs(out, exist_ok=True)
    open(out + '/map.bin', 'wb').write(bytes(blocks))
    open(out + '/border.bin', 'wb').write(border)
    e = {'id': 'LAYOUT_SALZGROTTE_' + name, 'name': 'Salzgrotte%s_Layout' % name, 'width': W, 'height': H,
         'border_width': 2, 'border_height': 2,
         'primary_tileset': 'gTileset_General_Frlg', 'secondary_tileset': 'gTileset_Cave_Frlg',
         'border_filepath': 'data/layouts/Salzgrotte%s/border.bin' % name,
         'blockdata_filepath': 'data/layouts/Salzgrotte%s/map.bin' % name, 'layout_version': 'frlg_hoenn'}
    alt = [i for i, l in enumerate(d['layouts']) if l.get('id') == e['id']]
    if alt: d['layouts'][alt[0]] = e
    else: d['layouts'].append(e)
    print(e['id'], W, 'x', H)

mm1, mmb1, mmb2 = layout('LAYOUT_MT_MOON_1F'), layout('LAYOUT_MT_MOON_B1F'), layout('LAYOUT_MT_MOON_B2F')
def raster(l, b): W = l['width']; return [[struct.unpack_from('<H', b, (y * W + x) * 2)[0] for x in range(W)] for y in range(l['height'])]
def flach(M): return b''.join(struct.pack('<H', v) for r in M for v in r)
BODEN = lambda m: m | 3 << 12            # begehbar, Hoehe 3
WAND = lambda m: m | 1 << 10             # Kollision
WASSER = lambda m: m | 1 << 12           # Hoehe 1, surfbar
FELS, LEITER_AB, LEITER_AUF, LOCH, SCHWARZ = 0x283, 0x285, 0x296, 0x2af, 0x2f2
def felsen(M, pts):
    for x, y in pts: M[y][x] = WAND(FELS)
def stufe_sued(M, x0, x1, y):            # Felsstufe ueber dunklem Boden, Sprung nach Sueden
    for x in range(x0, x1 + 1): M[y][x] = WAND(0x2bc if x == x0 else 0x2be if x == x1 else 0x2bd)

M1 = raster(mm1, lies(mm1))
felsen(M1, [(x, 11) for x in range(35, 39)])
stufe_sued(M1, 30, 32, 29)
felsen(M1, [(2, 24), (3, 24), (5, 24), (6, 24)])                      # ZERTRUEMMERER-Tasche (Fels-Objekt 4,24)
felsen(M1, [(44, 23), (45, 23), (44, 26), (45, 26), (43, 24)])        # STAERKE-Tasche (Findling 43,25)
M1[34][9] = BODEN(LEITER_AB)
schreibe('1F', mm1['width'], mm1['height'], flach(M1), rand(mm1))

MB1 = raster(mmb1, lies(mmb1))
def raum_wand(M, x0, x1, y):             # Wandband wie oben in den Raeumen von B1F
    for x in range(x0, x1 + 1): M[y][x] = WAND(0x2c4); M[y + 1][x] = WAND(0x299)
raum_wand(MB1, 2, 12, 22)                # NR1
for y in range(24, 30):
    for x in range(2, 13): MB1[y][x] = BODEN(0x281)
    MB1[y][7] = WAND(0x2a8)              # Felsstufe, Sprung nach Westen
MB1[24][3] = BODEN(LEITER_AUF); MB1[27][10] = BODEN(LOCH)
for x in range(36, 47): MB1[6][x] = BODEN(0x281)                        # NR2: Ufer
for y in range(7, 12):
    for x in range(36, 47):
        if y == 7: m = 0x1a3 if x == 36 else 0x1a6
        else: m = 0x1ad if x == 36 else 0x1af if x == 46 else 0x1ae
        MB1[y][x] = WASSER(m)
# v2.5.13.8: See im Stil der METEORFAELLE (Metatiles aus gen_meteor_salz.py) mit Wasserfall als Kulisse.
# Der See reicht jetzt von x 29 bis 46 (Zeilen 7-9) und x 36-46 (Zeilen 10-11); von oben links (x 30-34) stuerzt ein
# Wasserfall (Zeilen 3-6) aus einem kleinen oberen Becken (Zeilen 1-2) in den See, eingefasst von Felswaenden.
# Wasserfall und oberes Becken haben Kollision (nur Kulisse, bis ein spaeteres Paket sie mit KASKADE oeffnet).
MW = dict(zip(('wasser rand_ol rand_o rand_or rand_l rand_r rand_ul rand_u rand_ur ecke_l ecke_r fall_ol fall_o '
               'fall_or fall fall_u gischt innen_l innen_r').split(), range(0x322, 0x335)))
SEE = lambda n: MW[n] | 1 << 12                     # surfbar, Hoehe 1
KUL = lambda n: MW[n] | 1 << 10 | 1 << 12           # Kulisse mit Kollision
for x in range(29, 36): MB1[0][x] = WAND(0x2c4)     # Fels ueber dem oberen Becken
for y in range(1, 7):
    MB1[y][29] = WAND(0x299); MB1[y][35] = WAND(0x299)
MB1[1][30] = KUL('rand_ol'); MB1[1][34] = KUL('rand_or')
for x in range(31, 34): MB1[1][x] = KUL('rand_o')
MB1[2][30] = KUL('ecke_l'); MB1[2][34] = KUL('ecke_r')
for x in range(31, 34): MB1[2][x] = KUL('wasser')
for x in range(30, 35):
    MB1[3][x] = KUL('fall_ol' if x == 30 else 'fall_or' if x == 34 else 'fall_o')
    MB1[4][x] = MB1[5][x] = KUL('fall'); MB1[6][x] = KUL('fall_u'); MB1[7][x] = SEE('gischt')
MB1[7][29] = SEE('rand_ol'); MB1[7][35] = SEE('rand_o'); MB1[7][46] = SEE('rand_or')
for x in range(36, 46): MB1[7][x] = SEE('rand_o')
for y in (8, 9):
    MB1[y][29] = SEE('rand_l'); MB1[y][46] = SEE('rand_r')
    for x in range(30, 46): MB1[y][x] = SEE('wasser')
MB1[10][36] = SEE('rand_l'); MB1[10][46] = SEE('rand_r')
for x in range(37, 46): MB1[10][x] = SEE('wasser')
MB1[11][36] = SEE('rand_ul'); MB1[11][46] = SEE('rand_ur')
for x in range(37, 46): MB1[11][x] = SEE('rand_u')
raum_wand(MB1, 28, 35, 10)
MB1[11][29] = WAND(0x294)                # verschlossener Hoehleneingang (Platzhalter v3.0.4)
MB1[11][33] = WAND(0x321)                # v2.5.13.7: Schrift der Alten (gen_schrift_salz.py), Raetsel im Osten
for y in (12, 13):
    for x in range(28, 47): MB1[y][x] = BODEN(0x281)
for x, y in ((45, 14), (46, 14), (45, 15), (46, 15)): MB1[y][x] = WAND(SCHWARZ) | 3 << 12   # v2.5.13.7: Nische (oeffnet sich)
schreibe('B1F', mmb1['width'], mmb1['height'], flach(MB1), rand(mmb1))

loch = struct.unpack_from('<H', lies(mm1), (6 * mm1['width'] + 5) * 2)[0]
MB2 = raster(mmb2, lies(mmb2)); MB2[38][8] = loch
MB2[13][9] = BODEN(LEITER_AUF)
schreibe('B2F', mmb2['width'], mmb2['height'], flach(MB2), rand(mmb2))

src = layout('LAYOUT_VICTORY_ROAD_1F_FRLG'); b = lies(src); SW = src['width']
W, H = 24, 22
M = [[struct.unpack_from('<H', b, (y * SW + x) * 2)[0] for x in range(W)] for y in range(H)]
mt = lambda m, c, z: m | c << 10 | z << 12
M[20][11] = mt(0x281, 0, 3)                         # Pfeil-Ausgang -> Boden
for x in (10, 11, 12): M[21][x] = mt(0x289, 1, 3)   # Oeffnung unten -> Felswand
schreibe('B3F', W, H, b''.join(struct.pack('<H', v) for r in M for v in r), rand(src))
open(lj, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
