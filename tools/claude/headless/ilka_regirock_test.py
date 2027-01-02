# v2.6.2: REGIROCK mit ILKA (Test-ROM aus regirock_testrom.sh, gleiche Test-Hilfen wie regirock_test.py).
#  A (Start 18): ILKA holt den Spieler am Eingang der WANDERDUENEN ein und fuehrt ihn zur Ruine,
#     in der Ruine steht sie im unteren Raum, Raetsel wie gehabt, Kammer: ILKA kommt nach, Doppelkampf
#     Spieler und ILKA gegen HARK und FENNA, REGIROCK trotzdem geraubt, ILKA redet; draussen geht sie
#     ein Stueck mit und schickt den Spieler zu SMILLA -> spielstaende/51_ilka_regirock.sav
#  B (Start 36, schon in den Duenen): ILKA wartet an der Tuer der Ruine und geht mit hinein
# Start: spielstaende/18_wanderduenen.sav (WATTENHAVEN unter MAIK, SCHRIFTLESER im Beutel, Orden 3).
#  1. in die Ruine, beide Tafeln lesen (Punkte, Hinweis in Punkten, Uebersetzung samt Hinweis)
#  2. ZERTRUEMMERER an falscher Stelle (8,24): geht nicht, Pforte zu
#  3. an der richtigen Stelle (10,24) ohne GESTEIN voran: Boden knirscht, Pforte zu
#  4. mit LITHOMITH (KAEFER/GESTEIN) an erster Stelle: Pforte offen
#  5. Kammer: REGIROCK erwacht, HARK und FENNA, zwei Kaempfe, Geraet, REGIROCK fort, Flags
#  6. erneut betreten: keine Szene, kein REGIROCK; -> spielstaende/19_regirock.sav
# usage: regirock_test.py   Screenshots: $SHOTS/regirock/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/ilka_regirock'
os.environ.setdefault('ELF', '/tmp/v252t.elf')
os.environ.setdefault('TEXTSHOTS', 'DesertRuins_Text_IlkaOffen,DesertRuins_Text_Geraet,DesertRuins_Text_IlkaLanturn,DesertRuins_Text_Erlischt,DesertRuins_Text_Leer,Wanderduenen_Text_IlkaFunk,Wanderduenen_Text_IlkaTuer,Wanderduenen_Text_IlkaEndlich,'
    'Wanderduenen_Text_IlkaAbschied,DesertRuins_Text_IlkaPunkte,DesertRuins_Text_IlkaHier,DesertRuins_Text_IlkaFrequenz,'
    'DesertRuins_Text_HarkBeide,DesertRuins_Text_IlkaDrei,DesertRuins_Text_IlkaZittert,DesertRuins_Text_IlkaDanach')
ROM = '/tmp/v252t.gba'
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game, ROOT
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

FLAGS = open(os.path.join(ROOT, 'include/constants/flags.h')).read()
def flagnr(name):
    m = re.search(rf'#define {name}\s+FLAG_UNUSED_0x([0-9A-Fa-f]+)', FLAGS)
    if m: return int(m.group(1), 16)
    m = re.search(rf'#define {name}\s+\(SYSTEM_FLAGS \+ 0x([0-9A-Fa-f]+)\)', FLAGS)
    if m: return 0x860 + int(m.group(1), 16)
    m = re.search(rf'#define {name}\s+0x([0-9A-Fa-f]+)', FLAGS)
    return int(m.group(1), 16)
def trainer_flag(name):
    t = open(os.path.join(ROOT, 'include/constants/opponents.h')).read()
    m = re.search(rf'#define {name}\s+(\w+)', t); v = m.group(1)
    if not v.isdigit(): v = re.search(rf'#define {v}\s+(\d+)', t).group(1)
    return 0x500 + int(v)
OFFEN = flagnr('FLAG_SYS_REGIROCK_PUZZLE_COMPLETED')
GERAUBT, HIDE = flagnr('FLAG_REGIROCK_GERAUBT'), flagnr('FLAG_HIDE_REGIROCK')
ILKA, ILKA_FERTIG = flagnr('FLAG_ILKA_RUINE'), flagnr('FLAG_ILKA_RUINE_FERTIG')

_choose = Game.choose
def choose_stark(self):              # Funktionstest: eigenes POKeMON im Kampf mit Werten 400
    a = self.sym['gBattleMons']
    if self.u(a + 4, 2) != 400:
        for o in (2, 4, 6, 8, 10): self.cmd(f'w {a + o:x} 90'); self.cmd(f'w {a + o + 1:x} 1')
    mx = self.u(a + 46, 2); self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    self.cmd(f"w {self.sym['gActionSelectionCursor']:x} 0")
    _choose(self)
