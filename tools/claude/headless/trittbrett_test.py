# v2.3.8: Nebenquest "Der Trittbrettfahrer" in Fennhusen ohne Fenster pruefen (mit Schrift in den Bildern).
# Startet aus /tmp/kapelle.state (durchspielen.py/akt1.py: Fennhusen nach der Moorlaterne, Stand 24),
# sichert im Spiel und laedt ueber WEITER neu, damit libmgba die Schrift zeichnet.
# Prueft: LORENZEN sperrt den Weg und gibt den ZETTEL MIT CODE nur mit KRABBY im Team (ohne KRABBY: KRABBY
# wird im RAM zum Ei gemacht), Zettel lesen im Beutel, drei Zettel am Brett, Kellertuer ohne KRABBY und mit
# falschem Code zu, mit 7309 offen, Kellerszene mit Kampf gegen HINNERK, Basis (PC, Heilstation, Kaefige),
# Lohn bei ANTJE, SOENKE und OKKE, Stempel am Brett, Weg ins Moor frei.
# usage: trittbrett_test.py [ROM]   (STATE_ROM/STATE_ELF: ROM und ELF, mit denen kapelle.state entstand)
# Screenshots: $SHOTS/trittbrett/
import sys, os, re
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/trittbrett'
os.environ.setdefault('TEXTSHOTS', 'Trittbrett_Text_*,Fennhusen_Apotheke_Text_*,Fennhusen_Keller_Text_*,'
                      'Funkraum_Text_FennJelle,Funkraum_Text_FennFlocke,Funkraum_Text_FennBruno')
sys.argv = sys.argv[:2] + ['--nur', '-']
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/funkraum_test.py').read().split("if 'A' in NUR")[0])
import akt1
TRITT, JELLE, FLOCKE, BRUNO = 0x40DB, 0x40DC, 0x40E5, 0x40F7
ITEM = {n: int(v) for n, v in re.findall(r'(ITEM_\w+) = (\d+),', open(ROOT + '/include/constants/items.h').read())}
def sb2(): return g.u(g.sym['gSaveBlock2Ptr'], 4)
def anzahl(item):                                  # gBagPockets[p] = {ItemSlot *slots; u16 capacity:10, id:6}
    key = g.u(sb2() + 0xAC, 2); n = 0
    for p in range(5):
        a = g.sym['gBagPockets'] + 8 * p; adr, cap = g.u(a, 4), g.u(a + 4, 2) & 0x3FF; m = g.mem(adr, 4 * cap)
        n += sum((m[4 * i + 2] | m[4 * i + 3] << 8) ^ key for i in range(cap) if m[4 * i] | m[4 * i + 1] << 8 == item)
    return n
def ei(an):                                        # KRABBY (Team-Platz 1) als schlechtes Ei markieren: BoxPokemon Byte 0x13, Bit 0 (isBadEgg)
    a = g.sym['gParties'] + 0x13; b = g.u(a, 1)
    g.cmd(f'w {a:x} {(b | 1) if an else (b & ~1):x}')
def gehe(ks):                                      # Schritte ohne Wegsuche (offenes Gitter steht nicht in map.bin)
    for k in ks:
        p = g.pos()
        for _ in range(4):
            g.step(k); g.run(12)
            if g.pos() != p: break
def zur_tuer():
    for _ in range(20):
        m = g.map()
        if m == 'Fennhusen_Apotheke': g.goto(5, 4); g.cmd(f'k {UP} 3'); g.run(20); return
        if m == 'Fennhusen': g.goto(19, 16); cross(UP, 'Fennhusen_Apotheke'); g.run(40)
        elif m == 'FallarborTown_PokemonCenter_1F': g.goto(7, 7); cross(DOWN, 'Fennhusen')
        else: g.step(DOWN); g.mash()

