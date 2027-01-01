# v2.3.11: Regionskarte und Fliegen ohne Fenster pruefen (mit Schrift in den Bildern).
# A: Wandkarte im Center der Funkhoehe: Cursor auf jedes gebaute Feld (richtiges MAPSEC, Name im Bild),
#    ein geplanter Ort hat kein MAPSEC, B schliesst die Karte.
# B (Test-ROM aus regionskarte_testrom.sh, FLY=/tmp/v2311t.gba, FLY_ELF=...): die Wandkarte gibt
#    Orden 6 und FLIEGEN; danach von der Funkhoehe zu jedem Center fliegen (Flugkarte, Ankunft am Heilort).
# Startet aus /tmp/funkhoehe.state (aus durchspielen.py; STATE_ROM/STATE_ELF wie in funkraum_test.py).
# Screenshots: /home/claude/shots/regionskarte/
# usage: regionskarte_test.py ROM [--nur A,B]
import sys, os, re
NUR_RK = sys.argv[sys.argv.index('--nur') + 1].split(',') if '--nur' in sys.argv else ['A', 'B']
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/regionskarte'
sys.argv = sys.argv[:2] + ['--nur', '-']
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/funkraum_test.py').read().split("if 'A' in NUR")[0])
import gba; gba.SHOTS = os.environ['SHOTS'][:-len('/funkraum')] if os.environ['SHOTS'].endswith('/funkraum') else os.environ['SHOTS']
os.makedirs(gba.SHOTS, exist_ok=True)
SAV = '/tmp/regionskarte.sav'

ids = re.findall(r'^\s+(MAPSEC_\w+),', open(ROOT + '/include/constants/region_map_sections.h').read(), re.M)
MS = {n: i for i, n in enumerate(ids)}
VISITED = [0x860 + k for k in (0x11, 0x13, 0x14, 0x17, 0x1A)]
def setflag(f):
    a = g.sb1() + g.flagoff + f // 8
    g.cmd(f'w {a:x} {g.u(a, 1) | 1 << f % 8:x}')
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def rm(): return g.u(g.sym['sRegionMap'], 4)
def cursor(): a = rm(); return g.u(a + 0x54, 2) - 1, g.u(a + 0x56, 2) - 2
def mapsec(): return g.u(rm(), 2)
def zum_feld(c, r):
    for _ in range(60):
        x, y = cursor()
        if (x, y) == (c, r): break
        k = RIGHT if x < c else LEFT if x > c else DOWN if y < r else UP
        g.key(k, 3, 14)
    g.run(30)

ZIELE = [   # Name, Feld, MAPSEC
    ('GRAUWASSER', (10, 14), 'MAPSEC_DEWFORD_TOWN'), ('GRAUWASSER-STRAND', (9, 14), 'MAPSEC_ROUTE_106'),
    ('KLIPPENPFAD', (10, 13), 'MAPSEC_ROUTE_107'), ('NEBELGROTTE', (9, 12), 'MAPSEC_GRANITE_CAVE'),
    ('ANKERBRUECK', (10, 11), 'MAPSEC_SLATEPORT_CITY'), ('DEICHWEG', (12, 11), 'MAPSEC_ROUTE_108'),
    ('DEICHWEG2', (13, 9), 'MAPSEC_ROUTE_108'), ('FENNHUSEN', (13, 8), 'MAPSEC_FALLARBOR_TOWN'),
    ('IRRLICHTMOOR', (15, 8), 'MAPSEC_ROUTE_113'), ('SALZHOEFT', (16, 6), 'MAPSEC_VERDANTURF_TOWN'),
    ('WINDHEIDE', (16, 5), 'MAPSEC_ROUTE_119'), ('FUNKHOEHE', (16, 3), 'MAPSEC_FORTREE_CITY'),
    ('WÜNSCHELWALD', (17, 11), 'MAPSEC_PETALBURG_WOODS'), ('LINDENHAG', (20, 11), 'MAPSEC_ROUTE_120'),   # v2.3.13 / v2.3.14
]
GEPLANT = [('KLOSTER', (22, 3))]   # WATTENHAVEN (v2.5) und RUNGHOLT (v2.6) gibt es inzwischen

def wandkarte(name='karte'):
    g.goto(11, 2); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.run(60); g.shot(f'{name}_text')
    for _ in range(40):
        if cb() == g.sym['MCB2_FieldUpdateRegionMap'] & ~1: break
        g.key(A, 3, 30)
    g.run(90)
    ok = cb() == g.sym['MCB2_FieldUpdateRegionMap'] & ~1
    check(ok, f'{name}: Wandkarte offen (cb {cb():x})')
    return ok

