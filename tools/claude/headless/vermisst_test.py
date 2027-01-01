# Vermisstenauftraege (v2.3.7) ohne Fenster pruefen.
# Startet ueber WEITER aus Spielstaenden in Pokemon-Centern (aus funkraum_test.py, Stand v2.3.6;
# Spielstaende passen zu jeder ROM): /tmp/fr_funkraum.sav (Funkraum Ankerbrueck, nach EDDA),
# /tmp/fr_kapelle.sav (Fennhusen nach HANNE), /tmp/fr_Salzhoeft.sav, /tmp/fr_Funkhoehe.sav.
# Prueft: alter Spielstand laedt, Beeren wandern aus der Tasche VERMISST in die Item-Tasche, Zettel
# abnehmen, Tasche VERMISST und Zettel lesen im Beutel, ohne Zettel laesst sich nichts loesen, ohne
# POKeBALL wartet das Pokemon, jeder Auftrag vom Zettel bis zum Lohn, Stempel am Brett.
# Textboxen der Auftraege fotografiert TEXTSHOTS (gba.py), Screenshots: /home/claude/shots/vermisst/
# usage: vermisst_test.py [ROM] [--nur A,B,C,D,E,F]  (B und F brauchen /tmp/vm_a2.sav aus A)
import sys, os, re, json
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/vermisst'
os.environ.setdefault('TEXTSHOTS', 'Vermisst_Text_*,Funkraum_Text_GrauWingull,Funkraum_Text_AnkerKai,'
                      'Funkraum_Text_AnkerAbra,Funkraum_Text_FennUbbo,Funkraum_Text_SalzJork,Funkraum_Text_FunkWiebke')
from gba import *
ROM = [a for a in sys.argv[1:2] if a.endswith('.gba')]
NUR = sys.argv[sys.argv.index('--nur') + 1].split(',') if '--nur' in sys.argv else 'ABCDEF'
STORY = 0x404E
V = {'PIEPS': 0x409B, 'KAI': 0x409D, 'ABRA': 0x40A1, 'UBBO': 0x40A8, 'JORK': 0x40B8, 'WIEBKE': 0x40BB}
ITEM = {n: int(v) for n, v in re.findall(r'(ITEM_\w+) = (\d+),', open(ROOT + '/include/constants/items.h').read())}
P_ITEMS, P_BALLS, P_TM, P_VERMISST, P_KEY = range(5)
fehler = []
g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)
def cross(k, ziel):
    for _ in range(8):
        if g.map() == ziel: break
        g.step(k)
    g.run(40); g.mash()
def hin(x, y):
    m = g.map()
    for _ in range(4):
        if g.goto(x, y, tries=400) or g.map() != m: break
    if g.pos() != (x, y): print('nicht erreicht', (x, y), g.map(), g.pos(), flush=True)
def talk(x, y, k, btn=A):
    hin(x, y); g.run(10); g.cmd(f'k {k} 3'); g.run(20); g.key(A, 3, 60); g.mash(btn=btn)
def sb2(): return g.u(g.sym['gSaveBlock2Ptr'], 4)
def geld(): return g.u(g.sb1() + 0x490, 4) ^ g.u(sb2() + 0xAC, 4)
def setze_var(v, n):
    a = g.sb1() + g.varoff + (v - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8:x}')
def setze_flag(f, an):
    a = g.sb1() + g.flagoff + f // 8; b = g.u(a, 1)
    g.cmd(f'w {a:x} {(b | 1 << f % 8) if an else (b & ~(1 << f % 8)):x}')
# Beutel: gBagPockets[p] = {ItemSlot *slots; u16 capacity:10, id:6}, Menge XOR Schluessel (SaveBlock2+0xAC)
def tasche(p):
    a = g.sym['gBagPockets'] + 8 * p
    return g.u(a, 4), g.u(a + 4, 2) & 0x3FF
def slots(p):
    adr, cap = tasche(p); key = g.u(sb2() + 0xAC, 2); m = g.mem(adr, 4 * cap)
    return [(m[4 * i] | m[4 * i + 1] << 8, (m[4 * i + 2] | m[4 * i + 3] << 8) ^ key) for i in range(cap)]
def anzahl(item):
    return sum(q for p in range(5) for i, q in slots(p) if i == item)
def setze_slot(p, i, item, menge):
    adr, cap = tasche(p); key = g.u(sb2() + 0xAC, 2); q = (menge ^ key) & 0xFFFF if item else 0
    for k, b in enumerate((item & 0xFF, item >> 8, q & 0xFF, q >> 8)): g.cmd(f'w {adr + 4 * i + k:x} {b:x}')
