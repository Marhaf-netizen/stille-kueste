# v2.3.12: VMs ohne Fenster pruefen (mit Schrift in den Bildern).
# A (normale ROM, Zustaende aus durchspielen.py; STATE_ROM/STATE_ELF wie in funkraum_test.py):
#    OKKE gibt ZERSCHNEIDER erst nach Orden 2, der Salzsieder ZERTRUEMMERER erst nach Orden 3,
#    BERTOLD STAERKE ab Stand 33, ILKA BLITZ und EDDA per Funk FLIEGEN ab Stand 39.
# B (Test-ROM aus vm_testrom.sh, VM=/tmp/v2312t.gba, VM_ELF=/tmp/v2312t.elf): die Wandkarte im Center der
#    Funkhoehe lehrt das erste Pokemon die Feldattacken. Ohne Orden: Meldung im Team-Menue, Fels und Findling
#    bleiben liegen. Mit Orden: BLITZ (Hoehle per Speicher vorgetaeuscht), ZERTRUEMMERER und STAERKE in der
#    Windheide, FLIEGEN nach Fennhusen (mit FLAG_FLUGSPERRE gesperrt), ZERSCHNEIDER im Moor und am Deichweg;
#    hinter jedem Hindernis liegt ein Item.
# Screenshots: /home/claude/shots/vm/
# usage: vm_test.py ROM [--nur A,B]
import sys, os
NUR_VM = sys.argv[sys.argv.index('--nur') + 1].split(',') if '--nur' in sys.argv else ['A', 'B']
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/vm'
sys.argv = sys.argv[:2] + ['--nur', '-']
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/funkraum_test.py').read().split("if 'A' in NUR")[0])
import gba; gba.SHOTS = os.environ['SHOTS'] = os.environ['SHOTS'][:-len('/funkraum')] if os.environ['SHOTS'].endswith('/funkraum') else os.environ['SHOTS']
os.makedirs(gba.SHOTS, exist_ok=True)

HM = dict(CUT=0x89, ROCK=0x6B, STRENGTH=0x6A, FLASH=0x6D, FLY=0x6E)
BADGE = {i: 0x866 + i for i in range(1, 9)}
USE_FLASH, USE_STRENGTH, FLUGSPERRE = 0x888, 0x889, 0x276
ITEMS = dict(deich=0x54, moor=0x55, fels=0x68, findling=0xE9)
def setflag(f, an=True):
    a = g.sb1() + g.flagoff + f // 8; v = g.u(a, 1)
    g.cmd(f'w {a:x} {(v | 1 << f % 8) if an else (v & ~(1 << f % 8)):x}')
def setvar(v, n):
    a = g.sb1() + g.varoff + (v - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8:x}')
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def ansprechen(x, y, k, name, n=3):
    g.goto(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60)
    g.mash(shots=(name, n))

