# v2.5.13: Die Glutstube (HARDERs Huette in der WINDHEIDE) ohne Fenster pruefen.
# Start: spielstaende/08_duellant.sav (Windheide 8,6, Orden 3). Der Test geht zur Huette (Tuer 17,14),
# prueft HARDER ohne Orden 3 (Flag kurz geloescht), dann mit Orden 3 die Sturmnacht mit HAUKE und TALKE,
# die Wahl mit "Spaeter", ein Nein am Bild und danach jedes der drei Jungen einmal aus demselben Zustand
# (Savestate in der Sitzung). Zum Schluss FEURIGEL genommen, Spielstand spielstaende/32_glutstube.sav.
# usage: glutstube_test.py [ROM]   Screenshots: $SHOTS/glutstube/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/glutstube'
os.environ.setdefault('TEXTSHOTS', 'Windheide_Huette_Text_*')
ROM = sys.argv[1] if len(sys.argv) > 1 else None
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game
from spielstand import lade, sichere
fehler = []
ROOT = os.path.abspath(HIER + '/../../..')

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
STURM, STARTER, F_FEU, F_PAN, F_FLE = (flagnr(n) for n in ('FLAG_GLUT_STURMNACHT', 'FLAG_GLUT_STARTER', 'FLAG_GLUT_FEURIGEL_WEG', 'FLAG_GLUT_PANFLAM_WEG', 'FLAG_GLUT_FLEMMLI_WEG'))
HAUKE, TALKE = trainernr('TRAINER_GRUNT_SPACE_CENTER_1'), trainernr('TRAINER_GRUNT_SPACE_CENTER_2')
ORDEN3 = 0x869

def setflag(f, an):
    a = g.sb1() + g.flagoff + f // 8; v = g.u(a, 1)
    v = v | 1 << f % 8 if an else v & ~(1 << f % 8)
    g.cmd(f'w {a:x} {v:x}')

def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def party():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return n, [g.u(p + i * 100 + 84, 1) for i in range(n)]


def warte_auf(bed, limit=1500, kampf=False):
    """A druecken (Kaempfe mitspielen), bis bed() gilt."""
    for i in range(limit):
        if bed(): return True
        if not g.overworld():
            if g.mon(0)[3] and g.mon(1)[3]:
                heilen(); a = g.sym['gBattleMons']; mx = g.u(a + 46, 2)
                g.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 43:x} {mx >> 8:x}')
                g.choose()
        elif g.tshots:
            g.textshot()
            if bed(): return True
        g.key(A, 3, 14)
    return False

def task_aktiv(*namen):
    """Laeuft gerade eine der Tasks (Menue, Ja/Nein)?"""
    ziele = {g.sym[n] & ~1 for n in namen if n in g.sym}
    t = g.mem(g.sym['gTasks'], 16 * 40)
    return any(t[i * 40 + 4] and (int.from_bytes(t[i * 40:i * 40 + 4], 'little') & ~1) in ziele for i in range(16))
def im_menue(): return task_aktiv('Task_HandleScrollingMultichoiceInput', 'Task_HandleMultichoiceInput')
def im_janein(): return task_aktiv('Task_HandleYesNoInput')

def objekte():
    """Aktive Objekte: (localId, gfx, x, y, frozen/invisible/player)"""
    o = g.mem(g.sym['gObjectEvents'], 16 * 0x24); r = []
    for i in range(16):
        e = o[i * 0x24:(i + 1) * 0x24]
        if e[0] & 1:
            r.append((e[8], int.from_bytes(e[4:6], 'little'), int.from_bytes(e[0x10:0x12], 'little', signed=True) - 7,
                      int.from_bytes(e[0x12:0x14], 'little', signed=True) - 7, 'F' if e[1] & 1 else '', 'I' if e[1] & 32 else '', 'P' if e[2] & 1 else ''))
    print('Objekte:', r, flush=True)

def wahl(index):
    """Im Menue index waehlen (Cursor per Tasten nach unten)."""
    for _ in range(index): g.key(DOWN, 3, 14)
    g.key(A, 3, 30)

g = lade(HIER + '/spielstaende/08_duellant.sav', ROM)
print('Start:', g.map(), g.pos(), 'Orden 3:', g.flag(ORDEN3), flush=True)
check(g.flag(ORDEN3), 'Spielstand hat Orden 3')

g.goto(17, 15); g.shot('huette_aussen')
for _ in range(6):
    if g.map() != 'Windheide': break
    g.step(UP)