def heilen():        # KP aller Team-Pokemon auf das Maximum (struct Pokemon: KP +86, max. KP +88)
    for i in range(party_anzahl()):
        a = g.sym['gParties'] + 100 * i
        mx = g.u(a + 88, 2); g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')
def schutz():        # Schutz-Schritte (VAR_REPEL_STEP_COUNT), damit der Testlauf nicht in wilde Kaempfe geraet
    setze_var(0x4021, 250)
def party_anzahl(): return g.u(g.sym['gPartiesCount'], 1)
def starte(sav):
    global g
    if g: g.p.kill()
    os.environ['SAV'] = sav
    g = Game(*ROM)
    g.run(400)
    for i in range(40):
        if g.overworld(): break
        g.key(START if i < 4 else A, 3, 40)
    g.run(60); g.mash(btn=B)
    print('weiter in', g.map(), g.pos(), 'Story', g.var(STORY), flush=True)
def sichern():
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 4")   # POKeDEX, POKeMON, BEUTEL, Name, SICHERN
    g.key(START, 3, 40); g.key(A, 3, 60)
    for i in range(4): g.key(A, 3, 150)
    g.run(300); g.mash(btn=B); g.run(120)
def beutel(name, tasche_nr, einsetzen=False):
    """Beutel auf einer Tasche oeffnen, Screenshot; optional erstes Item EINSETZEN (Zettel lesen)."""
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} {1 + g.flag(0x861):x}")
    g.cmd(f"w {g.sym['gBagPosition'] + 5:x} {tasche_nr:x}")
    g.key(START, 4, 30); g.key(A, 4, 150); g.shot(name)
    if einsetzen:
        g.key(A, 4, 40); g.shot(name + '_menue'); g.key(A, 4, 80)
        for i in range(14):
            g.run(40); g.shot(f'{name}_text_{i:02d}'); g.key(A, 4, 20)
    for _ in range(5): g.key(B, 4, 90)
    g.mash(btn=B)
def hoch():
    g.goto(2, 6); g.step(LEFT); g.run(80); g.mash()
def runter():
    g.goto(2, 6); g.step(LEFT); g.run(80); g.mash()
def raus():   # Center verlassen (Warp 0 = Tuer)
    m = g.map(); w = json.load(open(f'{ROOT}/data/maps/{m}/map.json'))['warp_events'][0]
    g.goto(w['x'], w['y'] - 1)
    for _ in range(6):
        if g.map() != m: break
        g.step(DOWN)
    g.run(60); g.mash()
def bis_text(sym, n=200):
    """A druecken, bis die Textbox sym (Label) gezeigt wird. True, wenn erreicht."""
    for _ in range(n):
        if g.u(g.sym['sGlobalScriptContext'] + 100, 4) == g.sym[sym]: g.run(80); return True
        if g.free(): return False
        g.key(A, 3, 30)
    return False
def brett(btn=A):
    talk(8, 5, UP, btn)

if 'A' in NUR:   # alter Spielstand, Beeren-Umzug, Ankerbrueck: Zettel KAI und ABRA, Beutel
    os.system('cp /tmp/fr_funkraum.sav /tmp/vm_a.sav')
    starte('/tmp/vm_a.sav')
    check(g.map() == 'Funkraum', f'alter Spielstand (v2.3.6) laedt: {g.map()} {g.pos()}')
    check(all(i == 0 for i, q in slots(P_VERMISST)), 'Tasche VERMISST ist leer')
    # Eine Beere in die alte Beeren-Tasche legen, sichern, neu laden: sie muss in die Item-Tasche wandern
    setze_slot(P_VERMISST, 0, ITEM['ITEM_ORAN_BERRY'], 3)
    sichern(); starte('/tmp/vm_a.sav')
    check(all(i == 0 for i, q in slots(P_VERMISST)) and anzahl(ITEM['ITEM_ORAN_BERRY']) == 3,
          f'Beeren aus der Tasche VERMISST in die Item-Tasche umgezogen ({anzahl(ITEM["ITEM_ORAN_BERRY"])} Sinelbeeren)')
    beutel('a_items_mit_beere', P_ITEMS)
    # Brett: KAI nein, dann ja; ABRA ja
    g.goto(8, 5); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
    bis_text('Vermisst_Text_Abnehmen'); g.shot('a_frage')   # Frage beim Zettel von KAI, dort NEIN
    g.key(DOWN, 3, 20); g.key(A, 3, 40); g.mash(btn=B)    # NEIN bei KAI, ABRA mit B ablehnen
    check(g.var(V['KAI']) == 0 and anzahl(ITEM['ITEM_ZETTEL_KAI']) == 0, 'Zettel KAI nicht abgenommen (Nein)')
    brett()
    check(g.var(V['KAI']) == 1 and anzahl(ITEM['ITEM_ZETTEL_KAI']) == 1, f'Zettel KAI genommen (Var {g.var(V["KAI"])})')
    check(g.var(V['ABRA']) == 1 and anzahl(ITEM['ITEM_ZETTEL_ABRA']) == 1, f'Zettel ABRA genommen (Var {g.var(V["ABRA"])})')
    brett()
    check(anzahl(ITEM['ITEM_ZETTEL_KAI']) == 1, 'Brett ein zweites Mal: kein doppelter Zettel')
    beutel('a_vermisst', P_VERMISST, einsetzen=True)
    sichern(); os.system('cp /tmp/vm_a.sav /tmp/vm_a2.sav')

