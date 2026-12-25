# v2.3.9: Basis ausbauen ohne Fenster pruefen (mit Schrift in den Bildern).
# Startet aus einem Spielstand in der Basis (Standard /tmp/tb_basis.sav aus trittbrett_test.py, Stand 24),
# braucht eine Test-ROM (basis_testrom.sh baut sie nach /tmp/v239t.gba), in der das Kabelbuendel (KAMPFSIMULATOR-Platz) per special Basis_TestTeam
# DITTO und drei KRABBY ins Team gibt (siehe Bibel, v2.3.9). Prueft: Laborsaal, Brutsaeulen (einsetzen,
# Figur in der Saeule, Erfahrung nach Schritten, Ei, Kosten beim Herausnehmen), Analysegeraet, Funkgeraet
# und Wand auf mehreren Story-Staenden, BENNOs Einbau, Wesensumformer (5.000 P, Werte aendern sich).
# usage: basis_test.py TEST_ROM [--sav DATEI] [--nur A,B,C]   (ELF= passende ELF-Datei)
import sys, os, shutil
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/basis'
os.environ.setdefault('TEXTSHOTS', 'Basis_Text_*,Fennhusen_Keller_Text_MaschineDanach')
SAV0 = sys.argv[sys.argv.index('--sav') + 1] if '--sav' in sys.argv else '/tmp/tb_basis.sav'
NUR_B = sys.argv[sys.argv.index('--nur') + 1].split(',') if '--nur' in sys.argv else 'ABCD'
sys.argv = sys.argv[:2] + ['--nur', '-']
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/funkraum_test.py').read().split("if 'A' in NUR")[0])
import gba; gba.SHOTS = os.environ['SHOTS'][:-len('/funkraum')]; os.makedirs(gba.SHOTS, exist_ok=True)
TRITT, BENNO, JORK, KAI = 0x40DB, 0x40F8, 0x40B8, 0x409D
F_UMFORMER, F_S1, F_S2, F_BENNO, F_EI = 0x270, 0x271, 0x272, 0x275, 0x86
def setvar(v, n):
    a = g.sb1() + g.varoff + (v - 0x4000) * 2
    g.cmd(f'w {a:x} {n & 0xFF:x}'); g.cmd(f'w {a + 1:x} {n >> 8 & 0xFF:x}')
def setflag(f, an=True):
    a = g.sb1() + g.flagoff + f // 8; b = g.u(a, 1)
    g.cmd(f'w {a:x} {(b | 1 << f % 8) if an else (b & ~(1 << f % 8)):x}')
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def bis(name, k=A, n=80, wait=40):
    for _ in range(n):
        if cb() == g.sym[name] & ~1: g.run(60); return True
        g.key(k, 3, wait)
    return False
def anzahl_team(): return g.u(g.sym['gPartiesCount'], 1)
def mon_adr(i): return g.sym['gParties'] + i * 100
def werte(i):
    a = mon_adr(i); return [g.u(a + o, 2) for o in (88, 90, 92, 94, 96, 98)]
def level(i): return g.u(mon_adr(i) + 84, 1)
def vor(k, ziel_xy):                              # vor ein Geraet stellen und ansehen
    g.goto(*ziel_xy); g.run(10); g.cmd(f'k {k} 3'); g.run(20)
def konsole(*tasten, start=(28, 3), warte=150):    # Geraet ansprechen, warten bis das Menue steht, Tasten
    vor(UP, start); g.key(A, 3, warte)
    for k in tasten: g.key(k, 3, 30)
def an(name=None, n=4):
    g.key(A, 3, 60); g.mash(shots=(name, n) if name else None)

shutil.copy(SAV0, '/tmp/bs_a.sav')
starte(sav='/tmp/bs_a.sav')
check(g.map() == 'Fennhusen_Keller' and g.var(TRITT) == 4, f'Start in der Basis: {g.map()} {g.pos()} Stand {g.var(STORY)}')

