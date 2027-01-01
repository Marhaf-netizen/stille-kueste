# v2.5.13.7: SCHRIFT DER ALTEN in NEBELGROTTE und SALZGROTTE ohne Fenster pruefen
# (Test-ROM aus schrift_alten_testrom.sh, ROM=/tmp/v25137t.gba, ELF=/tmp/v25137t.elf).
#   A  NEBELGROTTE ab spielstaende/24_bergrand.sav (KLIPPENPFAD vor dem Nordeingang, Stand 28):
#      Schriftwand (14,5) ohne SCHRIFTLESER (nur Punkte), Quelle -> SCHRIFTLESER, Wand mit Leser ohne STAERKE
#      (bleibt zu), Quelle -> STAERKE und Orden 3, Wand schieben, RIESENNUGGET und TM ERDBEBEN aufheben,
#      hinaus und wieder hinein (Kammer bleibt offen).
#   B  SALZGROTTE ab spielstaende/35_salzgrotte.sav (FUNKHOEHE vor der Station, Stand 36):
#      Wandkarte -> Feldattacken und LAPRAS; B1F: Tafel (33,11) ohne Leser, am Ufer-Ende (46,12) warten ohne
#      Leser (nichts), zurueck, Wandkarte -> SCHRIFTLESER; Tafel mit Leser, kurz warten und weggehen (nichts),
#      dann still stehen -> Nische offen, GLUECKS-EI (45,15). Am Ende spielstaende/40_schrift_alten.sav.
# usage: ELF=/tmp/v25137t.elf schrift_alten_test.py /tmp/v25137t.gba [A|B]   Screenshots: $SHOTS/schrift_alten/
import sys, os, re, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/schrift_alten'
os.environ.setdefault('TEXTSHOTS', 'Nebelgrotte_Text_Schrift*,Nebelgrotte_Text_Staerke*,Nebelgrotte_Text_Kammer*,'
                      'Salzgrotte_B1F_Text_OhneLeser,Salzgrotte_B1F_Text_Tafel,Salzgrotte_B1F_Text_Stille,Salzgrotte_B1F_Text_Nische*')
ROM = sys.argv[1] if len(sys.argv) > 1 else '/tmp/v25137t.gba'
TEILE = sys.argv[2] if len(sys.argv) > 2 else 'AB'
os.environ.setdefault('ELF', ROM[:-4] + '.elf')
from gba import A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
ROOT = os.path.abspath(HIER + '/../../..')
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def flagnr(name):
    for l in open(ROOT + '/include/constants/flags.h'):
        m = re.match(r'#define %s\s+FLAG_UNUSED_(0x[0-9A-F]+)' % name, l)
        if m: return int(m.group(1), 16)
    raise KeyError(name)
F = {n: flagnr(n) for n in ('FLAG_NEBEL_KAMMER_OFFEN', 'FLAG_NEBEL_RIESENNUGGET', 'FLAG_NEBEL_TM_ERDBEBEN',
                            'FLAG_SALZ_NISCHE_OFFEN', 'FLAG_SALZ_GLUECKSEI')}