if 'B' in NUR:   # Ankerbrueck -> Klippenpfad -> Nebelgrotte (ABRA) -> Klippenpfad (KAI, PIEPS ohne Zettel) -> Grauwasser
    os.system('cp /tmp/vm_a2.sav /tmp/vm_b.sav')
    starte('/tmp/vm_b.sav')
    runter(); raus()
    check(g.map() == 'Ankerbrueck', f'in Ankerbrueck {g.pos()}')
    talk(4, 17, DOWN); talk(21, 15, UP)          # ANKE und LENE mit Zettel
    heilen(); schutz()
    g.goto(10, 38); cross(DOWN, 'Klippenpfad'); g.goto(5, 2); cross(UP, 'Nebelgrotte')
    print('Grotte', g.map(), g.pos(), flush=True)
    # ohne Ball: alle Baelle weg, ABRA wartet
    baelle = slots(P_BALLS)
    for i, (it, q) in enumerate(baelle): setze_slot(P_BALLS, i, 0, 0)
    talk(21, 44, RIGHT)
    check(g.var(V['ABRA']) == 1, f'ohne POKeBALL: ABRA wartet (Var {g.var(V["ABRA"])})')
    setze_slot(P_BALLS, 0, ITEM['ITEM_POKE_BALL'], 2)
    talk(21, 44, RIGHT)
    check(g.var(V['ABRA']) == 2 and anzahl(ITEM['ITEM_BALL_MIT_ABRA']) == 1 and anzahl(ITEM['ITEM_POKE_BALL']) == 1,
          f'ABRA eingesammelt: Var {g.var(V["ABRA"])}, Ball mit ABRA {anzahl(ITEM["ITEM_BALL_MIT_ABRA"])}, POKeBALL {anzahl(ITEM["ITEM_POKE_BALL"])}')
    g.shot('b_grotte_ohne_abra')
    for i, (it, q) in enumerate(baelle): setze_slot(P_BALLS, i, it, q)
    g.goto(13, 46); cross(DOWN, 'Klippenpfad')
    print('Klippenpfad', g.pos(), flush=True)
    heilen(); schutz()
    g.goto(14, 10); g.shot('b_kai_klippe')
    for versuch in range(4):                   # KAI: Kampf (bei Niederlage aus dem Center zurueck)
        if g.map() != 'Klippenpfad': break
        talk(14, 11, DOWN)
        if g.var(V['KAI']) == 2: break
        heilen()
    check(g.var(V['KAI']) == 2 and g.flag(0x500 + 716), f'KUTTE KAI besiegt und heimgeschickt (Var {g.var(V["KAI"])}, Kaempfe {g.battles[-2:]})')
    g.goto(12, 35); g.shot('b_pieps_klippe'); talk(13, 35, RIGHT)
    check(g.var(V['PIEPS']) == 0 and anzahl(ITEM['ITEM_BALL_MIT_WINGULL']) == 0, 'ohne Zettel weicht PIEPS zurueck')
    g.goto(8, 45); cross(DOWN, 'Grauwasser')
    g.goto(13, 15); g.shot('b_grauwasser_tjade'); talk(13, 14, UP)
    g.goto(2, 11); cross(UP, 'DewfordTown_PokemonCenter_1F'); hoch(); brett()
    check(g.var(V['PIEPS']) == 1 and anzahl(ITEM['ITEM_ZETTEL_PIEPS']) == 1, 'Zettel PIEPS in Grauwasser genommen')
    runter(); raus(); g.goto(8, 0); cross(UP, 'Klippenpfad')
    talk(13, 35, RIGHT)
    check(g.var(V['PIEPS']) == 2 and anzahl(ITEM['ITEM_BALL_MIT_WINGULL']) == 1, 'PIEPS mit Zettel im Ball')
    g.goto(8, 45); cross(DOWN, 'Grauwasser')
    st, g0 = anzahl(ITEM['ITEM_SUPER_POTION']), geld()
    talk(13, 14, UP)
    check(g.var(V['PIEPS']) == 3 and anzahl(ITEM['ITEM_SUPER_POTION']) == st + 3 and anzahl(ITEM['ITEM_ZETTEL_PIEPS']) == 0
          and anzahl(ITEM['ITEM_BALL_MIT_WINGULL']) == 0, f'TJADE: 3 Supertraenke ({st} -> {anzahl(ITEM["ITEM_SUPER_POTION"])}), Zettel weg')
    g.goto(13, 15); g.shot('b_tjade_mit_pieps'); talk(13, 14, UP)
    g.goto(2, 11); cross(UP, 'DewfordTown_PokemonCenter_1F'); hoch(); brett()
    # zurueck nach Ankerbrueck ueber den dynamischen Warp des Funkraums
    grp, num = [k for k, v in g.maps.items() if v == 'SlateportCity_PokemonCenter_1F'][0]
    g.cmd(f'w {g.sb1() + 0x14:x} {grp:x}'); g.cmd(f'w {g.sb1() + 0x15:x} {num:x}')
    runter(); raus()
    check(g.map() == 'Ankerbrueck', f'zurueck in Ankerbrueck {g.pos()}')
    g.shot('c_anke_kai')
    g0 = geld(); talk(4, 17, DOWN)
    check(g.var(V['KAI']) == 3 and geld() == g0 + 3000 and anzahl(ITEM['ITEM_ZETTEL_KAI']) == 0, f'ANKE: 3.000 P ({g0} -> {geld()})')
    talk(5, 17, DOWN); talk(4, 17, DOWN)
    n0, g0 = party_anzahl(), geld()
    g.goto(21, 15); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)   # LENE: ABRA behalten (Ja), kein Spitzname
    check(bis_text('gText_NicknameThisPokemon'), 'LENE fragt nach dem Spitznamen'); g.shot('c_lene_spitzname')
    g.key(B, 3, 40); g.mash(btn=B)
    check(g.var(V['ABRA']) == 3 and anzahl(ITEM['ITEM_ZETTEL_ABRA']) == 0 and anzahl(ITEM['ITEM_BALL_MIT_ABRA']) == 0,
          f'LENE: Auftrag fertig (Var {g.var(V["ABRA"])}), Team {n0} -> {party_anzahl()}, Geld {g0} -> {geld()}')
    # Originaltrainer im neuen Team-Pokemon (BoxPokemon +20, 7 Zeichen; Zeichensatz: A = 0xBB)
    ot = g.mem(g.sym['gParties'] + 100 * (party_anzahl() - 1) + 20, 7)
    ot = ''.join(chr(b - 0xBB + 65) if 0xBB <= b <= 0xD4 else '' for b in ot.split(b'\xff')[0])
    check(party_anzahl() == n0 + 1 and ot == 'LENE', f'ABRA im Team, Originaltrainerin {ot}')
    talk(21, 15, UP)
    g.goto(5, 10); cross(UP, 'SlateportCity_PokemonCenter_1F'); hoch(); brett()
    sichern()