# ------------------------------------------------------------------ A: wer gibt die VMs
if 'A' in NUR_VM:
    # OKKE vor Orden 2 (Stand 17/18): keine VM
    starte(state='/tmp/fennhusen.state')
    check(not g.flag(BADGE[2]), f'Fennhusen vor HANNE: kein Orden 2 (Stand {g.var(STORY)})')
    ansprechen(7, 2, LEFT, 'a_okke_ohne_orden', 4)
    check(not g.flag(HM['CUT']), 'OKKE gibt ohne Orden 2 keine VM')
    # OKKE nach Orden 2 (Stand 24): ZERSCHNEIDER, mit Schrift
    starte(state='/tmp/kapelle.state')          # durchspielen.py hat OKKE nach der Laterne schon angesprochen
    check(g.flag(BADGE[2]) and g.flag(HM['CUT']), f'Durchlauf: nach Orden 2 hat OKKE ZERSCHNEIDER gegeben ({g.flag(HM["CUT"])})')
    umziehen('/tmp/kapelle.state', lambda: setflag(HM['CUT'], False), '/tmp/vmt_a.sav')
    check(g.flag(BADGE[2]) and not g.flag(HM['CUT']), f'Szene mit Schrift: Orden 2, Flag geloescht ({g.map()} {g.pos()})')
    ansprechen(7, 2, LEFT, 'a_okke', 2)
    check(g.flag(HM['CUT']) == 1, 'OKKE gibt ZERSCHNEIDER (FLAG_RECEIVED_HM_CUT)')
    ansprechen(7, 2, LEFT, 'a_okke_danach', 3)
    # Salzsieder vor Orden 3: keine VM
    starte(state='/tmp/salzhoeft.state')
    check(not g.flag(BADGE[3]), f'Salzhoeft vor BERTOLD: kein Orden 3 (Stand {g.var(STORY)})')
    ansprechen(9, 8, UP, 'a_sieder_ohne_orden', 4)
    check(not g.flag(HM['ROCK']), 'Salzsieder gibt ohne Orden 3 keine VM')
    # nach dem Finale (Stand 33): Sieder ZERTRUEMMERER, BERTOLD STAERKE
    starte(state='/tmp/finale.state')           # durchspielen.py spricht BERTOLD am Morgen an, den Sieder nicht
    check(g.flag(HM['STRENGTH']) and not g.flag(HM['ROCK']), f'Durchlauf: STAERKE {g.flag(HM["STRENGTH"])}, ZERTRUEMMERER {g.flag(HM["ROCK"])}')
    umziehen('/tmp/finale.state', lambda: setflag(HM['STRENGTH'], False), '/tmp/vmt_a.sav')
    check(g.flag(BADGE[3]) and g.var(STORY) == 33, f'Morgen nach dem Finale: Orden 3, Stand {g.var(STORY)}')
    ansprechen(9, 8, UP, 'a_sieder', 2)
    check(g.flag(HM['ROCK']) == 1, 'Salzsieder gibt ZERTRUEMMERER (FLAG_RECEIVED_HM_ROCK_SMASH)')
    ansprechen(9, 8, UP, 'a_sieder_danach', 3)
    ansprechen(18, 15, UP, 'a_bertold', 2)
    check(g.flag(HM['STRENGTH']) == 1, 'BERTOLD gibt STAERKE (FLAG_RECEIVED_HM_STRENGTH)')
    ansprechen(18, 15, UP, 'a_bertold_danach', 3)
    # ILKA nach dem Funkfeuer: durchspielen.py hat sie schon angesprochen, also VMs schon da
    starte(state='/tmp/station.state')
    check(g.var(STORY) == 39 and g.flag(HM['FLASH']) and g.flag(HM['FLY']),
          f'Durchlauf: nach ILKA BLITZ {g.flag(HM["FLASH"])} und FLIEGEN {g.flag(HM["FLY"])} (Stand {g.var(STORY)})')
    # Szene mit Schrift: Flags loeschen, ILKA noch einmal ansprechen
    def raus():
        g.goto(4, 19); cross(DOWN, 'Funkhoehe'); g.run(30)
        setflag(HM['FLASH'], False); setflag(HM['FLY'], False)
    umziehen('/tmp/station.state', raus, '/tmp/vmt_ilka.sav')
    check(g.map() == 'Funkhoehe' and not g.flag(HM['FLY']), f'Funkhoehe, VMs zurueckgesetzt: {g.pos()}')
    g.goto(13, 10); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
    g.mash(shots=('a_ilka_edda', 2))
    check(g.flag(HM['FLASH']) and g.flag(HM['FLY']), f'ILKA gibt BLITZ {g.flag(HM["FLASH"])}, EDDA FLIEGEN {g.flag(HM["FLY"])}')
    ansprechen(13, 10, UP, 'a_ilka_danach', 3)
    g.p.kill(); g = None

# ------------------------------------------------------------------ B: VMs einsetzen (Test-ROM)
def team_menue():
    for _ in range(4):
        g.run(60); g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 1")          # POKeMON
        g.key(START, 3, 40); g.key(A, 3, 90); g.run(30)
        if cb() == g.sym['CB2_UpdatePartyMenu'] & ~1: break
        g.key(B, 3, 40); g.mash(btn=B)
    g.key(A, 3, 40); g.run(20)
def feldattacke(nr, name):
    """Team-Menue, erstes Pokemon, Eintrag nr (0 BERICHT, 1-4 Attacken in Reihenfolge)."""
    team_menue()
    for _ in range(nr): g.key(DOWN, 3, 20)
    g.shot(f'{name}_menue'); g.key(A, 3, 60); g.run(60); g.shot(name)
def zu():
    for _ in range(8):
        if g.free(): break
        g.key(B, 3, 40); g.run(20)
    g.run(30); g.mash(btn=B)
def wandkarte_lehrt(satz):
    setvar(0x400F, satz)
    g.goto(11, 2); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.run(60)
    for _ in range(40):
        if cb() == g.sym['MCB2_FieldUpdateRegionMap'] & ~1: break
        g.key(A, 3, 30)
    g.run(60); g.key(B, 3, 60); g.run(60); g.mash(btn=B)
