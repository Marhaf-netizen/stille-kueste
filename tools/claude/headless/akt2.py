# Akt 2 ohne Fenster (ab v2.2): vom Morgen nach dem Akt-1-Finale (/tmp/finale.state aus akt1.py)
# ueber die Windheide zur Funkhoehe: Titel „AKT 2“, drei Trainer, Ankunft, ILKA, Center, Laden.
# v2.5.13.2: zwischen Windheide und Funkhoehe die SALZGROTTE (1F, B1F, B2F, B3F mit ILKA, zurueck ueber B2F/B1F).
# v2.5.13.9: der Umbau (Felsen, Felsstufen, neue Leitern) braucht hier nichts: Wegsuche, neue Leitern werden gemieden.
# v2.3: danach die Funkstation (Arena 4): Aufnahmen, Schalter-Raetsel, fuenf Trainer, ILKA, Funkfeuer.
# v2.6: danach zurueck nach WATTENHAVEN, SMILLA (Furt), Ebbe, RUNGHOLT mit Ankunft und TEDE (Stand 44).
# v2.8: nach dem KIRCHTURM zurück zur FUNKHÖHE, KLOSTERWEG, KLOSTER, MUTTER AGNES (Stand 48; noch nicht gelaufen).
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
                if g.goto(11, 4): g.step(UP); g.run(60); g.mash()   # v2.5.13.2: Felshuegel, Tuer (11,3)
            elif m.startswith('Salzgrotte'): grotte(ziel)
            else: g.step(DOWN); g.mash()
    import json, os
    def warps():
        return {(w['x'], w['y']) for w in json.load(open(f"{ROOT}/data/maps/{g.map()}/map.json"))['warp_events']}
    # v2.5.13.2: Weg durch die SALZGROTTE (Ebene: Ziel-Warp), ILKA auf B3F; Leitern meiden, ausser der Ziel-Leiter
    def grotte(ziel):
        for _ in range(30):
            m = g.map()
            if m == ziel or not m.startswith('Salzgrotte'): return
            ilka = g.flag(0x2A2)                       # FLAG_ILKA_GROTTE
            if m == 'Salzgrotte_B3F' and not ilka:
                g.goto(11, 19, warps()); g.cmd(f'k {DOWN} 3'); g.run(20); g.key(A, 3, 60); g.mash(shots=('ilka_grotte', 4)); continue
            x, y = {'Salzgrotte_1F': (5, 6), 'Salzgrotte_B1F': (22, 18) if not ilka else (45, 4),
                    'Salzgrotte_B2F': (8, 38) if not ilka else (5, 10), 'Salzgrotte_B3F': (3, 2)}[m]
            try: g.goto(x, y, warps() - {(x, y)})
            except RuntimeError: g.mash()
            g.run(60); g.mash()
            if m == 'Salzgrotte_B1F' and ilka and g.map() == m and g.pos() != (45, 4):
                g.goto(21, 18, warps()); g.step(UP); g.run(60); g.mash()   # aus B1F unten links wieder nach B2F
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
    heide(11, 4); g.shot('windheide_oben')
    print('Kaempfe in der Windheide', g.battles[-4:])
    g.step(UP); g.run(60); g.mash(); status('SALZGROTTE')   # v2.5.13.2: Tuer im Felshuegel (11,3)
    for _ in range(6):
        if g.map() == 'Funkhoehe': break
        weiter('Funkhoehe')
    status('aus der SALZGROTTE'); assert g.flag(0x2A2), 'ILKA in der SALZGROTTE nicht gefunden'
    g.goto(10, 21); g.run(30)
    g.mash(shots=('ankunft_funk', 4)); status('Ankunft Funkhoehe')
    assert g.var(STORY) == 35, g.var(STORY)
    g.goto(11, 16); g.shot('funkhoehe')
    g.goto(11, 11); g.shot('station')
    talk(11, 9, UP, 'ilka', 6); status('ILKA')
    assert g.var(STORY) == 36, g.var(STORY)
    g.shot('nach_ilka')                            # Tuer ist seit v2.3 offen (Warp in die Station)
    talk(14, 9, UP, 'stationsschild', 3); talk(14, 16, UP, 'ortsschild_funk', 3)
    talk(5, 7, LEFT, 'hinrich', 3); talk(6, 15, LEFT, 'gesa', 3)
    door(7, 14, 'FortreeCity_PokemonCenter_1F'); g.shot('center_funk'); talk(7, 4, UP, 'schwester_funk', 4)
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


