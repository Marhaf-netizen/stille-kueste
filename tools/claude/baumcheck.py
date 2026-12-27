# v2.4.2: Prueft die Baumraender der eigenen Karten (Baum oben/unten paarweise).
# usage: baumcheck.py ROOT [LAYOUT_ID ...]   (ohne IDs: alle eigenen Aussenkarten)
# Fehlerarten:
#   STAMM   Baumfuss ohne Krone darueber (nur der untere Teil eines Baums)
#   KRONE   Krone ohne Fuss darunter (nur der obere Teil eines Baums)
#   KANTE   Waldstueck oben ohne Kronenspitze (abgeschnittene Krone, General: 0x0C6 statt 0x00E)
#   HALB    halber Baum (zweibreite Baeume aus Fallarbor/Salzhoeft ohne Partner)
# Am Kartenrand (Zeile 0 bzw. letzte Zeile) setzt sich der Wald im Rand fort; das ist kein Fehler.
import sys, json, struct
root = sys.argv[1]
EIGENE = ['GRAUWASSER_STRAND', 'GRAUWASSER', 'KLIPPENPFAD', 'DEICHWEG', 'ANKERBRUECK', 'FENNHUSEN',
          'IRRLICHTMOOR', 'SALZHOEFT', 'WINDHEIDE', 'FUNKHOEHE', 'SEEWEG', 'WATTENHAVEN', 'WATTENHAVEN_EBBE', 'WANDERDUENEN']
# Familie: (Kronen, Waldmitte, Fuesse, zweibreit: links->rechts)
GENERAL = ({0x00E, 0x00F}, {0x0C6, 0x0C7}, {0x016, 0x017}, None)
DEWFORD = ({0x219, 0x238, 0x239, 0x240, 0x241, 0x242, 0x246, 0x247, 0x2D6}, {0x243, 0x2CF}, {0x23A, 0x244, 0x245, 0x2CE, 0x2DE}, None)
FALLARBOR = ({0x206, 0x207}, {0x26B, 0x26C}, {0x20E, 0x20F}, {0x206: 0x207, 0x26B: 0x26C, 0x20E: 0x20F})
FAMILIEN = {'gTileset_Dewford': [GENERAL, DEWFORD], 'gTileset_Fennhusen': [GENERAL, FALLARBOR],
            'gTileset_Salzhoeft': [GENERAL, FALLARBOR]}

# Bewusst so gelassen (wie in Faustauhaven): Kronen hinter einem Hausdach
AUSNAHMEN = {'GRAUWASSER': {(9, 4), (10, 4)}}

def pruefe(lid):
    L = [l for l in json.load(open(root + '/data/layouts/layouts.json'))['layouts'] if l.get('id') == 'LAYOUT_' + lid][0]
    W, H = L['width'], L['height']
    b = open(root + '/' + L['blockdata_filepath'], 'rb').read()
    v = [[struct.unpack_from('<H', b, (y * W + x) * 2)[0] & 0x3FF for x in range(W)] for y in range(H)]
    fam = FAMILIEN.get(L['secondary_tileset'], [GENERAL])
    fehler = []
    for KR, MI, FU, ZW in fam:
        alle = KR | MI | FU
        for y in range(H):
            for x in range(W):
                m = v[y][x]
                if m not in alle: continue
                o = v[y - 1][x] if y > 0 else None
                u = v[y + 1][x] if y < H - 1 else None
                if m in FU and o is not None and o not in KR | MI: fehler.append(('STAMM', x, y))
                if m in KR | MI and u is not None and u not in MI | FU: fehler.append(('KRONE', x, y))
                if m in MI and o is not None and o not in KR | MI: fehler.append(('KANTE', x, y))
                if ZW:
                    if m in ZW and (x + 1 >= W or v[y][x + 1] != ZW[m]) and x + 1 < W: fehler.append(('HALB', x, y))
                    rechts = {r: l for l, r in ZW.items()}
                    if m in rechts and x > 0 and v[y][x - 1] != rechts[m]: fehler.append(('HALB', x, y))
    return [f for f in fehler if (f[1], f[2]) not in AUSNAHMEN.get(lid, ())]

ids = sys.argv[2:] or EIGENE
summe = 0
for lid in ids:
    f = pruefe(lid)
    summe += len(f)
    print('%-18s %3d Fehler %s' % (lid, len(f), ' '.join('%s(%d,%d)' % e for e in f[:40])))
print('gesamt', summe)