def ja():                                          # Ja/Nein-Frage mit Ja beantworten, Rest wegdruecken
    for _ in range(3): g.key(A, 3, 40)
    g.run(60); g.mash()
def fliegen_nach(ziel, feld, pos, name):
    feldattacke(4, name + '_wahl')
    ok = cb() == g.sym['CB2_FlyMap'] & ~1
    check(ok, f'{name}: Flugkarte offen (cb {cb():x})')
    if not ok: zu(); return
    g.run(60)
    a = g.u(g.sym['sRegionMap'], 4)
    for _ in range(60):
        x, y = g.u(a + 0x54, 2) - 1, g.u(a + 0x56, 2) - 2
        if (x, y) == feld: break
        g.key(RIGHT if x < feld[0] else LEFT if x > feld[0] else DOWN if y < feld[1] else UP, 3, 14)
    g.run(30); g.shot(name + '_karte'); g.key(A, 3, 60); g.run(120)
    for _ in range(150):
        g.run(20)
        if g.map() == ziel and g.free(): break
    g.run(60); g.mash(); g.shot(name + '_ankunft')
    check(g.map() == ziel and g.pos() == pos, f'geflogen nach {ziel}: {g.map()} {g.pos()}')

if 'B' in NUR_VM and os.environ.get('VM'):
    ROM[:] = [os.environ['VM']]; ELF0 = os.environ.get('VM_ELF', ELF0)
    SAV = '/tmp/vmt_b.sav'
    def ins_center():
        g.goto(4, 19); cross(DOWN, 'Funkhoehe'); g.run(30)
        g.goto(4, 14); cross(UP, 'FortreeCity_PokemonCenter_1F'); g.run(30)
    os.environ.pop('STATE_ROM', None)
    ROM_STATE = os.environ.get('VM_STATE_ROM')               # Zustand stammt aus der normalen ROM
    if ROM_STATE: os.environ['STATE_ROM'] = ROM_STATE; os.environ['STATE_ELF'] = os.environ.get('VM_STATE_ELF', '')
    umziehen('/tmp/station.state', ins_center, SAV)
    check(g.map() == 'FortreeCity_PokemonCenter_1F', f'Test-ROM im Center der Funkhoehe: {g.map()}')
    # nicht bei der Schwester heilen: danach zeichnet libmgba ohne Fenster keine Schrift mehr (schon in v2.3.5)
    setvar(0x4021, 999)                                      # VAR_REPEL_STEP_COUNT: keine wilden Pokemon unterwegs
    wandkarte_lehrt(0)                                       # ZERSCHNEIDER, ZERTRUEMMERER, STAERKE, BLITZ
    # ohne Orden: Meldung, nichts passiert
    for b in (2, 3, 4): setflag(BADGE[b], False)
    for nr, name in ((1, 'zerschneider'), (2, 'zertruemmerer'), (3, 'staerke'), (4, 'blitz')):
        feldattacke(nr, f'b_ohne_orden_{name}')
        check(cb() == g.sym['CB2_UpdatePartyMenu'] & ~1, f'{name} ohne Orden: bleibt im Team-Menue')
        zu()
    check(not g.flag(USE_FLASH) and not g.flag(USE_STRENGTH), 'ohne Orden: weder BLITZ noch STAERKE aktiv')
    for b in (2, 3, 4): setflag(BADGE[b])
    # BLITZ: drinnen geht es nicht, in einer (vorgetaeuschten) Hoehle schon
    feldattacke(4, 'b_blitz_center'); zu()
    check(not g.flag(USE_FLASH), 'BLITZ im Center: geht hier nicht')
    hdr = g.sym['gMapHeader'] + 0x1A; alt = g.u(hdr, 1)
    g.cmd(f'w {hdr:x} {alt | 0x20:x}')
    feldattacke(4, 'b_blitz_hoehle'); g.run(120); g.mash(); g.shot('b_blitz_danach')
    check(g.flag(USE_FLASH) == 1, f'BLITZ in der Hoehle eingesetzt (FLAG_SYS_USE_FLASH {g.flag(USE_FLASH)})')
    g.cmd(f'w {hdr:x} {alt:x}'); setflag(USE_FLASH, False)
    wandkarte_lehrt(1)                                       # ... FLIEGEN statt BLITZ
    g.goto(7, 8); cross(DOWN, 'Funkhoehe'); g.run(30)
    g.goto(11, 21); cross(DOWN, 'Windheide'); g.run(40)
    check(g.map() == 'Windheide', f'in der Windheide: {g.pos()}')
    # rissiger Fels (9,16): ohne Orden 3 bleibt er liegen
    setflag(BADGE[3], False)
    ansprechen(10, 16, LEFT, 'b_fels_ohne_orden', 3)
    g.step(LEFT); g.run(20)
    check(g.pos() == (10, 16), f'Fels ohne Orden liegt noch: {g.pos()}')
    setflag(BADGE[3])
    g.cmd(f'k {LEFT} 3'); g.run(20); g.key(A, 3, 60); g.shot('b_fels_frage'); ja(); g.shot('b_fels_weg')
    g.goto(9, 16)                                            # das mitlaufende Pokemon tauscht beim Einsatz den Platz
    check(g.pos() == (9, 16), f'ZERTRUEMMERER: Fels weg, Spieler auf {g.pos()}')
    ansprechen(8, 16, LEFT, 'b_fels_item', 3)
    check(g.flag(ITEMS['fels']) == 1, 'Item hinter dem Fels (Granitstein)')
    # Findling (20,10): ohne Orden 3 nichts, mit Orden zweimal schieben
    setflag(BADGE[3], False)
    ansprechen(19, 10, RIGHT, 'b_findling_ohne_orden', 3)
    check(not g.flag(USE_STRENGTH), 'STAERKE ohne Orden nicht aktiv')
    setflag(BADGE[3])
    g.cmd(f'k {RIGHT} 3'); g.run(20); g.key(A, 3, 60); g.shot('b_findling_frage'); ja()
    check(g.flag(USE_STRENGTH) == 1, 'STAERKE eingesetzt (FLAG_SYS_USE_STRENGTH)')
    for i in range(8):
        if g.pos() == (21, 10): break
        g.step(RIGHT); g.run(30)
        if i == 1: g.shot('b_findling_geschoben')
    check(g.pos() == (21, 10), f'Findling zweimal geschoben, Spieler auf {g.pos()}')
    g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60); g.mash(shots=('b_findling_item', 3))
    check(g.flag(ITEMS['findling']) == 1, 'Item hinter dem Findling (AP-Plus)')
    # FLIEGEN: mit FLAG_FLUGSPERRE nicht, sonst nach Fennhusen
    g.goto(14, 12)
    setflag(FLUGSPERRE)
    feldattacke(4, 'b_flugsperre')
    check(cb() == g.sym['CB2_UpdatePartyMenu'] & ~1, 'FLAG_FLUGSPERRE: keine Flugkarte')
    zu(); setflag(FLUGSPERRE, False)
    setflag(BADGE[4], False)
    feldattacke(4, 'b_fliegen_ohne_orden')
    check(cb() == g.sym['CB2_UpdatePartyMenu'] & ~1, 'FLIEGEN ohne Orden 4: keine Flugkarte')
    zu(); setflag(BADGE[4])
    fliegen_nach('Fennhusen', (13, 8), (3, 8), 'b_flug_fennhusen')
    # Gestruepp im Moor (18,40)
    g.goto(8, 0); cross(UP, 'Irrlichtmoor'); g.run(40)
    setflag(BADGE[2], False)
    ansprechen(17, 40, RIGHT, 'b_moor_ohne_orden', 3)
    g.step(RIGHT); g.run(20)
    check(g.pos() == (17, 40), f'Gestruepp ohne Orden 2 bleibt: {g.pos()}')
    setflag(BADGE[2])
    g.cmd(f'k {RIGHT} 3'); g.run(20); g.key(A, 3, 60); g.shot('b_moor_frage'); ja(); g.shot('b_moor_weg')
    ansprechen(20, 39, RIGHT, 'b_moor_item', 3)
    check(g.flag(ITEMS['moor']) == 1, 'Item auf der Torfinsel (Bannsticker)')
    # Gestruepp am Deichweg (13,40)
    g.goto(8, 49); cross(DOWN, 'Fennhusen'); g.run(40)
    g.goto(8, 29); cross(DOWN, 'Deichweg'); g.run(40)
    check(g.map() == 'Deichweg', f'am Deichweg: {g.pos()}')
    g.goto(12, 40); g.cmd(f'k {RIGHT} 3'); g.run(20); g.key(A, 3, 60); g.shot('b_deich_frage'); ja(); g.shot('b_deich_weg')
    ansprechen(14, 41, RIGHT, 'b_deich_item', 3)
    check(g.flag(ITEMS['deich']) == 1, 'Item in der Lichtung am Deich (Sonderbonbon)')
    g.p.kill()
print('FEHLER:', fehler if fehler else 'keine')