if 'C' in NUR:   # Fennhusen: UBBO im Irrlichtmoor, GESINE
    os.system('cp /tmp/fr_kapelle.sav /tmp/vm_c.sav')
    starte('/tmp/vm_c.sav')
    if g.map() != 'Funkraum': hoch()
    brett()
    check(g.var(V['UBBO']) == 1 and anzahl(ITEM['ITEM_ZETTEL_UBBO']) == 1, 'Zettel UBBO genommen')
    runter(); raus()
    talk(21, 16, RIGHT)
    heilen(); schutz()
    setze_var(0x40DB, 4); setze_var(0x4002, 0)   # v2.3.8: Quest in Fennhusen als erledigt setzen (LORENZEN sperrt sonst)
    g.goto(8, 1); cross(UP, 'Irrlichtmoor')
    print('Moor', g.pos(), flush=True)
    g.goto(7, 55); g.shot('c_ubbo'); talk(7, 54, RIGHT)
    check(g.var(V['UBBO']) == 2 and anzahl(ITEM['ITEM_TASCHENUHR']) == 1, f'Taschenuhr gefunden (Var {g.var(V["UBBO"])})')
    g.goto(8, 70); cross(DOWN, 'Fennhusen')
    talk(21, 16, RIGHT)
    check(g.var(V['UBBO']) == 3 and anzahl(ITEM['ITEM_WATER_STONE']) >= 1 and anzahl(ITEM['ITEM_TASCHENUHR']) == 0
          and anzahl(ITEM['ITEM_ZETTEL_UBBO']) == 0, f'GESINE: Wasserstein, Uhr und Zettel weg')
    talk(21, 16, RIGHT)
    g.goto(3, 9); cross(UP, 'FallarborTown_PokemonCenter_1F'); hoch(); brett()

