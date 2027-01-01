# Erzeugt data/layouts/Wattenhaven/{map,border}.bin (Flut) und data/layouts/Wattenhaven_Ebbe/{map,border}.bin
# (Ebbe) fuer v2.5: Hafen am Watt, General + Slateport (Metatile-Nummern wie in gen_ankerbrueck.py).
# Osten: die Stadt auf einem gepflasterten Kai (Center, Laden, TAUCHERHAUS, Fischerhaus, Platz mit der
# GEZEITENUHR). Westen: das WATT (bei Flut Wasser, bei Ebbe Sand mit Prielen; am Kai bleibt eine Rinne).
# Sueden: das Hafenbecken, unten (Versatz 0) mit dem SEEWEG verbunden; x >= 34 Steilkueste und grosse
# Baeume wie am oberen Ende des Seewegs. Anleger (L): Hafen (24-25, 25) und Treppe ins Watt (18, 13-14).
# usage: gen_wattenhaven.py ROOT
import sys, struct, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
root = sys.argv[1]
W, H = 48, 40   # v2.5.1: 8 Spalten rechts dazu (Weg in die WANDERDUENEN, nur General-Metatiles)
# ~ Meer (immer Wasser)  w Watt  q Kai  L Anleger (Kai, begehbar bis ans Wasser)  g Gras  p Pflasterweg  T Wald
KARTE = '''
wwwwwwwwwwwwwwwwwwqTTTTTTTTTTTTTTTTTTTTT
wwwwwwwwwwwwwwwwwwqTTTTTTTTTTTTTTTTTTTTT
wwwwwwwwwwwwwwwwwwqTTTTTTTTTTTTTTTTTTTTT
wwwwwwwwwwwwwwwwwwqgggggggggggggggTTTTTT
wwwwwwwwwwwwwwwwwwqgggggggggggggggTTTTTT
wwwwwwwwwwwwwwwwwwqgggggggggggggggTTTTTT
wwwwwwwwwwwwwwwwwwqgggggggggggggggTTTTTT
wwwwwwwwwwwwwwwwwwqgpppppppppppppgTTTTTT
wwwwwwwwwwwwwwwwwwqgpppppppppppppgTTTTTT
wwwwwwwwwwwwwwwwwwqggggggppggggggggTTTTT
wwwwwwwwwwwwwwwwwwqggggggppggggggggTTTTT
wwwwwwwwwwwwwwwwwwqqqqqggppggggggggTTTTT
wwwwwwwwwwwwwwwwwwqqqqqppppggggggggTTTTT
wwwwwwwwwwwwwwwwwwLqqqqppppggggggggTTTTT
wwwwwwwwwwwwwwwwwwLqqqqggppggggggggTTTTT
wwwwwwwwwwwwwwwwwwqqqqqggppggggggggTTTTT
wwwwwwwwwwwwwwwwwwqggggggppgggpppppTTTTT
wwwwwwwwwwwwwwwwwwqggggggppppppggggTTTTT
wwwwwwwwwwwwwwwwwwqqqqqqqqqqqqqqqqTTTTTT
wwwwwwwwwwwwwwwwwwqqqqqqqqqqqqqqqqTTTTTT
wwwwwwwwwwwwwwwwwwqqqqqqqqqqqqqqqqTTTTTT
wwwwwwwwwwwwwwwwwwqqqqqqqqqqqqqqqqTTTTTT
wwwwwwwwwwwwwwwwwwqqqqqqqqqqqqqqqqTTTTTT
wwwwwwwwwwwwwwww~~qqqqqqqqqqqqqqqqTTTTTT
wwwwwwwwwwwwww~~~~qqqqqqqqqqqqqqqqTTTTTT
wwwwwwwwwww~~~~~~~qqqqqqLLqqqqqqqqTTTTTT
wwwwwww~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
www~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~CCCCCC
'''.strip('\n').split('\n')
assert len(KARTE) == H and all(len(r) == 40 for r in KARTE), [(i, len(r)) for i, r in enumerate(KARTE) if len(r) != 40]
G = [list(r + ('T' if y < 26 else 'C') * (W - 40)) for y, r in enumerate(KARTE)]
# v2.5.1: Weg nach Osten in die WANDERDUENEN (Zeilen 16-17): Pflaster bis x 34, ab x 35 Sandweg aus General
# (s, bis an den Rand; die WANDERDUENEN sind rechts mit Versatz 0 angeschlossen). Lichtung (38-39, 14-15) fuer MAIK.
for x in range(31, 35): G[17][x] = 'p'
# v2.5.19: SCHULE von HERRN ZINTL oben rechts (Haus 35-38, 3-6, Tuer (36,6)) auf einer Lichtung im Wald;
# der Pflasterweg der Zeilen 7-8 geht bis x 38 weiter.
for y in range(3, 9):
    for x in range(34, 40): G[y][x] = 'g'
for y in (7, 8):
    for x in range(33, 39): G[y][x] = 'p'
for x in (33, 34): G[16][x] = 'p'
for y in (16, 17):
    for x in range(35, W): G[y][x] = 's'
for y in (14, 15):
    for x in (38, 39): G[y][x] = 'g'