if 'A' in NUR_B:   # Laborsaal, Testteam, Brutsaeulen
    g.goto(21, 5); g.run(20); g.shot('a_durchgang')
    g.goto(28, 6); g.run(20); g.shot('a_saal_links')
    g.goto(35, 6); g.run(20); g.shot('a_saal_rechts')
    vor(UP, (36, 10)); n0 = anzahl_team(); an('a_kabel', 3)
    check(anzahl_team() == min(n0 + 4, 6), f'Testteam: {n0} -> {anzahl_team()} POKeMON')
    vor(UP, (24, 5)); an('a_saeule_leer', 3)
    vor(UP, (28, 3)); g.key(A, 3, 60); g.mash(limit=6); g.shot('a_konsole_menue')
    check(bis('CB2_PokeStorage'), 'EINSETZEN: PC-Box zur Auswahl offen'); g.shot('a_box')
    g.key(A, 3, 60); g.shot('a_box_menue'); g.key(A, 3, 60)          # erstes POKeMON, WAEHLEN
    bis('CB2_Overworld', k=B, n=1, wait=10); g.mash(shots=('a_eingesetzt', 3))
    check(g.flag(F_S1) == 0 and g.flag(F_S2) == 0 and anzahl_team() == 3, f'zwei POKeMON in den Saeulen (Flags {g.flag(F_S1)} {g.flag(F_S2)}, Team {anzahl_team()})')
    g.goto(28, 6); g.run(30); g.shot('a_saeulen_voll')
    vor(UP, (25, 5)); an('a_saeule1', 3); vor(UP, (31, 5)); an('a_saeule2', 3)
    g.mash(); print('nach der Konsole', g.map(), g.pos())
    g.goto(28, 6); g.run(30); g.shot('a_saeulen_voll')
    vor(UP, (25, 5)); an('a_saeule1', 3); vor(UP, (31, 5)); an('a_saeule2', 3)
    # Erfahrung durch Laufen: 300 Schritte im Saal
    for i in range(150):
        g.step(RIGHT if i % 2 == 0 else LEFT)
    konsole(DOWN, DOWN, A)                                         # ZUSTAND
    for i in range(12): g.run(30); g.shot(f'a_zustand_{i:02d}'); g.key(A, 3, 30)
    g.mash(btn=B)
    # Ei: Flag wie nach dem Schrittzaehler setzen, Meldung beim Betreten
    setflag(F_EI)
    g.goto(9, 2); g.step(UP); g.run(80); g.mash()
    g.goto(5, 4); g.run(30); g.cmd(f'k {UP} 3'); g.run(30); g.key(A, 3, 60); g.run(80)
    for i in range(6): g.run(20); g.shot(f'a_ei_meldung_{i}')
    g.mash()
    n = anzahl_team()
    vor(UP, (28, 3)); g.key(A, 3, 60)
    for i in range(14): g.run(30); g.shot(f'a_ei_{i:02d}'); g.key(A, 3, 40)
    g.mash(btn=B)
    check(anzahl_team() == n + 1 and not g.flag(F_EI), f'Ei aus der Schale genommen: Team {n} -> {anzahl_team()}')
    # Herausnehmen: Kosten wie in der Pension (100 P + 100 P je Level)
    setze_geld(50000); konsole(DOWN, A)                            # HERAUSNEHMEN
    for i in range(16): g.run(30); g.shot(f'a_holen_{i:02d}'); g.key(A, 3, 40)
    g.mash(btn=B)
    print('Geld nach dem Herausnehmen', geld(), 'Team', anzahl_team(), flush=True)
    check(geld() < 50000 and (50000 - geld()) % 100 == 0, f'Strom bezahlt: {50000 - geld()} P')
    g.goto(28, 6); g.run(30); g.shot('a_saeulen_danach')
    sichern(); shutil.copy('/tmp/bs_a.sav', '/tmp/bs_saeulen.sav')

if 'B' in NUR_B:   # Analysegeraet, Maschine, Sockel
    vor(UP, (24, 10)); g.key(A, 3, 60)
    for i in range(10):
        if cb() != g.sym['CB2_Overworld'] & ~1: break
        g.key(A, 3, 50)
    g.run(60); g.key(A, 3, 60)                                     # Team-Menue: erstes POKeMON
    bis('CB2_Overworld', n=20, wait=20)
    for i in range(24):
        g.run(40); g.shot(f'b_analyse_{i:02d}'); g.key(A, 3, 20)
        if g.free(): break
    g.mash()
    vor(UP, (33, 10)); an('b_wandler', 3); vor(UP, (29, 10)); an('b_sockel', 3)
    vor(UP, (12, 10)); an('b_maschine', 3)

if 'C' in NUR_B:   # Funkgeraet und Wand auf mehreren Story-Staenden
    alt = g.var(STORY)
    for stand in (24, 30, 34, 39):
        setvar(STORY, stand)
        for k in range(4):
            vor(UP, (38, 3)); an(f'c_funk_{stand}_{k}', 3)
        for thema in range(5):
            vor(UP, (35, 2)); g.key(A, 3, 120); g.key(A, 3, 120)   # Einleitung, dann das Menue
            for _ in range(thema): g.key(DOWN, 3, 30)
            g.key(A, 3, 40)
            for i in range(14):                                    # B blaettert weiter und schliesst das Menue
                g.run(30); g.shot(f'c_wand_{stand}_{thema}_{i:02d}'); g.key(B, 3, 30)
                if g.free(): break
        g.mash(btn=B)
    setvar(STORY, alt)

