# Akt 1 ohne Fenster: vom Zustand auf der Turmspitze (/tmp/spitze.state aus durchspielen.py)
# durch den Morgen in Ankerbrueck und ueber den Deichweg (v1.4). usage: akt1.py [ROM]
import sys
from gba import *
STORY = 0x404E

def run(g):
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def cross(k, ziel):
        for _ in range(8):
            if g.map() == ziel: break
            g.step(k)
        g.run(40); g.mash()
    def out(x, y): g.goto(x, y); cross(DOWN, 'Ankerbrueck'); g.run(60)
    g.cmd('G /tmp/spitze.state'); g.run(10)
    g.goto(13, 10); g.step(UP); g.run(80); g.mash()   # v2.6.1: Laternentuer seit v2.4.3 auf (13,9)
    for _ in range(5): g.step(DOWN)
    g.goto(6, 17); cross(DOWN, 'Ankerbrueck'); g.run(60)
    g.goto(15, 17); g.step(UP); g.run(40); g.mash(shots=('morgen', 5)); status('Morgen im Labor')
    g.cmd('F /tmp/morgen.state')
    out(6, 12); g.goto(10, 7); g.shot('nordtor_offen')
    def deich(x, y):                               # laufen auf dem Deichweg, auch ueber Niederlagen hinweg
        while g.map() != 'Deichweg' or not g.goto(x, y):
            if g.map() != 'Deichweg':
                print('  Niederlage auf dem Deichweg', g.battles[-1:])
                while g.map() != 'Ankerbrueck': g.step(DOWN); g.mash()
                g.goto(10, 6); cross(UP, 'Deichweg')
    g.goto(10, 6); cross(UP, 'Deichweg'); g.run(30); g.shot('deichweg'); status('Deichweg')
    deich(9, 40); deich(9, 30); status('nach Jan'); deich(10, 16); g.step(RIGHT); g.key(A); g.mash(shots=('harm', 4))
    deich(13, 17); g.goto(14, 17); g.shot('weide'); deich(9, 18)
    deich(9, 12); status('nach Frieda'); deich(9, 10); g.step(UP); g.run(30); g.mash(shots=('fernsicht', 5)); status('Fernsicht')
    deich(9, 6); g.step(RIGHT); g.key(A); g.mash(shots=('schild', 4))
    print('Kaempfe auf dem Deichweg', g.battles[-6:])
    g.cmd('F /tmp/deichweg.state')
    fennhusen(g, cross)


def fennhusen(g, cross):                           # v1.5: Dorf, Ankunft, Hanne, Center, Laden, Sperre im Norden
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)}', flush=True)
    def door(x, y, ziel): g.goto(x, y); cross(UP, ziel); g.run(60)
    def out(x, y): g.goto(x, y); cross(DOWN, 'Fennhusen'); g.run(60)
    def talk(x, y, k, name=None, n=6):
        g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    while g.map() != 'Fennhusen':                  # auch ueber Niederlagen (Klaas oben am Deich) hinweg
        m = g.map()
        if m == 'Deichweg':
            if g.goto(8, 0): g.step(UP); g.run(30)
        elif m == 'Ankerbrueck': g.goto(10, 6); cross(UP, 'Deichweg')
        else: g.step(DOWN); g.mash()
    g.run(60); g.shot('fennhusen_eingang'); status('Fennhusen')
    g.goto(8, 22); g.step(UP); g.run(30); g.mash(shots=('ankunft', 5)); status('Ankunft')
    g.goto(8, 18); g.shot('fennhusen_dorf')
    g.goto(12, 5); g.shot('kapelle_turm'); g.goto(17, 10); g.shot('kapelle')
    talk(17, 9, UP, 'hanne', 10); status('Hanne')
    talk(17, 9, UP, 'hanne_danach', 3)
    talk(10, 8, UP, 'kapellenschild', 3); talk(14, 16, UP, 'hannes_tuer', 3); talk(19, 16, UP, 'okkes_tuer', 3)
    talk(6, 18, DOWN, 'ortsschild', 3)
    door(3, 8, 'FallarborTown_PokemonCenter_1F'); g.shot('center_fenn'); talk(7, 4, UP, 'schwester_fenn', 4)
    talk(3, 3, LEFT, 'center_torf', 3); out(7, 8); status('nach Center')
    door(3, 16, 'FallarborTown_Mart'); g.goto(3, 3); g.cmd(f'k {LEFT} 3'); g.run(20); g.key(A, 3, 90); g.key(A, 3, 60)
    g.key(A, 3, 90); g.shot('laden_fenn')
    for _ in range(12): g.key(B, 3, 30)
    g.mash(btn=B); out(3, 7); status('nach Laden')
    talk(7, 2, LEFT, 'okke', 4); status('Okkes Hinweis')
    g.cmd('F /tmp/fennhusen.state')
    moor(g, cross)