def duenen(g):                                     # v2.5.1: SCHRIFTLESER von KLIPP (TAUCHERHAUS), MAIK, WANDERDUENEN
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    g.goto(31, 7); cross(g, UP, 'MossdeepCity_House2'); g.run(60)
    g.goto(4, 5); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40); g.mash()
    g.goto(3, 8); cross(g, DOWN, 'Wattenhaven'); g.run(60)
    g.goto(35, 16); g.step(RIGHT); g.run(30); g.mash(limit=8000)   # MAIK (Trigger x 36), sechs ENTON
    g.goto(47, 16); cross(g, RIGHT, 'Wanderduenen'); g.run(60)
    g.cmd('F /tmp/wanderduenen.state'); status('v2.5.1 fertig (WANDERDUENEN, MAIK besiegt)')
    rungholt(g)


def rungholt(g):                                   # v2.6: SMILLA und die Furt, RUNGHOLT bei Ebbe, TEDE (Stand 44)
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    import json, struct, types
    layouts = [l.get('id') for l in json.load(open(ROOT + '/data/layouts/layouts.json'))['layouts']]
    alt = g.grid
    def grid(self):                                # geladene Karte (Ebbe/Flut); Wasser (Ebene 1) zu Fuss gesperrt
        w, h, v = alt()
        if self.map() == 'Wattenhaven':
            l = self.lay[layouts[self.u(self.sb1() + 50, 2) - 1]]
            v = struct.unpack(f'<{w*h}H', open(ROOT + '/' + l['blockdata_filepath'], 'rb').read())
        if self.map() in ('Wattenhaven', 'Rungholt'):
            v = tuple(x | (1 << 10) if x >> 12 == 1 else x for x in v)
        return w, h, v
    g.grid = types.MethodType(grid, g)
    def talk(x, y, k, n=4, name=None):
        g.goto(x, y); g.run(20)
        for _ in range(3):
            g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
            if g.scripting(): break
        g.mash(shots=(name, n) if name else None)
    for _ in range(8):
        if g.map() == 'Wattenhaven': break
        g.goto(0, 16) if g.map() == 'Wanderduenen' else None; g.step(LEFT); g.run(10)
        if not g.free(): g.mash()
    g.run(40); g.goto(31, 7); cross(g, UP, 'MossdeepCity_House2'); g.run(60)
    for _ in range(3):
        if g.var(STORY) >= 42: break
        talk(4, 5, UP, 6, 'smilla_furt')
    assert g.var(STORY) == 42, g.var(STORY)
    g.goto(4, 7); cross(g, DOWN, 'Wattenhaven'); g.run(60)
    talk(20, 13, UP); g.run(60); g.mash()           # GEZEITENUHR: Ebbe (Ja ist vorgewaehlt)
    assert g.flag(0x285), 'keine Ebbe'
    g.goto(17, 13); g.goto(2, 12); g.step(LEFT); g.run(30)
    for _ in range(80):
        if g.map() == 'Rungholt': break
        g.key(A, 3, 20)
    g.run(120); g.mash(shots=('rungholt_ankunft', 4))
    assert g.map() == 'Rungholt' and g.var(STORY) == 43, (g.map(), g.var(STORY))
    g.cmd('F /tmp/rungholt.state'); status('in RUNGHOLT')
    talk(31, 9, LEFT, 6, 'tede')
    assert g.var(STORY) == 44, g.var(STORY)
    status('v2.6 fertig (RUNGHOLT, TEDE)')
    kirchturm(g)


def kirchturm(g):                                  # v2.7: SMILLA öffnet die Kirche, Sielräder, Arena 5 (Stand 47)
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    import struct, types
    alt = g.grid
    def grid(self):                                # im Kirchturm die Karte aus dem RAM (Ebbe/Flut)
        if self.map() != 'Rungholt_Kirchturm': return alt()
        a = self.sym['gBackupMapLayout']; bw = self.u(a, 4); ptr = self.u(a + 8, 4); v = []
        for y in range(22): v += list(struct.unpack('<15H', self.mem(ptr + ((y + 7) * bw + 7) * 2, 30)))
        return 15, 22, tuple(v)
    g.grid = types.MethodType(grid, g)
    def talk(x, y, k):
        g.goto(x, y); g.run(20)
        for _ in range(3):
            g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
            if g.scripting(): break
        g.mash()
    def rad(x, y, k, ebbe):                        # Sielrad drehen (Ja ist vorgewaehlt)
        for _ in range(3):
            if g.var(0x40FB) == ebbe: break
            talk(x, y, k)
    talk(7, 11, LEFT)                              # SMILLA öffnet die Kirchentür (45)
    assert g.var(STORY) == 45, g.var(STORY)
    g.goto(5, 10); cross(g, UP, 'Rungholt_Kirchturm'); g.run(60); g.mash()
    assert g.var(STORY) == 46, g.var(STORY)
    g.goto(8, 15); rad(8, 15, RIGHT, 1)            # Flut: über die Bohlen, dann Ebbe
    g.goto(2, 8); rad(2, 8, LEFT, 0)               # Ebbe: durchs Becken (JENS), dann Flut
    g.goto(7, 4)                                   # Flut: über die Bohlen (ANTJE)
    for _ in range(3):
        if g.flag(0x86B): break
        talk(7, 4, UP)                             # SMILLA, danach LAPRAS: Ja (behalten)
    assert g.flag(0x86B) and g.var(STORY) == 47, (g.flag(0x86B), g.var(STORY))
    g.cmd('F /tmp/kirchturm.state'); status('v2.7 fertig (Orden 5, Glockenlicht)')
    kloster(g)