# Priele im Watt (bleiben bei Ebbe Wasser): ein Priel vom Hafenbecken nach Norden und ein Tuempel
for y in range(14, 27):
    x0 = 8 if y > 20 else 9 if y > 17 else 10
    G[y][x0] = G[y][x0 + 1] = '~'
for y in (6, 7):
    for x in (4, 5, 6): G[y][x] = '~'
CENTER, LADEN, TAUCHER, FISCHER = (20, 3), (25, 3), (30, 3), (29, 13)
SCHULE = (35, 3)    # v2.5.19: Schule von HERRN ZINTL, Tuer (36,6)
PFLEGE = (27, 20)   # v2.5.14: KNUDSENs "Pflegestation fuer Meeres-POKeMON" am Hafen, Tuer (28,23)

def at(x, y): return G[min(max(y, 0), H - 1)][min(max(x, 0), W - 1)]
WASSER = '~wC'
M = {}                                                  # (x,y) -> [Metatile, Kollision, Ebene]
def put(x, y, m, c=1, z=3): M[x, y] = [m, c, z]
for y in range(H):
    for x in range(W):
        k = G[y][x]; n, s, w, e = at(x, y - 1), at(x, y + 1), at(x - 1, y), at(x + 1, y)
        if k in '~w':
            Land = lambda c: c not in WASSER
            m = 0x188 if Land(n) and Land(w) else 0x18A if Land(n) and Land(e) else 0x189 if Land(n) else 0x190 if Land(w) \
                else 0x192 if Land(e) else 0x198 if Land(at(x - 1, y - 1)) else 0x19A if Land(at(x + 1, y - 1)) else 0x170
            M[x, y] = [m, 0, 1]
        elif k == 'C':                                  # Steilkueste und grosse Baeume wie im SEEWEG
            if x == 34: M[x, y] = [0x17A, 1, 0]
            else:
                links = (x - 35) % 2 == 0
                M[x, y] = [(0x1D4 if links else 0x1D5) if y % 2 == 0 else (0x1DC if links else 0x1DD), 1, 0]
        elif k == 'g': M[x, y] = [0x001, 0, 3]
        elif k == 'T':
            baum = lambda xx, yy: at(xx, yy) == 'T' or (yy < 0 and xx >= 19)
            M[x, y] = [baeume.general(x, y, baum(x, y - 1), baum(x, y + 1)), 1, 3]
        elif k == 's':                                  # Sandweg aus General (0x118-0x12A), am rechten Rand offen
            f = lambda xx, yy: at(xx, yy) not in 'sp' and xx < W
            N, S = f(x, y - 1), f(x, y + 1)
            M[x, y] = [0x119 if N else 0x129 if S else 0x121, 0, 3]
        elif k == 'p':
            f = lambda c: c in 'gT'
            N, S, L, R = f(n), f(s), f(w), f(e)
            m = 0x208 if N and L else 0x20A if N and R else 0x209 if N else 0x218 if S and L else 0x21A if S and R else 0x219 if S \
                else 0x210 if L else 0x212 if R else 0x232 if f(at(x - 1, y + 1)) else 0x233 if f(at(x + 1, y + 1)) \
                else 0x23A if f(at(x - 1, y - 1)) else 0x23B if f(at(x + 1, y - 1)) else 0x211
            M[x, y] = [m, 0, 3]
        elif k in 'qL':
            N, S, L, R = n in WASSER, s in WASSER, w in WASSER, e in WASSER
            gN, gS, gL, gR = (c in 'gT' for c in (n, s, w, e))
            m, c = 0x202, 1
            if k == 'L': m, c = 0x202, 0                # Anleger: Kai bis ans Wasser, begehbar
            elif N: m = 0x255 if L else 0x24D if R else 0x245
            elif S: m = 0x2FE if L else 0x2FF if R else 0x25D
            elif L: m = 0x234
            elif R: m = 0x23C
            else:
                c = 0
                if gN: m = 0x33B if gL else 0x33D if gR else 0x33C
                elif gS: m = 0x34B if gL else 0x34D if gR else 0x34C
                elif gL: m = 0x343
                elif gR: m = 0x345
            M[x, y] = [m, c, 3]

# ---------------------------------------------------------------- Gebaeude und Kleinteile
def stamp(x, y, rows, free=()):
    for j, r in enumerate(rows):
        for i, m in enumerate(r):
            if m is not None: put(x + i, y + j, m, 0 if m in free else 1, 0)