if 'D' in NUR:   # Salzhoeft: JORK im Lagerhaus, TELSE
    os.system('cp /tmp/fr_Salzhoeft.sav /tmp/vm_d.sav')
    starte('/tmp/vm_d.sav')
    if g.map() != 'Funkraum': hoch()
    # Stand nach dem Lagerhaus (27): KNUT und SUeNJE besiegt (Trainer-Flags), KNUT versteckt
    if g.var(STORY) < 27: setze_var(STORY, 27)
    setze_flag(0x500 + 4, 1); setze_flag(0x500 + 5, 1); setze_flag(0x3C, 1)   # KNUT und SUeNJE besiegt
    brett()
    check(g.var(V['JORK']) == 1 and anzahl(ITEM['ITEM_ZETTEL_JORK']) == 1, 'Zettel JORK genommen')
    runter(); raus()
    g.goto(5, 14); cross(UP, 'Salzhoeft_Lagerhaus'); print('Lagerhaus', g.pos(), flush=True)
    hin(1, 3); setze_flag(0x500 + 5, 0)   # SUeNJE erst am Platz zuruecksetzen, sonst sieht sie den Spieler
    talk(1, 3, UP)
    check(g.var(V['JORK']) == 1, f'SUeNJE noch nicht besiegt: JORK bleibt (Var {g.var(V["JORK"])}, Flag {g.flag(0x505)})')
    setze_flag(0x500 + 5, 1)
    g.shot('d_jork_lager'); talk(1, 3, UP)
    check(g.var(V['JORK']) == 2, f'JORK befreit (Var {g.var(V["JORK"])})')
    g.goto(15, 2); cross(RIGHT, 'Salzhoeft'); g.run(60)
    g.goto(20, 17); g.shot('d_jork_heim'); talk(20, 16, UP)
    g0 = geld(); talk(16, 8, UP)
    check(g.var(V['JORK']) == 3 and geld() == g0 + 5000 and anzahl(ITEM['ITEM_ZETTEL_JORK']) == 0, f'TELSE: 5.000 P ({g0} -> {geld()})')
    talk(16, 8, UP); talk(20, 16, UP)
    g.goto(4, 19); cross(UP, 'VerdanturfTown_PokemonCenter_1F'); hoch(); brett()

if 'E' in NUR:   # Funkhoehe: Zettel WIEBKE
    os.system('cp /tmp/fr_Funkhoehe.sav /tmp/vm_e.sav')
    starte('/tmp/vm_e.sav')
    if g.map() != 'Funkraum': hoch()
    brett()
    check(g.var(V['WIEBKE']) == 1 and anzahl(ITEM['ITEM_ZETTEL_WIEBKE']) == 1, 'Zettel WIEBKE genommen')
    beutel('e_vermisst', P_VERMISST, einsetzen=True)

if 'F' in NUR:   # LENE: ABRA nicht behalten -> 2.000 P (ABRA im Ball per RAM, Stand 2)
    os.system('cp /tmp/vm_a2.sav /tmp/vm_f.sav')
    starte('/tmp/vm_f.sav')
    setze_var(V['ABRA'], 2)
    frei = [i for i, (it, q) in enumerate(slots(P_KEY)) if it == 0][0]
    setze_slot(P_KEY, frei, ITEM['ITEM_BALL_MIT_ABRA'], 1)
    runter(); raus()
    n0, g0 = party_anzahl(), geld()
    g.goto(21, 15); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
    check(bis_text('Vermisst_Text_LeneFrage'), 'LENE fragt, ob der Spieler ABRA behalten will')
    g.mash(btn=B)                            # B blaettert weiter und waehlt bei Ja/Nein NEIN
    check(g.var(V['ABRA']) == 3 and geld() == g0 + 2000 and party_anzahl() == n0 and anzahl(ITEM['ITEM_ZETTEL_ABRA']) == 0,
          f'LENE behaelt ABRA: 2.000 P ({g0} -> {geld()}), Team {n0} -> {party_anzahl()}')

print('FEHLER:', fehler if fehler else 'keine')
