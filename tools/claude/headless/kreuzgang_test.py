# v2.9: KREUZGANG (Arena 6) mit MUTTER AGNES ab spielstaende/53_kloster.sav (KLOSTER, Stand 48).
#  A  KLOSTERKIRCHE: AGNES fragt „Kämpfst du, um zu retten?“; Weg Nein (B) und Weg Ja (A) öffnen beide den
#     KREUZGANG (Stand 49, AGNES versteckt, Tür begehbar).
#  B  KREUZGANG (MAP_MOSSDEEP_CITY_GYM): Novizin, Heiligenfigur am Eingang, ein Bodenschalter dreht die Figuren,
#     ein Kreis im Boden trägt weiter. Der Weg durchs Rätsel ist das unveränderte Rätsel aus Smaragd; der Test
#     springt danach per Spielstand vor den letzten Kreis und fährt damit zu AGNES.
#  C  AGNES: Kampf (Lv 40-43), SCHWEIGEORDEN, VM KASKADE, TM GEDANKENGUT, KLOSTERLICHT (7 von 8), Stand 50;
#     danach Text, zurück in die KIRCHE, Turmschwester -> spielstaende/54_kreuzgang.sav
import sys, os, re, shutil, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/kreuzgang'
os.environ.setdefault('TEXTSHOTS', 'Kloster_Text_Agnes*,Kreuzgang_Text_Agnes*,Kreuzgang_Text_Licht*,Kreuzgang_Text_Orden*,Kreuzgang_Text_Novizin,Kloster_Text_TurmschwesterLicht')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, START, UP, DOWN, LEFT, RIGHT, Game
from spielstand import lade, sichere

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
        if im_team:                                  # POKéMON besiegt: nächstes wählen
            g.key(DOWN, 3, 20); g.key(A, 3, 30); g.key(A, 3, 30); continue
        g.key(A if k or sieg is None else B, 3, 14)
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


def hat_item(item):
    """Sucht das Item in allen Taschen des Beutels (gBagPockets: Zeiger + Kapazitaet je Tasche)."""
    bp = g.sym['gBagPockets']
    for t in range(8):
        zeiger, kap = g.u(bp + 8 * t, 4), g.u(bp + 8 * t + 4, 2) & 0x3FF
        if not (0x02000000 <= zeiger < 0x04000000) or kap > 400: continue
        for i in range(kap):
            if g.u(zeiger + 4 * i, 2) == item: return True
    return False

def figuren():
    """Positionen aller aktiven Figuren außer dem Spieler (gObjectEvents, currentCoords bei 0x10)."""
    oe, pid = g.sym['gObjectEvents'], g.u(g.sym['gPlayerAvatar'] + 5, 1)
    return sorted((g.u(oe + i * 0x24 + 0x10, 2), g.u(oe + i * 0x24 + 0x12, 2)) for i in range(16)
                  if i != pid and g.u(oe + i * 0x24, 1) & 1)

STORY, VAR_FEUER = 0x404E, 0x408B
FLAG_AGNES_WEG, FLAG_BADGE06 = 0x4B6, 0x867 + 5
HM_WATERFALL, TM_CALM_MIND = 688, 585
KG = 'MossdeepCity_Gym'

g = lade(HIER + '/spielstaende/53_kloster.sav', ROM)
print('Start:', g.map(), g.pos(), g.var(STORY), flush=True)

# ---------------------------------------------------------------- A
tuer(16, 9, UP, 'Kloster_Kirche')
hin(15, 5)
g.save(2)
ansprechen(UP, btn=B)                                  # Nein = um zu strafen
check(g.var(STORY) == 49 and g.flag(FLAG_AGNES_WEG), f'Weg Nein: Stand 49, AGNES fort ({g.var(STORY)})')
g.load(2); g.run(30)
ansprechen(UP, btn=A)                                  # Ja = um zu retten
check(g.var(STORY) == 49 and g.flag(FLAG_AGNES_WEG), f'Weg Ja: Stand 49, AGNES fort ({g.var(STORY)})')
g.shot('kirche_tuer_offen')
hin(4, 7); g.step(UP); g.run(150); g.mash()
check(g.map() == KG, f'im KREUZGANG: {g.map()} {g.pos()}')
g.shot('kreuzgang_eingang')

# ---------------------------------------------------------------- B
hin(6, 33); ansprechen(LEFT)
hin(4, 35); ansprechen(UP)
g.shot('eingang_figur')
hin(3, 31); g.shot('vor_schalter')
vorher = figuren()
hin(3, 30); g.run(120); g.mash()
for _ in range(5):                                     # ALMUT (1,30) sieht den Spieler am Schalter
    if g.free(): break
    if not g.overworld(): kaempfe.append(kampf('almut'))
    g.mash(); g.run(60)
nachher = figuren()
check(g.free() and vorher != nachher, f'Bodenschalter dreht die Figuren: {vorher} -> {nachher}')
g.shot('nach_schalter')
# Kreis im Boden (13,32) -> (21,10) neben AGNES
springe(KG, 13, 33, '/tmp/kreuzgang_b.sav')
g.step(UP); g.run(200); g.mash()
check(g.map() == KG and g.pos() == (21, 10), f'Kreis trägt zum Podest: {g.pos()}')
g.shot('podest')

# ---------------------------------------------------------------- C
feuer = g.var(VAR_FEUER)
hin(23, 8)
g.cmd(f'k {UP} 3'); g.run(20)
for _ in range(40):
    if not g.overworld(): break
    g.key(A, 3, 30)
gg, s = kampf('agnes')
print('AGNES:', gg, s, flush=True)
check(s == 1 and sorted(l for a, l in gg) == [40, 41, 42, 43], f'AGNES besiegt (Lv 40-43): {gg} {s}')
g.mash(btn=A)
check(g.flag(FLAG_BADGE06), 'SCHWEIGEORDEN (Orden 6)')
check(hat_item(HM_WATERFALL) and hat_item(TM_CALM_MIND), 'VM KASKADE und TM GEDANKENGUT im Beutel')
check(g.var(STORY) == 50, f'Stand 50: {g.var(STORY)}')
check(g.var(VAR_FEUER) == feuer + 1 == 7, f'KLOSTERLICHT zählt: {g.var(VAR_FEUER)} (vorher {feuer})')
g.shot('agnes_danach')
ansprechen(UP)
# zurück: Kreis (21,6) zum Eingang, dann in die KIRCHE
hin(21, 7); g.step(UP); g.run(200); g.mash()
check(g.map() == KG and g.pos()[1] >= 29, f'zurück am Eingang: {g.pos()}')
hin(6, 34)
for _ in range(3):
    if g.map() != KG: break
    g.step(DOWN); g.run(150); g.mash()
check(g.map() == 'Kloster_Kirche', f'zurück in der KIRCHE: {g.map()} {g.pos()}')
hin(11, 3); ansprechen(UP)
g.shot('kirche_danach')
sichere(g, HIER + '/spielstaende/54_kreuzgang.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