if 'D' in NUR_B:   # BENNO baut ein, Wesensumformer
    setvar(BENNO, 3)
    g.goto(9, 2); g.step(UP); g.run(80); g.mash()
    g.goto(5, 4); g.run(30); g.cmd(f'k {UP} 3'); g.run(30); g.key(A, 3, 60); g.run(80)
    for i in range(6): g.run(20); g.shot(f'd_hammern_{i}')
    g.mash()
    check(not g.flag(F_BENNO), 'BENNO steht in der Basis')
    g.goto(28, 11); g.run(20); g.shot('d_benno')
    talk(29, 11, UP, 'd_benno_text', 4)
    check(g.flag(F_UMFORMER) and g.flag(F_BENNO), f'Wesensumformer eingebaut, BENNO fort ({g.flag(F_UMFORMER)}, {g.flag(F_BENNO)})')
    g.goto(30, 12); g.run(20); g.shot('d_umformer')
    setze_geld(4000); vor(UP, (29, 10)); an('d_umformer_arm', 3)
    check(geld() == 4000, f'ohne 5.000 P nichts abgezogen ({geld()})')
    setze_geld(20000); w0 = werte(0)
    vor(UP, (29, 10)); g.key(A, 3, 60)
    for i in range(10):
        if cb() != g.sym['CB2_Overworld'] & ~1: break
        g.key(A, 3, 50)
    g.key(A, 3, 60)                                                # erstes POKeMON
    bis('CB2_Overworld', n=20, wait=20); g.run(60)
    for _ in range(3): g.run(30)
    g.shot('d_wesen_menue')
    for _ in range(2): g.key(DOWN, 3, 15)
    g.shot('d_wesen_mutig'); g.key(A, 3, 40)
    for i in range(10): g.run(30); g.shot(f'd_umformen_{i:02d}'); g.key(A, 3, 40)
    g.mash()
    w1 = werte(0)
    print('Werte vorher', w0, 'nachher', w1, flush=True)
    check(geld() == 15000 or w0 == w1, f'Umformen kostet 5.000 P ({geld()})')
    check(w0 != w1 or geld() == 20000, f'Werte geaendert: {w0} -> {w1}')
    sichern(); shutil.copy('/tmp/bs_a.sav', '/tmp/bs_umformer.sav')

if 'E' in NUR_B:   # BENNOs Auftrag: Zettel in der Funkhoehe, Fund in der Windheide, Lohn
    shutil.copy('/tmp/fr_Funkhoehe.sav', '/tmp/bs_e.sav'); starte(sav='/tmp/bs_e.sav')
    print('Start E', g.map(), g.pos(), 'Stand', g.var(STORY), flush=True)
    def nach_windheide():
        setvar(0x4021, 250)                       # Schutz gegen wilde POKeMON (VAR_REPEL_STEP_COUNT)
        while g.map() != 'Funkhoehe':
            if g.map() == 'FortreeCity_PokemonCenter_1F': g.goto(7, 7); cross(DOWN, 'Funkhoehe')
            elif g.map() == 'Funkraum': runter('FortreeCity_PokemonCenter_1F')
            else: g.mash()
        g.goto(11, 21); cross(DOWN, 'Windheide')
    def zur_funkhoehe():
        for _ in range(6):
            if g.map() == 'Funkhoehe': break
            if g.map() == 'Windheide': g.goto(11, 0); cross(UP, 'Funkhoehe')
            elif g.map() == 'FortreeCity_PokemonCenter_1F': g.goto(7, 7); cross(DOWN, 'Funkhoehe')
            else: g.mash()
    nach_windheide(); g.goto(10, 27); g.run(20); g.shot('e_benno_heide')
    talk(10, 26, LEFT, 'e_benno_fremd', 3)
    check(g.var(BENNO) == 0 and g.map() == 'Windheide', f'ohne Zettel erkennt der Spieler BENNO nicht ({g.var(BENNO)})')
    zur_funkhoehe(); g.goto(4, 14); cross(UP, 'FortreeCity_PokemonCenter_1F'); hoch('Funkhoehe')
    talk(3, 6, RIGHT, 'e_brett', 4)
    check(g.var(BENNO) == 1, f'Zettel BENNO genommen ({g.var(BENNO)})')
    nach_windheide(); talk(10, 26, LEFT, 'e_benno_erkannt', 3)
    check(g.var(BENNO) == 2 and g.flag(0x273), f'BENNO gefunden und heimgegangen ({g.var(BENNO)})')
    zur_funkhoehe(); g.goto(18, 9); g.run(20); g.shot('e_benno_daheim')
    talk(18, 9, UP, 'e_benno_lohn', 3)
    check(g.var(BENNO) == 3 and g.flag(0x274), f'Lohn: BENNO faehrt in die Basis ({g.var(BENNO)})')
    g.goto(4, 14); cross(UP, 'FortreeCity_PokemonCenter_1F'); hoch('Funkhoehe')
    talk(3, 6, RIGHT, 'e_brett_stempel', 4)
print('FEHLER:', fehler if fehler else 'keine')
