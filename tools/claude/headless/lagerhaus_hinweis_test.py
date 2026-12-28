# v2.5.6: offene Kiste im LAGERHAUS sichtbar und Hinweise (Wunsch des Nutzers, 28.12.2026).
# Start: spielstaende/04_salzhoeft.sav; Story per RAM auf 26 (mit TELSE gesprochen), SUeNJE wieder unbesiegt.
#  1. Siedehaustuer bei 26: Hinweis aufs LAGERHAUS
#  2. LAGERHAUS: Bild mit der offenen Kiste (Figur OFFENE_KISTE auf (1,6)), Kampf gegen SUeNJE,
#     danach ihr Hinweis auf die Kiste; andere Kiste (3,6) zeigt auf die offene
#  3. offene Kiste ansehen -> Story 27; Siedehaustuer: Klopfen -> 28   -> spielstaende/23_lagerhaus.sav
# usage: lagerhaus_hinweis_test.py   Screenshots: $SHOTS/lagerhaus/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/lagerhaus'
os.environ.setdefault('TEXTSHOTS', 'Salzhoeft_Text_SiedehausHinweis,Salzhoeft_Lagerhaus_Text_SuenjeKiste,'
                      'Salzhoeft_Lagerhaus_Text_KistenHinweis,Salzhoeft_Lagerhaus_Text_SuenjeDefeat,Salzhoeft_Lagerhaus_Text_Helme1,Salzhoeft_Text_Klopfen1')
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
def choose_stark(self):
    a = self.sym['gBattleMons']
    if self.u(a + 4, 2) != 400:
        for o in (2, 4, 6, 8, 10): self.cmd(f'w {a + o:x} 90'); self.cmd(f'w {a + o + 1:x} 1')
    mx = self.u(a + 46, 2); self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    self.cmd(f"w {self.sym['gActionSelectionCursor']:x} 0")
    _choose(self)
Game.choose = choose_stark
STORY = 0x404E
def setze_story(v):
    a = g.sb1() + g.varoff + (STORY - 0x4000) * 2; g.cmd(f'w {a:x} {v:x}'); g.cmd(f'w {a + 1:x} 0')
def talk(x, y, k):
    g.goto(x, y); g.run(20)
    soll = {DOWN: 1, UP: 2, LEFT: 3, RIGHT: 4}[k]
    for _ in range(3):                                  # nur drehen, bis die Blickrichtung stimmt
        if g.u(g.sym['gObjectEvents'] + 0x18, 1) & 15 == soll: break
        g.cmd(f'k {k} 3'); g.run(20)
    g.key(A, 3, 40); g.mash(); g.run(20)

g = lade(HIER + '/spielstaende/04_salzhoeft.sav')
F = trainer_flag('TRAINER_GRUNT_AQUA_HIDEOUT_4')
adr = g.sb1() + g.flagoff + F // 8
g.cmd(f'w {adr:x} {g.u(adr, 1) & ~(1 << F % 8) & 0xFF:x}')
setze_story(26)
check(g.var(STORY) == 26 and not g.flag(F), 'Story 26, SUeNJE unbesiegt')
talk(17, 14, UP)
check(g.tcount.get('Salzhoeft_Text_SiedehausHinweis', 0) > 0, 'Siedehaustuer bei 26: Hinweis aufs LAGERHAUS')
g.goto(5, 14)
for _ in range(12):
    if g.map() == 'Salzhoeft_Lagerhaus': break
    g.step(UP); g.run(5)
g.run(40)
g.goto(4, 4); g.run(20); g.shot('kiste_sichtbar')
talk(2, 4, DOWN)
check(g.flag(F), 'SUeNJE besiegt')
talk(2, 4, DOWN)   # noch einmal ansprechen
check(g.tcount.get('Salzhoeft_Lagerhaus_Text_SuenjeKiste', 0) > 0, 'SUeNJE zeigt auf die offene Kiste')
talk(3, 5, DOWN)
check(g.tcount.get('Salzhoeft_Lagerhaus_Text_KistenHinweis', 0) > 0, 'andere Kiste zeigt auf die offene Kiste')
talk(1, 3, DOWN)   # offene Kiste steht auf (1,4) im Gang
check(g.var(STORY) == 27, f'offene Kiste angesehen: Story {g.var(STORY)}')
g.goto(15, 2)
for _ in range(12):
    if g.map() == 'Salzhoeft': break
    g.step(RIGHT); g.run(5)
g.run(60)
talk(17, 14, UP)
check(g.var(STORY) == 28, f'Klopfen an der Siedehaustuer: Story {g.var(STORY)}')
sichere(g, HIER + '/spielstaende/23_lagerhaus.sav')
print('Fehler:', fehler if fehler else 'keine', flush=True)
