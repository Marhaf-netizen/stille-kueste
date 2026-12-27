# v2.4.2: Baumraender am GRAUWASSER-STRAND und in GRAUWASSER (Dewford-Metatiles), siehe Bibel v2.4.2.
# Die beiden Karten haben keinen eigenen Generator; das Skript setzt nur die Felder unten neu
# und laesst alles andere in map.bin unveraendert. Mehrfach ausfuehren ist harmlos.
# Baeume (Dewford): Krone auf Sand 0x239, Krone am Wasser 0x246, Waldmitte 0x243, Fuss 0x23A / 0x244.
# usage: gen_strand_baeume.py ROOT
import sys, struct
root = sys.argv[1]
KRONE, KRONE_WASSER, MITTE, FUSS, FUSS2, FELS, SAND = 0x239, 0x246, 0x243, 0x23A, 0x244, 0x0E2, 0x124

def lade(n):
    b = open(root + '/data/layouts/%s/map.bin' % n, 'rb').read()
    return list(struct.unpack('<%dH' % (len(b) // 2), b))
def sichere(n, v):
    open(root + '/data/layouts/%s/map.bin' % n, 'wb').write(struct.pack('<%dH' % len(v), *v))

def baeume(v, W, zeilen, y0=0, oben_wald=True, oben_wasser=False):
    """zeilen: ASCII ab Zeile y0. T Baum, . Sand, R Fels, ' ' unveraendert lassen."""
    T = lambda x, y: 0 <= y - y0 < len(zeilen) and zeilen[y - y0][x] == 'T'
    for dy, z in enumerate(zeilen):
        y = y0 + dy
        for x, k in enumerate(z):
            if k == ' ': continue
            if k == '.': m, c = SAND, 0
            elif k == 'R': m, c = FELS, 1
            else:
                if dy == 0 and y > 0: oben = v[(y - 1) * W + x] & 0x3FF in (MITTE, KRONE, KRONE_WASSER)
                else: oben = T(x, y - 1) or (y == 0 and oben_wald)
                unten = T(x, y + 1)
                if not unten: m = FUSS if x % 3 else FUSS2
                elif oben: m = MITTE
                else: m = KRONE_WASSER if (y == 0 and oben_wasser) else KRONE
                c = 1
            v[y * W + x] = m | c << 10 | (v[y * W + x] & 0xF000)

# ---------------------------------------------------------------- Strand (20 x 20)
# Vorher: geschlossene Wand in Zeile 0-3, Zeile 3 abwechselnd Fuss und Krone (Kronen ohne Stamm).
# Jetzt: versetzte Gruppen, zwei Nischen mit Felsen, ein einzelner Baum im Sand (8, 7-8). Rand oben ist Meer.
# Spalte 18 bleibt ab Zeile 4 frei (MARINs Ausloeser), Spalte 19 endet wie GRAUWASSER x 0 in Zeile 5.
W = 20
v = lade('GrauwasserStrand')
STRAND = [
    'TTTTTTTTTTTTTTTTTTTT',   # 0
    'TTTTTTTTTTTTTTTTTTTT',   # 1
    'TTTTTT..TTTTTTT.TTTT',   # 2
    'TTTTT...RTTTTT.R.TTT',   # 3
    '      ...TT.T......T',   # 4  (x 0-4 Meer, x 5 Uferkante bleiben)
    '                   T',   # 5
    '                    ',   # 6
    '        T           ',   # 7  einzelner Baum im Sand
    '        T           ',   # 8
]
STRAND = [z.ljust(W) for z in STRAND]
baeume(v, W, STRAND, oben_wald=True, oben_wasser=True)
# Zeile 0 hat das Meer ueber sich (Rand 0x170): Kronen statt Waldmitte
for x in range(W):
    if v[x] & 0x3FF == MITTE: v[x] = (v[x] & ~0x3FF) | KRONE_WASSER
# Baumgruppe rechts unten (x 19, y 14-19): oberste Krone auf Sand statt Waldmitte
v[14 * W + 19] = KRONE | 1 << 10 | (v[14 * W + 19] & 0xF000)
sichere('GrauwasserStrand', v)

# ---------------------------------------------------------------- Grauwasser (20 x 20)
# Wald oben links (x 1-5) endete in Zeile 3 mit Kronen ohne Stamm; jetzt versetzt.
# Die beiden losen Kronen (10-11, 17) werden zu zwei ganzen Baeumen (Krone 17, Fuss 18).
v = lade('Grauwasser')
GW = [
    ' TTTTT',   # 2
    ' TTT..',   # 3
    '   T..',   # 4
]
baeume(v, W, [z.ljust(W) for z in GW], y0=2)
for x in (10, 11):
    v[17 * W + x] = KRONE | 1 << 10 | (v[17 * W + x] & 0xF000)
    v[18 * W + x] = (FUSS if x % 2 else FUSS2) | 1 << 10 | (v[18 * W + x] & 0xF000)
sichere('Grauwasser', v)
print('Strand und Grauwasser: Baumraender gesetzt')
