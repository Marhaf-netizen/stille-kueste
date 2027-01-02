# v2.5.17: BLÜTENPFAD und FEENWALD (freiwillig, östlich von FENNHUSEN hinter Gestrüpp).
# Erzeugt das Tileset gTileset_Feenwald (data/tilesets/secondary/feenwald = Kopie von Fennhusen,
# gleiche Metatile-Nummern, damit der Kartenübergang zu FENNHUSEN stimmt) und die Layouts
# data/layouts/Bluetenpfad und data/layouts/Feenwald.
#  - Palette 12 = rosa Fassung von Rustboro-Palette 12: Die großen Bäume aus General (0x1D4 ..., wie im
#    UHLENWALD) nutzen Palette 12 des Secondary und werden damit rosa. Die Moorkapelle aus Fennhusen
#    (auch Palette 12) kommt hier nicht vor.
#  - Palette 10 und 11 = General-Palette 2 mit rosa bzw. lila Blüten; angehängte Metatiles ab
#    ALT_M: Blumen 0x004 in diesen Paletten (gleiche Kacheln 508-511, blühen also mit).
# Die Karten sind aus Blöcken zu 2x2 Feldern gebaut: T = rosa Baum, . = Wiese, , = hohes Gras.
# Blumen (rot/rosa/lila) verteilt das Skript zufällig (fester Seed) auf der Wiese.
# BLÜTENPFAD x 0-7: nur General-Metatiles (Bäume einbreit), weil FENNHUSEN diesen Teil mit seinem
# eigenen Tileset zeichnet (Palette 12 ist dort die Moorkapelle).
# usage: gen_feenwald.py ROOT [VORSCHAU_DIR]
import sys, struct, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baeume
root = sys.argv[1]
QUELLE = root + '/data/tilesets/secondary/fennhusen'
ZIEL = root + '/data/tilesets/secondary/feenwald'
GEN = root + '/data/tilesets/primary/general'

# ---------------------------------------------------------------- Tileset
os.makedirs(ZIEL + '/palettes', exist_ok=True)
for i in range(16): shutil.copy(QUELLE + '/palettes/%02d.pal' % i, ZIEL + '/palettes/%02d.pal' % i)
shutil.copy(QUELLE + '/tiles.png', ZIEL + '/tiles.png')
def lies_pal(p): return [tuple(map(int, l.split())) for l in open(p).read().split('\n')[3:19]]
def schreib_pal(p, farben):
    open(p, 'w').write('JASC-PAL\r\n0100\r\n16\r\n' + ''.join('%d %d %d\r\n' % tuple(c) for c in farben))
def hell(c): return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]
def verlauf(t, a, b): return tuple(int(a[k] + t * (b[k] - a[k])) for k in range(3))
# Palette 12: rosa Bäume (Grüntöne 2-10 nach Helligkeit auf Rosa; 1 und 15 = Gras, 11-14 Stamm bleiben)
R12 = lies_pal(root + '/data/tilesets/secondary/rustboro/palettes/12.pal')
P12 = list(R12)
gruen = [2, 3, 4, 5, 6, 7, 8, 9, 10]          # 1 und 15 sind das Gras um den Stamm: bleiben grün
hs = [hell(R12[i]) for i in gruen]; lo, hi = min(hs), max(hs)
for i in gruen:
    t = (hell(R12[i]) - lo) / (hi - lo)
    P12[i] = verlauf(t ** 0.7, (150, 52, 112), (255, 214, 234))
schreib_pal(ZIEL + '/palettes/12.pal', P12)
# Palette 10/11: Blüten (Index 9 Blüte, 10 Blüte dunkel, 11 Blüte hell) rosa bzw. lila
P2 = lies_pal(GEN + '/palettes/02.pal')
P10 = list(P2); P10[9], P10[10], P10[11] = (246, 120, 186), (200, 70, 140), (255, 214, 236)
P11 = list(P2); P11[9], P11[10], P11[11] = (160, 120, 240), (110, 80, 200), (222, 208, 255)
schreib_pal(ZIEL + '/palettes/10.pal', P10)
schreib_pal(ZIEL + '/palettes/11.pal', P11)

