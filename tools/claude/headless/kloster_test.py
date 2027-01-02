# v2.8: KLOSTERWEG und KLOSTER STILLWASSER ab spielstaende/52_kirchturm.sav (KIRCHTURM, Stand 47).
# Der Rückweg von RUNGHOLT zur FUNKHÖHE wird übersprungen: Der Test setzt den Ort im Spielstand um
# (springe(): Ort und Position in SaveBlock1 schreiben, sichern, neu laden).
#  A  FUNKHÖHE -> KLOSTERWEG: bei Stand 46 schickt Schwester MARTHE zurück, bei 47 frei; Trainer GESA,
#     BROMME, WILMA, ONNO; Bälle OVALER STEIN, HYPERTRANK.
#  B  KLOSTER: Pförtnerin, DUFTBEUTEL, verstecktes SAHNEHÄUBCHEN; KIRCHE: AGNES erzählt (-> 48), Heilerin,
#     KREUZGANG verriegelt, LEUCHTSTEIN; KÜCHE: SIMPLE TEESCHALE, versteckte EDLE TEESCHALE; GÄSTEHAUS:
#     RIEKE sagt zu (FLAG_WANDLER_ZUGESAGT) -> spielstaende/53_kloster.sav
#  C  BASIS: RIEKE steht da, baut den FÄHIGKEITSWANDLER ein; ohne 10.000 P nichts, mit 10.000 P gewandelt,
#     dieselbe Fähigkeit noch einmal kostet nichts.
import sys, os, re, shutil, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/kloster'
os.environ.setdefault('TEXTSHOTS', 'Kloster_Text_Agnes*,Klosterweg_Text_Marthe,Kloster_Text_Rieke1,Basis_Text_Rieke2,Basis_Text_WandlerFertig,Basis_Text_WandlerGleich')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, START, UP, DOWN, LEFT, RIGHT, Game
from spielstand import lade, sichere
STORY = 0x404E
F = dict(MARTHE=0x4AA, OVAL=0x4AB, HYPER=0x4AC, DUFT=0x4AD, SAHNE=0x4AE, LEUCHT=0x4AF, SIMPLE=0x4B0, EDLE=0x4B1,
         ZUGESAGT=0x4B2, WANDLER=0x4B3, RIEKE_KL=0x4B4, RIEKE_BASIS=0x4B5)
fehler = []
g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def trainer_flag(name):
    for l in open(os.path.join(HIER, '../../../include/constants/opponents.h')):
        m = re.match(rf'#define {name}\s+(\d+)', l)
        if m: return 0x500 + int(m.group(1))

def setvar(v, n):
    a = g.sb1() + g.varoff + (v - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8 & 0xFF:x}')
def sb2(): return g.u(g.sym['gSaveBlock2Ptr'], 4)
def geld(): return g.u(g.sb1() + 0x490, 4) ^ g.u(sb2() + 0xAC, 4)
def setze_geld(n):
    v = n ^ g.u(sb2() + 0xAC, 4)
    for i in range(4): g.cmd(f'w {g.sb1() + 0x490 + i:x} {v >> 8 * i & 0xFF:x}')