g = None
def schutz(n=250):
    a = g.sb1() + g.varoff + (0x4021 - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8:x}')
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def warte(): g.mash()
def blockiert():
    if not g.map().startswith('Salzgrotte'): return set()
    w, h, v = g.grid()
    return {(i % w, i // w) for i in range(w * h) if v[i] >> 12 == 1}
def warps():
    return {(w['x'], w['y']) for w in json.load(open(f"{ROOT}/data/maps/{g.map()}/map.json"))['warp_events']}
def hin(x, y):
    avoid = (warps() | blockiert()) - {(x, y)}
    for _ in range(4):
        if g.goto(x, y, avoid) or g.pos() == (x, y): return True
        warte()
    return g.pos() == (x, y)
def durch(x, y, ziel, richtung=None):
    start = g.map()
    try: g.goto(x, y, (warps() | blockiert()) - {(x, y)})
    except RuntimeError: pass
    if g.map() == start and richtung: g.step(richtung)
    for _ in range(40):
        if g.map() != start: break
        g.run(10)
    g.run(60); warte()
    check(g.map() == ziel, f'{start} -> {ziel}: {g.map()} {g.pos()}')
def drehen(k): g.cmd(f'k {k} 3'); g.run(20)
def ja():
    for _ in range(3): g.key(A, 3, 40)
    g.run(60); warte()
def bis(k, y, n=12):
    for _ in range(n):
        if g.pos()[1] == y: break
        g.cmd(f'k {k} 3'); g.run(40)
def lesen(name):
    """A an der Tafel: erste Punkt-Box fotografieren, dann alles wegdruecken (Textboxen per TEXTSHOTS)."""
    g.key(A, 3, 90); g.shot(name); warte()

# ======================================================================= A: NEBELGROTTE
if 'A' in TEILE:
    g = lade(HIER + '/spielstaende/24_bergrand.sav', ROM)
    print('Start A:', g.map(), g.pos(), flush=True)
    schutz()
    g.step(UP); g.run(60); warte()
    if g.map() != 'Nebelgrotte': durch(5, 1, 'Nebelgrotte', UP)
    check(g.map() == 'Nebelgrotte', f'in der NEBELGROTTE: {g.map()} {g.pos()}')
    hin(14, 6); drehen(UP); lesen('a1_punkte')
    check(not g.flag(F['FLAG_NEBEL_KAMMER_OFFEN']) and g.pos() == (14, 6), 'ohne SCHRIFTLESER: Wand bleibt zu')
    hin(6, 44); drehen(DOWN); g.key(A, 3, 40); warte()          # Quelle: SCHRIFTLESER (Test-ROM)
    hin(14, 6); drehen(UP); lesen('a2_leser')
    check(not g.flag(F['FLAG_NEBEL_KAMMER_OFFEN']), 'mit SCHRIFTLESER ohne STAERKE: Wand bleibt zu')
    hin(6, 44); drehen(DOWN); g.key(A, 3, 40); warte()          # Quelle: STAERKE und Orden 3 (Test-ROM)
    schutz()
    hin(14, 6); drehen(UP)
    for _ in range(25):                                          # bis zur Ja/Nein-Frage
        g.key(A, 3, 40)
        if g.flag(F['FLAG_NEBEL_KAMMER_OFFEN']): break
    g.run(200); warte(); g.run(30)
    check(g.flag(F['FLAG_NEBEL_KAMMER_OFFEN']), f'STAERKE: Kammer offen (FLAG_NEBEL_KAMMER_OFFEN)')
    g.shot('a3_kammer_offen')
    g.step(UP); g.run(20); g.step(UP); g.run(20)
    check(g.pos() == (14, 4), f'durch die offene Wand in die Kammer (14,4): {g.pos()}')
    g.step(LEFT); g.run(20); drehen(UP); g.key(A, 3, 40); warte()
    g.step(RIGHT); g.run(20); g.step(RIGHT); g.run(20); drehen(UP); g.key(A, 3, 40); warte()
    check(g.flag(F['FLAG_NEBEL_RIESENNUGGET']), 'RIESENNUGGET aufgehoben')
    check(g.flag(F['FLAG_NEBEL_TM_ERDBEBEN']), 'TM ERDBEBEN aufgehoben')
    g.shot('a4_kammer_leer')
    g.step(LEFT); g.run(20); g.step(DOWN); g.run(20); g.step(DOWN); g.run(20)
    durch(5, 3, 'Klippenpfad', UP)
    g.step(DOWN); g.run(20); durch(5, 1, 'Nebelgrotte', UP)
    hin(14, 6); g.step(UP); g.run(20); g.step(UP); g.run(20)
    check(g.pos() == (14, 4), f'nach dem Wiederkommen ist die Kammer offen (14,4): {g.pos()}')
    g.shot('a5_wieder_offen')
    g.p.kill()

# ======================================================================= B: SALZGROTTE
def zur_wandkarte():
    durch(45, 4, 'Funkhoehe')
    durch(7, 13, 'FortreeCity_PokemonCenter_1F', UP)
    hin(11, 2); drehen(UP); g.key(A, 3, 60); g.run(60)
    for _ in range(40):
        if cb() == g.sym['MCB2_FieldUpdateRegionMap'] & ~1: break
        g.key(A, 3, 30)
    g.run(60); g.key(B, 3, 60); g.run(120); g.mash(btn=B)
    durch(7, 8, 'Funkhoehe', DOWN)
    schutz()
    durch(11, 20, 'Salzgrotte_B1F', UP)
def ueber_see(hin_=True):
    if hin_:
        hin(40, 6); drehen(DOWN); g.key(A, 3, 40); ja(); bis(DOWN, 12)
        check(g.pos() == (40, 12), f'ueber den See im Wassergang (40,12): {g.pos()}')
    else:
        hin(40, 12); drehen(UP); g.key(A, 3, 40); ja(); bis(UP, 6)
        check(g.pos() == (40, 6), f'zurueck am Ufer (40,6): {g.pos()}')

if 'B' in TEILE:
    g = lade(HIER + '/spielstaende/35_salzgrotte.sav', ROM)
    print('Start B:', g.map(), g.pos(), flush=True)
    schutz()
    durch(11, 20, 'Salzgrotte_B1F', UP)
    g.step(LEFT); g.run(10)
    zur_wandkarte()                                              # Feldattacken und LAPRAS
    ueber_see()
    hin(33, 12); drehen(UP); lesen('b1_punkte')
    hin(46, 12); g.run(900); warte()
    check(not g.flag(F['FLAG_SALZ_NISCHE_OFFEN']), 'ohne SCHRIFTLESER: Stillstehen am Ufer-Ende oeffnet nichts')
    ueber_see(False)
    zur_wandkarte()                                              # SCHRIFTLESER
    ueber_see()
    hin(33, 12); drehen(UP); lesen('b2_leser')
    hin(46, 12); g.run(300); g.step(LEFT); g.run(500); warte()
    check(not g.flag(F['FLAG_SALZ_NISCHE_OFFEN']), 'weggegangen: Nische bleibt zu')
    g.step(RIGHT); g.run(20); hin(46, 13)
    check(g.pos() == (46, 13), f'am Ende des Ufers (46,13): {g.pos()}')
    for _ in range(12):
        g.run(60)
        if not g.free(): break
    warte(); g.run(30)
    check(g.flag(F['FLAG_SALZ_NISCHE_OFFEN']), 'still gestanden: Nische offen (FLAG_SALZ_NISCHE_OFFEN)')
    check(not g.flag(F['FLAG_SALZ_GLUECKSEI']), 'GLUECKS-EI sichtbar (Flag geloescht)')
    g.shot('b3_nische')
    for _ in range(3):
        if g.pos()[1] == 14: break
        g.step(DOWN); g.run(20)
    for _ in range(3):
        if g.pos()[0] == 45: break
        g.step(LEFT); g.run(20)
    check(g.pos() == (45, 14), f'in der Nische (45,14): {g.pos()}')
    drehen(DOWN); g.key(A, 3, 40); warte()
    check(g.flag(F['FLAG_SALZ_GLUECKSEI']), 'GLUECKS-EI aufgehoben')
    g.step(UP); g.run(20)
    sichere(g, HIER + '/spielstaende/40_schrift_alten.sav'); print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
    g.p.kill()

print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