def kloster(g):                                    # v2.8: zurück zur FUNKHÖHE, KLOSTERWEG, KLOSTER, MUTTER AGNES (Stand 48)
    # (noch nicht gelaufen) Rückweg: KIRCHTURM -> RUNGHOLT -> Furt -> WATTENHAVEN (Ebbe), GEZEITENUHR auf Flut,
    # am Anleger (24,25) aufs Wasser, SEEWEG nach Süden bis an den rechten Rand (39,72) = LANDESTELLE der FUNKHÖHE.
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def talk(x, y, k):
        g.goto(x, y); g.run(20)
        for _ in range(3):
            g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
            if g.scripting(): break
        g.mash()
    if g.map() == 'Rungholt_Kirchturm': g.goto(7, 19); cross(g, DOWN, 'Rungholt'); g.run(60)
    if g.map() == 'Rungholt': g.goto(35, 13); cross(g, RIGHT, 'Wattenhaven'); g.run(60); g.mash()
    if g.flag(0x285): talk(20, 13, UP); g.run(60); g.mash()   # GEZEITENUHR: Flut
    g.goto(24, 25); g.cmd(f'k {DOWN} 3'); g.run(20)
    for _ in range(40):                            # SURFER (LAPRAS) am Anleger: Ja
        if g.u(g.sym['gPlayerAvatar'], 1) & 8 and g.free(): break
        g.key(A, 3, 30)
    for _ in range(12):
        if g.map() == 'Seeweg': break
        g.step(DOWN); g.run(5)
        if not g.free(): g.mash()
    g.goto(39, 72); cross(g, RIGHT, 'Funkhoehe'); g.run(60); g.mash()
    g.goto(23, 14); cross(g, RIGHT, 'Klosterweg'); g.run(40); g.mash()
    for x, y in ((8, 10), (8, 15), (20, 15), (20, 4), (31, 4), (31, 10), (43, 10)): g.goto(x, y)
    cross(g, RIGHT, 'Kloster'); g.run(40); g.mash()
    g.goto(16, 9); cross(g, UP, 'Kloster_Kirche'); g.run(60); g.mash()
    for _ in range(3):
        if g.var(STORY) >= 48: break
        talk(15, 5, UP)                            # MUTTER AGNES erzählt (48)
    assert g.var(STORY) == 48, g.var(STORY)
    g.cmd('F /tmp/kloster.state'); status('v2.8 fertig (KLOSTER, MUTTER AGNES)')


def kreuzgang(g):                                  # v2.9: AGNES öffnet den KREUZGANG (49), Arena 6 (50)
    # (noch nicht gelaufen) Der Weg durch das Drehfiguren-Rätsel (Arena von Moosbach) ist noch nicht
    # eingetragen; bis zum Prüfpaket v2.9.3 nur bis in den KREUZGANG. kreuzgang_test.py springt per
    # Spielstand vor den Kreis (13,32), der zum Podest (21,10) führt, und kämpft dort gegen AGNES (23,7).
    def talk(x, y, k):
        g.goto(x, y); g.run(20)
        for _ in range(3):
            g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
            if g.scripting(): break
        g.mash()
    if g.var(STORY) == 48: talk(15, 5, UP)          # Frage: Ja = um zu retten
    assert g.var(STORY) == 49, g.var(STORY)
    g.goto(4, 7); cross(g, UP, 'MossdeepCity_Gym'); g.run(60); g.mash()
    raise NotImplementedError('Weg durch den KREUZGANG fehlt noch (Prüfpaket v2.9.3)')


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
