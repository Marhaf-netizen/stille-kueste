# v2.5.14: Die falsche Pflegestation in WATTENHAVEN ohne Fenster pruefen.
# Start: spielstaende/17_wattenhaven.sav (WATTENHAVEN 20,13, Stand 41).
#   Station (Tuer 28,23): KNUDSEN (Spende abgelehnt), Tuer zum Hinterraum zu, SPENDENLISTE (Hinweis 1);
#   hinaus ueber (5,16) ohne Szene; Matrose JANNES am Kai (22,21, Hinweis 2); wieder hinein: LORENZEN kommt,
#   KNUDSEN flieht, Tuer offen; Hinterraum: Kampf gegen KNUDSEN, Wahl mit "Spaeter", LORENZEN erneut ansprechen,
#   Nein am Bild, dann HYDROPI (Lv 20). Becken leer; hinaus, JANNES danach, FUNKRAUM: TOMKE erzaehlt einmal.
# Am Ende entsteht spielstaende/42_pflegestation.sav (WATTENHAVEN vor der Station, 28,24).
# usage: pflegestation_test.py [ROM]   Screenshots: $SHOTS/pflegestation/
import sys, os, re, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/pflegestation'
os.environ.setdefault('TEXTSHOTS', 'Wattenhaven_Pflegestation_Text_*,Wattenhaven_Text_Jannes*,Funkraum_Text_PflegerinWattenhaven')
ROM = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('-') else None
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
def trainernr(name):
    for l in open(ROOT + '/include/constants/opponents.h'):
        m = re.match(r'#define %s\s+(\d+)' % name, l)
        if m: return 0x500 + int(m.group(1))
LISTE, JANNES, JUNGE, TOMKE = (flagnr('FLAG_PFLEGE_' + n) for n in ('HINWEIS_LISTE', 'HINWEIS_JANNES', 'JUNGE_WEG', 'TOMKE'))
KNUDSEN = trainernr('TRAINER_GRUNT_SPACE_CENTER_3')
VAR = 0x40F9
SQUIRTLE, MUDKIP, PIPLUP = 0, 0, 0

g = lade(HIER + '/spielstaende/17_wattenhaven.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
def schutz(n=250):
    a = g.sb1() + g.varoff + (0x4021 - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8:x}')
def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')
def party():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return n, [g.u(p + i * 100 + 84, 1) for i in range(n)]
def warps():
    return {(w['x'], w['y']) for w in json.load(open(f"{ROOT}/data/maps/{g.map()}/map.json"))['warp_events']}
def hin(x, y):
    for _ in range(4):
        try:
            if g.goto(x, y, warps() - {(x, y)}) or g.pos() == (x, y): return True
        except RuntimeError as e: print(e)
        g.mash()
    return g.pos() == (x, y)
def durch(x, y, ziel, richtung):
    start = g.map()
    if richtung == UP: hin(x, y + 1)
    else:
        try: g.goto(x, y)
        except RuntimeError as e: print(e)
    for _ in range(6):
        if g.map() != start: break
        g.step(richtung); g.run(20)
    g.run(80); g.mash()
    check(g.map() == ziel, f'{start} -> {ziel}: {g.map()} {g.pos()}')
def drehen(k): g.cmd(f'k {k} 3'); g.run(20)
def task_aktiv(*namen):
    ziele = {g.sym[n] & ~1 for n in namen if n in g.sym}
    t = g.mem(g.sym['gTasks'], 16 * 40)
    return any(t[i * 40 + 4] and (int.from_bytes(t[i * 40:i * 40 + 4], 'little') & ~1) in ziele for i in range(16))
def im_menue(): return g.overworld() and task_aktiv('Task_HandleScrollingMultichoiceInput', 'Task_HandleMultichoiceInput')
def im_janein(): return g.overworld() and task_aktiv('Task_HandleYesNoInput')
def warte_auf(bed, limit=1500):
    for i in range(limit):
        if bed(): return True
        if not g.overworld():
            if (g.u(g.sym['gMain'] + 4, 4) & ~1) == g.sym['CB2_UpdatePartyMenu'] & ~1:
                g.key(B, 3, 30); continue              # Team-Menue im Kampf: zurueck
            g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 0")
            if g.mon(0)[3] and g.mon(1)[3]:
                heilen(); a = g.sym['gBattleMons']; mx = g.u(a + 46, 2)
                g.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 43:x} {mx >> 8:x}')
                g.choose()
        elif g.tshots:
            g.textshot()
            if bed(): return True
        g.key(A, 3, 14)
    return False
def wahl(index):
    for _ in range(index): g.key(DOWN, 3, 14)
    g.key(A, 3, 30)
def kollision(x, y):
    l = g.sym['gBackupMapLayout']; w = g.u(l, 4); p = g.u(l + 8, 4)
    return g.u(p + ((y + 7) * w + x + 7) * 2, 2) >> 10 & 3

