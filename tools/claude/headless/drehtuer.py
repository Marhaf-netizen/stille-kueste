# v2.3.14: Drehtueren in der Halle der Harmonie (Layout der Arena von Baumhausen, MAP_FORTREE_CITY_GYM)
# nachgebaut, damit der Testbot den Weg findet. Logik wie in src/rotating_gate.c (ohne BUGFIX): Laeuft der
# Spieler auf ein Feld im 4x4-Kasten einer Tuer, dreht sie sich, wenn dort ein Arm ist und die Arme beim
# Drehen nirgends an eine Wand (Kollision 1) stossen; sonst ist der Schritt gesperrt.
# Zustand: (x, y, Ausrichtungen der 8 Tueren). loese() sucht per Breitensuche den kuerzesten Weg.
# usage (zum Ansehen): drehtuer.py [ZIEL_X ZIEL_Y]
import struct, json, os
from collections import deque
ROOT = os.path.abspath(os.path.dirname(__file__) + '/../../..')
N, S, W, E = 'N', 'S', 'W', 'E'
DXY = {N: (0, -1), S: (0, 1), W: (-1, 0), E: (1, 0)}
L1, L2, L3, L4, T1, T2, T3, T4 = range(8)
# (x, y, Form, Ausrichtung) aus sRotatingGate_FortreePuzzleConfig
TUEREN = [(6, 7, T2, 1), (9, 15, T2, 2), (3, 19, T2, 1), (2, 6, T1, 1), (9, 12, T1, 0), (6, 23, T1, 0),
          (12, 22, T1, 0), (6, 3, L4, 2)]
ARME = [[1, 0, 1, 0, 0, 0, 0, 0], [1, 1, 1, 0, 0, 0, 0, 0], [1, 0, 1, 1, 0, 0, 0, 0], [1, 1, 1, 1, 0, 0, 0, 0],
        [1, 0, 1, 0, 1, 0, 0, 0], [1, 1, 1, 0, 1, 0, 0, 0], [1, 0, 1, 1, 1, 0, 0, 0], [1, 0, 1, 0, 1, 1, 0, 0]]
ARM_N, ARM_E, ARM_S, ARM_W = range(4)
ACW, CW = 1, 2
def rot(r, arm, lang): return (r << 4) | (arm << 1) | lang
X = 255
INFO = {
    N: [X, X, X, X, rot(CW, ARM_W, 1), rot(CW, ARM_W, 0), rot(ACW, ARM_E, 0), rot(ACW, ARM_E, 1), X, X, X, X, X, X, X, X],
    S: [X, X, X, X, X, X, X, X, rot(ACW, ARM_W, 1), rot(ACW, ARM_W, 0), rot(CW, ARM_E, 0), rot(CW, ARM_E, 1), X, X, X, X],
    W: [X, rot(ACW, ARM_N, 1), X, X, X, rot(ACW, ARM_N, 0), X, X, X, rot(CW, ARM_S, 0), X, X, X, rot(CW, ARM_S, 1), X, X],
    E: [X, X, rot(CW, ARM_N, 1), X, X, X, rot(CW, ARM_N, 0), X, X, X, rot(ACW, ARM_S, 0), X, X, X, rot(ACW, ARM_S, 1), X],
}
POS_CW = [(0, -1), (1, -2), (0, 0), (1, 0), (-1, 0), (-1, 1), (-1, -1), (-2, -1)]
POS_ACW = [(-1, -1), (-1, -2), (0, -1), (1, -1), (0, 0), (0, 1), (-1, 0), (-2, 0)]

def karte(layout='LAYOUT_FORTREE_CITY_GYM'):
    l = [l for l in json.load(open(ROOT + '/data/layouts/layouts.json'))['layouts'] if l.get('id') == layout][0]
    w, h = l['width'], l['height']
    v = struct.unpack(f'<{w*h}H', open(ROOT + '/' + l['blockdata_filepath'], 'rb').read())
    return w, h, [[v[y * w + x] >> 10 & 3 for x in range(w)] for y in range(h)]
W_, H_, KOLL = karte()
def koll(x, y): return KOLL[y][x] if 0 <= x < W_ and 0 <= y < H_ else 1

def kann_drehen(i, ori, richtung):
    gx, gy, form, _ = TUEREN[i]; pos = POS_ACW if richtung == ACW else POS_CW
    for arm in range(4):
        for j in range(2):
            if ARME[form][2 * arm + j]:
                dx, dy = pos[2 * ((ori + arm) % 4) + j]
                if koll(gx + dx, gy + dy) == 1: return False
    return True
def hat_arm(i, ori, info):
    arm, lang = info // 2 & 7, info & 1
    return ARME[TUEREN[i][2]][((arm - ori + 4) % 4) * 2 + lang]
def tuer(richtung, x, y, oris):
    """Wie CheckForRotatingGatePuzzleCollision: (gesperrt, neue Ausrichtungen)"""
    for i, (gx, gy, _, _) in enumerate(TUEREN):
        if gx - 2 <= x <= gx + 1 and gy - 2 <= y <= gy + 1:
            info = INFO[richtung][(y - gy + 2) * 4 + (x - gx + 2)]
            if info != X:
                r, a = info >> 4, info & 0xF
                if hat_arm(i, oris[i], a):
                    if kann_drehen(i, oris[i], r):
                        o = list(oris); o[i] = (o[i] - 1) % 4 if r == ACW else (o[i] + 1) % 4
                        return False, tuple(o)
                    return True, oris
    return False, oris
def schritt(x, y, oris, richtung, figuren=()):
    dx, dy = DXY[richtung]; nx, ny = x + dx, y + dy
    if koll(nx, ny) or (nx, ny) in figuren: return None
    gesperrt, o = tuer(richtung, nx, ny, oris)
    return None if gesperrt else (nx, ny, o)
def start_oris(): return tuple(t[3] for t in TUEREN)
def loese(start, ziel, oris=None, figuren=(), neben=False):
    """Kuerzester Weg als Liste von Richtungen; neben=True: bis auf ein Feld neben das Ziel."""
    oris = oris or start_oris(); s = (start[0], start[1], oris); prev = {s: None}; q = deque([s])
    def fertig(c): return (abs(c[0] - ziel[0]) + abs(c[1] - ziel[1]) == 1) if neben else (c[0], c[1]) == tuple(ziel)
    while q:
        c = q.popleft()
        if fertig(c):
            weg = []
            while prev[c]: c, r = prev[c]; weg.append(r)
            return weg[::-1]
        for r in (N, S, W, E):
            n = schritt(c[0], c[1], c[2], r, figuren)
            if n and n not in prev: prev[n] = (c, r); q.append(n)
    return None
def erreichbar(start, oris=None, figuren=()):
    oris = oris or start_oris(); s = (start[0], start[1], oris); seen = {s}; q = deque([s])
    while q:
        c = q.popleft()
        for r in (N, S, W, E):
            n = schritt(c[0], c[1], c[2], r, figuren)
            if n and n not in seen: seen.add(n); q.append(n)
    return {(c[0], c[1]) for c in seen}

if __name__ == '__main__':
    import sys
    ziel = tuple(map(int, sys.argv[1:3])) if len(sys.argv) > 2 else (15, 3)
    weg = loese((15, 23), ziel)
    print(len(weg) if weg else None, ''.join(weg or []))
    r = erreichbar((15, 23))
    for y in range(H_):
        print('%2d ' % y + ''.join('o' if (x, y) in r else ('#' if KOLL[y][x] else '.') for x in range(W_)))
