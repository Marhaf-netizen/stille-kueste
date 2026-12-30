# v2.5.13.2: SALZGROTTE zwischen WINDHEIDE und FUNKHOEHE ohne Fenster pruefen.
# Start: spielstaende/30_finale_leichter.sav (Salzhoeft 10,9, Stand 33). Der Test geht durch die Windheide hinauf
# zum Felshuegel (Tuer 11,3), in die SALZGROTTE 1F, wartet dort auf einen wilden Kampf (Art aus der Tabelle),
# kaempft gegen alle fuenf Trainer (JOOST, FENJA, HAYO, MATTIS, HARM; Kaempfe mit voller KP, damit nichts
# verloren geht), geht 1F -> B1F -> B2F -> Loch (8,38) -> B3F zu ILKA (FLAG_ILKA_GROTTE), zurueck nach B2F
# und ueber B1F (39,4)/(45,4) hinauf in die FUNKHOEHE. Dort Ankunft (Stand 35), ILKA vor der Station (36),
# dann die offene Tuer in die Funkstation (MAUVILLE_CITY_GYM). Vorher wird an der Tuer der Zettel geprueft,
# solange ILKA noch nicht gefunden ist (Teil B: Flag kurz geloescht).
# Am Ende entsteht spielstaende/35_salzgrotte.sav (FUNKHOEHE vor der Station, Stand 36).
# usage: salzgrotte_test.py [ROM]   Screenshots: $SHOTS/salzgrotte/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/salzgrotte'
os.environ.setdefault('TEXTSHOTS', 'Salzgrotte_B3F_Text_Ilka*,Funkhoehe_Text_TuerZettel,Funkhoehe_Text_AnkunftZettel,Salzgrotte_1F_Text_Hauer')
ROM = sys.argv[1] if len(sys.argv) > 1 else None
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
def species(name):
    for l in open(ROOT + '/include/constants/species.h'):
        m = re.match(r'\s*SPECIES_%s\s*=\s*(\d+)' % name, l)
        if m: return int(m.group(1))
ILKA = flagnr('FLAG_ILKA_GROTTE')
TR = {n: trainernr(t) for n, t in (('JOOST', 'TRAINER_ALBERT'), ('FENJA', 'TRAINER_HOPE'), ('HAYO', 'TRAINER_SHANNON'),
                                   ('MATTIS', 'TRAINER_SAMUEL'), ('HARM', 'TRAINER_EDGAR'))}
WILD = {species(n) for n in ('ZUBAT', 'GEODUDE', 'PARAS', 'GOLBAT', 'NOSEPASS', 'CLEFAIRY', 'LUNATONE', 'SOLROCK')}
STAND = 0x404E

g = lade(HIER + '/spielstaende/30_finale_leichter.sav', ROM)
print('Start:', g.map(), g.pos(), 'Stand', g.var(STAND), flush=True)

def setflag(f, an):
    a = g.sb1() + g.flagoff + f // 8; v = g.u(a, 1)
    v = v | 1 << f % 8 if an else v & ~(1 << f % 8)
    g.cmd(f'w {a:x} {v:x}')
def schutz(n=250):   # Schutz-Schritte (VAR_REPEL_STEP_COUNT)
    a = g.sb1() + g.varoff + (0x4021 - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8:x}')
def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')
wild_art = []
def warte(limit=3000):
    """A druecken bis frei; in Kaempfen volle KP fuer den Spieler (es geht um die Karte, nicht ums Balancing)."""
    calm = 0
    for i in range(limit):
        if g.free():
            calm += 1
            if calm > 4: return True
            g.run(10); continue
        calm = 0
        if not g.overworld():
            if g.mon(0)[3] and g.mon(1)[3]:
                heilen(); a = g.sym['gBattleMons']; mx = g.u(a + 46, 2)
                g.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 43:x} {mx >> 8:x}')
                g.choose()
        elif g.tshots: g.textshot()
        g.key(A, 3, 14)
    return False
g.mash = lambda *a, **k: warte()          # goto() drueckt Kaempfe mit voller KP weg
import json
def warps():
    return {(w['x'], w['y']) for w in json.load(open(f"{ROOT}/data/maps/{g.map()}/map.json"))['warp_events']}
def hin(x, y, avoid=()):
    avoid = (set(avoid) | warps()) - {(x, y)}
    for _ in range(4):
        if g.goto(x, y, avoid) or g.pos() == (x, y): return True
        warte()
    return g.pos() == (x, y)
