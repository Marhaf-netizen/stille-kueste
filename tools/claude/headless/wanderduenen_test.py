# v2.5.1: WANDERDUENEN, SCHRIFTLESER, DUENENRUINE und CHEMIKER MAIK ohne Fenster pruefen.
# Start: spielstaende/17_wattenhaven.sav (WATTENHAVEN (20,13) vor der Gezeitenuhr, Flut, Stand 41).
#  1. TAUCHERHAUS: SMILLA, KLIPP funkt, SCHRIFTLESER im Beutel
#  2. Weg nach Osten: MAIK sperrt (Trigger x 36), Szene, Kampf gegen sechs HIGHES ENTON (verwirrt beim Einwechseln),
#     danach treten MAIK und ENTON auf die Lichtung
#  3. WANDERDUENEN: Kartenuebergang, Sandsturm, wilde POKeMON nur aus der Liste
#  4. DUENENRUINE: Tafel mit Punkten und Uebersetzung, Pforte bleibt zu
#  5. DUENENKRAUT (36,3) finden, MAIK geben: TM PSYCHOKINESE
#  6. -> spielstaende/18_wanderduenen.sav (WATTENHAVEN vor MAIK auf der Lichtung)
# usage: wanderduenen_test.py [ROM]   Screenshots: $SHOTS/wanderduenen/
import sys, os, re, json, struct
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/wanderduenen'
os.environ.setdefault('TEXTSHOTS', 'MossdeepCity_House2_Text_Funk,Wattenhaven_Text_MaikIntro,DesertRuins_Text_Tafel1,'
                      'DesertRuins_Text_PforteZu,Wattenhaven_Text_MaikKraut3')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game, ROOT
from spielstand import lade, sichere
fehler = []
STORY = 0x404E
WILD = {27, 328, 449, 843, 140, 410, 142}      # Sandan, Knacklion, Hippopotas, Sankabuh, Kabuto, Schilterus, Aerodactyl

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

FLAGS = open(os.path.join(ROOT, 'include/constants/flags.h')).read()
def flagnr(name):
    m = re.search(rf'#define {name}\s+FLAG_UNUSED_0x([0-9A-Fa-f]+)', FLAGS)
    if m: return int(m.group(1), 16)
    m = re.search(rf'#define {name}\s+\(FLAG_HIDDEN_ITEMS_START \+ 0x([0-9A-Fa-f]+)\)', FLAGS)
    return 0x1F4 + int(m.group(1), 16)
def trainer_flag(name):
    m = re.search(rf'#define {name}\s+(\d+)', open(os.path.join(ROOT, 'include/constants/opponents.h')).read())
    return 0x500 + int(m.group(1))

# Zeichensatz fuer Kampftexte
CHARS = {}
for l in open(os.path.join(ROOT, 'charmap.txt'), encoding='utf-8'):
    m = re.match(r"^'(.)'\s*=\s*([0-9A-F]{2})\s*$", l)
    if m: CHARS.setdefault(int(m.group(2), 16), m.group(1))
def kampftext():
    b = g.mem(g.sym['gDisplayedStringBattle'], 120)
    return ''.join(CHARS.get(c, ' ') if c != 0xFF else '|' for c in b).split('|')[0]

_choose = Game.choose
def choose_stark(self):              # Funktionstest: eigenes POKeMON im Kampf mit Werten 400
    a = self.sym['gBattleMons']
    if self.u(a + 4, 2) != 400:
        for o in (2, 4, 6, 8, 10): self.cmd(f'w {a + o:x} 90'); self.cmd(f'w {a + o + 1:x} 1')
    mx = self.u(a + 46, 2); self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    self.cmd(f"w {self.sym['gActionSelectionCursor']:x} 0")
    _choose(self)
Game.choose = choose_stark

def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def warte_frei(n=600, btn=A):
    for i in range(n):
        if g.free() and i > 20: return
        if g.tshots and g.overworld(): g.textshot()
        g.key(btn, 3, 14)

def tuer(k, ziel):
    g.step(k)
    for _ in range(40):
        if g.map() == ziel and g.free(): break
        g.run(10)
    g.run(30)

def cross(k, ziel):
    for _ in range(12):
        if g.map() == ziel: break
        g.step(k); g.run(5)
        if not g.free(): g.mash()
    g.run(40)