Game.choose = choose_stark
_key = Game.key
def key_ohne_wechsel(self, k, hold=4, wait=12):  # Frage „Wechseln?“ nach einem K.O.: im Team-Menue zurueck
    if not self.overworld() and self.u(self.sym['gMain'] + 4, 4) & ~1 == self.sym['CB2_UpdatePartyMenu'] & ~1:
        k = B
    _key(self, k, hold, wait)

def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def warte_frei(n=600, btn=A):
    for i in range(n):
        if g.free() and i > 20: return
        if g.tshots and g.overworld(): g.textshot()
        g.key(btn, 3, 14)
def tuer(k, ziel):
    start = (g.map(), g.pos())
    for _ in range(3):
        g.run(30); g.step(k)
        for _ in range(40):
            if g.map() == ziel and g.free(): break
            g.run(10)
        if (g.map(), g.pos()) != start: break
    g.run(30)
def cross(k, ziel):
    for _ in range(12):
        if g.map() == ziel: break
        g.step(k); g.run(5)
        if not g.free(): g.mash()
    g.run(40)
def lesen(x, y, test=0):
    g.goto(x, y); g.cmd(f'k {UP} 3'); g.run(20)
    if test: g.cmd(f"w {g.sym['gRuineTest']:x} {test}")
    g.key(A, 3, 60)
def zertruemmerer(name):
    """Team-Menue, erstes POKeMON, Eintrag 1 (erste Feldattacke = ZERTRUEMMERER)."""
    for _ in range(4):
        g.run(60); g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 1")
        g.key(START, 3, 40); g.key(A, 3, 90); g.run(30)
        if cb() == g.sym['CB2_UpdatePartyMenu'] & ~1: break
        g.key(B, 3, 40); g.mash(btn=B)
    g.key(A, 3, 40); g.run(20)
    g.key(DOWN, 3, 20); g.shot(f'{name}_menue'); g.key(A, 3, 60); g.run(120); g.shot(name)
def zu():
    for _ in range(10):
        if g.free(): break
        if g.overworld(): g.textshot()
        g.key(B, 3, 40); g.run(20)
    g.run(30); g.mash(btn=B)
    for _ in range(3): g.key(B, 3, 40); g.run(30)          # Startmenue schliessen


def team():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return n
def reden(x, y, k):
    g.goto(x, y); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60); warte_frei(300)

teil = sys.argv[1] if len(sys.argv) > 1 else 'AB'
if 'B' in teil:
    g = lade(HIER + '/spielstaende/36_duenen_seeweg.sav', ROM)
    print('B Start:', g.map(), g.pos(), flush=True)
    check(not g.flag(ILKA) and not g.flag(GERAUBT), 'B: ILKA noch nicht getroffen, REGIROCK noch da')
    g.goto(26, 9); g.step(UP); g.run(20); g.shot('b_tuer')
    warte_frei(400)
    check(g.flag(ILKA) and g.tcount.get('Wanderduenen_Text_IlkaEndlich', 0) > 0, 'B: ILKA wartet an der Tuer und kommt mit')
    tuer(UP, 'DesertRuins')
    reden(11, 26, RIGHT)
    check(g.tcount.get('DesertRuins_Text_IlkaPunkte', 0) > 0, 'B: ILKA steht in der Ruine (unterer Raum)')
    g.p.kill()