FALLEN = {(5, 25), (17, 25), (15, 39), (7, 53)}     # Trigger "Graben" auf den falschen Zweigen (v2.5.8)
def moor(g, cross):                                # v1.6: Irrlichtmoor, Rätsel, Marin-Kampf 2, Versteck
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def talk(x, y, k, name=None, n=6):
        g.goto(x, y, avoid=FALLEN); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    def ins_moor():                                # von ueberall (auch nach Niederlage im Center) ins Moor
        for _ in range(20):
            m = g.map()
            if m == 'Irrlichtmoor': return
            if m == 'Fennhusen': g.goto(8, 0); cross(UP, 'Irrlichtmoor')
            else: g.step(DOWN); g.mash()
    ins_moor(); g.run(60); status('Irrlichtmoor')
    if g.var(STORY) == 18:
        g.goto(8, 68); g.step(UP); g.run(30); g.mash(shots=('moor_ankunft', 4)); status('Ankunft im Moor')
    g.goto(10, 67); g.cmd(f'k {DOWN} 3'); g.run(20); g.key(A, 3, 60); g.mash(shots=('moor_schild', 4))
    g.goto(8, 63); g.shot('moor_eingang')
    talk(7, 55, LEFT, 'irrlicht', 4)               # falsches Licht, dann absichtlich in den Graben
    g.shot('gabel1'); g.step(UP); g.step(UP); g.run(30); g.mash(shots=('graben', 4)); g.run(60); status('nach dem Graben')
    assert g.map() == 'Irrlichtmoor' and g.pos() == (8, 64), g.pos()
    talk(15, 55, RIGHT, 'echtes_licht', 4)
    talk(7, 41, LEFT, None); g.shot('gabel2')
    talk(11, 26, RIGHT, None); g.shot('gabel3')
    for versuch in range(25):                      # Marin vor der Huette, bei Niederlage zurueck aus dem Center
        ins_moor()
        if g.var(STORY) >= 20: break
        g.goto(11, 23, avoid=FALLEN); g.shot('vor_huette')
        if versuch == 0: g.cmd('F /tmp/vor_marin2.state')     # fuer marin2_test.py
        g.step(UP); g.run(20)
        g.mash(shots=('marin2', 8)); status(f'Marin-Kampf 2, Versuch {versuch + 1}')
    assert g.var(STORY) == 20, g.var(STORY)
    g.goto(11, 20); g.step(UP); g.run(80); g.mash(shots=('versteck', 4)); status('Versteck')
    talk(3, 2, UP, 'funkgeraet', 6); talk(1, 3, LEFT, 'kasten', 4); talk(3, 4, DOWN, 'seekarte', 6)
    talk(7, 3, UP, 'modell', 4); talk(6, 5, UP, 'finsterball', 4); status('Versteck durchsucht')
    assert g.var(STORY) == 21, g.var(STORY)
    g.goto(7, 6); cross(DOWN, 'Irrlichtmoor'); g.run(60); status('wieder draussen')
    g.goto(8, 64, avoid=FALLEN); g.goto(8, 71); cross(DOWN, 'Fennhusen'); g.run(60)
    talk(7, 2, LEFT, 'okke_danach', 4); status('zurueck in Fennhusen')
    g.cmd('F /tmp/moor.state')
    kapelle(g, cross)