def springe(karte, x, y, datei):
    """Ort im Spielstand umsetzen: Karte und Position schreiben, sichern, neu laden."""
    global g
    gruppe, nr = next(k for k, m in g.maps.items() if m == karte)
    s = g.sb1()
    g.cmd(f'w {s + 4:x} {gruppe:x}'); g.cmd(f'w {s + 5:x} {nr:x}'); g.cmd(f'w {s + 6:x} ff')
    lay = json.load(open(os.path.join(HIER, '../../../data/maps', karte, 'map.json')))['layout']
    lid = [l.get('id') for l in json.load(open(os.path.join(HIER, '../../../data/layouts/layouts.json')))['layouts']].index(lay) + 1
    g.cmd(f'w {s + 0x32:x} {lid & 0xFF:x}'); g.cmd(f'w {s + 0x33:x} {lid >> 8:x}')   # mapLayoutId
    for off, v in ((0, x), (2, y), (8, x), (10, y)):
        g.cmd(f'w {s + off:x} {v & 0xFF:x}'); g.cmd(f'w {s + off + 1:x} {v >> 8 & 0xFF:x}')
    # Spielerfigur mitnehmen (wird beim Sichern nach SaveBlock1.objectEvents kopiert), andere Figuren aus
    oe, pid = g.sym['gObjectEvents'], g.u(g.sym['gPlayerAvatar'] + 5, 1)
    for i in range(16):
        a = oe + i * 0x24
        if i != pid: g.cmd(f'w {a:x} {g.u(a, 1) & 0xFE:x}'); continue
        g.cmd(f'w {a + 9:x} {nr:x}'); g.cmd(f'w {a + 10:x} {gruppe:x}'); g.cmd(f'w {a + 11:x} 33')
        for off in (0x0C, 0x10, 0x14):
            for k, v in ((0, x + 7), (2, y + 7)):
                g.cmd(f'w {a + off + k:x} {v & 0xFF:x}'); g.cmd(f'w {a + off + k + 1:x} {v >> 8 & 0xFF:x}')
    # Sichern wie sichere(), aber nach InitSave (SaveMapView) die gespeicherte Kartenansicht löschen
    # (SaveBlock1.mapView, 0x34-0x233), sonst legt das Spiel beim Laden die alte Ansicht über die neue Karte.
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 4")
    g.key(START, 3, 40); g.key(A, 3, 60)
    for i in range(0x34, 0x234): g.cmd(f'w {s + i:x} 0')
    for _ in range(4): g.key(A, 3, 150)
    g.run(300); g.mash(btn=B); g.run(120)
    shutil.copy(g.arbeit, datei); g.p.kill()
    g = lade(datei, ROM)

