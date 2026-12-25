# Strandgut-Pokemon gegen Spende (v2.3.6) ohne Fenster pruefen.
# Startet ueber WEITER aus einem Spielstand in einem Pokemon-Center (Standard: /tmp/fr_Funkhoehe.sav aus
# funkraum_test.py, Spielstaende passen zu jeder ROM), geht in den FUNKRAUM und spendet bei TOMKE.
# Prueft: Vorstellung und Uebergabe (Screenshots), kein Geld, Nein, Team voll -> Box, Team und Boxen
# voll -> Ablehnung, dann N Spenden je Ordenstand 1-8 (Orden per Flag gesetzt): Grundform im Pool,
# Level = 5 x Orden, Entwicklungsstufe passt zum Level, Geld abgezogen, Pokedex-Eintrag.
# Die Artdaten fuer die Pruefung schreibt gen_strandgut.py --json.
# usage: strandgut_test.py [ROM] [--sav DATEI] [--n N]
import sys, os, json, re, subprocess, collections, shutil
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/strandgut'
from gba import *
ROM = [a for a in sys.argv[1:2] if a.endswith('.gba')]
SAV0 = sys.argv[sys.argv.index('--sav') + 1] if '--sav' in sys.argv else '/tmp/fr_Funkhoehe.sav'
N = int(sys.argv[sys.argv.index('--n') + 1]) if '--n' in sys.argv else 40
BADGE1, INTRO = 0x867, 0x46
DEX_CAUGHT = 13849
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
def sb2(): return g.u(g.sym['gSaveBlock2Ptr'], 4)
def geld(): return g.u(g.sb1() + 0x490, 4) ^ g.u(sb2() + 0xAC, 4)
def setze_geld(n):
    v = n ^ g.u(sb2() + 0xAC, 4)
    for i in range(4): g.cmd(f'w {g.sb1() + 0x490 + i:x} {v >> 8 * i & 0xFF:x}')
def setze_flag(f, an):
    a = g.sb1() + g.flagoff + f // 8; b = g.u(a, 1)
    g.cmd(f'w {a:x} {(b | 1 << f % 8) if an else (b & ~(1 << f % 8)):x}')
def setze_orden(n):
    for i in range(8): setze_flag(BADGE1 + i, i < n)
def letzte():
    m = g.mem(g.sym['gStrandgutLetzte'], 16)
    return struct.unpack('<8H', m)
def party_anzahl(): return g.u(g.sym['gPartiesCount'], 1)
def party_level(i): return g.u(g.sym['gParties'] + 100 * i + 84, 1)
def party_leeren(ab=1):
    for i in range(100 * ab, 600): g.cmd(f"w {g.sym['gParties'] + i:x} 0")
def gefangen(dexnr):
    return g.u(g.sb1() + DEX_CAUGHT + (dexnr - 1) // 8, 1) >> (dexnr - 1) % 8 & 1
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
def hoch():
    g.goto(2, 6); g.step(LEFT); g.run(80); g.mash()
    check(g.map() == 'Funkraum', f'Treppe hoch, jetzt {g.map()} {g.pos()}')
def ansprechen():
    g.goto(10, 4); g.run(10); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 40)
def spende(shots=None):
    """TOMKE ansprechen, mit A bis zur Spende (Ja), danach B (kein Spitzname). True, wenn gespendet."""
    n0 = letzte()[0]
    ansprechen()
    k = 0
    for i in range(400):
        if letzte()[0] != n0: break
        if g.free(): return False
        g.key(A, 3, 14)
        if shots and i % shots[1] == 0: g.shot(f'{shots[0]}_a{k:03d}'); k += 1
    g.mash(btn=B, shots=shots)
    return True

# Artdaten und Pool
S = '/tmp/strandgut_arten.json'
subprocess.run(['python3', ROOT + '/tools/claude/gen_strandgut.py', ROOT, '--json', S], check=True)
D = json.load(open(S)); POOL = set(D['pool']); ARTEN = D['arten']
# Artnummern aus species.h (alle mit festem Wert; Aliase wie SPECIES_VIVILLON zeigen auf eine Form)
NAME = {}
for name, wert in re.findall(r'^\s+(SPECIES_\w+) = (\d+),', open(ROOT + '/include/constants/species.h').read(), re.M):
    NAME[int(wert)] = name
DEXNR = {n: i for i, n in enumerate(re.findall(r'^\s+(NATIONAL_DEX_\w+),', open(ROOT + '/include/constants/pokedex.h').read(), re.M))}
ERLAUBT = {'IF_GENDER', 'IF_ATK_GT_DEF', 'IF_ATK_EQ_DEF', 'IF_ATK_LT_DEF', 'IF_PID_UPPER_MODULO_10_GT',
           'IF_PID_UPPER_MODULO_10_EQ', 'IF_PID_UPPER_MODULO_10_LT', 'IF_PID_MODULO_100_GT', 'IF_PID_MODULO_100_EQ',
           'IF_PID_MODULO_100_LT', 'IF_NATURE', 'IF_AMPED_NATURE', 'IF_LOW_KEY_NATURE', 'IF_REGION', 'IF_NOT_REGION'}