g.run(60); g.mash()
check(g.map() == 'Windheide_Huette', f'in der Huette: {g.map()} {g.pos()}')
g.goto(5, 4); g.step(UP); g.run(10); g.shot('huette_innen')

# 1. ohne Orden 3: HARDER weist ab
setflag(ORDEN3, False)
g.key(A, 3, 30); g.mash()
check(not g.flag(STURM), 'ohne Orden 3 keine Sturmnacht')
setflag(ORDEN3, True)

# Die Jungen ansprechen (FEURIGEL auf 7,3)
g.goto(7, 4); g.step(UP); g.run(10); g.key(A, 3, 30); g.mash()
g.goto(5, 4); g.step(UP); g.run(10)

# 2. mit Orden 3: Sturmnacht, zwei Kaempfe, dann Menue -> "Spaeter"
n0, lv0 = party()
heilen()
g.key(A, 3, 30)
ok = warte_auf(im_menue, 4000)
check(ok, 'Sturmnacht gespielt, Wahl-Menue offen')
check(g.flag(HAUKE) and g.flag(TALKE), 'HAUKE und TALKE besiegt')
check(g.flag(STURM), 'FLAG_GLUT_STURMNACHT gesetzt')
print('Kaempfe:', g.battles, flush=True)
g.shot('menue')
wahl(3); g.mash()
check(not g.flag(STARTER) and party()[0] == n0, '"Spaeter": kein POKeMON')

# 3. erneut ansprechen, FEURIGEL zeigen, Nein
p = g.pos(); print('Position nach der Szene:', p, flush=True); objekte()
# HARDER steht jetzt auf (5,5) (bis zum Verlassen der Karte); Spieler (4,5) schaut nach rechts
g.key(A, 3, 30)
check(warte_auf(im_menue), 'Menue beim zweiten Gespraech')
wahl(0)
check(warte_auf(im_janein, 400), 'Bild und Ja/Nein fuer FEURIGEL'); g.run(30); g.shot('bild_feurigel')
g.key(B, 3, 30)
check(warte_auf(im_menue, 400), 'nach Nein wieder im Menue')
g.save(1)

ziele = [(1, 'PANFLAM', F_PAN), (2, 'FLEMMLI', F_FLE), (0, 'FEURIGEL', F_FEU)]
for idx, name, fl in ziele:
    g.load(1); g.run(10)
    wahl(idx)
    check(warte_auf(im_janein, 400), f'Bild und Ja/Nein fuer {name}'); g.run(30); g.shot(f'bild_{name.lower()}')
    g.key(A, 3, 60)
    # Spitzname? -> Nein
    check(warte_auf(im_janein, 600), f'{name}: Frage nach dem Spitznamen'); g.key(B, 3, 30)
    g.mash()
    n, lv = party()
    check(g.flag(STARTER), f'{name}: FLAG_GLUT_STARTER')
    check(g.flag(fl) and sum(g.flag(f) for f in (F_FEU, F_PAN, F_FLE)) == 1, f'{name}: nur dieses Junge versteckt')
    check(n == n0 + 1 and lv[-1] == 20 or n == 6 and n0 == 6, f'{name}: im Team mit Lv 20 ({n0}->{n}, {lv})')
    g.shot(f'danach_{name.lower()}')

# kein zweites Geschenk
g.key(A, 3, 30); g.mash()
check(party()[0] == n0 + 1, 'kein zweites Geschenk')
# Team zeigen
g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 1"); g.key(START, 3, 40); g.key(A, 3, 120); g.shot('team')
for _ in range(5): g.key(B, 3, 60)
g.run(60)

# hinaus und wieder hinein: Kutten weg, FEURIGEL weg, die anderen zwei da
print('vor dem Hinausgehen:', g.map(), g.pos(), g.free(), flush=True); objekte()
def raus():
    for _ in range(8):
        if g.map() != 'Windheide_Huette': break
        g.step(DOWN); g.run(20)
    g.run(80); g.mash()
raus()
check(g.map() == 'Windheide', f'wieder draussen: {g.map()} {g.pos()}')
g.step(UP); g.run(80); g.mash(); g.run(30); g.shot('huette_danach')
check(g.map() == 'Windheide_Huette', 'wieder in der Huette')
raus()
g.step(DOWN); g.run(30)
sichere(g, HIER + '/spielstaende/32_glutstube.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