ALT_MT = open(QUELLE + '/metatiles.bin', 'rb').read()
ALT_AT = open(QUELLE + '/metatile_attributes.bin', 'rb').read()
ALT_M = len(ALT_MT) // 16
GMT = open(GEN + '/metatiles.bin', 'rb').read(); GAT = open(GEN + '/metatile_attributes.bin', 'rb').read()
def gmeta(m): return list(struct.unpack_from('<8H', GMT, 16 * m)), struct.unpack_from('<H', GAT, 2 * m)[0]
MT_NEU, AT_NEU = [], []
def neues_meta(eintraege, attr):
    MT_NEU.append(eintraege); AT_NEU.append(attr); return 0x200 + ALT_M + len(MT_NEU) - 1
def blume(pal):
    e, a = gmeta(0x004)
    e = e[:4] + [(x & 0x0FFF) | pal << 12 for x in e[4:]]
    return neues_meta(e, a)
BLUME = {'f': 0x004, 'p': blume(10), 'v': blume(11)}
# 02.01.2027: Blumentor am Weg in den NEBELGANG (tools/claude/tor.py): Girlande über den Warp-Feldern
# (MB_EAST_ARROW_WARP), Pfosten darüber/darunter, Holzschild. Die Kacheln werden an tiles.png angehängt.
import tor
from PIL import Image
_im = Image.open(ZIEL + '/tiles.png'); _alt = _im.width // 8 * (_im.height // 8)
_neu = []; _nr = {}
def _kachel(t):
    if not any(t): return 0
    if t in _nr: return _nr[t]
    i = 512 + _alt + len(_neu); _neu.append(t); _nr[t] = i; return i
def _mit_oben(bild, unten, attr):
    oben = []
    for ky in (0, 8):
        for kx in (0, 8):
            k = _kachel(tuple(bild[ky + y][kx + x] for y in range(8) for x in range(8)))
            oben.append(k | 10 << 12 if k else 0)
    return neues_meta(unten + oben, attr)