TRAUERNDE = [((2, 17), DOWN), ((12, 24), DOWN), ((16, 10), UP), ((15, 4), UP)]   # Wiebke, Gesche, Harke, Tjark
def kapelle(g, cross):                             # v1.7: Tonband, dunkle Kapelle, Hanne, Moorlaterne
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def talk(x, y, k, name=None, n=6):
        g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    def in_kapelle():                              # von ueberall (auch aus dem Center) in die Kapelle
        for _ in range(20):
            m = g.map()
            if m == 'Moorkapelle': return
            if m == 'Fennhusen': g.goto(17, 8); cross(UP, 'Moorkapelle'); g.run(60); g.mash()
            else: g.step(DOWN); g.mash()
    status('vor dem Tonband')
    g.goto(17, 10); g.shot('kapelle_zu')
    talk(17, 9, UP, 'tonband', 6); status('Tonband')
    assert g.var(STORY) == 22, g.var(STORY)
    g.shot('kapelle_offen')
    in_kapelle(); g.shot('kapelle_dunkel'); status('Kapelle')
    talk(5, 25, UP, 'kuester', 4)
    for i, ((x, y), k) in enumerate(TRAUERNDE):
        for versuch in range(6):
            in_kapelle(); vorher = len(g.battles)
            try: talk(x, y, k, f'trauernde{i + 1}', 8)   # Trainer kommen oft selbst entgegen
            except RuntimeError: pass
            if len(g.battles) == vorher and g.map() == 'Moorkapelle':
                g.mash()
            if g.map() == 'Moorkapelle' and len(g.battles) > vorher and g.battles[-1][0] == 1: break
            print('  Niederlage in der Kapelle', g.battles[-1:])
        g.shot(f'kapelle_licht{i + 1}'); status(f'Trauernde {i + 1}')
    # Der Bot verliert beim Lernen neuer Attacken Lehmschuss und Aquaknarre und benutzt keine Traenke.
    # Gegen Hanne bekommt Krabby darum die Attacken eines Spielers und 3 simulierte Supertraenke (wie hanne_test.py --echt).
    import edda_hilfe
    edda_hilfe.EDDA = (1360, 607, 708, 1361)
    alt = g.choose; edda_hilfe.install(g, 0, False, 3); hilfe = g.choose
    def choose():
        a = g.sym['gBattleMons']
        if g.mon(1)[0] in edda_hilfe.EDDA and g.mon(0)[1] != [341, 55, 106, 232]:
            for i, m in enumerate((341, 55, 106, 232)): edda_hilfe.w16(g, a + 12 + 2 * i, m)
            for i, pp in enumerate((15, 25, 30, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
        hilfe()
        if g.mon(1)[0] == 607 and g.mem(a + 37, 1)[0]: g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} 0")
    g.choose = choose
    for versuch in range(15):
        in_kapelle(); g.traenke = 3
        g.goto(4, 4); g.shot('vor_hanne')
        if versuch == 0: g.cmd('F /tmp/vor_hanne.state')      # fuer hanne_test.py
        g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=('hanne_kampf', 8)); status(f'Hanne, Versuch {versuch + 1}')
        if g.var(STORY) >= 23: break
    g.choose = alt
    g.run(60); g.mash(shots=('laterne', 3)); status('Moorlaterne')
    assert g.var(STORY) == 24 and g.flag(0x860 + 0x8), (g.var(STORY), g.flag(0x868))
    print('Leuchtfeuer', g.var(0x408B), 'Orden 2', g.flag(0x868))
    g.shot('laterne_brennt')
    talk(18, 9, UP, 'hanne_nachher', 3); talk(7, 2, LEFT, 'okke_bohlen', 4)
    in_kapelle(); g.shot('kapelle_hell'); talk(5, 25, UP, 'kuester_danach', 4)
    g.goto(5, 26); cross(DOWN, 'Fennhusen'); g.run(60); status('wieder draussen')
    g.cmd('F /tmp/kapelle.state')
    trittbrett(g, cross)
    salzhoeft(g, cross)


TRITT = 0x40DB                                     # VAR_TRITTBRETT
HINNERK = (81, 100, 88)                            # Magnetilo, Voltobal, Sleima
def menu_offen(g, name='Task_HandleScrollingMultichoiceInput'):
    a, f = g.sym['gTasks'], g.sym[name] & ~1
    return any(g.u(a + 40 * i, 4) & ~1 == f and g.mem(a + 40 * i + 4, 1)[0] for i in range(16))
def code_eingeben(g, ziffern, shots=None):         # an der Kellertuer: A, Texte, Ja, vier Raedchen
    g.key(A, 3, 60)
    for n, z in enumerate(ziffern):
        for _ in range(60):
            if menu_offen(g): break
            g.key(A, 3, 40)
        g.run(20)
        for _ in range(z): g.key(DOWN, 3, 12)
        if shots: g.shot(f'{shots}_{n + 1}')
        g.key(A, 3, 30)