umziehen('/tmp/kapelle.state', lambda: None, '/tmp/tb_a.sav')
check(g.map() == 'Fennhusen' and g.var(STORY) == 24 and g.var(TRITT) == 0, f'Start: {g.map()} Stand {g.var(STORY)} Quest {g.var(TRITT)}')
g.goto(8, 3); g.shot('a_lorenzen_steht')
# 1. ohne KRABBY: Sperre, Vorstellung, kein Zettel
ei(True); g.goto(8, 2); g.step(UP); g.run(30); g.mash()
check(g.var(TRITT) == 1 and anzahl(ITEM['ITEM_ZETTEL_CODE']) == 0 and g.pos()[1] >= 2, f'ohne KRABBY: Sperre, kein Zettel (Quest {g.var(TRITT)}, {g.pos()})')
# 2. mit KRABBY: Zettel
ei(False); talk(9, 2, RIGHT)
check(g.var(TRITT) == 2 and anzahl(ITEM['ITEM_ZETTEL_CODE']) == 1, f'mit KRABBY: ZETTEL MIT CODE (Quest {g.var(TRITT)})')
g.goto(8, 2); g.step(UP); g.run(30); g.mash()
check(g.map() == 'Fennhusen' and g.pos()[1] >= 2, f'Weg ins Moor weiter gesperrt {g.pos()}')
talk(9, 2, RIGHT)
# Zettel im Beutel lesen (Tasche VERMISST = 3)
g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 2"); g.cmd(f"w {g.sym['gBagPosition'] + 5:x} 3")
g.key(START, 4, 30); g.key(A, 4, 150); g.shot('a_beutel'); g.key(A, 4, 40); g.key(A, 4, 80)
for i in range(6): g.run(40); g.shot(f'a_zettel_lesen_{i}'); g.key(A, 4, 20)
for _ in range(5): g.key(B, 4, 90)
g.mash(btn=B)
# 3. Brett im FUNKRAUM: drei Zettel abnehmen
g.goto(3, 8); cross(UP, 'FallarborTown_PokemonCenter_1F'); hoch('Fennhusen')
talk(3, 6, RIGHT, 'a_brett', 6)
check([g.var(v) for v in (JELLE, FLOCKE, BRUNO)] == [1, 1, 1], f'drei Zettel genommen: {[g.var(v) for v in (JELLE, FLOCKE, BRUNO)]}')
runter('FallarborTown_PokemonCenter_1F'); g.goto(7, 7); cross(DOWN, 'Fennhusen')
talk(12, 17, DOWN); talk(5, 9, DOWN); talk(7, 2, LEFT)     # Familien vor der Loesung
# 4. Kellertuer
zur_tuer(); g.shot('a_apotheke')
ei(True); g.key(A, 3, 60); g.mash(); check(g.map() == 'Fennhusen_Apotheke' and g.var(TRITT) == 2, 'Kellertuer ohne KRABBY zu'); ei(False)
zur_tuer(); akt1.code_eingeben(g, (1, 2, 3, 4)); g.mash()
check(g.map() == 'Fennhusen_Apotheke' and g.var(TRITT) == 2, 'falscher Code: Schloss bleibt zu')
sichern(); os.system('cp /tmp/tb_a.sav /tmp/tb_tuer.sav')
zur_tuer(); alt = akt1.hinnerk_choose(g)
for versuch in range(8):
    g.traenke = 3
    if versuch == 0: akt1.code_eingeben(g, (7, 3, 0, 9), 'a_code')
    else: zur_tuer(); g.key(A, 3, 60)
    g.mash(shots=('a_keller', 6))
    print('Versuch', versuch + 1, g.map(), g.var(TRITT), g.battles[-1:], flush=True)
    if g.var(TRITT) >= 4: break
