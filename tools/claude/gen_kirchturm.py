# v2.7: KIRCHTURM von RUNGHOLT, Arena 5 mit SMILLA (Wasser). Rätsel mit Ebbe und Flut.
# Erzeugt data/layouts/Rungholt_Kirchturm/{map,border}.bin (General + gTileset_Rungholt).
# Das Kirchenschiff ist eingestürzt und läuft durch die alten Siele mit dem Meer voll oder leer.
# Drei SIELRÄDER (S) schalten VAR_KIRCHTURM_EBBE um; src/kirchturm.c tauscht dann die Kacheln:
#   W = Becken:  Flut Wasser 0x170 (gesperrt)   <-> Ebbe Schlick 0x116 (begehbar)
#   B = Bohlen:  Flut Bohlen 0x1AB (begehbar)   <-> Ebbe Grube 0x1A9 (gesperrt, die Bohlen liegen unten)
# Die Karte wird im Flut-Zustand gespeichert. Am Ende prüft eine Breitensuche, dass SMILLA erreichbar ist
# und man aus jedem erreichbaren Bereich zurück zum Ausgang kommt.
# Ausgang: (7,20) ist Metatile 0x300 aus gen_rungholt.py (Sand mit MB_SOUTH_ARROW_WARP), Warp 0.
# usage: gen_kirchturm.py ROOT
import sys, struct, os
from collections import deque
root = sys.argv[1]

KARTE = [
    '###############',  # 0
    '#=#=#=#=#=#=#=#',  # 1  Fenster
    '#####.....#####',  # 2
    '#####..M..#####',  # 3  SMILLA (7,3)
    '#####.....#####',  # 4
    '#####.....#####',  # 5
    '########B######',  # 6
    '########B######',  # 7
    '#S...........##',  # 8
    '#.............#',  # 9
    '#.............#',  # 10
    '####W##########',  # 11
    '####W##########',  # 12
    '#.........#...#',  # 13
    '#.........#...#',  # 14
    '#........S#...#',  # 15
    '#######B####W##',  # 16
    '#######B####W##',  # 17
    '#.............#',  # 18
    '#o...........o#',  # 19
    '#S.....D......#',  # 20 Ausgang (7,20): Sand mit Pfeil-Warp nach unten
    '###############',  # 21
]
W, H = len(KARTE[0]), len(KARTE)
assert all(len(z) == W for z in KARTE)

SAND = (0x124, 0x11C)
M = {}
for y, z in enumerate(KARTE):
    for x, k in enumerate(z):
        if k in '.M': m, c, e = SAND[(x * 7 + y * 3) % 5 == 0], 0, 3
        elif k == '#': m, c, e = 0x37B if y != 0 else 0x37C, 1, 0
        elif k == '=': m, c, e = 0x381, 1, 0
        elif k == 'W': m, c, e = 0x170, 1, 3
        elif k == 'B': m, c, e = 0x1AB, 0, 3
        elif k == 'S': m, c, e = 0x1A8, 1, 3
        elif k == 'o': m, c, e = 0x12E, 1, 3
        elif k == 'D': m, c, e = 0x300, 0, 3
        M[x, y] = (m, c, e)

d = root + '/data/layouts/Rungholt_Kirchturm'; os.makedirs(d, exist_ok=True)
open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y][0] | M[x, y][1] << 10 | M[x, y][2] << 12)
                                          for y in range(H) for x in range(W)))
open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x37B | 0x400] * 4))

# ---------------------------------------------------------------- Prüfung des Rätsels
def frei(x, y, ebbe):
    if not (0 <= x < W and 0 <= y < H): return False
    k = KARTE[y][x]
    if k in '.MD': return k != 'M'
    if k == 'W': return ebbe
    if k == 'B': return not ebbe
    return False
def schalter_bei(x, y):
    return any(0 <= x + dx < W and 0 <= y + dy < H and KARTE[y + dy][x + dx] == 'S'
               for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
def nachbarn(s):
    x, y, e = s
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if frei(x + dx, y + dy, e): yield (x + dx, y + dy, e)
    if schalter_bei(x, y): yield (x, y, not e)
def suche(start):
    seen = {start}; q = deque([start])
    while q:
        s = q.popleft()
        for n in nachbarn(s):
            if n not in seen: seen.add(n); q.append(n)
    return seen
start = (7, 20, False)
alle = suche(start)
assert any((x, y) == (7, 4) for x, y, e in alle), 'SMILLA nicht erreichbar'
for s in alle:                                   # kein Festsitzen: von überall zurück zur Tür
    assert any((x, y) == (7, 20) for x, y, e in suche(s)), ('festgesessen', s)
# kürzester Weg (Anzahl Schalter)
prev = {start: None}; q = deque([start]); ziel = None
while q:
    s = q.popleft()
    if s[:2] == (7, 4): ziel = s; break
    for n in nachbarn(s):
        if n not in prev: prev[n] = s; q.append(n)
weg = []
while ziel: weg.append(ziel); ziel = prev[ziel]
print('Kirchturm', W, 'x', H, '- Weg zu SMILLA:', len(weg) - 1, 'Schritte,',
      sum(1 for a, b in zip(weg, weg[1:]) if a[2] != b[2]), 'Sielräder')
