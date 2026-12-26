# v2.3.14: LINDENHAG und die Pruefung der Harmonie ohne Fenster pruefen.
# Weg: Deichweg -> Uhlenwald (Hainwaechter laesst durch) -> LINDENHAG (Ankunft, Schild, Schrein, Leute),
# Haeuser mit BLATTSTEIN und GROSSWURZEL, Halle der Harmonie (Drehtueren, Weg per drehtuer.py), VATER EIK zu
# frueh, drei Stationen mit falschen und richtigen Antworten, Hueter, Kampf gegen VATER EIK, Starterwahl
# ("Spaeter", "Nein", dann jeder der vier Starter einmal aus demselben Zustand).
# Braucht /tmp/deichweg.state aus durchspielen.py (STATE_ROM/STATE_ELF, falls die ROM eine andere ist).
# Das Skript sichert im Spiel und startet die Test-ROM neu ueber WEITER (Spielstand passt zu jeder ROM).
# Legt /tmp/vor_eik.state an (fuer eik_test.py, passt nur zur Test-ROM). Screenshots: $SHOTS/lindenhag/
# usage: lindenhag_test.py [ROM]
import sys, os
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/lindenhag'
from gba import *
import drehtuer
ROM = [a for a in sys.argv[1:2] if a.endswith('.gba')]
ELF0 = os.environ.get('ELF', ROOT + '/pokeemerald.elf')
STATE = os.environ.get('LINDEN_STATE', '/tmp/deichweg.state')
EIK, ERLE, HOLM, TANNE = 0x500 + 270, 0x500 + 402, 0x500 + 655, 0x500 + 404
F_BLATT, F_WURZEL, F_STILLE, F_EINKLANG, F_GABE, F_STARTER, F_ANKUNFT = 0x1DA, 0x1DE, 0x1DF, 0x1E0, 0x1E1, 0x1E2, 0x1E3
DEX_CAUGHT = 13849
fehler = []
g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def starte(sav=None, state=None):
    global g
    if g: g.p.kill()
    if sav: os.environ['SAV'] = sav
    else: os.environ.pop('SAV', None)
    rom = [os.environ['STATE_ROM']] if state and os.environ.get('STATE_ROM') else ROM
    os.environ['ELF'] = os.environ.get('STATE_ELF', ELF0) if state and os.environ.get('STATE_ROM') else ELF0
    g = Game(*rom)
    if state: g.run(100); g.cmd(f'G {state}'); g.run(30); g.mash(); return
    g.run(400)
    for i in range(40):
        if g.overworld(): break
        g.key(START if i < 4 else A, 3, 40)
    g.run(60); g.mash(btn=B)
def sichern():
    g.run(60); g.mash(btn=B); g.run(30)
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 4")
    g.key(START, 3, 40); g.key(A, 3, 60)
    for i in range(4): g.key(A, 3, 150)
    g.run(300); g.mash(btn=B); g.run(120)