def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def kampf(name):
    gegner = []; sieg = None; war = False
    for i in range(12000):
        k = not g.overworld()
        if war and not k: sieg = g.outcome()
        war = k
        if not k and not g.scripting() and i > 30: break
        if k and g.mon(1)[3]:
            art = g.mon(1)[0]
            if art not in [a for a, l in gegner]:
                gegner.append((art, g.mon(1)[3])); g.run(300); g.shot(f'{name}_kampf_{len(gegner)}')
            if g.mon(0)[3]:
                a = g.sym['gBattleMons']
                if g.u(a + 4, 2) != 400:
                    for o in (2, 4, 6, 8, 10): g.cmd(f'w {a + o:x} 90'); g.cmd(f'w {a + o + 1:x} 1')
                mx = g.u(a + 46, 2)
                g.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 43:x} {mx >> 8:x}')
                g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 0")
                pp = g.mem(a + 37, 4); gut = [x for x in range(4) if pp[x]] or [0]
                g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {gut[(i // 40) % len(gut)]:x}")
        if g.tshots and not k: g.textshot()
        im_team = g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym['CB2_UpdatePartyMenu'] & ~1
        g.key(B if im_team else A if k or sieg is None else B, 3, 14)
    heilen()
    return gegner, sieg

kaempfe = []
def hin(x, y, tries=40):
    for _ in range(tries):
        if g.pos() == (x, y): return True
        if not g.free():
            kaempfe.append(kampf('weg'))
        else:
            echt = g.mash; g.mash = lambda *a, **k: True
            try: g.goto(x, y, tries=4, stop=lambda: not g.free())
            except RuntimeError as e: print('goto', e, flush=True); return False
            finally: g.mash = echt
    return g.pos() == (x, y)

def ansprechen(richtung, btn=A):
    g.run(30)
    for _ in range(3):
        g.cmd(f'k {richtung} 3'); g.run(20); g.key(A, 3, 60)
        if g.scripting(): break
    g.mash(btn=btn)

def tuer(x, y, richtung, ziel):
    hin(x, y); g.step(richtung); g.run(120); g.mash()
    check(g.map() == ziel, f'nach {ziel}: {g.map()} {g.pos()}')

def raus(x, y, karte):                                          # auf die Matte und weiter nach unten
    hin(x, y - 1)
    for _ in range(3):
        if g.map() != karte: break
        g.step(DOWN); g.run(120); g.mash()

# ---------------------------------------------------------------- A
AB_KIRCHE = '--ab-kirche' in sys.argv          # Entwicklung: ab dem Zustand vor der KIRCHE (/tmp/kt_kirche.state)
if AB_KIRCHE:
    g = Game(*([ROM] if ROM else [])); g.cmd('G /tmp/kt_kirche.state'); g.run(10)
else:
  g = lade(HIER + '/spielstaende/52_kirchturm.sav', ROM)
if not AB_KIRCHE:
    print('Start:', g.map(), g.pos(), g.var(STORY), flush=True)
    springe('Funkhoehe', 20, 14, '/tmp/kloster_a.sav')
    check(g.map() == 'Funkhoehe' and g.pos() == (20, 14), f'in der FUNKHÖHE: {g.map()} {g.pos()}')
    g.shot('funkhoehe_ost')
    setvar(STORY, 46)
    hin(23, 14); g.step(RIGHT); g.run(30); g.step(RIGHT); g.run(10); g.step(RIGHT); g.run(30); g.mash(shots=('marthe', 3))
    check(g.map() == 'Klosterweg' and g.pos()[0] < 2 and not g.flag(F['MARTHE']), f'Stand 46: MARTHE schickt zurück: {g.map()} {g.pos()}')
    g.step(LEFT); g.step(LEFT); g.run(30)
    setvar(STORY, 47)
    hin(23, 14); g.step(RIGHT); g.run(40); g.mash()
    check(g.map() == 'Klosterweg', f'Stand 47: auf dem KLOSTERWEG: {g.map()} {g.pos()}')
    check(g.flag(F['MARTHE']), 'MARTHE versteckt')
    g.shot('klosterweg_eingang')
    hin(3, 10); ansprechen(UP)
    hin(8, 10); hin(8, 15); hin(20, 15); hin(20, 4)
    hin(14, 2); ansprechen(LEFT)
    check(g.flag(F['OVAL']), 'OVALER STEIN')
    hin(20, 4); hin(31, 4); hin(31, 10); hin(38, 10)
    hin(31, 17); ansprechen(DOWN)
    check(g.flag(F['HYPER']), 'HYPERTRANK')
    for t, xy, r in (('TRAINER_KAYLA', (9, 13), RIGHT), ('TRAINER_MARK', (21, 8), RIGHT), ('TRAINER_TASHA', (26, 5), DOWN),
                     ('TRAINER_WILLIAM', (36, 10), UP)):
        if not g.flag(trainer_flag(t)):
            print('nicht gesehen, anreden:', t, flush=True)
            hin(*xy); g.cmd(f'k {r} 3'); g.run(20); g.key(A, 3, 60); kaempfe.append(kampf(t))
        check(g.flag(trainer_flag(t)), f'{t} besiegt')
    print('Kaempfe:', kaempfe, flush=True)
    hin(43, 10); g.step(RIGHT); g.run(40); g.mash()
    check(g.map() == 'Kloster', f'im KLOSTER: {g.map()} {g.pos()}')

# ---------------------------------------------------------------- B
if not AB_KIRCHE:
    g.cmd('F /tmp/kt_kirche.state')
g.shot('kloster_eingang')
hin(12, 10); ansprechen(DOWN)
hin(11, 4); ansprechen(UP)
check(g.flag(F['DUFT']), 'DUFTBEUTEL')
for _ in range(3):
    if g.flag(F['SAHNE']): break
    hin(22, 6); ansprechen(UP)
check(g.flag(F['SAHNE']), 'SAHNEHÄUBCHEN (versteckt)')
hin(16, 9); g.shot('kirche_aussen')
tuer(16, 9, UP, 'Kloster_Kirche')
g.shot('kirche_innen')
hin(15, 5); ansprechen(UP)
check(g.var(STORY) == 48, f'AGNES hat erzählt, Stand 48: {g.var(STORY)}')
hin(19, 8); ansprechen(RIGHT)
hin(14, 10); ansprechen(LEFT)
hin(11, 3); ansprechen(UP)
hin(8, 5); ansprechen(LEFT)
check(g.flag(F['LEUCHT']), 'LEUCHTSTEIN')
hin(4, 5); g.step(DOWN); g.run(20)
check(g.map() == 'Kloster_Kirche' and g.pos() == (4, 5), f'KREUZGANG verriegelt: {g.map()} {g.pos()}')
ansprechen(DOWN)
hin(17, 18)
for _ in range(3):
    if g.map() != 'Kloster_Kirche': break
    g.step(DOWN); g.run(120); g.mash()
check(g.map() == 'Kloster', f'aus der Kirche: {g.map()} {g.pos()}')
tuer(20, 16, UP, 'Kloster_Kueche')
hin(9, 3); ansprechen(UP)
check(g.flag(F['SIMPLE']), 'SIMPLE TEESCHALE von WALBURGA')
hin(1, 2); ansprechen(UP)
check(g.flag(F['EDLE']), 'EDLE TEESCHALE (versteckt im Schrank)')
hin(7, 5); ansprechen(UP)
raus(3, 7, 'Kloster_Kueche')
tuer(10, 16, UP, 'Kloster_Gaestehaus')
hin(2, 5); ansprechen(LEFT)
hin(6, 4); ansprechen(UP, btn=A)
check(g.flag(F['ZUGESAGT']) and g.flag(F['RIEKE_KL']), f'RIEKE sagt zu und geht ({g.flag(F["ZUGESAGT"])}, {g.flag(F["RIEKE_KL"])})')
g.shot('gaestehaus_leer')
raus(3, 8, 'Kloster_Gaestehaus')
check(g.map() == 'Kloster', f'zurück im KLOSTER: {g.map()} {g.pos()}')
sichere(g, HIER + '/spielstaende/53_kloster.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)

# ---------------------------------------------------------------- C
springe('Fennhusen_Apotheke', 5, 4, '/tmp/kloster_c.sav')     # Figuren laden erst nach einem echten Warp
for _ in range(3):
    if g.map() == 'Fennhusen_Keller': break
    ansprechen(UP); g.run(120); g.mash()
check(g.map() == 'Fennhusen_Keller' and not g.flag(F['RIEKE_BASIS']), f'RIEKE steht in der Basis: {g.map()} {g.pos()} {g.flag(F["RIEKE_BASIS"])}')
g.shot('basis_rieke')
hin(33, 11); ansprechen(UP)
check(g.flag(F['WANDLER']) and g.flag(F['RIEKE_BASIS']), 'WANDLER eingebaut, RIEKE fort')
hin(34, 12); g.run(30); g.shot('basis_wandler')
def wandler(platz):
    cb = lambda: g.u(g.sym['gMain'] + 4, 4) & ~1
    hin(34, 10); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
    for _ in range(15):                                          # Texte bis zur Teamauswahl
        if cb() == g.sym['CB2_UpdatePartyMenu'] & ~1 or g.free(): break
        g.key(A, 3, 50)
    if g.free(): return                                          # z. B. ohne Geld: kein Menü
    g.run(60); g.key(A, 3, 60)                                   # erstes POKéMON
    for _ in range(40):
        if cb() == g.sym['CB2_Overworld'] & ~1: break
        g.run(20)
    g.run(400)                                                   # Text fertig, Auswahl steht
    for _ in range(platz): g.key(DOWN, 3, 20)
    g.shot(f'wandler_menue_{platz}'); g.key(A, 3, 40)
    g.mash(btn=A)
setze_geld(5000); wandler(2)
check(geld() == 5000, f'ohne 10.000 P nichts: {geld()}')
setze_geld(30000); wandler(2)
if geld() == 30000:                                             # hatte schon die versteckte
    print('hatte schon Platz 2, nehme Platz 0', flush=True); platz = 0; wandler(0)
else: platz = 2
check(geld() == 20000, f'Wandlung kostet 10.000 P: {geld()}')
wandler(platz)
check(geld() == 20000, f'dieselbe FÄHIGKEIT noch einmal: nichts abgezogen ({geld()})')
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
