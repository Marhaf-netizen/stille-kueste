# v2.5.5: Korrekturen (Wuensche des Nutzers, 28.12.2026), Test-ROM aus vater_testrom.sh (Sprung per gVaterTestWarp).
# Start: spielstaende/04_salzhoeft.sav (Trittbrett-Quest abgeschlossen, POKeMON des Vaters im Team).
#  A. Kellerszene noch einmal (VAR_TRITTBRETT auf 3, Sprung in den Keller): nach dem Kampf liegt HINNERK
#     am Boden (OBJ_EVENT_GFX_HINNERK_LIEGT statt des alten Mannes), Bild davon
#  B. EP-TEILER im Labor: Ball auf (16,12), von (16,11) aufheben, Flag und Beutel pruefen
#  C. Suedrand von ANKERBRUECK: Bilder vom neuen Ufer und vom Brueckenende
# usage: korrekturen_v255_test.py   Screenshots: $SHOTS/v255/   -> spielstaende/22_ep_teiler.sav
import sys, os, re, struct
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/v255'
os.environ.setdefault('ELF', '/tmp/v2315t.elf')
os.environ.setdefault('TEXTSHOTS', 'Fennhusen_Keller_Text_Still,Fennhusen_Keller_Text_Lorenzen1')
ROM = '/tmp/v2315t.gba'
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game, ROOT
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
_choose = Game.choose
def choose_stark(self):
    a = self.sym['gBattleMons']
    if self.u(a + 4, 2) != 400:
        for o in (2, 4, 6, 8, 10): self.cmd(f'w {a + o:x} 90'); self.cmd(f'w {a + o + 1:x} 1')
    mx = self.u(a + 46, 2); self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    self.cmd(f"w {self.sym['gActionSelectionCursor']:x} 0")
    _choose(self)
Game.choose = choose_stark
EV = open(os.path.join(ROOT, 'include/constants/event_objects.h')).read()
def gfx_nr(name):
    i = EV.index('enum'); n = 0
    for l in EV[i:].split('\n')[1:]:
        m = re.match(r'\s*(OBJ_EVENT_GFX_\w+)', l)
        if m:
            if m.group(1) == name: return n
            n += 1
FL = open(os.path.join(ROOT, 'include/constants/flags.h')).read()
def flagnr(name):
    m = re.search(rf'#define {name}\s+FLAG_UNUSED_0x([0-9A-Fa-f]+)', FL); return int(m.group(1), 16)
ITEMS = {n: int(v) for n, v in re.findall(r'(ITEM_\w+) = (\d+),', open(ROOT + '/include/constants/items.h').read())}
def sb2(): return g.u(g.sym['gSaveBlock2Ptr'], 4)
def anzahl(item):
    key = g.u(sb2() + 0xAC, 2); n = 0
    for p in range(5):
        a = g.sym['gBagPockets'] + 8 * p; adr, cap = g.u(a, 4), g.u(a + 4, 2) & 0x3FF; m = g.mem(adr, 4 * cap)
        n += sum((m[4 * i + 2] | m[4 * i + 3] << 8) ^ key for i in range(cap) if m[4 * i] | m[4 * i + 1] << 8 == item)
    return n
def objekte():
    a = g.sym['gObjectEvents']; r = []
    for i in range(16):
        d = g.mem(a + i * 0x24, 0x24)
        if d[0] & 1: r.append(struct.unpack('<H', d[4:6])[0])
    return r
def springe(karte, x, y):
    gr, nu = {v: k for k, v in g.maps.items()}[karte]; a = g.sym['gVaterTestWarp']
    for i, v in enumerate((gr + 1, nu, x, y)): g.cmd(f'w {a + i:x} {v:x}')
    for _ in range(60):
        g.run(10)
        if g.map() == karte: break
    g.run(30)

g = lade(HIER + '/spielstaende/04_salzhoeft.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
TRITT = 0x40DB
LIEGT = gfx_nr('OBJ_EVENT_GFX_HINNERK_LIEGT')
# A. Szene
a = g.sb1() + g.varoff + (TRITT - 0x4000) * 2
g.cmd(f'w {a:x} 3'); g.cmd(f'w {a + 1:x} 0')
springe('Fennhusen_Keller', 9, 2)
check(g.map() == 'Fennhusen_Keller', f'im Keller: {g.map()}')
gesehen = False
for i in range(3000):
    if LIEGT in objekte() and g.overworld():
        if not gesehen:
            g.run(30); g.shot('a_hinnerk_liegt'); gesehen = True
    if g.var(TRITT) == 4 and g.free(): break
    if g.overworld():
        g.key(A, 3, 10)
    else:
        g.mash(limit=3000)
gesehen = gesehen or g.tcount.get('Fennhusen_Keller_Text_Still', 0) > 0
check(gesehen, 'HINNERK liegt nach dem Kampf als eigene Figur (Forscher am Boden) im Keller')
check(g.var(TRITT) == 4, f'Szene vorbei: VAR_TRITTBRETT = {g.var(TRITT)}')
# B. EP-TEILER
F = flagnr('FLAG_ITEM_EP_TEILER')
n0 = anzahl(ITEMS['ITEM_EXP_SHARE'])
check(not g.flag(F), 'EP-TEILER noch nicht aufgehoben')
g.goto(16, 11); g.cmd(f'k {DOWN} 3'); g.run(20); g.shot('b_vor_ball')
g.key(A, 3, 60); g.run(60); g.shot('b_ep_teiler_text')
g.mash(btn=A); g.run(30)
check(g.flag(F) and anzahl(ITEMS['ITEM_EXP_SHARE']) == n0 + 1, f'EP-TEILER im Beutel ({n0} -> {anzahl(ITEMS["ITEM_EXP_SHARE"])})')
sichere(g, HIER + '/spielstaende/22_ep_teiler.sav')
# C. Ankerbrueck Sued
springe('Ankerbrueck', 10, 33); g.run(60); g.shot('c_ufer_bruecke')
g.goto(13, 36); g.run(30); g.shot('c_ufer_rechts')
g.goto(9, 32); g.goto(4, 31); g.run(30); g.shot('c_ufer_links')
check(g.pos() == (4, 31), f'Uferzeile 31 begehbar: {g.pos()}')
print('Fehler:', fehler if fehler else 'keine', flush=True)