schutz()
check(g.map() == 'Wattenhaven', f'Start in WATTENHAVEN: {g.map()} {g.pos()}')
durch(28, 23, 'Wattenhaven_Pflegestation', UP)
check(g.pos() in ((5, 17), (5, 16)), f'in der Station an der Matte: {g.pos()}')
g.shot('vorraum')
# KNUDSEN ueber den Tresen ansprechen, Spende ablehnen
hin(7, 14); drehen(UP); g.key(A, 3, 30)
check(warte_auf(im_janein, 600), 'KNUDSEN fragt nach einer Spende')
g.key(B, 3, 30); g.mash()
check(g.var(VAR) == 0, 'noch keine Razzia')
# Tuer zum Hinterraum ist zu
hin(3, 10); drehen(UP); g.key(A, 3, 30); g.mash()
g.step(UP); g.run(30)
check(g.map() == 'Wattenhaven_Pflegestation' and g.pos() == (3, 10), f'Tuer zum Hinterraum zu: {g.pos()}')
# SPENDENLISTE
hin(6, 14); drehen(UP); g.key(A, 3, 30); g.mash()
check(g.flag(LISTE), 'SPENDENLISTE gelesen (Hinweis 1)')
# hinaus ueber (5,16): ohne zweiten Hinweis keine Szene
durch(5, 17, 'Wattenhaven', DOWN)
check(g.var(VAR) == 0, 'beim Hinausgehen noch keine Razzia')
# JANNES am Kai
hin(22, 22); drehen(UP); g.key(A, 3, 30); g.mash()
check(g.flag(JANNES), 'JANNES erzaehlt vom SEEPER (Hinweis 2)')
# wieder hinein: LORENZEN, KNUDSEN flieht
durch(28, 23, 'Wattenhaven_Pflegestation', UP)
if g.pos() == (5, 17): g.step(UP); g.run(20)
g.run(30); g.mash(); g.run(30)
check(g.var(VAR) == 1, f'Razzia: KNUDSEN geflohen (VAR_PFLEGE {g.var(VAR)})')
check(kollision(3, 9) == 0, 'Tuer zum Hinterraum offen (ohne Kollision)')
g.shot('vorraum_nach_flucht')
# Hinterraum: Szene und Kampf
heilen()
hin(3, 10)
g.step(UP); g.run(60)
check(warte_auf(im_menue, 5000), 'Kampf gegen KNUDSEN gespielt, Wahl-Menue offen')
print('Kaempfe:', g.battles, flush=True)
check(g.flag(KNUDSEN), 'KNUDSEN besiegt (Trainerflag)')
check(g.var(VAR) == 2, f'KNUDSEN abgefuehrt (VAR_PFLEGE {g.var(VAR)})')
g.shot('menue')
n0, lv0 = party()
wahl(3); g.mash()
check(g.var(VAR) == 2 and party()[0] == n0, '"Spaeter": kein POKeMON')
print('Position:', g.map(), g.pos(), flush=True)
hin(3, 7); drehen(RIGHT); g.key(A, 3, 30)
check(warte_auf(im_menue, 600), 'LORENZEN erneut angesprochen: Menue')
wahl(0)
check(warte_auf(im_janein, 400), 'Bild und Ja/Nein fuer SCHIGGY'); g.run(30); g.shot('bild_schiggy')
g.key(B, 3, 30)
check(warte_auf(im_menue, 400), 'nach Nein wieder im Menue')
wahl(1)
check(warte_auf(im_janein, 400), 'Bild und Ja/Nein fuer HYDROPI'); g.run(30); g.shot('bild_hydropi')
g.key(A, 3, 60)
check(warte_auf(im_janein, 600), 'Frage nach dem Spitznamen'); g.key(B, 3, 30)
g.mash()
n, lv = party()
check(g.var(VAR) == 3, f'Junges erhalten (VAR_PFLEGE {g.var(VAR)})')
check(n == n0 + 1 and lv[-1] == 20 or n0 == 6, f'HYDROPI mit Lv 20 im Team ({n0}->{n}, {lv})')
sp = g.u(g.u(g.sym['gPlayerPartyPtr'], 4) + (n - 1) * 100 + 32, 2)
check(g.flag(JUNGE), 'Becken leer (FLAG_PFLEGE_JUNGE_WEG)')
g.shot('hinterraum_leer')
# hinaus
for _ in range(3):
    if g.pos()[1] > 7: break
    g.step(DOWN); g.run(40)
g.run(60); g.mash()
check(g.map() == 'Wattenhaven_Pflegestation' and g.pos()[1] >= 10, f'zurueck im Vorraum: {g.pos()}')
durch(5, 17, 'Wattenhaven', DOWN)
hin(22, 22); drehen(UP); g.key(A, 3, 30); g.mash()
# FUNKRAUM: TOMKE
durch(21, 6, 'MossdeepCity_PokemonCenter_1F', UP)
print('Center:', g.pos(), flush=True)
g.goto(2, 6); g.step(LEFT); g.run(80); g.mash()
check(g.map() == 'Funkraum', f'im FUNKRAUM: {g.map()} {g.pos()}')
hin(10, 3); drehen(UP); g.key(A, 3, 30)
for _ in range(60):
    if g.flag(TOMKE) and g.free(): break
    if im_janein(): g.key(B, 3, 30)
    else: g.textshot(); g.key(A, 3, 14)
g.mash(btn=B)
check(g.flag(TOMKE), 'TOMKE erzaehlt von den zwei Jungen')
# zurueck vor die Station und sichern
g.goto(2, 6); g.step(LEFT); g.run(80); g.mash()
check(g.map() == 'MossdeepCity_PokemonCenter_1F', f'Treppe hinunter: {g.map()} {g.pos()}')
durch(7, 8, 'Wattenhaven', DOWN)
print('danach:', g.map(), g.pos(), flush=True)
if g.map() == 'Wattenhaven':
    hin(28, 24); g.run(30)
    check(g.pos() == (28, 24), f'vor der Station (28,24): {g.pos()}')
    if not fehler or '--sichern' in sys.argv:
        sichere(g, HIER + '/spielstaende/42_pflegestation.sav'); print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
else:
    check(False, f'nicht zurueck nach WATTENHAVEN: {g.map()}')
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
