# 02.01.2027 (Wunsch des Nutzers): Blumentor an den Ein- und Ausgängen von BLÜTENPFAD, NEBELGANG und FEENWALD.
# Zwei Holzpfosten mit Blütenkranz oberhalb und unterhalb eines waagrechten Wegs (2 Felder hoch) am Kartenrand,
# dazwischen eine Blütengirlande über dem Weg (obere Ebene, der Spieler geht darunter durch).
# Farben sind Indizes einer Blumenpalette nach dem Muster von General-Palette 2 (in gTileset_Feenwald und
# gTileset_Zauberwald/Nebelgang jeweils Palette 10): 1-3 Blattgrün, 5 Holz, 6 Holz Schatten, 7 Holz hell,
# 8 Holz dunkel/Umriss, 9 Blüte, 10 Blüte dunkel, 11 Blüte hell. 0 = durchsichtig.
import math

def _leer(): return [[0] * 16 for _ in range(16)]

def _bluete(b, cx, cy, gross=True):
    for dx, dy in ((0, -1), (-1, 0), (1, 0), (0, 1)) + (((-1, -1), (1, -1), (-1, 1), (1, 1)) if gross else ()):
        x, y = cx + dx, cy + dy
        if 0 <= x < 16 and 0 <= y < len(b): b[y][x] = 10 if dy > 0 else 9
    if 0 <= cx < 16 and 0 <= cy < len(b): b[cy][cx] = 11

def _pfosten(b, y0, y1):
    for y in range(y0, y1):
        for x in range(5, 11):
            b[y][x] = 8 if x in (5, 10) else 7 if x == 6 else 6 if x == 9 else 5
        if (y - y0) % 5 == 4:                                  # Holzfuge
            for x in range(6, 10): b[y][x] = 6

def bilder():
    oben, unten = _leer(), _leer()
    _pfosten(oben, 5, 16)
    for x, y in ((4, 3), (8, 1), (11, 3), (6, 5), (10, 5)):     # Blütenkranz oben auf dem Pfosten
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if 0 <= x + dx < 16 and 0 <= y + dy < 16 and oben[y + dy][x + dx] == 0: oben[y + dy][x + dx] = 2
    for x, y in ((4, 3), (8, 1), (11, 3), (7, 5)): _bluete(oben, x, y)
    _pfosten(unten, 0, 13)
    for x in range(4, 12): unten[13][x] = 8 if x in (4, 11) else 6
    for x in range(5, 11): unten[14][x] = 6                   # Sockel/Schatten
    _bluete(unten, 11, 2, False); unten[3][10] = 2; unten[1][12] = 1
    # Girlande über den zwei Wegfeldern (32 Pixel), leicht durchhängend, mit Blättern und Blüten
    g = [[0] * 16 for _ in range(32)]
    for y in range(32):
        x = int(round(7.5 + 3.0 * math.sin(math.pi * y / 32.0)))
        g[y][x] = 3; g[y][x + 1] = 2
        if y % 4 == 1: g[y][x - 1] = 1
        if y % 4 == 3: g[y][x + 2] = 1
    for y in (3, 10, 17, 24, 29):
        x = int(round(7.5 + 3.0 * math.sin(math.pi * y / 32.0)))
        _bluete(g, x + (1 if y % 2 else 0), y, y in (10, 24))
    return {'pfosten_oben': oben, 'pfosten_unten': unten, 'girlande_oben': g[:16], 'girlande_unten': g[16:]}

def schild(nach_links):
    """Holzschild mit Pfeil (16x16, gleiche Farben)."""
    b = _leer()
    for y in range(9, 15):                                     # Pfahl
        for x in (7, 8): b[y][x] = 8 if x == 7 else 6
    for y in range(2, 10):                                     # Brett
        for x in range(1, 15):
            b[y][x] = 8 if y in (2, 9) or x in (1, 14) else 7 if y == 3 else 5
    for i in range(7):                                         # Pfeil
        x = 4 + i if not nach_links else 11 - i
        b[6][x] = 11; b[5][x] = 11 if i < 6 else b[5][x]
    tip = 11 if not nach_links else 4
    for d in (1, 2):
        for yy in (5 - d, 6 + d):
            xx = tip - d if not nach_links else tip + d
            if 2 <= yy <= 8: b[yy][xx] = 11
    _bluete(b, 13, 2, False)
    return b