def durch(x, y, ziel, richtung=None):
    """Zum Warp (x, y) gehen (ggf. noch einen Schritt in richtung) und auf die Karte ziel warten."""
    start = g.map()
    g.goto(x, y, warps() - {(x, y)})
    if g.map() == start and richtung: g.step(richtung)
    for _ in range(40):
        if g.map() != start: break
        g.run(10)
    g.run(60); warte()
    check(g.map() == ziel, f'{start} -> {ziel}: {g.map()} {g.pos()}')
def trainer(name, x, y, richtung):
    hin(x, y); g.step(richtung); g.run(5); g.key(A, 3, 20); warte()
    check(g.flag(TR[name]), f'{name} besiegt (Trainerflag)')

# --- Windheide hinauf zum Felshuegel
schutz()
durch(21, 0, 'Windheide', UP)
hin(11, 4); g.shot('windheide_huegel')
check(g.var(STAND) == 34, f'Akt-2-Titel in der Windheide gesehen (Stand 34): {g.var(STAND)}')
durch(11, 3, 'Salzgrotte_1F', UP)
check(g.pos() == (18, 37), f'Ankunft auf 1F unten (18,37): {g.pos()}'); g.shot('1f_eingang')

# --- wilder Kampf auf 1F
hin(18, 33); schutz(0)
for i in range(300):
    g.step(UP if i % 2 else DOWN); g.run(4)
    if not g.overworld(): break
g.run(200)
art = g.mon(1)[0] if not g.overworld() else None
check(art in WILD, f'wildes POKeMON auf 1F aus der Tabelle: Art {art}')
g.shot('1f_wild'); warte(); schutz()

# --- 1F: Trainer, SALZHAUER, Leiter nach B1F
trainer('JOOST', 14, 17, LEFT)
trainer('FENJA', 44, 12, RIGHT)          # v2.5.13.9: FENJA steht jetzt rechts an Zeile 12
hin(43, 7); g.step(LEFT); g.key(A, 3, 20); warte()
durch(5, 6, 'Salzgrotte_B1F')
durch(22, 18, 'Salzgrotte_B2F'); g.shot('b2f')
trainer('HAYO', 12, 21, UP)
trainer('MATTIS', 36, 21, RIGHT)
durch(8, 38, 'Salzgrotte_B3F'); g.shot('b3f')
trainer('HARM', 14, 7, UP)

# --- ILKA im Kohlenstollen
check(not g.flag(ILKA), 'vor dem Gespraech: FLAG_ILKA_GROTTE nicht gesetzt')
hin(11, 19); g.step(DOWN); g.run(5); g.shot('b3f_ilka'); g.key(A, 3, 20); warte()
check(g.flag(ILKA), f'ILKA gefunden (FLAG_ILKA_GROTTE): {g.flag(ILKA)}'); g.shot('b3f_ilka_weg')

# --- zurueck und hinauf in die Funkhoehe
durch(3, 2, 'Salzgrotte_B2F')
durch(5, 10, 'Salzgrotte_B1F')
durch(45, 4, 'Funkhoehe')
check(g.pos()[1] == 21, f'vor dem Hoehlenausgang (Zeile 21): {g.pos()}'); g.shot('funkhoehe_ausgang')
hin(10, 21); warte()
check(g.var(STAND) == 35, f'Ankunft in der Funkhoehe (Stand 35): {g.var(STAND)}')

# --- Teil B: Zettel an der Tuer, solange ILKA nicht gefunden ist (Flag kurz geloescht, Karte neu betreten)
setflag(ILKA, False)
durch(11, 20, 'Salzgrotte_B1F', UP)
g.step(LEFT); g.run(10)                   # von der Leiter herunter und wieder hinauf
durch(45, 4, 'Funkhoehe')
hin(11, 8); g.step(UP); g.key(A, 3, 20); g.shot('tuer_zettel'); warte()
check(g.pos() == (11, 8), f'Tuer zu, ILKA nicht vor der Station: {g.pos()}')
setflag(ILKA, True)
durch(11, 20, 'Salzgrotte_B1F', UP)
g.step(LEFT); g.run(10)
durch(45, 4, 'Funkhoehe')

# --- ILKA vor der Station, Tuer offen
hin(11, 9); g.step(UP); g.key(A, 3, 20); warte()
check(g.var(STAND) == 36, f'ILKA vor der Station gesprochen (Stand 36): {g.var(STAND)}'); g.shot('funkhoehe_station')
hin(11, 9)
sichere(g, HIER + '/spielstaende/35_salzgrotte.sav'); print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
durch(11, 8, 'MauvilleCity_Gym', UP)

print('Kaempfe:', g.battles, flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
