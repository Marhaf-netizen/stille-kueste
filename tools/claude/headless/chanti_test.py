# v2.5.16: NIEDLICH-TRAINERIN CHANTI im Uhlenwald (14,9) ab spielstaende/10_julian.sav.
# Kampf gegen PUMMELUFF Lv 14, PII Lv 14, FEELINARA Lv 16, danach Geschenk EVOLI Lv 10 ins Team,
# Text danach, kein zweites Geschenk.  -> spielstaende/44_chanti.sav
# usage: chanti_test.py [ROM]   Screenshots: $SHOTS/chanti/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/chanti'
os.environ.setdefault('TEXTSHOTS', 'Uhlenwald_Text_Chanti*')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
import re
DEX_SEEN, DEX_CAUGHT = 13720, 13849
fehler = []
g = None
# (Hilfen wie in julian_christian_test.py)

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def trainer_flag(name):
    for l in open(os.path.join(HIER, '../../../include/constants/opponents.h')):
        m = re.match(rf'#define {name}\s+(\d+)', l)
        if m: return 0x500 + int(m.group(1))

def dex(o, nr): return g.u(g.sb1() + o + (nr - 1) // 8, 1) >> ((nr - 1) % 8) & 1

def team():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return n, p

def heilen():
    n, p = team()
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def team_auffuellen():
    """Team mit Kopien des ersten POKeMON auf 6 auffuellen (andere PID, damit keine echten Doppel)."""
    n, p = team()
    erstes = g.mem(p, 100)
    for i in range(n, 6):
        for k, b in enumerate(erstes):
            g.cmd(f'w {p + i * 100 + k:x} {b:x}')
    g.cmd(f"w {g.u(g.sym['gPlayerPartyCountPtr'], 4):x} 6")

def cross(k, ziel):
    for _ in range(10):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()

def kampf_und_skript(name):
    """Kampf ausfechten (eigenes POKeMON mit Werten 400), danach Skript mit B (Nein beim Spitznamen)."""
    gegner = []; sieg = None; war = False
    for i in range(4000):
        kampf = not g.overworld()
        if war and not kampf: sieg = g.outcome()
        war = kampf
        if not kampf and not g.scripting() and i > 30: break
        if kampf and g.mon(1)[3]:
            art = g.mon(1)[0]
            if art not in gegner:
                gegner.append(art); g.run(400); g.shot(f'{name}_kampf_{len(gegner)}')
            if g.mon(0)[3]:
                a = g.sym['gBattleMons']
                if g.u(a + 4, 2) != 400:                           # Funktionstest: Werte 400 im Kampf
                    for o in (2, 4, 6, 8, 10): g.cmd(f'w {a + o:x} 90'); g.cmd(f'w {a + o + 1:x} 1')
                g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 0")      # immer KAMPF
                pp = g.mem(a + 37, 4); gut = [k for k in range(4) if pp[k]] or [0]
                g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {gut[(i // 40) % len(gut)]:x}")
        if g.tshots and not kampf: g.textshot()
        if os.environ.get('DEBUG') and i % 100 == 0: g.shot(f'{name}_dbg_{i:04d}')
        im_team = g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym['CB2_UpdatePartyMenu'] & ~1
        g.key(B if im_team else A if kampf or sieg is None else B, 3, 14)   # Tauschen? -> zurueck
    heilen()
    return gegner, sieg

PUMMELUFF, PII, FEELINARA, EVOLI = 39, 173, 700, 133
FLAG_CHANTI_EVOLI = 0x49A

g = lade(HIER + '/spielstaende/10_julian.sav', ROM)
print('Start:', g.map(), g.pos(), flush=True)
n0, _ = team()
flag = trainer_flag('TRAINER_CLARISSA')
# Figuren kommen aus dem Spielstand: einmal in den Deichweg und zurueck, damit CHANTI geladen wird
def hin(x, y):
    for _ in range(40):
        if g.pos() == (x, y): return
        if not g.free(): kampf_und_skript('weg'); g.mash(btn=B)
        else: g.goto(x, y, tries=4)
hin(0, 26); cross(LEFT, 'Deichweg'); cross(RIGHT, 'Uhlenwald')
check(g.map() == 'Uhlenwald', f'im Uhlenwald: {g.map()} {g.pos()}')
heilen()
hin(16, 11); heilen()
check(not g.flag(flag), 'CHANTI noch nicht besiegt')
g.step(UP); g.run(20); g.step(UP); g.run(60)        # (16,9): CHANTI sieht den Spieler
g.shot('chanti_lichtung')
gegner, sieg = kampf_und_skript('chanti')
g.mash(btn=B)
print('Gegner:', gegner, 'Ergebnis:', sieg, flush=True)
check(gegner == [PUMMELUFF, PII, FEELINARA], f'Gegner PUMMELUFF, PII, FEELINARA: {gegner}')
check(sieg == 1 and g.flag(flag), 'CHANTI besiegt')
check(g.flag(FLAG_CHANTI_EVOLI), 'FLAG_CHANTI_EVOLI: EVOLI geschenkt')
check(dex(DEX_CAUGHT, EVOLI), 'EVOLI im Pokedex gefangen')
check(dex(DEX_SEEN, FEELINARA) and not dex(DEX_CAUGHT, FEELINARA), 'FEELINARA nur gesehen')
n, p = team()
a = p + (n - 1) * 100
check(n == n0 + 1, f'EVOLI im Team: {n0} -> {n}')
check(g.u(a + 84, 1) == 10, f'EVOLI auf Lv 10: {g.u(a + 84, 1)}')
# nochmal ansprechen: Text danach, kein zweites Geschenk
x, y = g.pos()
print('nach dem Kampf:', g.map(), (x, y), flush=True)
# CHANTI ist beim Sehen zum Spieler gelaufen und steht jetzt links neben ihm
g.cmd(f'k {LEFT} 3'); g.run(20); g.key(A, 3, 60); g.mash(btn=B)
n2, _ = team()
check(n2 == n and g.free(), 'Text danach, kein zweites Geschenk')
g.step(DOWN); g.run(30)
sichere(g, HIER + '/spielstaende/44_chanti.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
