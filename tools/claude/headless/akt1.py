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
    g.goto(10, 3); g.step(UP); g.run(80); g.mash()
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


FALLEN = {(5, 12), (17, 12), (15, 22), (7, 32)}     # Trigger "Graben" auf den falschen Zweigen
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
        g.goto(8, 46); g.step(UP); g.run(30); g.mash(shots=('moor_ankunft', 4)); status('Ankunft im Moor')
    g.goto(10, 47); g.cmd(f'k {DOWN} 3'); g.run(20); g.key(A, 3, 60); g.mash(shots=('moor_schild', 4))
    g.goto(11, 42); g.shot('moor_eingang')
    talk(7, 34, LEFT, 'irrlicht', 4)               # falsches Licht, dann absichtlich in den Graben
    g.shot('gabel1'); g.step(UP); g.step(UP); g.run(30); g.mash(shots=('graben', 4)); g.run(60); status('nach dem Graben')
    assert g.map() == 'Irrlichtmoor' and g.pos() == (11, 40), g.pos()
    talk(15, 34, RIGHT, 'echtes_licht', 4)
    talk(7, 24, LEFT, None); g.shot('gabel2')
    talk(11, 13, RIGHT, None); g.shot('gabel3')
    for versuch in range(25):                      # Marin vor der Huette, bei Niederlage zurueck aus dem Center
        ins_moor()
        if g.var(STORY) >= 20: break
        g.goto(11, 9, avoid=FALLEN); g.shot('vor_huette')
        if versuch == 0: g.cmd('F /tmp/vor_marin2.state')     # fuer marin2_test.py
        g.step(UP); g.run(20)
        g.mash(shots=('marin2', 8)); status(f'Marin-Kampf 2, Versuch {versuch + 1}')
    assert g.var(STORY) == 20, g.var(STORY)
    g.goto(11, 6); g.step(UP); g.run(80); g.mash(shots=('versteck', 4)); status('Versteck')
    talk(3, 2, UP, 'funkgeraet', 6); talk(1, 3, LEFT, 'kasten', 4); talk(3, 4, DOWN, 'seekarte', 6)
    talk(7, 3, UP, 'modell', 4); talk(6, 5, UP, 'finsterball', 4); status('Versteck durchsucht')
    assert g.var(STORY) == 21, g.var(STORY)
    g.goto(7, 6); cross(DOWN, 'Irrlichtmoor'); g.run(60); status('wieder draussen')
    g.goto(11, 40, avoid=FALLEN); g.goto(8, 49); cross(DOWN, 'Fennhusen'); g.run(60)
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


if __name__ == '__main__':
    g = Game(*[a for a in sys.argv[1:] if a.endswith('.gba')]); g.run(10)
    def cross(k, ziel):
        for _ in range(8):
            if g.map() == ziel: break
            g.step(k)
        g.run(40); g.mash()
    if '--kapelle' in sys.argv:                    # ab /tmp/moor.state nur die Kapelle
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