def hinnerk_choose(g, traenke=3):                  # Lehmschuss (4x gegen Magnetilo) und simulierte Supertraenke
    import edda_hilfe
    edda_hilfe.EDDA = HINNERK
    alt = g.choose; edda_hilfe.install(g, 0, False, traenke); hilfe = g.choose
    def choose():
        a = g.sym['gBattleMons']
        if g.mon(1)[0] in HINNERK and g.mon(0)[1] != [341, 61, 106, 232]:
            for i, m in enumerate((341, 61, 106, 232)): edda_hilfe.w16(g, a + 12 + 2 * i, m)
            for i, pp in enumerate((15, 30, 30, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
        vorher = g.traenke; hilfe()
        if g.mon(1)[0] in HINNERK and g.traenke == vorher and g.mem(a + 37, 1)[0]:   # Metallklaue gegen Sleima
            g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {3 if g.mon(1)[0] == 88 else 0:x}")
    g.choose = choose
    return alt


def trittbrett(g, cross):                          # v2.3.8: LORENZEN, APOTHEKE, Keller, HINNERK, Basis
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Trittbrett={g.var(TRITT)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def talk(x, y, k, name=None, n=6):
        g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    def zur_tuer():                                # von ueberall in Fennhusen (auch aus dem Center) vor die Kellertuer
        for _ in range(20):
            m = g.map()
            if m == 'Fennhusen_Apotheke': g.goto(5, 4); g.cmd(f'k {UP} 3'); g.run(20); return
            if m == 'Fennhusen': g.goto(19, 16); cross(UP, 'Fennhusen_Apotheke'); g.run(40)
            else: g.step(DOWN); g.mash()
    status('vor LORENZEN')
    g.goto(8, 2); g.step(UP); g.run(30); g.mash(shots=('lorenzen', 6)); status('LORENZEN')
    assert g.var(TRITT) == 2, g.var(TRITT)
    g.goto(8, 2); g.step(UP); g.run(30); g.shot('lorenzen_sperre'); g.mash(); print('Sperre', g.pos())
    assert g.map() == 'Fennhusen', g.map()
    talk(9, 2, RIGHT, 'lorenzen_hinweis', 4)
    talk(19, 16, UP)                               # Tuer ist jetzt offen: hinein
    if g.map() != 'Fennhusen_Apotheke': cross(UP, 'Fennhusen_Apotheke')
    g.run(40); g.shot('apotheke'); status('APOTHEKE')
    zur_tuer(); g.cmd('F /tmp/vor_hinnerk.state')  # fuer hinnerk_test.py (Stand 2, vor der Kellertuer)
    code_eingeben(g, (1, 2, 3, 4)); g.mash(); g.shot('code_falsch'); print('falscher Code', g.var(TRITT), g.map())
    assert g.var(TRITT) == 2
    zur_tuer(); alt = hinnerk_choose(g)
    for versuch in range(10):
        g.traenke = 3
        if versuch == 0: code_eingeben(g, (7, 3, 0, 9), 'code')
        else: zur_tuer(); g.key(A, 3, 60)
        g.mash(shots=('keller', 8)); status(f'HINNERK, Versuch {versuch + 1}')
        if g.var(TRITT) >= 4: break
    g.choose = alt
    assert g.var(TRITT) == 4, g.var(TRITT)
    g.run(60); g.shot('basis'); print('Auftraege', [g.var(v) for v in (0x40DC, 0x40E5, 0x40F7)])
    g.goto(9, 2); g.step(UP); g.run(60); g.mash(); status('wieder oben')
    g.goto(3, 6)
    for _ in range(6):
        if g.map() != 'Fennhusen_Apotheke': break
        g.step(DOWN)
    g.run(60); g.mash(); status('draussen')
    talk(12, 17, DOWN, 'antje', 6); talk(13, 17, DOWN, 'jelle', 3)
    talk(5, 9, DOWN, 'soenke', 5); talk(7, 2, LEFT, 'okke_bruno', 6)
    print('Auftraege nach Lohn', [g.var(v) for v in (0x40DC, 0x40E5, 0x40F7)])
    g.cmd('F /tmp/trittbrett.state')


def salzhoeft(g, cross):                           # v1.8: Moor nach Norden, Salzhöft, TELSE, KNUT, Lagerhaus
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def talk(x, y, k, name=None, n=6):
        if g.map() == 'VerdanturfTown_PokemonCenter_1F' and draussen[0]: nach_salzhoeft()   # nach Niederlage im Gras
        g.goto(x, y, avoid=FALLEN if g.map() == 'Irrlichtmoor' else ()); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    draussen = [True]
    def door(x, y, ziel): g.goto(x, y); cross(UP, ziel); g.run(60); draussen[0] = False
    def out(x, y): g.goto(x, y); cross(DOWN, 'Salzhoeft'); g.run(60); draussen[0] = True
    def nach_salzhoeft():                          # von ueberall (auch aus dem Center) nach Salzhoeft
        for _ in range(30):
            m = g.map()
            if m == 'Salzhoeft': return
            if m == 'Fennhusen': g.goto(8, 0); cross(UP, 'Irrlichtmoor'); g.run(40)
            elif m == 'Irrlichtmoor': g.goto(16, 1, avoid=FALLEN); cross(UP, 'Salzhoeft'); g.run(40)
            elif m == 'Salzhoeft_Lagerhaus': g.goto(15, 2); cross(RIGHT, 'Salzhoeft'); g.run(40)
            else: g.step(DOWN); g.mash()
    nach_salzhoeft(); g.run(60); g.shot('salz_eingang'); status('Salzhoeft')
    g.goto(16, 23); g.step(UP); g.run(30); g.mash(shots=('salz_ankunft', 4)); status('Ankunft')
    assert g.var(STORY) == 25, g.var(STORY)
    g.goto(16, 19); g.shot('salz_weg'); g.goto(10, 9); g.shot('salz_mitte'); g.goto(10, 8); g.shot('salz_gradierwerk')
    talk(13, 22, UP, 'salz_ortsschild', 3); talk(10, 7, UP, 'salz_gradierwerk_text', 4)
    talk(5, 14, UP, 'salz_tor_zu', 3)
    talk(16, 8, UP, 'telse', 8); status('TELSE')
    assert g.var(STORY) == 26, g.var(STORY)
    g.shot('knut_da')
    # Wie gegen Hanne: Krabby bekommt im Kampf die Attacken eines Spielers (Lehmschuss, Aquaknarre, Haertner,
    # Metallklaue) und 2 simulierte Supertraenke je Kampf; der Bot verliert sie sonst beim Lernen neuer Attacken.
    import edda_hilfe
    edda_hilfe.EDDA = (422, 747, 827, 592)          # Shellos, Mareanie (KNUT), Nickit, Frillish (SUENJE)
    alt = g.choose; edda_hilfe.install(g, 0, False, 2); hilfe = g.choose
    def choose():
        a = g.sym['gBattleMons']
        if g.mon(1)[0] in edda_hilfe.EDDA and g.mon(0)[1] != [341, 55, 106, 232]:
            for i, m in enumerate((341, 55, 106, 232)): edda_hilfe.w16(g, a + 12 + 2 * i, m)
            for i, pp in enumerate((15, 25, 30, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
        hilfe()
    g.choose = choose
    for versuch in range(15):                      # KNUT, bei Niederlage zurueck aus dem Center
        nach_salzhoeft(); g.traenke = 2
        if g.flag(0x3C): break
        try:
            g.goto(9, 14); g.run(10); g.goto(8, 14); g.mash(shots=('knut', 8))
            if g.map() == 'Salzhoeft' and not g.flag(0x3C):
                talk(6, 14, LEFT, 'knut_ansprechen', 8)
        except RuntimeError as e: print('  ', e)
        status(f'KNUT, Versuch {versuch + 1}')
    assert g.flag(0x3C), 'KNUT nicht besiegt'
    g.shot('knut_weg')
    for versuch in range(15):                      # Lagerhaus und SÜNJE
        nach_salzhoeft(); g.traenke = 2; door(5, 14, 'Salzhoeft_Lagerhaus'); draussen[0] = False; g.shot('lagerhaus')
        try:
            if versuch == 0: talk(16, 8, DOWN, 'tauchball', 4)
            talk(2, 4, DOWN, 'suenje', 8)
            if g.map() == 'Salzhoeft_Lagerhaus':
                talk(1, 5, DOWN, 'helme', 8)
        except RuntimeError as e: print('  ', e)
        status(f'Lagerhaus, Versuch {versuch + 1}')
        if g.var(STORY) >= 27: break
    assert g.var(STORY) == 27, g.var(STORY)
    g.choose = alt
    talk(1, 5, DOWN, 'helme_danach', 4); talk(4, 5, DOWN, 'lager_kisten', 3); talk(15, 9, DOWN, 'lager_liste', 3)
    g.goto(15, 2); cross(RIGHT, 'Salzhoeft'); g.run(60); draussen[0] = True; status('wieder draussen')   # Pfeil-Warp an der Leiter
    talk(16, 8, UP, 'telse_danach', 4); talk(17, 14, UP, 'klopfen', 6); talk(20, 13, UP, 'siedehaus_schild', 4)
    talk(9, 8, UP, 'salzsieder', 4); talk(17, 17, RIGHT, 'salz_alte', 4)
    door(4, 19, 'VerdanturfTown_PokemonCenter_1F'); g.shot('center_salz'); talk(7, 4, UP, 'schwester_salz', 4)
    talk(5, 5, LEFT, 'center_salz_mann', 3); out(7, 8)
    door(13, 19, 'VerdanturfTown_Mart'); g.goto(3, 3); g.cmd(f'k {LEFT} 3'); g.run(20); g.key(A, 3, 90); g.key(A, 3, 60)
    g.key(A, 3, 90); g.shot('laden_salz')
    for _ in range(12): g.key(B, 3, 30)
    g.mash(btn=B); out(3, 7)
    talk(3, 20, DOWN, 'hypertrank', 4); status('Salzhoeft fertig')
    g.cmd('F /tmp/salzhoeft.state')
    siedehaus(g, cross)


# ---------------------------------------------------------------- v1.9: Siedehaus (Arena 3)
GYM = {'1': 'LavaridgeTown_Gym_1F', 'B': 'LavaridgeTown_Gym_B1F'}
def gym_plan():
    """Graph beider Stockwerke: Schächte (1F) und Ventile (B1F) wechseln das Stockwerk."""
    import json, struct
    lay = {l.get('id'): l for l in json.load(open(ROOT + '/data/layouts/layouts.json'))['layouts']}
    def attrs(p): b = open(ROOT + '/' + p, 'rb').read(); return struct.unpack(f'<{len(b) // 2}H', b)
    prim = attrs('data/tilesets/primary/building/metatile_attributes.bin')
    sec = attrs('data/tilesets/secondary/lavaridge_gym/metatile_attributes.bin')
    F = {}
    for f, m in GYM.items():
        d = json.load(open(f'{ROOT}/data/maps/{m}/map.json')); l = lay[d['layout']]; w, h = l['width'], l['height']
        v = struct.unpack(f'<{w * h}H', open(ROOT + '/' + l['blockdata_filepath'], 'rb').read())
        aktiv = {}
        for i, a in enumerate(d['warp_events']):
            mt = v[a['y'] * w + a['x']] & 0x3FF
            if (prim[mt] if mt < 512 else sec[mt - 512]) & 0xFF in (41, 104) and a['dest_map'].startswith('MAP_LAVARIDGE'):
                aktiv[a['x'], a['y']] = int(a['dest_warp_id'])
        F[f] = (w, h, v, d['warp_events'], aktiv)
    return F
def gym_weg(F, start, ziel):
    """Kuerzester Weg; gibt die Liste der Stockwerkwechsel (Stockwerk, Schacht/Ventil) bis zum Ziel."""
    prev = {start: None}; q = deque([start])
    while q:
        c = q.popleft()
        if c == ziel: break
        f, x, y = c; w, h, v, W, aktiv = F[f]
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            nx, ny = x + dx, y + dy
            if not (0 <= nx < w and 0 <= ny < h) or v[ny * w + nx] >> 10 & 3: continue
            n = (f, nx, ny)
            if (nx, ny) in aktiv:
                o = 'B' if f == '1' else '1'; d = F[o][3][aktiv[nx, ny]]; n = (o, d['x'], d['y'])
            if n not in prev: prev[n] = (c, (f, nx, ny)); q.append(n)
    assert ziel in prev, 'kein Weg im Siedehaus'
    wechsel = []; c = ziel
    while prev[c]:
        c0, t = prev[c]
        if c0[0] != c[0]: wechsel.append(t)
        c = c0
    return wechsel[::-1]

def siedehaus(g, cross):                           # v1.9: Klopfen, Siedehaus mit Schaechten, BERTOLD, Siedefeuer
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def talk(x, y, k, name=None, n=6):
        g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    def nach_salzhoeft():
        for _ in range(30):
            m = g.map()
            if m == 'Salzhoeft': return
            if m in GYM.values(): return
            g.step(DOWN); g.mash()
    F = gym_plan()
    def floor(): return next((f for f, m in GYM.items() if m == g.map()), None)
    def zu_bertold(shots=False):                   # durch Schaechte und Dampf bis vor BERTOLD (13,10)
        n = 0
        for _ in range(40):
            f = floor()
            if f is None: return False
            if f == '1' and g.pos() == (13, 10): return True
            w = gym_weg(F, (f, *g.pos()), ('1', 13, 10))
            if not w: g.goto(13, 10, avoid=set(F['1'][4])); continue
            wf, wx, wy = w[0]
            vorher = g.map()
            try: g.goto(wx, wy, avoid=set(F[wf][4]) - {(wx, wy)})
            except RuntimeError as e: print('  ', e); g.mash(); continue
            for _ in range(30):
                g.run(10)
                if g.free(): break
            g.mash()
            if shots and g.map() != vorher: g.shot(f'siede_wechsel{n:02d}'); n += 1
        return False
    status('vor dem Siedehaus')
    if g.var(STORY) == 27: talk(17, 14, UP, 'klopfen', 6); status('Klopfen')   # sonst schon am Ende von salzhoeft()
    assert g.var(STORY) == 28, g.var(STORY)
    g.shot('siedehaus_offen')
    g.goto(17, 14); cross(UP, GYM['1']); g.run(30); g.mash(shots=('siede_betreten', 6)); g.shot('siede_innen'); status('Siedehaus')
    talk(14, 16, RIGHT, 'siede_alter', 6)
    import edda_hilfe
    edda_hilfe.EDDA = (1320, 1321, 1322, 688, 524, 837, 1358)
    alt = g.choose; edda_hilfe.install(g, 0, False, 2); hilfe = g.choose
    ECHT = (341, 61, 106, 232)                     # Lehmschuss, Blubbstrahl, Haertner, Metallklaue
    def choose():
        a = g.sym['gBattleMons']
        if g.mon(1)[0] in edda_hilfe.EDDA and g.mon(0)[1] != list(ECHT):
            for i, m in enumerate(ECHT): edda_hilfe.w16(g, a + 12 + 2 * i, m)
            for i, pp in enumerate((15, 20, 30, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
        hilfe()
    g.choose = choose
    for versuch in range(15):
        nach_salzhoeft(); g.traenke = 2
        if g.map() == 'Salzhoeft': g.goto(17, 14); cross(UP, GYM['1']); g.run(30); g.mash()
        try: ok = zu_bertold(shots=versuch == 0)
        except RuntimeError as e: print('  ', e); ok = False
        status(f'zu BERTOLD, Versuch {versuch + 1}')
        if not ok: continue
        if versuch == 0 or not __import__('os').path.exists('/tmp/vor_bertold.state'): g.cmd('F /tmp/vor_bertold.state')
        g.shot('vor_bertold'); g.traenke = 3
        g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=('bertold_kampf', 10)); status(f'BERTOLD, Versuch {versuch + 1}')
        if g.var(STORY) >= 29: break
    g.choose = alt
    g.run(60); g.mash(shots=('siedefeuer', 3)); status('Siedefeuer')
    assert g.var(STORY) == 30 and g.flag(0x869), (g.var(STORY), g.flag(0x869))
    print('Leuchtfeuer', g.var(0x408B), 'Orden 3', g.flag(0x869), 'TM Durchbruch', g.flag(0xA8))
    g.shot('siedefeuer_brennt')
    talk(17, 15, RIGHT, 'bertold_draussen', 4); talk(16, 8, UP, 'telse_feuer', 4); talk(17, 14, UP, 'siedetuer_offen', 2)
    g.goto(17, 14); cross(UP, GYM['1']); g.run(30); g.mash(); g.shot('siede_leer')
    talk(14, 16, RIGHT, 'siede_alter_danach', 4)
    g.goto(13, 17); cross(DOWN, 'Salzhoeft'); g.run(60); g.mash(); status('wieder draussen')
    g.cmd('F /tmp/siedehaus.state')
    finale(g, cross)


# ---------------------------------------------------------------- v2.0: Akt-1-Finale
def finale(g, cross):                              # Neumondnacht, Marin-Kampf 3, GRETE, Funkgeraet, Ende von Akt 1
    def status(t): print(f'{t}: {g.map()} {g.pos()} Story={g.var(STORY)} Kaempfe={len(g.battles)} {g.battles[-1:]}', flush=True)
    def talk(x, y, k, name=None, n=6):
        g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
        g.mash(shots=(name, n) if name else None)
    def nach_draussen():
        for _ in range(30):
            if g.map() == 'Salzhoeft': return
            g.step(DOWN); g.mash()
    nach_draussen(); status('vor der Nacht')
    assert g.var(STORY) == 30, g.var(STORY)
    talk(18, 15, UP, 'bertold_nacht', 6); g.run(120); g.mash(); status('Nacht')
    assert g.var(STORY) == 31, g.var(STORY)
    g.shot('nacht_center'); g.goto(10, 12); g.shot('nacht_kutten')
    import edda_hilfe
    edda_hilfe.EDDA = (820, 747, 592, 198, 318)   # Marin: Greedent, Mareanie, Frillish; GRETE: Murkrow, Mareanie, Carvanha
    BESTE = {820: 280, 747: 232, 592: 232, 198: 280, 318: 280}
    ECHT = (341, 106, 280, 232)                    # Lehmschuss, Haertner, Durchbruch (TM von BERTOLD), Metallklaue
    alt = g.choose; edda_hilfe.install(g, 0, False, 3); hilfe = g.choose
    def choose():
        a = g.sym['gBattleMons']
        if g.mon(1)[0] in edda_hilfe.EDDA and g.mon(0)[1] != list(ECHT):
            for i, m in enumerate(ECHT): edda_hilfe.w16(g, a + 12 + 2 * i, m)
            for i, pp in enumerate((15, 30, 15, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
        mv = g.mon(0)[1]; hp, mx = g.mon(0)[2], g.mon(0)[4]
        if g.traenke and 0 < hp * 3 < mx: hilfe(); return   # Trank wie gegen BERTOLD: 60 KP, Zug mit Haertner
        b = BESTE.get(g.mon(1)[0])
        if b in mv: g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {mv.index(b):x}")
        else: hilfe()
    g.choose = choose
    for versuch in range(15):
        nach_draussen(); g.traenke = 3
        if g.var(STORY) >= 33: break
        try:
            g.goto(10, 9)
            if versuch == 0: g.cmd('F /tmp/vor_finale.state')
            import glob, os                        # Bilder nur vom letzten Versuch behalten
            for f in glob.glob(SHOTS + '/finale_*'): os.remove(f)
            g.step(UP); g.run(30)
            g.mash(limit=6000, shots=('finale', 4))
        except RuntimeError as e: print('  ', e)
        status(f'Finale, Versuch {versuch + 1}')
        if g.var(STORY) >= 33: break
    g.choose = alt
    g.run(120); g.mash(); status('Morgen nach dem Finale')
    assert g.var(STORY) == 33, g.var(STORY)
    print('Leuchtfeuer', g.var(0x408B), 'Kaempfe', g.battles[-4:])
    g.shot('morgen_salzhoeft')
    talk(18, 15, UP, 'bertold_morgen', 4); talk(16, 8, UP, 'telse_morgen', 4); talk(17, 17, RIGHT, 'alte_morgen', 4)
    status('Akt 1 fertig')
    g.cmd('F /tmp/finale.state')


if __name__ == '__main__':
    g = Game(*[a for a in sys.argv[1:] if a.endswith('.gba')]); g.run(10)
    def cross(k, ziel):
        for _ in range(8):
            if g.map() == ziel: break
            g.step(k)
        g.run(40); g.mash()
    if '--finale' in sys.argv:                     # ab /tmp/siedehaus.state nur das Finale
        g.cmd('G /tmp/siedehaus.state'); g.run(10); finale(g, cross)
    elif '--siedehaus' in sys.argv:                  # ab /tmp/salzhoeft.state nur das Siedehaus
        g.cmd('G /tmp/salzhoeft.state'); g.run(10); siedehaus(g, cross)
    elif '--salzhoeft' in sys.argv:                  # ab /tmp/trittbrett.state nur Salzhoeft
        g.cmd('G /tmp/trittbrett.state'); g.run(10); salzhoeft(g, cross)
    elif '--trittbrett' in sys.argv:                 # ab /tmp/kapelle.state nur die Quest in Fennhusen (v2.3.8)
        g.cmd('G /tmp/kapelle.state'); g.run(10); trittbrett(g, cross)
    elif '--kapelle' in sys.argv:                    # ab /tmp/moor.state nur die Kapelle
        g.cmd('G /tmp/moor.state'); g.run(10); kapelle(g, cross)
    elif '--moor' in sys.argv:                       # ab /tmp/fennhusen.state nur das Moor
        g.cmd('G /tmp/fennhusen.state'); g.run(10)
        def cross(k, ziel):
            for _ in range(8):
                if g.map() == ziel: break
                g.step(k)
            g.run(40); g.mash()
        moor(g, cross)
    else: run(g)
