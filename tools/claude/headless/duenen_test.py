# v2.5.1: WANDERDÜNEN, SCHRIFTLESER, CHEMIKER MAIK und DÜNENRUINE ohne Fenster prüfen.
# Start: spielstaende/17_wattenhaven.sav (WATTENHAVEN (20,13) vor der Gezeitenuhr, Flut, Stand 41).
#  1. TAUCHERHAUS: SMILLA gibt KLIPPs Paket (SCHRIFTLESER im Beutel, FLAG_SCHRIFTLESER)
#  2. Weg nach Osten (35,16): MAIK sperrt, Szene, Kampf gegen sechs HIGHES ENTON (jedes beim Einwechseln
#     verwirrt), danach gehen MAIK und ENTON in die Dünen
#  3. WANDERDÜNEN: Wetter Sandsturm, MAIK (2,11) erklärt das DÜNENKRAUT, vier wilde Kämpfe nur mit Arten aus
#     der Liste (Lv 32-36)
#  4. DÜNENKRAUT (21,52) finden, zu MAIK: TM29, FLAG_MAIK_KRAUT
#  5. Ruine (12,23): drei Tafeln mit Übersetzung, Pforte bleibt zu (kein Durchgang nach oben)
#  6. -> spielstaende/18_wanderduenen.sav (vor der DÜNENRUINE)
# Mit --ohne-leser: nur Schritt 2 und 5 ohne SCHRIFTLESER (nur Punkte, keine Übersetzung), kein Spielstand.
# usage: duenen_test.py [ROM] [--ohne-leser]   Screenshots: $SHOTS/duenen/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/duenen'
os.environ.setdefault('TEXTSHOTS', 'MossdeepCity_House2_Text_Paket2,Duenen_Text_MaikEnton,Duenen_Text_MaikKraut3,'
                      'DesertRuins_Text_Links,DesertRuins_Text_Pforte,DesertRuins_Text_NurPunkte,Duenen_Text_MaikSuche')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
OHNE = '--ohne-leser' in sys.argv
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game, ROOT
from spielstand import lade, sichere
fehler = []
ITEM_SCHRIFTLESER, ITEM_DUENENKRAUT = 890, 891
PSYDUCK = 54
ERLAUBT = {27, 328, 449, 843, 140, 410, 142}   # Sandan, Knacklion, Hippopotas, Sankabuh, Kabuto, Schilterus, Aerodactyl
CONF_OFF = 0x54                                 # gBattleMons[i].volatiles.confusionTimer (Bits 0-2), aus einem Testobjekt bestimmt

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def flagnr(name):
    s = open(os.path.join(ROOT, 'include/constants/flags.h')).read()
    m = re.search(rf'#define {name}\s+FLAG_UNUSED_0x([0-9A-Fa-f]+)', s)
    if m: return int(m.group(1), 16)
    m = re.search(rf'#define {name}\s+\(FLAG_HIDDEN_ITEMS_START \+ 0x([0-9A-Fa-f]+)\)', s)
    if m: return 0x1F4 + int(m.group(1), 16)
    return int(re.search(rf'#define {name}\s+0x([0-9A-Fa-f]+)', s).group(1), 16)

def trainer_flag(name):
    n = int(re.search(rf'#define {name}\s+(\d+)', open(os.path.join(ROOT, 'include/constants/opponents.h')).read()).group(1))
    return 0x500 + n                                # TRAINER_FLAGS_START

def hat_item(item):
    """Sucht das Item in allen Taschen des Beutels (gBagPockets: Zeiger + Kapazitaet je Tasche)."""
    bp = g.sym['gBagPockets']
    for t in range(8):
        zeiger, kap = g.u(bp + 8 * t, 4), g.u(bp + 8 * t + 4, 2) & 0x3FF
        if not (0x02000000 <= zeiger < 0x04000000) or kap > 400: continue
        for i in range(kap):
            if g.u(zeiger + 4 * i, 2) == item: return True
    return False

def tuer(k, ziel):
    g.step(k)
    for _ in range(40):
        if g.map() == ziel and g.free(): break
        g.run(10)
    g.run(30)

def warte_frei(n=600, btn=A):
    for i in range(n):
        if g.free() and i > 20: return
        if g.tshots and g.overworld(): g.textshot()
        g.key(btn, 3, 14)