r4 = lambda a: list(range(a, a + 4))
HAUS = [[0x2C0, 0x2C1, 0x2C1, 0x2C2], [0x2C8, 0x2C9, 0x2C9, 0x2CA], [0x2D0, 0x2D4, 0x2D1, 0x2D2], [0x020, 0x2DC, 0x013, 0x022]]
stamp(*CENTER, [r4(0x048), r4(0x050), r4(0x058), r4(0x060)], {0x061})                                   # Pokemon-Center
stamp(*LADEN, [[0x028, 0x029, 0x029, 0x02B], r4(0x030), r4(0x038), [0x060, 0x041, 0x042, 0x043]], {0x041})  # Laden
stamp(*TAUCHER, HAUS, {0x2DC})                                                                         # Taucherhaus
stamp(*FISCHER, HAUS, {0x2DC})                                                                         # Fischerhaus
stamp(*PFLEGE, HAUS, {0x2DC})                                                                          # Pflegestation (v2.5.14)
stamp(*SCHULE, HAUS, {0x2DC})                                                                          # Schule (v2.5.19)
for x, y in ((24, 6), (33, 9), (21, 18), (28, 16), (34, 6)): put(x, y, 0x003)                                   # Schilder
for x, y in ((19, 10), (20, 10), (21, 10), (19, 16), (20, 16), (33, 14), (33, 15), (27, 10), (28, 10)): put(x, y, 0x004, 0)  # Blumen (v2.5.13.1: (32,15) lag im Fischerhaus, jetzt (33,14))
for x, y, m in ((32, 19, 0x33E), (33, 19, 0x33F), (33, 20, 0x20C), (19, 23, 0x33F), (20, 23, 0x33E), (19, 22, 0x20C)):
    put(x, y, m)                                                                                       # Kisten
for x, y in ((22, 24), (31, 24), (19, 20)): put(x, y, 0x32D)                                          # Poller ((27,24) seit v2.5.14 weg: vor der Pflegestation)
def schiff(x, y): stamp(x, y, [[0x338, 0x339, 0x33A], [0x340, 0x341, 0x342], [0x348, 0x349, 0x34A]])
schiff(29, 27); schiff(14, 28)
for i, j in ((2, 31), (13, 34), (30, 33), (6, 37)):                                                             # Felsen im Hafen
    put(i, j, 0x150, 1, 1); put(i + 1, j, 0x151, 1, 1); put(i, j + 1, 0x158, 1, 1); put(i + 1, j + 1, 0x159, 1, 1)

FLUT = {k: list(v) for k, v in M.items()}

# ---------------------------------------------------------------- Ebbe: das Watt faellt trocken
# Sand bleibt weg von den Kaimauern (eine Rinne Wasser), ausser vor der Treppe (L).
def sand(x, y):
    if not (0 <= x < W and 0 <= y < H): return sand(min(max(x, 0), W - 1), min(max(y, 0), H - 1))
    if G[y][x] != 'w': return False
    rinne = any(at(x + a, y + b) == 'q' for a, b in ((1, 0), (0, -1), (0, 1), (1, -1), (1, 1)))
    vor_treppe = any(at(x + 1, y + b) == 'L' for b in (-1, 0, 1)) and at(x + 1, y) == 'L'
    return not rinne or vor_treppe
E = {k: list(v) for k, v in M.items()}
for y in range(H):
    for x in range(W):
        if sand(x, y):
            E[x, y] = [0x11C if not sand(x, y - 1) and G[max(y - 1, 0)][x] != 'q' else 0x124, 0, 3]
        elif G[y][x] in '~w' and FLUT[x, y][0] in (0x170, 0x188, 0x189, 0x18A, 0x190, 0x192, 0x198, 0x19A):
            n, s, w, e = sand(x, y - 1), sand(x, y + 1), sand(x - 1, y), sand(x + 1, y)
            nw, ne = sand(x - 1, y - 1), sand(x + 1, y - 1)
            if not (n or w or e or nw or ne): continue
            m = 0x146 if n and w else 0x145 if n and e else 0x12C if n else (0x125 if nw else 0x11D) if w \
                else (0x123 if ne else 0x11B) if e else 0x12D if nw else 0x12B
            E[x, y] = [m, 0, 1]
for x, y in ((3, 3), (14, 9), (6, 17), (13, 19), (2, 13)):                                         # Steine im Schlick
    assert sand(x, y); E[x, y] = [0x12E, 1, 3]

# ---------------------------------------------------------------- Dateien schreiben
assert all(M[x, y][0] < 0x200 for y in range(H - 8, H) for x in range(W)), 'Kartenuebergang unten nur General'
assert all(M[x, y][0] < 0x200 for y in range(H) for x in range(W - 8, W)), 'Kartenuebergang rechts nur General'
def schreibe(name, K):
    d = root + '/data/layouts/' + name; os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', K[x, y][0] | K[x, y][1] << 10 | K[x, y][2] << 12) for y in range(H) for x in range(W)))
    open(d + '/border.bin', 'wb').write(struct.pack('<4H', *[0x170 | 0x1000] * 4))
schreibe('Wattenhaven', FLUT); schreibe('Wattenhaven_Ebbe', E)
tuer = lambda p, dx, dy: (p[0] + dx, p[1] + dy)
print('Wattenhaven', W, 'x', H, '| Center-Tuer', tuer(CENTER, 1, 3), 'Laden-Tuer', tuer(LADEN, 1, 3),
      'Taucherhaus-Tuer', tuer(TAUCHER, 1, 3), 'Fischerhaus-Tuer', tuer(FISCHER, 1, 3), 'Pflegestation-Tuer', tuer(PFLEGE, 1, 3))
print('Sandfelder bei Ebbe:', sum(1 for y in range(H) for x in range(W) if sand(x, y)))