def stufen(art, level):
    """Level-Entwicklungen von art bis level, deren Bedingungen erlaubt sind (ohne IF_REGION, wir sind nie dort)."""
    return [e for e in ARTEN[art]['evos'] if e['methode'] == 'EVO_LEVEL' and int(e['param']) <= level
            and set(e['bedingungen']) <= ERLAUBT and 'IF_REGION' not in e['bedingungen']]
def erreichbar(grund, art, level):
    if grund == art: return True
    return any(erreichbar(e['ziel'], art, level) for e in stufen(grund, level))

# 1. Vorstellung, Uebergabe mit Screenshots, Geld
shutil.copy(SAV0, '/tmp/sg_test.sav')
starte('/tmp/sg_test.sav')
print('Start in', g.map(), g.pos(), 'Orden', sum(g.flag(BADGE1 + i) for i in range(8)), flush=True)
hoch(); g.shot('funkraum')
check(not g.flag(INTRO), 'TOMKEs Vorstellung noch nicht gehoert')
party_leeren(); setze_geld(25000)
ok = spende(shots=('erste', 2))
l = letzte()
check(ok and g.flag(INTRO), f'erste Spende: {NAME.get(l[2])} Lv {l[3]} (Grundform {NAME.get(l[1])})')
check(geld() == 15000, f'10.000 P abgezogen ({geld()})')
check(party_anzahl() == 2 and party_level(1) == l[3], f'im Team: {party_anzahl()} POKeMON, Level {party_level(1)}')
# 2. ohne genug Geld
setze_geld(9999); n0 = letzte()[0]
ansprechen(); g.mash(shots=('kein_geld', 2))
check(letzte()[0] == n0 and geld() == 9999, f'kein Geld: keine Spende, Geld {geld()}')
# 3. Nein
setze_geld(20000); n0 = letzte()[0]
ansprechen(); g.run(300); g.shot('nein_frage')
g.mash(btn=B, shots=('nein', 1))                # Vorstellung ist gehoert: B blaettert und waehlt NEIN
check(letzte()[0] == n0 and geld() == 20000, f'Nein: keine Spende, Geld {geld()}')
# 4. Team voll -> Box
setze_geld(999999)
while party_anzahl() < 6: spende()
check(party_anzahl() == 6, f'Team voll ({party_anzahl()})')
sto = g.u(g.sym['gPokemonStoragePtr'], 4); boxen = sto + 0x8344 - 420 * 80
vorher = g.u(boxen, 4)
ok = spende(shots=('box', 2)); l = letzte()
check(ok and g.u(boxen, 4) != vorher, f'sechste Spende in die Box: {NAME.get(l[2])} (PID {g.u(boxen, 4):08x})')
# 5. Team und Boxen voll -> Ablehnung
krabby = g.mem(g.sym['gParties'], 80)
for i in range(420 * 80): g.cmd(f'w {boxen + i:x} {krabby[i % 80]:x}')
g0, n0 = geld(), letzte()[0]
ansprechen(); g.mash(shots=('voll', 2))
check(letzte()[0] == n0 and geld() == g0, f'Team und Boxen voll: abgelehnt, Geld {geld()}')
for i in range(420 * 80): g.cmd(f'w {boxen + i:x} 0')
# 6. viele Spenden je Ordenstand
party_leeren()
ergebnis = collections.defaultdict(list); offen = collections.Counter()
for orden in range(1, 9):
    setze_orden(orden)
    for k in range(N):
        setze_geld(50000)
        if not spende():
            check(False, f'Orden {orden}: Spende {k} kam nicht zustande'); break
        n, grund, art, level = letzte()[:4]
        gn, an = NAME.get(grund), NAME.get(art)
        ergebnis[orden].append((gn, an))
        if gn not in POOL: check(False, f'Grundform nicht im Pool: {gn}')
        if level != 5 * orden or party_level(1) != 5 * orden: check(False, f'Level {level}/{party_level(1)} statt {5 * orden}')
        if not erreichbar(gn, an, level): check(False, f'{an} ist von {gn} auf Lv {level} nicht erreichbar')
        weiter = stufen(an, level)
        if any(not e['bedingungen'] or e['bedingungen'] == ['IF_NOT_REGION'] for e in weiter):
            check(False, f'{an} haette sich auf Lv {level} weiterentwickeln muessen: {weiter}')
        elif weiter: offen[(an, level)] += 1
        if geld() != 40000: check(False, f'Geld {geld()} statt 40000')
        if not gefangen(DEXNR[ARTEN[an]['dex']]): check(False, f'{an} nicht im Pokedex')
        if any(ARTEN[x]['flags'] for x in (gn, an)): check(False, f'Sonderart: {gn} {an}')
        party_leeren()
    entw = sum(a != b for a, b in ergebnis[orden])
    print(f'Orden {orden} (Lv {5 * orden}): {len(ergebnis[orden])} Spenden, {entw} entwickelt, z. B. ' +
          ', '.join(f'{ARTEN[a]["name"]}->{ARTEN[b]["name"]}' if a != b else ARTEN[a]['name'] for a, b in ergebnis[orden][:8]), flush=True)
alle = [x for v in ergebnis.values() for x in v]
check(len(alle) == 8 * N, f'{len(alle)} Spenden auf allen Ordenstaenden, {len(set(a for a, b in alle))} verschiedene Grundformen')
if offen: print('nur mit Bedingung (Geschlecht, PID, Werte) nicht weiterentwickelt:', dict(offen))
print('FEHLER:', fehler if fehler else 'keine')