def cross(k, ziel):
    for _ in range(12):
        if g.map() == ziel: break
        g.step(k); g.run(5)
        if not g.free(): g.mash()
    g.run(40)

def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        if mx: g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def kampf(name):
    """Trainerkampf mit Werten 400 und voller KP; meldet je Gegner (Art, hoechster Verwirrungszaehler)"""
    gesehen = {}; folge = []; sieg = None; war = False
    for i in range(6000):
        k = not g.overworld()
        if war and not k: sieg = g.outcome()
        war = k
        if not k and not g.scripting() and i > 30: break
        if k and g.mon(1)[3]:
            a = g.sym['gBattleMons']; pers = g.u(a + g.monsize + 0x4C, 4)
            if g.mon(1)[2] > 0:
                if pers not in gesehen:
                    folge.append(pers); gesehen[pers] = [g.mon(1)[0], 0]
                    if len(folge) in (1, 6): g.run(260); g.shot(f'{name}_{len(folge)}')
                v = g.u(a + g.monsize + CONF_OFF, 1) & 7
                gesehen[pers][1] = max(gesehen[pers][1], v)
            if g.mon(0)[3]:
                if g.u(a + 4, 2) != 400:
                    for o in (2, 4, 6, 8, 10): g.cmd(f'w {a + o:x} 90'); g.cmd(f'w {a + o + 1:x} 1')
                mx = g.u(a + 46, 2); g.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 43:x} {mx >> 8:x}')
                g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 0")
                pp = g.mem(a + 37, 4); gut = [j for j in range(4) if pp[j]] or [0]
                g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {gut[(i // 40) % len(gut)]:x}")
        if g.tshots and not k: g.textshot()
        im_team = g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym['CB2_UpdatePartyMenu'] & ~1
        g.key(B if im_team else A if k or sieg is None else B, 3, 14)   # Tauschen? -> zurueck
    heilen()
    return [tuple(gesehen[p]) for p in folge], sieg

def tafel(x, y, name):
    g.goto(x, y + 1); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
    g.run(60); g.shot(f'{name}_punkte')
    warte_frei(300)

g = lade(HIER + '/spielstaende/17_wattenhaven.sav', ROM)
print('Start:', g.map(), g.pos(), 'Stand', g.var(0x404E), flush=True)

# 1. SCHRIFTLESER von SMILLA
if not OHNE:
    g.goto(31, 7); tuer(UP, 'MossdeepCity_House2')
    g.goto(4, 5); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40)
    warte_frei(600)
    check(g.flag(flagnr('FLAG_SCHRIFTLESER')) and hat_item(ITEM_SCHRIFTLESER), 'SCHRIFTLESER von SMILLA im Beutel')
    g.goto(3, 8); tuer(DOWN, 'Wattenhaven')

# 2. MAIK am Weg nach Osten
mf = trainer_flag('TRAINER_BRYAN')
check(not g.flag(mf), 'MAIK noch nicht besiegt')
g.goto(34, 16); g.shot('weg_osten')
g.step(RIGHT); g.run(30)
if g.pos() == (34, 16):                    # alter Spielstand: Karte wurde neu geladen (MAIK fehlte)
    g.run(60); g.cmd(f'k {RIGHT} 12'); g.run(40)
check(g.pos() == (35, 16) and not g.free(), f'Trigger am Weg: {g.pos()}')
for i in range(400):                       # Szene bis zum Kampf
    if not g.overworld(): break
    if g.tshots: g.textshot()
    g.key(A, 3, 14)
gesehen, sieg = kampf('maik')
warte_frei(400)
print('Gegner:', gesehen, 'Ergebnis:', sieg, flush=True)
check(len(gesehen) == 6 and all(s == PSYDUCK for s, v in gesehen), f'sechs ENTON: {gesehen}')
check(all(2 <= v <= 5 for s, v in gesehen), f'jedes ENTON beim Einwechseln verwirrt: {[v for s, v in gesehen]}')
check(sieg == 1 and g.flag(mf), 'MAIK besiegt')
check(g.flag(flagnr('FLAG_MAIK_WATT_WEG')) and not g.flag(flagnr('FLAG_MAIK_DUENE_WEG')), 'MAIK vom Weg in die Dünen')
cross(RIGHT, 'Wanderduenen')
check(g.map() == 'Wanderduenen', f'in den WANDERDÜNEN: {g.map()} {g.pos()}')
g.run(60); g.shot('duenen_eingang')

if not OHNE:
    # 3. MAIK in den Duenen, wilde Kaempfe
    g.goto(2, 12); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40); warte_frei(300)
    check(g.tcount.get('Duenen_Text_MaikSuche', 0) > 0, 'MAIK in den Dünen erklärt das DÜNENKRAUT')
    wild = []
    g.goto(8, 16)
    for j in range(600):
        if len(wild) >= 4: break
        if g.overworld():
            g.cmd(f'k {UP if j % 8 < 4 else DOWN} 10'); g.run(12)
            continue
        for _ in range(400):                       # Kampf: Art und Level merken, dann fliehen (Init. 400)
            if g.overworld(): break
            a = g.sym['gBattleMons']
            if g.mon(0)[3] and g.mon(1)[3]:
                if len(wild) == 0 or wild[-1][2] != j:
                    wild.append((g.mon(1)[0], g.mon(1)[3], j))
                    if len(wild) == 1: g.run(200); g.shot('wild_1')
                g.cmd(f'w {a + 6:x} 90'); g.cmd(f'w {a + 7:x} 1')
                g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 3")
            g.key(A, 3, 14)
        g.run(40); g.mash(btn=B); heilen()
    print('wild:', wild, flush=True)
    check(len(wild) >= 4 and all(a in ERLAUBT and 32 <= l <= 36 for a, l, _ in wild), f'wilde Arten aus der Liste, Lv 32-36: {wild}')

    # 4. DUENENKRAUT (ohne wilde Kaempfe hin und zurueck: SCHUTZ mit Level 100 an erster Stelle)
    p0 = g.u(g.sym['gPlayerPartyPtr'], 4); lv = g.u(p0 + 84, 1)
    g.cmd(f'w {p0 + 84:x} 64')
    rep = g.sb1() + g.varoff + (0x4021 - 0x4000) * 2; g.cmd(f'w {rep:x} fa'); g.cmd(f'w {rep + 1:x} 0')
    g.goto(21, 51); g.cmd(f'k {DOWN} 3'); g.run(20); g.key(A, 3, 40); warte_frei(300)
    check(hat_item(ITEM_DUENENKRAUT), 'DÜNENKRAUT gefunden')
    g.goto(2, 12); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40); warte_frei(600)
    check(g.flag(flagnr('FLAG_MAIK_KRAUT')) and not hat_item(ITEM_DUENENKRAUT) and g.tcount.get('Duenen_Text_MaikKraut3', 0) > 0,
          'MAIK hat das Kraut, TM29 erhalten')
    g.cmd(f'w {p0 + 84:x} {lv:x}')
    g.shot('maik_danach')

# 5. Ruine
g.goto(12, 24); tuer(UP, 'DesertRuins')
check(g.map() == 'DesertRuins', f'in der DÜNENRUINE: {g.map()} {g.pos()}')
g.run(60); g.shot('ruine')
tafel(5, 20, 'tafel_links'); tafel(11, 20, 'tafel_rechts'); tafel(8, 20, 'pforte')
if OHNE:
    check(g.tcount.get('DesertRuins_Text_NurPunkte', 0) >= 1 and not g.tcount.get('DesertRuins_Text_Links') and not g.tcount.get('DesertRuins_Text_Pforte'),
          f'ohne SCHRIFTLESER nur Punkte: {g.tcount}')
else:
    check(g.tcount.get('DesertRuins_Text_Links', 0) > 0 and g.tcount.get('DesertRuins_Text_Pforte', 0) > 0,
          f'Übersetzung mit SCHRIFTLESER: {g.tcount}')
g.cmd(f'k {UP} 10'); g.run(40)
check(g.pos() == (8, 21) and g.map() == 'DesertRuins', f'Pforte bleibt zu: {g.pos()}')
if not OHNE:
    g.goto(8, 28)
    sichere(g, HIER + '/spielstaende/18_wanderduenen.sav')
    print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