def cross(k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()
def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')
def team():                                         # (Anzahl, Level des letzten)
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return n, g.u(p + (n - 1) * 100 + 84, 1)
def gefangen(nr): return g.u(g.sb1() + DEX_CAUGHT + (nr - 1) // 8, 1) >> ((nr - 1) % 8) & 1
_choose = Game.choose
import edda_hilfe
def choose_heil(self):                              # Funktionstest: KRABBY (im Kampf auf Lv 25) bleibt bei vollen KP
    if self.mon(0)[3] and self.mon(0)[3] < 25 and self.mon(0)[0] == 98: edda_hilfe.boost(self, 25)
    a = self.sym['gBattleMons']; mx = self.u(a + 46, 2)
    self.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); self.cmd(f'w {a + 43:x} {mx >> 8:x}')
    for i in range(4): self.cmd(f'w {a + 38 + i:x} 14')
    for i in range(8): self.cmd(f'w {a + 24 + i:x} 6')
    _choose(self)
Game.choose = choose_heil

# --------------------------------------------------------------- Laufen mit Hoehenstufen und Figuren
def figuren():
    a = g.sym['gObjectEvents']; r = set()
    for i in range(16):
        m = g.mem(a + i * 0x24, 0x14)
        if m[0] & 1 and not m[2] & 1 and m[8] not in (0xFE, 0xFF):
            r.add((int.from_bytes(m[0x10:0x12], 'little', signed=True) - 7, int.from_bytes(m[0x12:0x14], 'little', signed=True) - 7))
    return r
def hoehe():
    a = g.sym['gObjectEvents']
    for i in range(16):
        m = g.mem(a + i * 0x24, 0x0C)
        if m[0] & 1 and m[2] & 1: return m[0x0B] & 0xF
    return 0
def goto_e(x, y, neben=False, tries=150):
    """BFS mit Hoehenstufen (Plattformen in LINDENHAG) und den Figuren aus dem RAM."""
    start = g.map()
    for _ in range(tries):
        if not g.free(): g.mash()
        if g.map() != start: return False
        p = g.pos()
        if (abs(p[0] - x) + abs(p[1] - y) == 1) if neben else p == (x, y): return True
        w, h, v = g.grid(); fig = figuren() - {(x, y)}
        s = (p[0], p[1], hoehe()); prev = {s: None}; q = deque([s]); ziel = None
        while q:
            c = q.popleft()
            if (abs(c[0] - x) + abs(c[1] - y) == 1) if neben else (c[0], c[1]) == (x, y): ziel = c; break
            for k, dx, dy in ((UP, 0, -1), (DOWN, 0, 1), (LEFT, -1, 0), (RIGHT, 1, 0)):
                nx, ny = c[0] + dx, c[1] + dy
                if not (0 <= nx < w and 0 <= ny < h) or (nx, ny) in fig: continue
                t = v[ny * w + nx]
                if t >> 10 & 3: continue
                e = t >> 12
                if e not in (0, 15) and c[2] not in (0, 15) and e != c[2]: continue
                n = (nx, ny, c[2] if e == 15 else e)
                if n not in prev: prev[n] = (c, k); q.append(n)
        if not ziel: raise RuntimeError(f'kein Weg {p}->{(x, y)}')
        c = ziel
        while prev[c][0] != s: c = prev[c][0]
        g.step(prev[c][1])
        for _ in range(3):
            if g.pos() != p or not g.free(): break
            g.run(20); g.step(prev[c][1])
    return False
def blick(x, y):
    p = g.pos(); return RIGHT if x > p[0] else LEFT if x < p[0] else DOWN if y > p[1] else UP
def talk(x, y, name=None, n=4, mash=True):
    goto_e(x, y, neben=True) if g.map() != 'FortreeCity_Gym' else goto_tuer(x, y, neben=True)
    g.run(10); g.cmd(f'k {blick(x, y)} 3'); g.run(20); g.key(A, 3, 60)
    if mash: g.mash(shots=(name, n) if name else None)
def menu_offen(name):
    a, f = g.sym['gTasks'], g.sym[name] & ~1
    return any(g.u(a + 40 * i, 4) & ~1 == f and g.mem(a + 40 * i + 4, 1)[0] for i in range(16))
def warte_menu(name='Task_HandleScrollingMultichoiceInput', shot=None):
    war_kampf = False
    for _ in range(800):
        if menu_offen(name) or (name == 'Task_HandleScrollingMultichoiceInput' and menu_offen('Task_HandleMultichoiceInput')): break
        kampf = not g.overworld()
        if war_kampf and not kampf: g.battles.append((g.outcome(), *g.last))
        war_kampf = kampf
        if kampf and g.mon(0)[3] and g.mon(1)[3]: g.choose(); g.last = [g.mon(0)[2:], g.mon(1)[0], g.mon(1)[2:]]
        g.key(A, 3, 20)
    else: return False
    g.run(20)
    if shot: g.shot(shot)
    return True
def waehle(i, shot=None, name=None):
    ok = warte_menu(shot=shot)
    for _ in range(i): g.key(DOWN, 3, 14)
    g.key(A, 3, 30)
    g.mash(shots=(name, 3) if name else None) if name is not False else None
    return ok
def jaodernein(ja, shot=None):
    ok = warte_menu('Task_HandleYesNoInput', shot)
    if not ja: g.key(DOWN, 3, 14)
    g.key(A, 3, 30)
    return ok

# --------------------------------------------------------------- Drehtueren in der Halle
def oris(): return tuple(g.mem(g.sb1() + g.varoff, 8))
def goto_tuer(x, y, neben=False, tries=20):
    for _ in range(tries):
        if not g.free(): g.mash()
        p = g.pos()
        if (abs(p[0] - x) + abs(p[1] - y) == 1) if neben else p == (x, y): return True
        weg = drehtuer.loese(p, (x, y), oris(), figuren() - {(x, y)}, neben)
        if weg is None: raise RuntimeError(f'Halle: kein Weg {p}->{(x, y)} {oris()}')
        tasten = {'N': UP, 'S': DOWN, 'W': LEFT, 'E': RIGHT}
        for r in weg:
            q = g.pos(); g.step(tasten[r])
            for _ in range(3):
                if g.pos() != q or not g.free(): break
                g.run(20); g.step(tasten[r])
            if not g.free() or g.pos() == q: break          # Kampf oder Text: neu planen
    p = g.pos(); return (abs(p[0] - x) + abs(p[1] - y) == 1) if neben else p == (x, y)

# =============================================================== Ablauf
sav = '/tmp/lh.sav'
if os.path.exists(sav): os.remove(sav)
starte(sav=sav, state=STATE)
g.goto(10, 27); sichern()
starte(sav=sav)
check(g.map() == 'Deichweg', f'Spielstand am Deichweg: {g.map()} {g.pos()}')
setvar = lambda v, n: (g.cmd(f'w {g.sb1() + g.varoff + (v - 0x4000) * 2:x} {n & 0xFF:x}'))
g.cmd(f"w {g.sb1() + g.varoff + (0x4021 - 0x4000) * 2:x} e7"); g.cmd(f"w {g.sb1() + g.varoff + (0x4021 - 0x4000) * 2 + 1:x} 3")  # Schutz: keine wilden

g.goto(23, 27); cross(RIGHT, 'Uhlenwald')
check(g.map() == 'Uhlenwald', f'im Uhlenwald: {g.pos()}')
heilen(); g.goto(36, 6); g.shot('uhlen_waechter')
talk(38, 7, 'waechter', 3)
heilen(); g.goto(39, 6); g.shot('uhlen_rand')
g.step(RIGHT); g.run(30)
for _ in range(3):
    if g.map() == 'FortreeCity': break
    g.step(RIGHT); g.run(30)
check(g.map() == 'FortreeCity' and g.pos()[0] == 0, f'in LINDENHAG angekommen: {g.map()} {g.pos()}')
g.run(10); g.mash(shots=('ankunft', 3))
check(g.flag(F_ANKUNFT) == 1, 'Ankunft gesehen (FLAG_UNUSED_0x1E3)')
g.run(60); g.shot('dorf_eingang')
goto_e(6, 7); g.run(40); g.shot('dorf_platz')
talk(6, 9, 'schild', 2)
talk(4, 3, 'schrein', 4)
talk(2, 4, 'espe', 3)
talk(4, 12, 'hasel', 3)
talk(8, 10, 'ulme', 3)
# Rueckweg in den Uhlenwald und wieder herein: keine zweite Ankunft
goto_e(0, 6); g.step(LEFT); g.run(40); g.mash()
check(g.map() == 'Uhlenwald' and g.pos() == (39, 6), f'zurueck in den Uhlenwald: {g.map()} {g.pos()}')
g.step(RIGHT); g.run(40); g.mash()
check(g.map() == 'FortreeCity' and g.pos() == (0, 6), f'wieder in LINDENHAG ohne Szene: {g.map()} {g.pos()}')

# Haeuser
def haus(tx, ty, karte, aktionen):
    goto_e(tx, ty + 1); g.step(UP); g.run(60); g.mash()
    ok = g.map() == karte; check(ok, f'Haus {karte} betreten ({g.map()})')
    if not ok: return
    g.run(30); g.shot(f'haus_{karte}')
    aktionen()
    goto_e(3, 5);
    for _ in range(4):
        if g.map() != karte: break
        g.step(DOWN); g.run(40)
    g.run(40); g.mash()
haus(10, 3, 'FortreeCity_House1', lambda: (talk(1, 3, 'buche', 3), talk(7, 4, 'blattstein', 3)))
check(g.flag(F_BLATT) == 1, 'BLATTSTEIN eingesammelt')
haus(17, 3, 'FortreeCity_House2', lambda: talk(2, 3, 'linde', 3))
haus(25, 3, 'FortreeCity_House3', lambda: (talk(5, 4, 'esche', 3), talk(0, 3, 'grosswurzel', 3)))
check(g.flag(F_WURZEL) == 1, 'GROSSWURZEL eingesammelt')
haus(32, 2, 'FortreeCity_House4', lambda: talk(6, 4, 'holunder', 3))
haus(12, 13, 'FortreeCity_House5', lambda: talk(2, 4, 'knud', 3))
haus(37, 13, 'FortreeCity_DecorationShop', lambda: talk(6, 5, 'kiefer', 3))
talk(31, 3, 'ahorn', 3)
talk(24, 12, 'eibe', 3)
goto_e(22, 14); g.run(30); g.shot('halle_aussen')

# Halle der Harmonie
goto_e(22, 12); g.step(UP); g.run(60); g.mash()
check(g.map() == 'FortreeCity_Gym', f'in der Halle der Harmonie: {g.map()} {g.pos()}')
g.run(40); g.shot('halle_eingang')
talk(15, 21, 'ginster', 5)
talk(14, 21, 'figur', 2)
heilen()
# zuerst zu VATER EIK (zu frueh)
goto_tuer(15, 3); g.run(20); g.shot('vor_eik_frueh')
talk(15, 2, 'eik_zu_frueh', 3)
check(not g.flag(EIK), 'VATER EIK kaempft nicht vor den drei Stationen')
# wieder hinaus und hinein (Tueren zurueckgesetzt)
heilen(); goto_tuer(15, 23); cross(DOWN, 'FortreeCity')
check(g.map() == 'FortreeCity', f'Halle verlassen: {g.map()} {g.pos()}')
cross(UP, 'FortreeCity_Gym'); g.run(30)
check(g.map() == 'FortreeCity_Gym' and oris() == drehtuer.start_oris(), f'Halle neu betreten, Tueren zurueckgesetzt: {oris()}')
# STILLE (4,14): erst "Das Meer" (falsch), dann "Den Wald"
heilen(); talk(4, 14, mash=False); waehle(0, 'stille_frage', 'stille_meer')
check(not g.flag(F_STILLE), 'STILLE: "Das Meer" besteht nicht')
talk(4, 14, mash=False); waehle(1, None, 'stille_wald')
check(g.flag(F_STILLE) == 1, 'STILLE bestanden ("Den Wald")')
# EINKLANG (10,10): erst "Fangen", dann "Heilen"
heilen(); talk(10, 10, mash=False); waehle(0, 'einklang_frage', 'einklang_fangen')
check(not g.flag(F_EINKLANG), 'EINKLANG: "Fangen" besteht nicht')
talk(10, 10, mash=False); waehle(1, None, 'einklang_heilen')
check(g.flag(F_EINKLANG) == 1, 'EINKLANG bestanden ("Heilen")')
# GABE (1,10): erst "Ein POKeMON", dann "Salz", dann "Einen TRANK"
heilen(); talk(1, 10, mash=False); waehle(2, 'gabe_frage', 'gabe_pokemon')
talk(1, 10, mash=False); waehle(1, None, 'gabe_salz')
check(not g.flag(F_GABE), 'GABE: POKeMON und Salz bestehen nicht')
talk(1, 10, mash=False); waehle(0, None, 'gabe_trank')
check(g.flag(F_GABE) == 1, 'GABE bestanden (TRANK gegeben)')
print('Kaempfe gegen Hueter:', [b for b in g.battles], flush=True)
# VATER EIK
heilen(); goto_tuer(15, 3); g.cmd(f'k {UP} 3'); g.run(20); g.shot('vor_eik')
g.cmd('F /tmp/vor_eik.state')
g.key(A, 3, 60)
waehle(4, 'eik_wahl', False)                        # Kampf, dann Menue: "Spaeter"
g.mash(shots=('eik_spaeter', 3))
check(g.flag(EIK) == 1, 'VATER EIK besiegt')
check(not g.flag(F_STARTER), 'nach "Spaeter" noch kein Starter')
print('Kampf gegen EIK:', g.battles[-1:], flush=True)
g.save(2)
n0 = team()[0]
STARTER = [('BISASAM', 1), ('GECKARBOR', 252), ('CHELAST', 387), ('ENDIVIE', 152)]
for i, (name, nr) in enumerate(STARTER):
    g.load(2); g.run(30)
    g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
    waehle(i, f'wahl_{name}_menue' if i == 0 else None, False)
    if i == 0:                                      # erst "Nein", zurueck ins Menue
        jaodernein(False, 'wahl_bild'); waehle(i, None, False)
    jaodernein(True, f'wahl_{name}')
    jaodernein(False)                               # kein Spitzname
    g.mash(shots=(f'erhalten_{name}', 3))
    n, lv = team()
    check(n == n0 + 1 and lv == 10 and gefangen(nr) and g.flag(F_STARTER), f'{name} erhalten: Team {n0}->{n}, Lv {lv}, gefangen {gefangen(nr)}')
    talk(15, 2, f'eik_danach_{name}' if i == 0 else None, 3)
    check(team()[0] == n, f'{name}: kein zweites Geschenk')
talk(15, 21, 'ginster_danach', 3)
goto_tuer(15, 23); g.step(DOWN); g.run(60); g.mash()
talk(4, 3, 'schrein_danach', 4)
print('Kaempfe:', g.battles, flush=True)
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
