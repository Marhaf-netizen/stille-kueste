# v2.5.3: Zeichen der TIEFE pruefen: Kampfuebergang, Trainerbild, Figur in der Oberwelt.
# Start: spielstaende/04_salzhoeft.sav (Salzhoeft, SUeNJE im Lagerhaus schon besiegt).
#  1. Trainer-Flag von SUeNJE (TRAINER_GRUNT_AQUA_HIDEOUT_4) loeschen, ins Lagerhaus
#  2. Screenshot der Figur (AQUA_MEMBER_F mit T-Anker auf dem Kopftuch)
#  3. ansprechen: Kampfuebergang B_TRANSITION_AQUA mit Zeichen der TIEFE (mehrere Bilder),
#     Trainerbild im Kampf, Kampf gewinnen; danach -> spielstaende/20_tiefe_zeichen.sav
# usage: tiefe_zeichen_test.py   Screenshots: $SHOTS/tiefe/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/tiefe'
from gba import A, B, UP, DOWN, LEFT, RIGHT, START, Game, ROOT
from spielstand import lade, sichere
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def trainer_flag(name):
    t = open(os.path.join(ROOT, 'include/constants/opponents.h')).read()
    m = re.search(rf'#define {name}\s+(\w+)', t); v = m.group(1)
    if not v.isdigit(): v = re.search(rf'#define {v}\s+(\d+)', t).group(1)
    return 0x500 + int(v)
_choose = Game.choose
def choose_stark(self):              # Funktionstest: eigenes POKeMON im Kampf mit Werten 400
    a = self.sym['gBattleMons']
    if self.u(a + 4, 2) != 400:
        for o in (2, 4, 6, 8, 10): self.cmd(f'w {a + o:x} 90'); self.cmd(f'w {a + o + 1:x} 1')
    mx = self.u(a + 46, 2); self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    self.cmd(f"w {self.sym['gActionSelectionCursor']:x} 0")
    _choose(self)
Game.choose = choose_stark

g = lade(HIER + '/spielstaende/04_salzhoeft.sav')
print('Start:', g.map(), g.pos(), flush=True)
F = trainer_flag('TRAINER_GRUNT_AQUA_HIDEOUT_4')
adr = g.sb1() + g.flagoff + F // 8
g.cmd(f'w {adr:x} {g.u(adr, 1) & ~(1 << F % 8) & 0xFF:x}')
check(not g.flag(F), 'SUeNJE wieder unbesiegt (Trainer-Flag geloescht)')
g.goto(5, 14)
for _ in range(12):
    if g.map() == 'Salzhoeft_Lagerhaus': break
    g.step(UP); g.run(5)
g.run(20)
check(g.map() == 'Salzhoeft_Lagerhaus', f'im Lagerhaus: {g.map()} {g.pos()}')
g.run(60); print('Eingang:', g.pos(), g.free(), g.flag(F), flush=True)
g.shot('01_suenje_oberwelt')      # SUeNJE sieht den Spieler am Eingang und kommt heran
weg = g.goto(2, 4, stop=lambda: not g.free())
print('Weg:', weg, g.pos(), g.free(), flush=True)
g.shot('01b_vor_suenje')
if g.free():
    g.cmd(f'k {DOWN} 3'); g.run(20); g.key(A, 3, 10)
# Intro-Text wegdruecken, bis der Uebergang laeuft; dann alle 5 Bilder einen Screenshot
def kampf(): return not g.overworld()
def uebergang():
    tasks = g.mem(g.sym['gTasks'], 16 * 40)
    return any(tasks[k*40+4] and int.from_bytes(tasks[k*40:k*40+4], 'little') & ~1 == g.sym['Task_BattleTransition'] & ~1
               for k in range(16))
richt = [DOWN, DOWN, DOWN, DOWN]
for i in range(600):
    if uebergang() or kampf(): break
    if g.free() and i % 20 == 19:
        g.cmd(f'k {richt[(i // 20) % 4]} 2'); g.run(10)
    g.key(A, 2, 4)
    for _ in range(6):
        if uebergang(): break
        g.run(1)
print('Abbruch bei', i, 'uebergang', uebergang(), 'kampf', kampf(), hex(g.u(g.sym['gMain'] + 4, 4)), flush=True)
n = 0
while uebergang() and n < 40:
    g.shot(f'02_uebergang_{n:02d}'); n += 1; g.run(5)
check(n >= 3, f'Kampfuebergang in {n} Bildern festgehalten')
for i in range(400):
    if g.u(g.sym['gBattleTypeFlags'], 4) and g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym['BattleMainCB2'] & ~1: break
    g.run(2)
g.run(150); g.shot('03_trainerbild')
g.mash(limit=6000)
g.run(60)
check(g.flag(F), 'Kampf gegen SUeNJE gewonnen')
check(g.map() == 'Salzhoeft_Lagerhaus' and g.free(), f'zurueck in der Oberwelt: {g.map()} {g.pos()}')
g.shot('04_danach')
sichere(g, HIER + '/spielstaende/20_tiefe_zeichen.sav')
print('Fehler:', fehler if fehler else 'keine', flush=True)
