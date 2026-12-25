# v2.3.10: Zimmer im Elternhaus ohne Fenster pruefen (mit Schrift in den Bildern).
# Startet aus /tmp/vor_boot.state (Grauwasser am Abend, aus durchspielen.py), laeuft ins Haus,
# die Treppe hinauf, sichert im Zimmer und startet neu ueber WEITER. Prueft: Treppe hoch und runter,
# PC (Menue mit ITEM-LAGER, Gegenstand einlagern), Bett (heilt), Foto, Fenster auf mehreren
# Story-Staenden, Fernseher, Uhr, Tisch. Screenshots: /home/claude/shots/zimmer/
# usage: zimmer_test.py ROM   (ELF= passende ELF-Datei; STATE_ROM/STATE_ELF wie in funkraum_test.py)
import sys, os
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/zimmer'
os.environ.setdefault('TEXTSHOTS', 'Grauwasser_Zimmer_Text_*,gText_PlayerHouseBootPC')
sys.argv = sys.argv[:2] + ['--nur', '-']
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/funkraum_test.py').read().split("if 'A' in NUR")[0])
import gba; gba.SHOTS = os.environ['SHOTS'][:-len('/funkraum')] if os.environ['SHOTS'].endswith('/funkraum') else os.environ['SHOTS']
os.makedirs(gba.SHOTS, exist_ok=True)
SAV = '/tmp/zimmer.sav'

def setvar(v, n):
    a = g.sb1() + g.varoff + (v - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8 & 0xFF:x}')
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def ansehen(x, y, k, name, n=3):
    g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
    g.mash(shots=(name, n))
def mon_hp(i=0): return g.u(g.sym['gParties'] + i * 100 + 86, 2)
def set_hp(n, i=0):
    a = g.sym['gParties'] + i * 100 + 86
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8 & 0xFF:x}')

def sichern(name='sichern'):                       # vor dem Boot noch ohne POKeDEX: SICHERN ist Eintrag 3
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 3")
    g.key(START, 3, 40); g.shot('startmenue'); g.key(A, 3, 60)
    for i in range(4): g.key(A, 3, 150)
    g.run(300); g.mash(btn=B); g.run(120)

def ins_zimmer():
    g.goto(8, 9); cross(UP, 'DewfordTown_House2')
    g.goto(7, 2); g.shot('erdgeschoss_treppe')
    cross(UP, 'Grauwasser_Zimmer'); g.run(30)

umziehen('/tmp/vor_boot.state', ins_zimmer, SAV)
check(g.map() == 'Grauwasser_Zimmer', f'Treppe hoch: {g.map()} {g.pos()} Stand {g.var(STORY)}')
g.step(DOWN); g.run(20); g.shot('zimmer')

# PC: einschalten, Menue, ITEM-LAGER -> ITEM ABLEGEN, zurueck, ausschalten
def pc_an():
    g.goto(0, 2); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 120); g.shot('pc_text'); g.key(A, 3, 120); g.run(60)
pc_an(); g.shot('pc_menue')
g.key(A, 3, 60); g.run(30); g.shot('pc_itemlager')          # ITEM-LAGER
g.key(DOWN, 3, 20); g.key(A, 3, 80); g.run(120); g.shot('pc_ablegen')   # ITEM ABLEGEN -> Beutel
check(cb() != g.sym['CB2_Overworld'] & ~1, f'ITEM ABLEGEN: Beutel offen (cb {cb():x})')
for i in range(3): g.key(B, 3, 120)
g.run(60); g.shot('pc_zurueck')
for i in range(3): g.key(B, 3, 60)
g.mash(btn=B); g.run(30); g.shot('pc_aus')
check(g.free() and g.map() == 'Grauwasser_Zimmer', f'PC ausgeschaltet, frei: {g.map()} {g.pos()}')
# Deko-Menue: DEKORATION -> AUFSTELLEN -> Kategorien
pc_an(); g.key(DOWN, 3, 20); g.key(DOWN, 3, 20); g.key(A, 3, 80); g.run(40); g.shot('pc_deko')
g.key(A, 3, 60); g.run(30); g.shot('pc_deko_aufstellen')
for i in range(4): g.key(B, 3, 60)
g.mash(btn=B); g.run(30)
check(g.free(), 'Deko-Menue verlassen')

ansehen(1, 2, UP, 'tisch')
ansehen(2, 2, UP, 'foto')
ansehen(4, 2, UP, 'fernseher')
ansehen(5, 2, UP, 'uhr')
for st in (0, 3, 4, 6, 14):
    setvar(STORY, st)
    ansehen(3, 2, UP, f'fenster_{st:02d}')
    if st == 4: ansehen(2, 2, UP, 'foto_4')
setvar(STORY, 3)

# Bett: KP senken, hinlegen, geheilt
hp0 = mon_hp(); set_hp(1)
g.goto(1, 6); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 150); g.shot('bett_frage'); g.key(A, 3, 60)
g.mash(shots=('bett', 3))
mx = g.u(g.sym['gParties'] + 88, 2)
check(mon_hp() == mx, f'Bett heilt: KP {mon_hp()}/{mx} (vorher {hp0}, gesenkt auf 1)')

# Treppe runter
g.goto(7, 2); cross(UP, 'DewfordTown_House2'); g.run(30)
check(g.map() == 'DewfordTown_House2' and g.pos() in ((7, 1), (7, 2)), f'Treppe runter: {g.map()} {g.pos()}')
g.step(DOWN); g.run(20); g.shot('unten')
g.goto(4, 7); cross(DOWN, 'Grauwasser')
check(g.map() == 'Grauwasser', f'Haus verlassen: {g.map()} {g.pos()}')
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine')