g = lade(HIER + '/spielstaende/17_wattenhaven.sav', ROM)
print('Start:', g.map(), g.pos(), 'Stand', g.var(STORY), flush=True)
check(g.map() == 'Wattenhaven' and g.var(STORY) == 41, f'Start in WATTENHAVEN, Stand 41: {g.map()} {g.var(STORY)}')

# 1. TAUCHERHAUS
g.goto(31, 7); tuer(UP, 'MossdeepCity_House2')
g.goto(4, 5); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40)
warte_frei(800)
check(g.flag(flagnr('FLAG_SCHRIFTLESER')), 'KLIPP hat gefunkt, SCHRIFTLESER erhalten')
g.goto(3, 8); tuer(DOWN, 'Wattenhaven')

# 2. MAIK
heilen()
g.goto(35, 16); g.run(10); g.shot('maik_vorher')
g.step(RIGHT); g.run(30)
verwirrt = [0]; texte = set()
_key = Game.key
def key_mit_text(self, k, hold=4, wait=12):     # Kampftexte mitlesen
    if self.u(self.sym['gMain'] + 4, 4) & ~1 == self.sym['CB2_UpdatePartyMenu'] & ~1:
        k = B                                      # Frage „Wechseln?“ nach einem K.O.: im Menue zurueck
    _key(self, k, hold, wait)
    if not self.overworld():
        t = kampftext()
        if t not in texte:
            texte.add(t)
            if 'verwirrt' in t:
                verwirrt[0] += 1
                if verwirrt[0] == 1: self.shot('kampf_verwirrt')
Game.key = key_mit_text
for i in range(3):
    warte_frei(300)
    if not g.overworld() or g.flag(trainer_flag('TRAINER_TYRON')): break
g.mash(limit=6000)
Game.key = _key
verwirrt = verwirrt[0]
g.mash(); g.run(30)
check(g.flag(trainer_flag('TRAINER_TYRON')), 'MAIK besiegt')
check(verwirrt >= 3, f'Texte mit „verwirrt“ im Kampf: {verwirrt}')
print('  Beispiele:', [t for t in texte if 'verwirrt' in t][:3], flush=True)
g.shot('maik_danach')

# 3. WANDERDUENEN
g.goto(47, 16)
cross(RIGHT, 'Wanderduenen')
check(g.map() == 'Wanderduenen', f'in den WANDERDUENEN: {g.map()} {g.pos()}')
wetter = g.u(g.sym['gWeatherPtr'], 4) if 'gWeatherPtr' in g.sym else 0
g.run(60); g.shot('duenen_start')
wild = []
for i in range(60):
    if len(wild) >= 5: break
    vorher = len(g.battles)
    try: g.goto(14 + (i % 2) * 10, 20 + (i // 2 % 3) * 3)
    except RuntimeError: pass
    for b in g.battles[vorher:]:
        if len(b) > 2 and b[2]: wild.append(b[2])
    heilen()
print('wilde Arten:', wild, flush=True)
check(len(wild) >= 2, f'wilde Kaempfe in den Duenen: {wild}')
check(all(w in WILD for w in wild), f'nur Arten aus der Liste: {[w for w in wild if w not in WILD]}')

# 4. DUENENRUINE
g.goto(26, 8); tuer(UP, 'DesertRuins')
check(g.map() == 'DesertRuins', f'in der DUENENRUINE: {g.map()} {g.pos()}')
g.goto(5, 21); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
g.shot('tafel_punkte')
warte_frei(400)
check(g.tcount.get('DesertRuins_Text_Tafel1', 0) > 0, 'Tafel 1 mit Uebersetzung')
g.goto(8, 21); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
warte_frei(400)
g.step(UP); g.run(40)
check(g.map() == 'DesertRuins' and g.pos() == (8, 21), f'Pforte bleibt zu: {g.map()} {g.pos()}')
g.goto(8, 29); tuer(DOWN, 'Wanderduenen')

# 5. DUENENKRAUT
kraut = flagnr('FLAG_HIDDEN_ITEM_ROUTE_128_HEART_SCALE_2')
g.goto(36, 4); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40); g.mash()
check(g.flag(kraut), 'DUENENKRAUT gefunden')
g.goto(0, 16); cross(LEFT, 'Wattenhaven')
g.goto(38, 16); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40)
warte_frei(600)
check(g.flag(flagnr('FLAG_MAIK_KRAUT')), 'DUENENKRAUT abgegeben, TM PSYCHOKINESE')
g.shot('maik_kraut')
sichere(g, HIER + '/spielstaende/18_wanderduenen.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