g.choose = alt
check(g.var(TRITT) == 4 and g.map() == 'Fennhusen_Keller', f'Kellerszene vorbei, Keller = Basis ({g.var(TRITT)}, {g.map()})')
check([g.var(v) for v in (JELLE, FLOCKE, BRUNO)] == [2, 2, 2], f'Faelle geloest: {[g.var(v) for v in (JELLE, FLOCKE, BRUNO)]}')
g.run(30); g.shot('a_basis')
# 5. Basis: Heilstation, PC, Kaefige
a = g.sym['gParties']; g.cmd(f'w {a + 86:x} 1'); g.cmd(f'w {a + 87:x} 0')
talk(9, 7, UP)
check(g.u(a + 86, 2) == g.u(a + 88, 2), f'Heilstation: KP {g.u(a + 86, 2)}/{g.u(a + 88, 2)}')
grid0 = g.grid                                     # offenes Gitter (6,9-10): in map.bin steht dort noch Kollision
def grid_offen():
    w, h, v = grid0(); v = list(v)
    if g.map() == 'Fennhusen_Keller':
        for y in (9, 10): v[y * w + 6] &= 0x3FF
    return w, h, v
g.grid = grid_offen
g.goto(0, 6)
check(g.pos() == (0, 6), f'Gitter offen, im Nebenraum am PC: {g.pos()}'); g.shot('a_nebenraum')
g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
for i in range(4): g.run(40); g.shot(f'a_pc_{i}'); g.key(A, 3, 40)
for _ in range(8): g.key(B, 3, 60)
g.mash(btn=B); check(g.free() and g.map() == 'Fennhusen_Keller', 'PC geoeffnet und geschlossen')
talk(19, 5, UP, 'a_kaefig', 2); talk(12, 10, UP, 'a_maschine', 2)
sichern(); os.system('cp /tmp/tb_a.sav /tmp/tb_basis.sav')
# 6. nach oben, Lohn
g.goto(9, 2); g.step(UP); g.run(60); g.mash()
check(g.map() == 'Fennhusen_Apotheke', f'Treppe hoch: {g.map()} {g.pos()}')
g.goto(3, 6)
for _ in range(6):
    if g.map() != 'Fennhusen_Apotheke': break
    g.step(DOWN)
g.run(60); g.mash(); g.goto(12, 16); g.shot('a_fennhusen_danach')
vorher = geld(); hyper = anzahl(ITEM['ITEM_HYPER_POTION']); feuer = anzahl(ITEM['ITEM_FIRE_STONE'])
talk(12, 17, DOWN); talk(13, 17, DOWN); talk(5, 9, DOWN); talk(6, 9, DOWN); talk(7, 2, LEFT); talk(5, 3, UP)
check([g.var(v) for v in (JELLE, FLOCKE, BRUNO)] == [3, 3, 3], f'Lohn abgeholt: {[g.var(v) for v in (JELLE, FLOCKE, BRUNO)]}')
check(geld() - vorher == 1500 and anzahl(ITEM['ITEM_HYPER_POTION']) - hyper == 2 and anzahl(ITEM['ITEM_FIRE_STONE']) - feuer == 1,
      f'Lohn: {geld() - vorher} P, Hypertraenke +{anzahl(ITEM["ITEM_HYPER_POTION"]) - hyper}, Feuerstein +{anzahl(ITEM["ITEM_FIRE_STONE"]) - feuer}')
check(all(anzahl(ITEM[f'ITEM_ZETTEL_{n}']) == 0 for n in ('JELLE', 'FLOCKE', 'BRUNO')), 'Zettel abgegeben')
g.goto(3, 8); cross(UP, 'FallarborTown_PokemonCenter_1F'); hoch('Fennhusen'); talk(3, 6, RIGHT, 'a_brett_stempel', 6)
runter('FallarborTown_PokemonCenter_1F'); g.goto(7, 7); cross(DOWN, 'Fennhusen')
g.goto(8, 0); cross(UP, 'Irrlichtmoor')
check(g.map() == 'Irrlichtmoor', f'Weg ins Moor frei: {g.map()}')
print('FEHLER:', fehler if fehler else 'keine')