_TB = tor.bilder(); _GRAS = gmeta(0x001)[0][:4]
PFEIL_O = [_mit_oben(_TB['girlande_oben'], gmeta(0x119)[0][:4], 98), _mit_oben(_TB['girlande_unten'], gmeta(0x129)[0][:4], 98)]
PFOSTEN = [_mit_oben(_TB['pfosten_oben'], _GRAS, 0x1000), _mit_oben(_TB['pfosten_unten'], _GRAS, 0x1000)]
TORSCHILD = _mit_oben(tor.schild(False), _GRAS, 0x1000)
_h = _im.height + (len(_neu) + 15) // 16 * 8
_t = Image.new('P', (128, _h)); _t.putpalette(_im.getpalette()); _t.paste(_im, (0, 0))
for _i, _d in enumerate(_neu):
    _s = Image.new('P', (8, 8)); _s.putdata(_d); _t.paste(_s, ((_alt + _i) % 16 * 8, (_alt + _i) // 16 * 8))
_t.save(ZIEL + '/tiles.png', bits=4)
open(ZIEL + '/metatiles.bin', 'wb').write(ALT_MT + b''.join(struct.pack('<8H', *m) for m in MT_NEU))
open(ZIEL + '/metatile_attributes.bin', 'wb').write(ALT_AT + b''.join(struct.pack('<H', a) for a in AT_NEU))

# ---------------------------------------------------------------- Kartenbau (Blöcke)
def baue(bloecke, felder, stempel=None, general_bis=0, name='', rate=0.0, seed=1, general_ab=10 ** 6):
    BH, BW = len(bloecke), len(bloecke[0])
    assert all(len(r) == BW for r in bloecke), (name, [len(r) for r in bloecke])
    W, H = 2 * BW, 2 * BH
    def blk(bx, by):
        if bx < 0 or by < 0 or bx >= BW or by >= BH: return 'T'
        return bloecke[by][bx]
    baum = lambda bx, by: blk(bx, by) == 'T'
    M = {}
    for by in range(BH):
        for bx in range(BW):
            x, y = 2 * bx, 2 * by; k = blk(bx, by)
            gen = x < general_bis or x >= general_ab
            if k == '=':                                     # Waldweg (General-Sandweg)
                for dx in (0, 1): M[x + dx, y] = 0x119; M[x + dx, y + 1] = 0x129
                continue
            if k == 'T' and gen:                # einbreite General-Bäume am Übergang
                for dx in (0, 1):
                    for dy in (0, 1):
                        xx, yy = x + dx, y + dy
                        ob = yy == 0 or blk(bx, (yy - 1) // 2) == 'T'
                        un = yy == H - 1 or blk(bx, (yy + 1) // 2) == 'T'
                        M[xx, yy] = baeume.general(xx, yy, ob, un) | 1 << 10
                continue
            if k == 'T':
                fo, fu, fl, fr = not baum(bx, by - 1), not baum(bx, by + 1), not baum(bx - 1, by), not baum(bx + 1, by)
                M[x, y] = 0x1D6 if fo and fl else 0x1D4
                M[x + 1, y] = 0x1D7 if fo and fr else 0x1D5
                if fu:
                    M[x, y + 1] = 0x1E6 if fl else 0x1E4; M[x + 1, y + 1] = 0x1E7 if fr else 0x1E5
                else:
                    M[x, y + 1], M[x + 1, y + 1] = 0x1DC, 0x1DD
                for dx in (0, 1):
                    for dy in (0, 1): M[x + dx, y + dy] |= 1 << 10
            elif k in 'WRP':
                for dx in (0, 1):
                    for dy in (0, 1): M[x + dx, y + dy] = 0x001     # füllt der Stempel
            else:
                g = 0x00D if k == ',' else 0x001
                for dx in (0, 1):
                    for dy in (0, 1): M[x + dx, y + dy] = g
                if baum(bx, by + 1) and not gen:
                    M[x, y + 1] = 0x1C6 if k == ',' else 0x1CE
                    M[x + 1, y + 1] = 0x1C7 if k == ',' else 0x1CF
    if stempel: stempel(M)
    import random
    rnd = random.Random(seed)
    for y in range(H):                                   # Blumen verstreut auf der Wiese
        for x in range(W):
            r = rnd.random(); art = 'fpv'[rnd.randrange(3)]
            if (x, y) in felder or M[x, y] != 0x001 or r >= rate: continue
            felder[x, y] = 'f' if x < general_bis or x >= general_ab else art
    for (x, y), k in felder.items():
        assert not M[x, y] & 0xC00, (name, 'Feld auf Baum', x, y)
        assert M[x, y] & 0x3FF in (0x001, 0x00D), (name, 'Feld nicht auf Wiese', x, y, hex(M[x, y]))
        M[x, y] = BLUME[k]
        assert not ((x < general_bis or x >= general_ab) and k != 'f'), (name, 'Sonderblume am Übergang', x, y)
    return W, H, M

def schreibe(name, W, H, M, border):
    d = root + '/data/layouts/' + name; os.makedirs(d, exist_ok=True)
    open(d + '/map.bin', 'wb').write(b''.join(struct.pack('<H', M[x, y] | 3 << 12) for y in range(H) for x in range(W)))
    open(d + '/border.bin', 'wb').write(struct.pack('<4H', *border))
    print(name, W, 'x', H)

def blumen(liste, art):
    return {p: art for p in liste}

# ---------------------------------------------------------------- BLÜTENPFAD (60 x 24)
# Links (x 0-1, y 8-9) mit FENNHUSEN verbunden (FENNHUSEN-Zeile = Zeile hier + 8),
# rechts (x 58-59, y 14-15) mit dem FEENWALD (Versatz siehe map.json).
BLUETEN = '''
TTTTTTTTTTTTTTTTTTTTTTTTTTTTTT
TTTTTTTTT....TTTTTTTTT,,,TTTTT
TTTTT.....,,,..TTTTT.,,,,.TTTT
TTTT..TT..,,,,...TT....,,.TTTT
......TT...,,...........TTTTTT
TTTT......TTT.....,,,TT...TTTT
TTTTTT,,..TTTT...,,,,TT...TTT.
TTTTTT,,,....TT.......TT..====
TTTTTTT,,,........TT.....,.,,.
TTTTTTTTT....TT,,,,....TTTTTTT
TTTTTTTTTTTTTTTT,,TTTTTTTTTTTT
TTTTTTTTTTTTTTTTTTTTTTTTTTTTTT
'''.strip('\n').split('\n')
FB = {}
W1, H1, M1 = baue(BLUETEN, FB, general_bis=8, name='Bluetenpfad', rate=0.14, seed=5)   # rechts Waldweg in den NEBELGANG (Warp, 02.01.2027)
for y in range(H1):                                      # Übergang: nur General-Metatiles
    for x in range(8): assert M1[x, y] & 0x3FF < 0x200, ('Bluetenpfad Rand', x, y)
M1[59, 14], M1[59, 15] = PFEIL_O
M1[59, 13], M1[59, 16] = PFOSTEN[0] | 1 << 10, PFOSTEN[1] | 1 << 10
M1[58, 13] = TORSCHILD | 1 << 10
schreibe('Bluetenpfad', W1, H1, M1, [0x1D4 | 0x400 | 0x3000, 0x1D5 | 0x400 | 0x3000, 0x1DC | 0x400 | 0x3000, 0x1DD | 0x400 | 0x3000])

# ---------------------------------------------------------------- FEENWALD (40 x 36)
# Links (x 0-1, y 24-25) mit dem BLÜTENPFAD verbunden. Oben der Wasserfall (Stempel WASSERFALL) mit
# dem Teich und dem Platz davor (für MEW im Nachspiel, N8).
FEEN = '''
TTTTTTTTTWWTTTTTTTTT
TTTTTTTTTWWTTTTTTTTT
TTTTTTRRRRRRRRTTTTTT
TTTTTTRRRRRRRRTTTTTT
TTTT...PPPPPP...TTTT
TTT....PPPPPP....TTT
TTT..............TTT
TTTT....T..T....TTTT
TTT,,,........,,,TTT
TT,,,,..TTTT..,,,,TT
TT,,,..TTTTTT...,,TT
TT.....TT..TT.....TT
............,,,...TT
TT..,,,TT..TT,,,..TT
TTT.,,,,....,,,,.TTT
TTTT,,,,TTTT,,,,TTTT
TTTTT..TTTTTT..TTTTT
TTTTTTTTTTTTTTTTTTTT
'''.strip('\n').split('\n')
FF = {}
def wasserfall(M):
    """Fluss von oben (W), Felswand mit Wasserfall (R, 3 breit), Teich mit Ufer (P), wie Route 119."""
    C = 1 << 10
    X = 18                                               # Wasserfall x 18-20
    for y in range(0, 4):                                # Fluss zwischen den Bäumen
        M[18, y] = 0x190 | C; M[19, y] = 0x170 | C; M[20, y] = 0x170 | C; M[21, y] = 0x17A | C
    for x in range(12, 28):                              # Felswand y 4-7
        M[x, 4] = 0x07C | C
        for y in (5, 6, 7): M[x, y] = 0x0A9 | C
    M[X, 4], M[X + 1, 4], M[X + 2, 4] = 0x0BB | C, 0x0B3 | C, 0x0B3 | C
    for y in (5, 6, 7): M[X, y] = M[X + 1, y] = M[X + 2, y] = 0x0B9 | C
    for y in range(8, 11):                               # Teich x 15-24, y 8-10
        for x in range(15, 25): M[x, y] = 0x170 | C
    M[X, 8], M[X + 1, 8], M[X + 2, 8] = 0x02C | C, 0x034 | C, 0x03C | C
    for y in range(8, 11): M[14, y] = 0x17C | C; M[25, y] = 0x17A | C
    for x in range(15, 25): M[x, 11] = 0x173 | C
    M[14, 11] = 0x089 | C; M[25, 11] = 0x074 | C
# Seit 02.01.2027 baut tools/claude/gen_zauberwald.py den FEENWALD (eigenes Tileset gTileset_Zauberwald).
W2 = H2 = M2 = None
print('Metatiles', ALT_M + len(MT_NEU), 'Blumen', {k: hex(v) for k, v in BLUME.items()})
