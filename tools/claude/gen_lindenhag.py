# Erzeugt data/layouts/Lindenhag/{map,border}.bin (v2.3.14): LINDENHAG, das Baumdorf der HAINLEUTE.
# Grundlage ist Baumhausen (data/layouts/FortreeCity/map.bin, bleibt unveraendert; Tilesets General + Fortree).
# Geaendert wird:
#  - links (x 0-7, y 0-12) nur General-Metatiles, damit der Uebergang vom Uhlenwald (General + Rustboro) stimmt:
#    Baum aus Baumhausen oben links weg, statt des POKeMON-CENTERS eine Lichtung mit dem CELEBI-Schrein,
#    statt des Ladens ein Kraeutergarten, Eingang aus dem Uhlenwald auf Zeile 6-7 (Verbindung links, Versatz 0);
#  - rechts (x 35-39, y 6-11) ist der Weg nach Route 120 zugewachsen;
#  - die Arena wird zur HALLE DER HARMONIE: Schild „GYM" am Gebaeude durch Fenster ersetzt, Arena-Schild weg.
# usage: gen_lindenhag.py ROOT [--vorschau]
import sys, struct, os
root = sys.argv[1]
W, H = 40, 20
src = open(root + '/data/layouts/FortreeCity/map.bin', 'rb').read()
M = [list(struct.unpack_from(f'<{W}H', src, 2 * y * W)) for y in range(H)]
def setz(x, y, mt, koll=None, hoehe=None):
    v = M[y][x]
    k = (v >> 10 & 3) if koll is None else koll
    h = (v >> 12) if hoehe is None else hoehe
    M[y][x] = mt | k << 10 | h << 12

# Linker Teil, ein Zeichen je Feld: T Baum (abwechselnd 0x0C6/0x0C7), . Wiese, f Blumen, s Ortsschild,
# u Baumfuss (0x017, wie in Baumhausen unter den Kronen), : Original behalten
LINKS = '''
TTTTTTTT
TTTTTTTT
TTTTuuuu
TTff.ffT
TT.f..fT
uTff.ffT
....f...
........
TT......
TTT...s.
TTT.....
TTTff.f.
TTff..f.
TTf..ff.
TTTf...:
'''.strip('\n').split('\n')
for y, zeile in enumerate(LINKS):
    for x, c in enumerate(zeile):
        if c == ':': continue
        if c == 'T': setz(x, y, 0x0C6 + (x + y) % 2, 1, 0)
        elif c == 'u': setz(x, y, 0x017, 1, 0)
        elif c == '.': setz(x, y, 0x001, 0, 3)
        elif c == 'f': setz(x, y, 0x004, 0, 3)
        elif c == 's': setz(x, y, 0x003, 1, 0)
# Uebergang zum gesprenkelten Weg von Baumhausen bei x 8 (Zeilen 8-10): linker Rand
for y in (8, 9): setz(8, y, 0x260, 0, 3)
setz(8, 10, 0x268, 0, 3)
# Rechts: Weg nach Route 120 zuwachsen lassen
for y in range(6, 12):
    for x in range(35, 40):
        mt = M[y][x] & 0x3FF
        if mt in (0x001, 0x00F, 0x017, 0x261, 0x26A, 0x262, 0x253) and not (y >= 11 and x >= 35 and mt not in (0x00F,)):
            setz(x, y, 0x0C6 + (x + y) % 2, 1, 0)
# Halle der Harmonie: „GYM"-Schild am Gebaeude durch die Fenster rechts ersetzen, Arena-Schild (26,9-10) weg
setz(19, 10, 0x1C3); setz(20, 10, 0x1C4)
setz(26, 9, 0x261, 0, 3); setz(26, 10, 0x261, 0, 3)

d = root + '/data/layouts/Lindenhag'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', v) for zeile in M for v in zeile))
open(d + '/border.bin', 'wb').write(open(root + '/data/layouts/FortreeCity/border.bin', 'rb').read())
# Pruefen: links (x 0-7, y 0-12; mehr sieht man vom Uhlenwald aus nicht) keine Metatiles aus Fortree
for y in range(13):
    for x in range(8):
        assert M[y][x] & 0x3FF < 0x200, ('Fortree-Metatile links', x, y, hex(M[y][x]))
print('Lindenhag', W, 'x', H)
