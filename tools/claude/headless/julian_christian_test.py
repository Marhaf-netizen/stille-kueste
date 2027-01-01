# v2.3.18: Zwei freiwillige Trainer ohne Fenster pruefen.
# A: ASS-TRAINER JULIAN im Uhlenwald (Nische links, 6,19) ab spielstaende/02_deichweg.sav: Kampf gegen
#    BAUZ Lv 15 und ARBORETOSS Lv 17, danach Geschenk BAUZ Lv 5 (Spieler als OT) ins Team, Zufallstexte.
#    -> spielstaende/10_julian.sav
# B: wie A, aber mit vollem Team (6 POKeMON): das BAUZ geht in den PC.
# C: TISCHTENNISSPIELER CHRISTIAN auf der Funkhoehe (19,2) ab spielstaende/05_funkhoehe.sav: Kampf gegen RELAXO Lv 29.
#    -> spielstaende/11_christian.sav
# Pokedex: BAUZ gefangen, ARBORETOSS und RELAXO nur gesehen.
# usage: julian_christian_test.py [ROM] [A|B|C ...]   Screenshots: $SHOTS/julian_christian/
import sys, os, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/julian_christian'
os.environ.setdefault('TEXTSHOTS', 'Uhlenwald_Text_Julian*,Funkhoehe_Text_Christian*,Zufall_Text_Julian*,Zufall_Text_Christian*')
ARGS = sys.argv[1:]
ROM = next((a for a in ARGS if a.endswith('.gba')), None)
TEILE = [a for a in ARGS if a in ('A', 'B', 'C')] or ['A', 'B', 'C']
from gba import A, B, UP, DOWN, LEFT, RIGHT, Game
from spielstand import lade, sichere
DEX_SEEN, DEX_CAUGHT = 13720, 13849
BAUZ, ARBORETOSS, RELAXO = 722, 723, 143          # nationale Nummern
fehler = []
g = None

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

def julian(voll):
    global g
    g = lade(HIER + '/spielstaende/02_deichweg.sav', ROM)
    print('Start:', g.map(), g.pos(), flush=True)
    if voll: team_auffuellen()
    n0, _ = team()
    flag = trainer_flag('TRAINER_YASU')
    g.goto(23, 27); cross(RIGHT, 'Uhlenwald')
    check(g.map() == 'Uhlenwald', f'im Uhlenwald: {g.map()} {g.pos()}')
    heilen()
    g.goto(7, 16); heilen()
    if not voll: g.shot('julian_nische')
    check(not g.flag(flag), 'JULIAN noch nicht besiegt')
    g.step(LEFT); g.run(60)                                 # (7,16) -> (6,16): JULIAN sieht den Spieler
    gegner, sieg = kampf_und_skript('julian' + ('_voll' if voll else ''))
    g.mash(btn=B)
    print('Gegner:', gegner, 'Ergebnis:', sieg, flush=True)
    check(len(gegner) == 2, f'zwei Gegner (BAUZ, ARBORETOSS): {gegner}')
    check(sieg == 1 and g.flag(flag), 'JULIAN besiegt')
    check(g.flag(0x278), 'FLAG_JULIAN_BAUZ: BAUZ geschenkt')
    check(dex(DEX_CAUGHT, BAUZ), 'BAUZ im Pokedex gefangen')
    check(dex(DEX_SEEN, ARBORETOSS) and not dex(DEX_CAUGHT, ARBORETOSS), 'ARBORETOSS nur gesehen')
    n, p = team()
    if voll:
        check(n == 6, f'Team bleibt voll: {n}')
    else:
        a = p + (n - 1) * 100
        ot_team = g.u(a + 4, 4); ot_spieler = g.u(g.u(g.sym['gSaveBlock2Ptr'], 4) + 0x0A, 4)
        check(n == n0 + 1, f'BAUZ im Team: {n0} -> {n}')
        check(g.u(a + 84, 1) == 5, f'BAUZ auf Lv 5: {g.u(a + 84, 1)}')
        check(ot_team == ot_spieler, f'Spieler ist Originaltrainer: {ot_team:x} / {ot_spieler:x}')
    # nochmal ansprechen: Zufallstext, kein zweites Geschenk
    for i in range(2):
        g.cmd(f'k {DOWN} 3'); g.run(20); g.key(A, 3, 60); g.mash(btn=B)
    n2, _ = team()
    check(n2 == n and g.free(), 'Zufallstexte danach, kein zweites Geschenk')
    if not voll:
        g.step(RIGHT); g.run(30)
        sichere(g, HIER + '/spielstaende/10_julian.sav')
        print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
    else:
        g.shot('julian_voll_danach')
    g.p.kill()

def christian():
    global g
    g = lade(HIER + '/spielstaende/05_funkhoehe.sav', ROM)
    print('Start:', g.map(), g.pos(), flush=True)
    flag = trainer_flag('TRAINER_TAKASHI')
    if g.map() != 'Funkhoehe':
        g.goto(4, 19) if g.map() == 'MauvilleCity_Gym' else None
        for _ in range(4):
            if g.map() == 'Funkhoehe': break
            g.step(DOWN); g.run(80); g.mash()
    check(g.map() == 'Funkhoehe', f'auf der Funkhoehe: {g.map()} {g.pos()}')
    # Figuren kommen aus dem Spielstand: einmal ins Center und zurueck, damit CHRISTIAN geladen wird
    g.goto(7, 14); g.step(UP); g.run(80); g.mash()   # v2.6.1: Center-Tuer seit v2.5.13.4 auf (7,13)
    print('im Center:', g.map(), g.pos(), flush=True)
    for _ in range(4):
        if g.map() == 'Funkhoehe': break
        g.step(DOWN); g.run(80); g.mash()
    check(g.map() == 'Funkhoehe', f'wieder auf der Funkhoehe: {g.map()} {g.pos()}')
    heilen()
    g.goto(19, 7); heilen(); g.shot('christian_wiese')
    check(not g.flag(flag), 'CHRISTIAN noch nicht besiegt')
    g.step(UP); g.run(20); g.step(UP); g.run(60)            # (19,5): CHRISTIAN sieht den Spieler
    gegner, sieg = kampf_und_skript('christian')
    g.mash(btn=B)
    print('Gegner:', gegner, 'Ergebnis:', sieg, flush=True)
    check(gegner == [RELAXO], f'Gegner RELAXO: {gegner}')
    check(sieg == 1 and g.flag(flag), 'CHRISTIAN besiegt')
    check(dex(DEX_SEEN, RELAXO) and not dex(DEX_CAUGHT, RELAXO), 'RELAXO nur gesehen')
    for i in range(3):
        g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash(btn=B)
    check(g.free(), 'Zufallstexte danach, Spieler frei')
    g.step(DOWN); g.run(30)
    sichere(g, HIER + '/spielstaende/11_christian.sav')
    print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
    g.p.kill()

if 'A' in TEILE: julian(False)
if 'B' in TEILE: julian(True)
if 'C' in TEILE: christian()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