def ins_center():
    fehlt = [hex(f) for f in VISITED if not g.flag(f)]
    if os.environ.get('STATE_ROM'):                        # Zustand aus alter ROM: Flags gab es noch nicht
        for f in VISITED: setflag(f)
    else:
        check(not fehlt, f'Flugziele beim Betreten freigeschaltet (fehlend: {fehlt})')
    g.goto(7, 14); cross(UP, 'FortreeCity_PokemonCenter_1F'); g.run(30)

if 'A' in NUR_RK:
    umziehen('/tmp/funkhoehe.state', ins_center, SAV)
    check(g.map() == 'FortreeCity_PokemonCenter_1F', f'im Center der Funkhoehe: {g.map()} {g.pos()}')
    if wandkarte():
        g.shot('karte_start')
        check(mapsec() == MS['MAPSEC_FORTREE_CITY'] and cursor() == (16, 3), f'Cursor startet auf FUNKHOEHE: {cursor()} MAPSEC {mapsec()}')
        for name, feld, ms in ZIELE:
            zum_feld(*feld); g.shot(f'karte_{name.lower()}')
            check(cursor() == feld and mapsec() == MS[ms], f'{name}: Feld {cursor()} MAPSEC {mapsec()} (soll {MS[ms]})')
        for name, feld in GEPLANT:
            zum_feld(*feld); g.shot(f'karte_geplant_{name.lower()}')
            check(mapsec() == MS['MAPSEC_NONE'], f'geplant {name}: kein MAPSEC ({mapsec()})')
        zum_feld(10, 11); g.shot('karte_ankerbrueck_cursor')
        g.key(B, 3, 60); g.run(60); g.mash(btn=B)
        check(g.free() and g.map() == 'FortreeCity_PokemonCenter_1F', f'Karte mit B geschlossen: {g.map()} {g.pos()}')
    # in den anderen Centern: Wandkarte da (Metatile mit MB_REGION_MAP im gemeinsamen Layout)
    g.p.kill()

FLUEGE = [('Grauwasser', (10, 14), (2, 11)), ('Ankerbrueck', (10, 11), (5, 10)), ('Fennhusen', (13, 8), (3, 8)),
          ('Salzhoeft', (16, 6), (4, 19)), ('Funkhoehe', (16, 3), (7, 14))]
def fliegen(ziel, feld, pos):
    for _ in range(4):
        g.run(60); g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 1")          # POKeMON
        g.key(START, 3, 40); g.key(A, 3, 90); g.run(30)
        if cb() == g.sym['CB2_UpdatePartyMenu'] & ~1: break
        g.key(B, 3, 40); g.mash(btn=B)
    g.key(A, 3, 40); g.run(20); g.shot(f'flug_menue_{ziel.lower()}')
    for i in range(4):                                       # Aktionsmenue: BERICHT, Fliegen, ITEM, ZURUECK
        if i: g.key(DOWN, 3, 20)
        g.key(A, 3, 120); g.run(60)
        if cb() == g.sym['CB2_FlyMap'] & ~1 or cb() == g.sym['CB2_Overworld'] & ~1: break
        for _ in range(3): g.key(B, 3, 40)
        g.key(A, 3, 40)
    check(cb() == g.sym['CB2_FlyMap'] & ~1, f'{ziel}: Flugkarte offen (cb {cb():x})')
    g.run(60); zum_feld(*feld); g.shot(f'flug_karte_{ziel.lower()}')
    g.key(A, 3, 60); start = g.map(); g.run(120)
    for _ in range(150):                                     # Flug: Feld, Animation, neue Karte, Landung
        g.run(20)
        if g.map() == ziel and g.free(): break
    g.run(60); g.mash(); g.shot(f'flug_ankunft_{ziel.lower()}')
    check(g.map() == ziel and g.pos() == pos, f'geflogen nach {ziel}: {g.map()} {g.pos()} (soll {pos})')

if 'B' in NUR_RK and os.environ.get('FLY'):
    ROM[:] = [os.environ['FLY']]; ELF0 = os.environ.get('FLY_ELF', ELF0)
    if not os.path.exists(SAV): umziehen('/tmp/funkhoehe.state', ins_center, SAV); g.p.kill()
    starte(sav=SAV)
    check(g.map() == 'FortreeCity_PokemonCenter_1F', f'Test-ROM im Center: {g.map()}')
    if wandkarte('Test-ROM'):
        g.key(B, 3, 60); g.run(60); g.mash(btn=B)
    check(g.flag(0x860 + 0xC) == 1, f'Test-ROM: Orden 6 gesetzt ({g.flag(0x86C)})')
    g.goto(7, 8); cross(DOWN, 'Funkhoehe'); g.run(30)
    check(g.map() == 'Funkhoehe', f'draussen in der Funkhoehe: {g.pos()}')
    for ziel, feld, pos in FLUEGE: fliegen(ziel, feld, pos)
    g.p.kill()
print('FEHLER:', fehler if fehler else 'keine')
