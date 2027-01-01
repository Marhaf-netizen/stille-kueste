# v2.5.15: ANGEL und PROFIANGEL ohne Fenster pruefen.
#   A (Start spielstaende/27_weckszene.sav, GRAUWASSER 8,9): OPA HINRICH am Steg (13,9) gibt die ANGEL;
#     am Steg (11,9) nach Norden angeln (ueber SELECT, Angel registriert) bis zum Biss und in den Kampf
#     (KARPADOR oder TENTACHA Lv 4-6 aus der neuen Tabelle).
#   B (Start spielstaende/42_pflegestation.sav, WATTENHAVEN 28,24): Angler am Kai (31,21) ohne Angel (alter Text),
#     mit ANGEL (Flag und Gegenstand per Speicher, wie nach Teil A) ohne geangeltes POKeMON (Aufgabe); am Anleger
#     (24,25) nach Sueden angeln, Biss, KARPADOR mit einem POKeBALL fangen, dem Angler zeigen -> PROFIANGEL;
#     mit der PROFIANGEL ein Biss bis in den Kampf (Art aus der PROFIANGEL-Tabelle). Spielstand 43 danach.
# usage: angeln_test.py [A|B|AB] [ROM]   Screenshots: $SHOTS/angeln/
import sys, os, re, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/angeln'
os.environ.setdefault('TEXTSHOTS', 'Grauwasser_Text_Angler*,Wattenhaven_Text_Fischer*')
NUR = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].endswith('.gba') else 'AB'
ROM = ([a for a in sys.argv[1:] if a.endswith('.gba')] or [None])[0]
from gba import A, B, SEL, UP, DOWN, LEFT, RIGHT
from spielstand import lade, sichere
ROOT = os.path.abspath(HIER + '/../../..')
fehler = []
def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def konst(datei, name):
    for l in open(ROOT + '/' + datei):
        m = re.match(r'\s*#define %s\s+(0x[0-9A-Fa-f]+|\d+)' % name, l) or re.match(r'\s*%s\s*=\s*(\d+),' % name, l)
        if m: return int(m.group(1), 0)
OLD_ROD, GOOD_ROD = konst('include/constants/flags.h', 'FLAG_RECEIVED_OLD_ROD'), konst('include/constants/flags.h', 'FLAG_RECEIVED_GOOD_ROD')
I_OLD, I_GOOD = konst('include/constants/items.h', 'ITEM_OLD_ROD'), konst('include/constants/items.h', 'ITEM_GOOD_ROD')
SP = {n: konst('include/constants/species.h', 'SPECIES_' + n) for n in ('MAGIKARP', 'TENTACOOL', 'HORSEA', 'SHELLDER', 'REMORAID', 'FINNEON', 'BARBOACH')}
print('Arten:', SP, 'Items:', I_OLD, I_GOOD, flush=True)
g = None

def setflag(f, an=True):
    a = g.sb1() + g.flagoff + f // 8; v = g.u(a, 1)
    g.cmd(f'w {a:x} {(v | 1 << f % 8) if an else (v & ~(1 << f % 8)):x}')
def tasche(p):
    base = g.sym['gBagPockets'] + p * 8; ptr = g.u(base, 4); cap = g.u(base + 4, 2)
    return ptr, cap
def im_beutel(item, p=4):
    ptr, cap = tasche(p)
    return any(g.u(ptr + i * 4, 2) == item for i in range(cap))
def gib(item, p=4):
    ptr, cap = tasche(p); key = g.u(g.u(g.sym['gSaveBlock2Ptr'], 4) + 0xAC, 2)
    for i in range(cap):
        if g.u(ptr + i * 4, 2) == 0:
            q = 1 ^ key
            g.cmd(f'w {ptr + i * 4:x} {item & 0xFF:x}'); g.cmd(f'w {ptr + i * 4 + 1:x} {item >> 8:x}')
            g.cmd(f'w {ptr + i * 4 + 2:x} {q & 0xFF:x}'); g.cmd(f'w {ptr + i * 4 + 3:x} {q >> 8 & 0xFF:x}')
            return
def registriere(item):
    a = g.sb1() + 0x496; g.cmd(f'w {a:x} {item & 0xFF:x}'); g.cmd(f'w {a + 1:x} {item >> 8:x}')
def schutz(n=250):
    a = g.sb1() + g.varoff + (0x4021 - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8:x}')
def drehen(k):
    g.run(20)
    for _ in range(2): g.cmd(f'k {k} 3'); g.run(20)
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def fisch_task():
    t = g.mem(g.sym['gTasks'], 16 * 40); ziel = g.sym['Task_Fishing'] & ~1
    for i in range(16):
        if t[i * 40 + 4] and int.from_bytes(t[i * 40:i * 40 + 4], 'little') & ~1 == ziel:
            return int.from_bytes(t[i * 40 + 8:i * 40 + 10], 'little')
    return None
def angeln(name, versuche=25):
    """SELECT (registrierte Angel), beim Biss A; True, sobald ein Kampf laeuft."""
    for v in range(versuche):
        g.key(SEL, 3, 30)
        if os.environ.get('DBG'): print(' Versuch', v, g.pos(), g.free(), flush=True); g._ls = -1
        leer = 0
        for _ in range(600):
            s = fisch_task()
            if os.environ.get('DBG') and s != getattr(g, '_ls', -1): print('  Schritt', s, g.free(), flush=True); g._ls = s
            if not g.overworld():
                for _ in range(100):
                    if g.mon(1)[3] and g.mon(0)[3]: break
                    g.run(10)
                g.run(30); return True
            if s is None:
                if g.free(): break
                leer += 1
                if leer > 40: g.key(B, 3, 10)
                else: g.run(5)
                continue
            leer = 0
            if s in (6, 7, 8, 9, 11, 12): g.key(A, 3, 4)
            elif s >= 13: g.key(B, 3, 10)
            else: g.run(4)
        g.mash(btn=B)
    return False