if 'A' in teil:
    g = lade(HIER + '/spielstaende/18_wanderduenen.sav', ROM)
    print('A Start:', g.map(), g.pos(), flush=True)
    g.goto(47, 16); cross(RIGHT, 'Wanderduenen')
    for _ in range(12):
        if g.flag(ILKA) and g.free(): break
        if g.free(): g.step(RIGHT); g.run(10)
        else:
            g.shot('a_szene'); warte_frei(600)
    print('nach der Szene:', g.map(), g.pos(), flush=True)
    g.shot('a_an_der_tuer')
    check(g.flag(ILKA) and g.tcount.get('Wanderduenen_Text_IlkaFunk', 0) > 0 and g.tcount.get('Wanderduenen_Text_IlkaTuer', 0) > 0,
          'A: ILKA holt den Spieler ein, erzaehlt vom Funk und fuehrt ihn zur Ruine')
    check(g.pos() == (25, 8), f'A: nach dem Weg steht der Spieler neben der Tuer (25,8): {g.pos()}')
    g.goto(26, 8); tuer(UP, 'DesertRuins')
    check(g.map() == 'DesertRuins', f'in der DUENENRUINE: {g.map()} {g.pos()}')
    reden(11, 26, RIGHT)
    check(g.tcount.get('DesertRuins_Text_IlkaPunkte', 0) > 0, 'A: ILKA wartet im unteren Raum')
    # Raetsel wie in regirock_test.py (Test-ROM: Attacke und LITHOMITH)
    lesen(5, 21, test=1); warte_frei(400)
    lesen(5, 21, test=2); warte_frei(400)
    g.goto(10, 24); zertruemmerer('mit_stein'); warte_frei(400); zu()
    check(g.flag(OFFEN), 'Pforte offen (LITHOMITH voran)')
    lesen(5, 21, test=3); warte_frei(400)          # LITHOMITH nach hinten: Team KINGLER, LAPRAS, LITHOMITH
    vorher = [g.u(g.u(g.sym['gPlayerPartyPtr'], 4) + i * 100, 4) for i in range(team())]
    reden(11, 26, RIGHT)
    check(g.tcount.get('DesertRuins_Text_IlkaOffen', 0) > 0, 'ILKA nach dem Raetsel: „Geh vor“')
    g.goto(8, 21); tuer(UP, 'DesertRuins'); g.run(30)
    heilen()
    check(g.pos() == (8, 11), f'in der Kammer: {g.pos()}')
    Game.key = key_ohne_wechsel
    g.step(UP); g.run(30)
    for i in range(6):
        g.mash(limit=8000, shots=('kammer', 150) if os.environ.get('DEBUG') else None)
        if g.flag(GERAUBT) and g.free(): break
    Game.key = _key
    print('Kaempfe:', g.battles, flush=True)
    g.run(30); g.shot('a_nach_raub')
    check(len(g.battles) == 1 and g.battles[0][0] == 1, f'genau ein Kampf (Doppelkampf) und gewonnen: {[b[0] for b in g.battles]}')
    check(g.flag(trainer_flag('TRAINER_HARK')) and g.flag(trainer_flag('TRAINER_FENNA')), 'HARK und FENNA besiegt')
    check(g.flag(GERAUBT) and g.flag(HIDE), 'REGIROCK trotzdem fortgeschleppt')
    check(not g.flag(flagnr('FLAG_FLUGSPERRE')), 'Flugsperre aufgehoben')
    for n in ('IlkaHier', 'IlkaFrequenz', 'HarkBeide', 'IlkaDrei', 'Geraet', 'IlkaLanturn', 'IlkaZittert', 'Erlischt', 'Leer', 'IlkaDanach'):
        check(g.tcount.get('DesertRuins_Text_' + n, 0) > 0, f'Text {n} gezeigt')
    nachher = [g.u(g.u(g.sym['gPlayerPartyPtr'], 4) + i * 100, 4) for i in range(team())]
    check(vorher == nachher, f'Team nach dem Doppelkampf vollstaendig und in alter Reihenfolge ({team()} POKeMON)')
    # LITHOMITH wieder weg, hinaus
    g.goto(8, 11); g.run(60)
    if g.pos() != (8, 21): g.step(DOWN); g.run(60)
    lesen(5, 21, test=4); warte_frei(400)
    g.goto(8, 29); tuer(DOWN, 'Wanderduenen')
    g.run(60); g.shot('a_draussen')
    warte_frei(600)
    print('Duenen:', g.map(), g.pos(), flush=True)
    check(g.flag(ILKA_FERTIG) and g.tcount.get('Wanderduenen_Text_IlkaAbschied', 0) > 0, 'draussen: ILKA geht ein Stueck mit, schickt zu SMILLA')
    check(g.pos() == (26, 11) and g.free(), f'Spieler danach frei auf (26,11): {g.pos()}')
    abschied = g.tcount.get('Wanderduenen_Text_IlkaAbschied', 0)
    g.goto(26, 8); tuer(UP, 'DesertRuins'); g.run(30)
    check(g.map() == 'DesertRuins' and g.free(), 'Ruine danach ohne Szene')
    g.goto(8, 29); tuer(DOWN, 'Wanderduenen'); g.run(60)
    check(g.free() and g.tcount.get('Wanderduenen_Text_IlkaAbschied', 0) == abschied and not g.flag(flagnr('FLAG_HIDE_ILKA_RUINE')) == False, 'keine zweite Abschiedsszene, ILKA fort')
    g.goto(26, 11)
    sichere(g, HIER + '/spielstaende/51_ilka_regirock.sav')
    print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
    g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
