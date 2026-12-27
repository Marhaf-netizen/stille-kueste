# Akt 2 ohne Fenster (ab v2.2): vom Morgen nach dem Akt-1-Finale (/tmp/finale.state aus akt1.py)
# ueber die Windheide zur Funkhoehe: Titel „AKT 2“, drei Trainer, Ankunft, ILKA, Center, Laden.
# v2.3: danach die Funkstation (Arena 4): Aufnahmen, Schalter-Raetsel, fuenf Trainer, ILKA, Funkfeuer.
# usage: akt2.py [ROM]            (startet ab /tmp/finale.state)
#        akt2.py --station [ROM]  (startet ab /tmp/funkhoehe.state, nur die Funkstation)
#        akt2.py --sperre [ROM]   (prueft ab /tmp/salzhoeft.state die Sperre oben in Salzhoeft vor Stand 33)
import sys
from gba import *
STORY = 0x404E


def cross(g, k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()


ECHT = (341, 106, 280, 232)                        # Lehmschuss, Haertner, Durchbruch (TM von BERTOLD), Metallklaue
BESTE = {602: 232, 417: 341, 180: 341, 479: 232,   # ELEKTRO: Lehmschuss (Zapplardin und Rotom schweben: Metallklaue)
         525: 280, 524: 280, 227: 280, 749: 280,   # Brockoloss, Lithomith, Panzaeron, Pampuli: Durchbruch
         279: 232,                                 # Pelipper: Metallklaue
         81: 341, 100: 341, 522: 341, 309: 341,    # Funkstation (v2.3): Magnetilo, Voltobal, Elezeba, Frizelbliz
         595: 341, 737: 341}                       # Wattzapf, Akkup
ILKA = (602, 170, 479, 171)                        # Zapplardin, Lampi, Rotom, Lanturn
ECHT_ILKA = (61, 106, 280, 232)                    # gegen ILKA Blubbstrahl statt Lehmschuss (Rotom schwebt und ist GEIST)
BESTE_ILKA = {602: 280, 170: 280, 479: 61, 171: 280}
def spieler_attacken(g, traenke=2):
    """Wie in den Boss-Tests: Krabby mit den Attacken eines Spielers und T Supertraenken je Kampf (60 KP, kostet den Zug)."""
    import edda_hilfe
    a = g.sym['gBattleMons']
    edda_hilfe.EDDA = tuple(range(1, 1400)); edda_hilfe.install(g, 0, False, traenke); hilfe = g.choose
    def choose():
        soll = ECHT_ILKA if g.mon(1)[0] in ILKA else ECHT
        if g.mon(0)[1] != list(soll):
            for i, m in enumerate(soll): edda_hilfe.w16(g, a + 12 + 2 * i, m)
            for i, pp in enumerate((15, 30, 15, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
            g.traenke = traenke
        mv = g.mon(0)[1]; hp, mx = g.mon(0)[2], g.mon(0)[4]
        if g.traenke and 0 < hp * 3 < mx: hilfe(); return
        b = (BESTE_ILKA if soll == ECHT_ILKA else BESTE).get(g.mon(1)[0], 232)
        g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {mv.index(b):x}")
    g.choose = choose


def run(g):
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def talk(x, y, k, name=None, n=6):
        g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    def door(x, y, ziel): g.goto(x, y); cross(g, UP, ziel); g.run(60)
    def out(x, y): g.goto(x, y); cross(g, DOWN, 'Funkhoehe'); g.run(60)
    def weiter(ziel):                              # von ueberall (auch nach Niederlage im Center) Richtung Norden
        for _ in range(40):
            m = g.map()
            if m == ziel: return
            if m == 'Salzhoeft':
                if g.goto(21, 0): g.step(UP); g.run(30); g.mash()
            elif m == 'Windheide':
                if ziel == 'Windheide': return
                if g.goto(11, 0): g.step(UP); g.run(30); g.mash()
            else: g.step(DOWN); g.mash()
    def heide(x, y):                               # laufen in der Windheide, auch ueber Niederlagen hinweg
        for _ in range(10):
            if g.map() == 'Windheide' and g.goto(x, y): return
            if g.map() != 'Windheide': print('  Niederlage in der Windheide', g.battles[-1:]); weiter('Windheide')
    spieler_attacken(g); g.run(30); status('Start Akt 2')
    assert g.var(STORY) >= 33, g.var(STORY)
    g.goto(21, 3); g.shot('salzhoeft_nordweg')
    g.goto(21, 0); g.step(UP); g.run(40)
    status('Windheide betreten'); g.shot('windheide_eingang')
    g.goto(21, 38); g.step(UP); g.run(30); g.mash(shots=('akt2', 3)); status('nach dem Titel')
    assert g.var(STORY) == 34, g.var(STORY)
    g.shot('windheide_unten')
    heide(15, 33); status('nach SVEN'); heide(11, 21); status('nach MALTE'); heide(14, 9); status('nach PIET')
    g.goto(14, 7); g.cmd(f'k {UP} 3'); g.run(10); g.goto(13, 7); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash(shots=('schild_heide', 3))
    heide(11, 1); g.shot('windheide_oben')
    print('Kaempfe in der Windheide', g.battles[-4:])
    g.step(UP); g.run(40); cross(g, UP, 'Funkhoehe'); g.run(20)
    for _ in range(4):
        if g.map() == 'Funkhoehe': break
        weiter('Funkhoehe')
    g.goto(11, 21); g.step(UP); g.run(30)
    g.mash(shots=('ankunft_funk', 4)); status('Ankunft Funkhoehe')
    assert g.var(STORY) == 35, g.var(STORY)
    g.goto(11, 16); g.shot('funkhoehe')
    g.goto(11, 11); g.shot('station')
    talk(11, 9, UP, 'ilka', 6); status('ILKA')
    assert g.var(STORY) == 36, g.var(STORY)
    g.shot('nach_ilka')                            # Tuer ist seit v2.3 offen (Warp in die Station)
    talk(14, 9, UP, 'stationsschild', 3); talk(14, 16, UP, 'ortsschild_funk', 3)
    talk(5, 7, LEFT, 'hinrich', 3); talk(6, 15, LEFT, 'gesa', 3)
    door(4, 14, 'FortreeCity_PokemonCenter_1F'); g.shot('center_funk'); talk(7, 4, UP, 'schwester_funk', 4)
    talk(5, 6, LEFT, 'center_funk_mann', 3); out(7, 8); status('nach Center')
    door(17, 14, 'FortreeCity_Mart'); g.goto(3, 3); g.cmd(f'k {LEFT} 3'); g.run(20); g.key(A, 3, 90); g.key(A, 3, 60)
    g.key(A, 3, 90); g.shot('laden_funk')
    for _ in range(12): g.key(B, 3, 30)
    g.mash(btn=B); out(3, 7); status('nach Laden')
    g.cmd('F /tmp/funkhoehe.state')
    status('v2.2 fertig')
    station(g)
    seeweg(g)


SCHALTER = [(0, 15), (4, 12), (3, 9), (8, 9)]       # Bodenschalter der Funkstation (Layout Malvenfroh)
def laufzeit_grid(g):
    """Wie g.grid, aber mit den Kollisionen aus dem RAM (Sperren per setmetatile)."""
    w, h, _ = Game.grid(g)
    b = g.sym['gBackupMapLayout']; W = g.u(b, 4); ptr = g.u(b + 8, 4)
    roh = g.mem(ptr, W * (h + 14) * 2)
    v = [int.from_bytes(roh[((y + 7) * W + x + 7) * 2:][:2], 'little') for y in range(h) for x in range(w)]
    return w, h, v


def station(g):
    """Funkstation: Aufnahmen beim Betreten, Schalter-Raetsel per Suche, Trainer, ILKA, Funkfeuer."""
    import random
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    g.grid = lambda: laufzeit_grid(g) if g.map() == 'MauvilleCity_Gym' else Game.grid(g)
    def hinein():                                   # von ueberall (auch aus dem Center) in die Station
        for _ in range(10):
            m = g.map()
            if m == 'MauvilleCity_Gym': return
            if m == 'Funkhoehe':
                if g.goto(11, 8): g.step(UP); g.run(60); g.mash(shots=('aufnahmen', 5) if g.var(STORY) == 36 else None)
            else: g.step(DOWN); g.run(40); g.mash()
    def erreichbar(meiden=()):
        w, h, v = g.grid(); p = g.pos(); seen = {p}; q = [p]
        while q:
            c = q.pop()
            for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                n = (c[0] + dx, c[1] + dy)
                if 0 <= n[0] < w and 0 <= n[1] < h and n not in seen and not v[n[1] * w + n[0]] >> 10 & 3:
                    seen.add(n)
                    if n not in meiden: q.append(n)
        return seen
    letzter = None; versuche = 0
    while g.var(STORY) < 38 and versuche < 80:
        versuche += 1
        hinein()
        if versuche == 1 or g.var(STORY) == 37 and versuche == 2: status('in der Station'); g.shot('station_innen')
        r = erreichbar(set(SCHALTER) - {g.pos()})
        def hin(x, y):                              # nur ueber den Zielschalter laufen, keine anderen
            try: return g.goto(x, y, avoid=[s for s in SCHALTER if s != (x, y)])
            except RuntimeError: pass                # besiegte Trainer bleiben stehen, wo sie den Spieler trafen
            try: return g.goto(x, y)
            except RuntimeError: return False
        if (5, 3) in r:
            print(f'  Station {versuche}: zu ILKA ab {g.pos()}', flush=True)
            if hin(5, 3):
                g.cmd(f'k {UP} 3'); g.run(20); g.shot('vor_ilka')
                g.cmd('F /tmp/vor_ilka.state')
                g.key(A, 3, 60); g.mash(shots=('ilka_kampf', 25)); status('nach dem ILKA-Kampf')
            continue
        print(f'  Station {versuche}: {g.map()} {g.pos()} Schalter={g.var(0x4093)} Ilka erreichbar={(5, 3) in r}', flush=True)
        frei = [s for s in SCHALTER if s in r and s != letzter]
        if not frei: frei = [s for s in SCHALTER if s in r]
        z = random.choice(frei); letzter = z
        hin(*z); g.run(20); g.mash()
    status('nach der Station'); assert g.var(STORY) >= 38, g.var(STORY)
    g.run(60); g.mash(shots=('funkfeuer', 4)); status('Funkfeuer')
    assert g.var(STORY) == 39, g.var(STORY)
    g.goto(11, 9); g.shot('funkhoehe_nacht')
    g.goto(13, 10); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash(shots=('ilka_danach', 3))
    g.goto(11, 8); g.step(UP); g.run(60); g.mash(); g.shot('station_danach')
    print('Kaempfe in der Station', g.battles[-8:])
    g.cmd('F /tmp/station.state')
    status('v2.3 fertig')


def seeweg(g):                                     # v2.4: KLIPPs LAPRAS (schon beim Gespraech mit ILKA), SEEWEG bis vor WATTENHAVEN
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    if g.map() != 'Funkhoehe': g.goto(4, 19); cross(g, DOWN, 'Funkhoehe'); g.run(60)
    if g.var(STORY) == 39:                         # EDDA und KLIPP noch nicht gehoert
        g.goto(13, 10); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash()
    assert g.var(STORY) >= 40, g.var(STORY)
    g.goto(4, 14); g.cmd(f'k {LEFT} 3'); g.run(20)
    for _ in range(40):
        if g.u(g.sym['gPlayerAvatar'], 1) & 8 and g.free(): break
        g.key(A, 3, 30)
    for _ in range(6):
        if g.map() == 'Seeweg': break
        g.step(LEFT); g.run(10)
        if not g.free(): g.mash()
    g.goto(18, 5); g.step(UP); g.run(20); g.mash(shots=('einfahrt', 3))
    g.cmd('F /tmp/seeweg.state'); status('v2.4 fertig (SEEWEG vor WATTENHAVEN)')
    wattenhaven(g)


def wattenhaven(g):                                # v2.5: bei Flut in den Hafen, am Anleger SMILLA (Stand 41)
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    for _ in range(12):
        if g.map() == 'Wattenhaven': break
        g.step(UP); g.run(5)
        if not g.free(): g.mash()
    g.run(40)
    g.goto(24, 26); g.step(UP); g.run(30); g.mash()   # anlegen (24,25)
    g.step(UP); g.run(30); g.mash(shots=('smilla', 4))  # Trigger (24,24): SMILLA
    assert g.var(STORY) >= 41, g.var(STORY)
    g.cmd('F /tmp/wattenhaven.state'); status('v2.5 fertig (WATTENHAVEN, SMILLA getroffen)')
    duenen(g)


def duenen(g):                                     # v2.5.1: SCHRIFTLESER von SMILLA, CHEMIKER MAIK sperrt den Weg nach Osten
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    g.goto(31, 7); g.step(UP); g.run(60)           # TAUCHERHAUS
    g.goto(4, 5); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40); g.mash()   # SMILLA: KLIPPs Paket
    g.goto(3, 8); g.step(DOWN); g.run(60)
    g.goto(34, 16); g.step(RIGHT); g.run(30)
    if g.pos() == (34, 16): g.run(60); g.step(RIGHT); g.run(30)   # Karte neu geladen (alter Stand)
    g.mash(shots=('maik', 20))                     # Szene und Kampf gegen sechs HIGHES ENTON (verwirrt)
    for _ in range(12):
        if g.map() == 'Wanderduenen': break
        g.step(RIGHT); g.run(5)
        if not g.free(): g.mash()
    g.goto(12, 24); g.step(UP); g.run(60)          # DUENENRUINE
    g.cmd('F /tmp/duenen.state'); status('v2.5.1 fertig (WANDERDUENEN, MAIK besiegt, in der DUENENRUINE)')


def sperre(g):                                     # vor Stand 33 schickt der Trigger oben in Salzhoeft zurueck
    g.cmd('G /tmp/salzhoeft.state'); g.run(10)
    print('Stand', g.var(STORY), g.map(), g.pos())
    g.goto(21, 2); g.step(UP); g.run(20); g.mash(shots=('sperre_nord', 3))
    print('nach der Sperre', g.map(), g.pos())
    assert g.map() == 'Salzhoeft' and g.pos()[1] >= 2


if __name__ == '__main__':
    g = Game(*[a for a in sys.argv[1:] if a.endswith('.gba')]); g.run(10)
    if '--sperre' in sys.argv: sperre(g)
    elif '--station' in sys.argv:
        g.cmd('G /tmp/funkhoehe.state'); g.run(10); spieler_attacken(g); station(g)
    else:
        g.cmd('G /tmp/finale.state'); g.run(10); run(g)