def gegner(): return g.mon(1)[0]
def kampf_beenden():
    for _ in range(3000):
        if g.overworld() and not g.scripting(): break
        if not g.overworld() and g.mon(0)[3] and g.mon(1)[3]:
            g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 3")   # FLUCHT
        g.key(A, 3, 14)
    g.mash(btn=B)
def fangen():
    """Im Kampf einen Ball aus der Balltasche werfen, bis gefangen."""
    for versuch in range(6):
        for _ in range(400):
            if g.overworld(): return
            if g.mon(0)[3] and g.mon(1)[3] and (cb() == g.sym['BattleMainCB2'] & ~1):
                break
            g.key(A, 3, 14)
        g.cmd(f"w {g.sym['gBagPosition'] + 5:x} 1")               # Balltasche
        g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 1")         # BEUTEL
        g.key(A, 3, 60); g.run(60)
        g.key(A, 3, 30); g.key(A, 3, 60)                          # Ball, Einsetzen
        for _ in range(300):
            if g.overworld(): return
            g.key(B, 3, 14)                                       # Spitzname: nein
    return

if 'A' in NUR:
    g = lade(HIER + '/spielstaende/27_weckszene.sav', ROM)
    print('A Start:', g.map(), g.pos(), flush=True)
    schutz()
    # Der Spielstand ist aelter als HINRICH: einmal ins Center und zurueck, damit die Karte neu geladen wird.
    g.goto(2, 11); g.step(UP); g.run(80); g.mash()
    for _ in range(4):
        if g.map() == 'Grauwasser': break
        g.step(DOWN); g.run(60)
    g.run(80); g.mash()
    check(g.map() == 'Grauwasser', f'A: wieder in GRAUWASSER: {g.pos()}')
    g.goto(12, 9); drehen(RIGHT); g.key(A, 3, 30); g.mash()
    check(g.flag(OLD_ROD), 'A: OPA HINRICH gibt die ANGEL (FLAG_RECEIVED_OLD_ROD)')
    check(im_beutel(I_OLD), 'A: ANGEL im Beutel (Basis-Items)')
    g.key(A, 3, 30); g.mash()
    check(not im_beutel(I_GOOD), 'A: keine zweite Angel')
    schutz(0); g.goto(11, 9); drehen(UP); registriere(I_OLD)
    ok = angeln('a'); g.shot('a_biss')
    art = gegner()
    check(ok and art in (SP['MAGIKARP'], SP['TENTACOOL']), f'A: Biss mit der ANGEL in GRAUWASSER, Kampf gegen Art {art} Lv {g.mon(1)[3]}')
    check(4 <= g.mon(1)[3] <= 6, f'A: Level passt zur Tabelle (4-6): {g.mon(1)[3]}')
    kampf_beenden()
    check(g.overworld(), f'A: nach dem Kampf wieder draussen: {g.map()} {g.pos()}')
    g.p.kill()

if 'B' in NUR:
    g = lade(HIER + '/spielstaende/42_pflegestation.sav', ROM)
    print('B Start:', g.map(), g.pos(), flush=True)
    schutz()
    g.goto(32, 21); drehen(LEFT); g.key(A, 3, 30); g.mash()
    check(not g.flag(GOOD_ROD), 'B: ohne ANGEL keine PROFIANGEL')
    setflag(OLD_ROD); gib(I_OLD)
    check(im_beutel(I_OLD), 'B: ANGEL in den Beutel gelegt (wie nach Teil A)')
    drehen(LEFT); g.key(A, 3, 30); g.mash()
    check(not g.flag(GOOD_ROD), 'B: ohne geangeltes POKeMON nur die Aufgabe')
    bälle = any(g.u(tasche(1)[0] + i * 4, 2) for i in range(tasche(1)[1]))
    check(bälle, 'B: POKeBAELLE im Beutel')
    schutz(0); g.goto(24, 25); drehen(DOWN); registriere(I_OLD)
    gefangen = False
    for runde in range(8):
        if not angeln('b'): continue
        art, lv = gegner(), g.mon(1)[3]
        print('B: Biss', art, lv, flush=True)
        if runde == 0:
            check(25 <= lv <= 27, f'B: Level der ANGEL in WATTENHAVEN (25-27): {lv}'); g.shot('b_biss')
        if art == SP['MAGIKARP']:
            n0 = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1)
            fangen(); g.mash(btn=B)
            n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1)
            gefangen = n > n0
            if gefangen: break
        else:
            kampf_beenden()
    check(gefangen, 'B: KARPADOR geangelt und gefangen')
    g.goto(32, 21); drehen(LEFT); g.key(A, 3, 30); g.mash()
    check(g.flag(GOOD_ROD) and im_beutel(I_GOOD), 'B: Angler gibt die PROFIANGEL')
    g.goto(24, 25); drehen(DOWN); registriere(I_GOOD)
    ok = angeln('c'); art, lv = gegner(), g.mon(1)[3]; g.shot('c_biss')
    check(ok and art in (SP['HORSEA'], SP['SHELLDER'], SP['REMORAID']), f'B: Biss mit der PROFIANGEL, Art {art} Lv {lv}')
    check(27 <= lv <= 30, f'B: Level der PROFIANGEL (27-30): {lv}')
    kampf_beenden()
    g.goto(24, 24)
    check(g.pos() == (24, 24), f'B: fuer den Spielstand am Anleger (24,24): {g.pos()}')
    if not fehler:
        sichere(g, HIER + '/spielstaende/43_angeln.sav'); print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
    g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
