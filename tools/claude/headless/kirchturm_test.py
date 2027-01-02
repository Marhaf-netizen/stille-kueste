# v2.7: KIRCHTURM von RUNGHOLT (Arena 5, SMILLA) ab spielstaende/50_rungholt.sav (WATTENHAVEN (2,12), Ebbe, Stand 44):
# Furt nach RUNGHOLT, SMILLA öffnet die Kirchentür (-> 45), Kirchturm: Begrüßung (-> 46), Sielräder (Ebbe/Flut,
# Kacheln im RAM), Seitenkammer mit ZAUBERWASSER, Trainer JENS, FREYA, ANTJE, SMILLA (Orden 5, VM SURFER,
# Glockenlicht „6 von 8“), KLIPPs Frage nach dem LAPRAS: A behalten (OT = Spieler), B zurückgeben (weg aus Team/Box).
# Danach KLIPPs Karte im Labor nicht geprüft (Text nur als Bild über TEXTSHOTS, falls man dorthin geht).
# -> spielstaende/52_kirchturm.sav (Weg A: LAPRAS behalten, vor SMILLA im Turm)
import sys, os, re, struct, json
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/kirchturm'
os.environ.setdefault('TEXTSHOTS', 'Kirchturm_Text_*,Rungholt_Text_SmillaFenster,Rungholt_Text_TuerOffen,Leuchtfeuer_Text_Brennt')
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN, LEFT, RIGHT, Game
from spielstand import lade, sichere
STORY, VAR_EBBE, VAR_WAHL, VAR_FEUER = 0x404E, 0x40FB, 0x40FC, 0x408B
FLAG_BADGE05, FLAG_ZAUBERWASSER = 0x867 + 4, 0x4A9
HM_SURF = 339
fehler = []
g = None

def check(ok, text):
    print(('OK     ' if ok else 'FEHLER ') + text, flush=True)
    if not ok: fehler.append(text)

def trainer_flag(name):
    for l in open(os.path.join(HIER, '../../../include/constants/opponents.h')):
        m = re.match(rf'#define {name}\s+(\d+)', l)
        if m: return 0x500 + int(m.group(1))

_grid = Game.grid
def grid_live(self):
    """Im Kirchturm die Karte aus dem RAM (Kacheln wechseln mit Ebbe und Flut)."""
    if self.map() != 'Rungholt_Kirchturm':
        w, h, v = _grid(self)
        if self.map() in ('Wattenhaven', 'Rungholt'):
            v = tuple(x | (1 << 10) if x >> 12 == 1 else x for x in v)
        return w, h, v
    a = self.sym['gBackupMapLayout']; bw = self.u(a, 4); ptr = self.u(a + 8, 4)
    w, h = 15, 22
    v = []
    for y in range(h):
        row = self.mem(ptr + ((y + 7) * bw + 7) * 2, w * 2)
        v += list(struct.unpack(f'<{w}H', row))
    return w, h, tuple(v)
Game.grid = grid_live

def heilen():
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    for i in range(n):
        a = p + i * 100; mx = g.u(a + 88, 2)
        g.cmd(f'w {a + 86:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 87:x} {mx >> 8:x}')

def kampf(name, nach=B):
    """Kampf ausfechten (eigene Werte 400), danach Texte mit nach (B = Nein, A = Ja)."""
    gegner = []; sieg = None; war = False
    for i in range(12000):
        k = not g.overworld()
        if war and not k: sieg = g.outcome()
        war = k
        if not k and not g.scripting() and i > 30: break
        if k and g.mon(1)[3]:
            art = g.mon(1)[0]
            if art not in [a for a, l in gegner]:
                gegner.append((art, g.mon(1)[3])); g.run(300); g.shot(f'{name}_kampf_{len(gegner)}')
            if g.mon(0)[3]:
                a = g.sym['gBattleMons']
                if g.u(a + 4, 2) != 400:
                    for o in (2, 4, 6, 8, 10): g.cmd(f'w {a + o:x} 90'); g.cmd(f'w {a + o + 1:x} 1')
                mx = g.u(a + 46, 2)                                  # im Test nicht umfallen
                g.cmd(f'w {a + 42:x} {mx & 0xFF:x}'); g.cmd(f'w {a + 43:x} {mx >> 8:x}')
                g.cmd(f"w {g.sym['gActionSelectionCursor']:x} 0")
                pp = g.mem(a + 37, 4); gut = [x for x in range(4) if pp[x]] or [0]
                g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {gut[(i // 40) % len(gut)]:x}")
        if g.tshots and not k: g.textshot()
        im_team = g.u(g.sym['gMain'] + 4, 4) & ~1 == g.sym['CB2_UpdatePartyMenu'] & ~1
        g.key(B if im_team else A if k or sieg is None else nach, 3, 14)
    heilen()
    return gegner, sieg

kaempfe = []
def hin(x, y, tries=40):
    for _ in range(tries):
        if g.pos() == (x, y): return True
        if not g.free():
            if not g.overworld() or g.u(g.sym['gBattleTypeFlags'], 4) or True:
                gg, s = kampf('weg'); kaempfe.append((gg, s))
        else:
            echt = g.mash; g.mash = lambda *a, **k: True
            try: g.goto(x, y, tries=4, stop=lambda: not g.free())
            except RuntimeError as e: print('goto', e, flush=True); return False
            finally: g.mash = echt
    return g.pos() == (x, y)

def ansprechen(richtung, btn=A):
    g.run(30)
    for _ in range(3):
        g.cmd(f'k {richtung} 3'); g.run(20); g.key(A, 3, 60)
        if g.scripting(): break
    g.mash(btn=btn)

def rad(richtung, ebbe_danach):
    ansprechen(richtung)                       # A = Ja
    check(g.var(VAR_EBBE) == ebbe_danach, f'Sielrad: {"Ebbe" if ebbe_danach else "Flut"} (Var {g.var(VAR_EBBE)})')

def kachel(x, y):
    a = g.sym['gBackupMapLayout']; bw = g.u(a, 4); ptr = g.u(a + 8, 4)
    return g.u(ptr + ((y + 7) * bw + x + 7) * 2, 2) & 0x3FF

def txt(b):
    return ''.join(chr(c - 0xBB + 65) if 0xBB <= c <= 0xD4 else chr(c - 0xD5 + 97) if 0xD5 <= c <= 0xEE else '?' for c in b.split(b'\xff')[0])
def team_lapras():
    """Originaltrainer aller LAPRAS im Team (nach Spitzname)."""
    n = g.u(g.u(g.sym['gPlayerPartyCountPtr'], 4), 1); p = g.u(g.sym['gPlayerPartyPtr'], 4)
    return [txt(g.mem(p + i * 100 + 20, 7)) for i in range(n) if txt(g.mem(p + i * 100 + 8, 10)) in ('LAPRAS', 'Lapras')]

g = lade(HIER + '/spielstaende/50_rungholt.sav', ROM)
print('Start:', g.map(), g.pos(), g.var(STORY), flush=True)
g.step(LEFT); g.run(30)
for _ in range(80):
    if g.map() == 'Rungholt': break
    g.key(A, 3, 20)
g.run(120); g.mash()
check(g.map() == 'Rungholt', f'nach RUNGHOLT: {g.map()} {g.pos()}')
hin(7, 11); ansprechen(LEFT)
check(g.var(STORY) == 45, f'SMILLA öffnet die Kirchentür, Stand 45: {g.var(STORY)}')
g.shot('tuer_offen')
hin(5, 10); g.step(UP); g.run(120); g.mash()
check(g.map() == 'Rungholt_Kirchturm', f'im KIRCHTURM: {g.map()} {g.pos()}')
check(g.var(STORY) == 46, f'SMILLA ruft von oben, Stand 46: {g.var(STORY)}')
check(kachel(7, 16) == 0x1AB and kachel(4, 11) == 0x170, f'Flut beim Betreten: {kachel(7,16):x} {kachel(4,11):x}')
g.shot('kirchturm_flut')
# Seitenkammer bei Ebbe
hin(2, 20); rad(LEFT, 1)
check(kachel(7, 16) == 0x1A9 and kachel(12, 16) == 0x116, f'Ebbe: Bohlen unten, Becken trocken: {kachel(7,16):x} {kachel(12,16):x}')
g.shot('kirchturm_ebbe')
hin(12, 14); ansprechen(UP)
check(g.flag(FLAG_ZAUBERWASSER), 'ZAUBERWASSER in der Seitenkammer')
hin(2, 20); rad(LEFT, 0)
# Weg: Bohlen bei Flut, Rad, Becken bei Ebbe, Rad, Bohlen bei Flut
check(hin(8, 15), f'über die Bohlen zum zweiten Rad: {g.pos()}')
rad(RIGHT, 1)
check(hin(4, 10), f'durch das trockene Becken: {g.pos()}')
if not g.flag(trainer_flag('TRAINER_ANDREA')):
    hin(10, 9); g.cmd(f'k {RIGHT} 3'); g.run(20); g.key(A, 3, 60); kaempfe.append(kampf('wiebke'))
check(g.flag(trainer_flag('TRAINER_ANDREA')), 'FREYA besiegt')
hin(2, 8); rad(LEFT, 0)
check(hin(8, 5), f'über die Bohlen nach oben: {g.pos()}')
hin(7, 4)
for t in ('TRAINER_CONNIE', 'TRAINER_ANDREA', 'TRAINER_DAPHNE'):
    if not g.flag(trainer_flag(t)):            # nicht im Weg gesehen: ansprechen
        lid = {'TRAINER_CONNIE': (2, 13), 'TRAINER_ANDREA': (11, 9), 'TRAINER_DAPHNE': (5, 5)}[t]
        print('Trainer nicht gesehen:', t, flush=True)
print('Kaempfe:', kaempfe, flush=True)
check(g.flag(trainer_flag('TRAINER_CONNIE')) and g.flag(trainer_flag('TRAINER_DAPHNE')), 'JENS und ANTJE besiegt (beide sehen den Spieler)')
g.save(1)
feuer = g.var(VAR_FEUER)
# Weg A: LAPRAS behalten
def smilla_kampf(name, nach):
    g.cmd(f'k {UP} 3'); g.run(20)
    for _ in range(40):
        if not g.overworld(): break
        g.key(A, 3, 30)
    return kampf(name, nach=nach)
gg, s = smilla_kampf('smilla', A)
print('SMILLA:', gg, s, flush=True)
check(s == 1 and sorted(l for a, l in gg) == [35, 36, 37, 38], f'SMILLA besiegt (Lv 35-38): {gg} {s}')
g.mash(btn=A)
check(g.flag(FLAG_BADGE05), 'GLOCKENORDEN (Orden 5)')
check(g.var(STORY) == 47, f'Stand 47: {g.var(STORY)}')
check(g.var(VAR_FEUER) == feuer + 1, f'Glockenlicht zählt: {g.var(VAR_FEUER)} (vorher {feuer})')
check(g.var(VAR_WAHL) == 1, f'LAPRAS behalten: {g.var(VAR_WAHL)}')
print('LAPRAS im Team, OT:', team_lapras(), flush=True)
check(len(team_lapras()) == 1 and team_lapras()[0] not in ('KLIPP', 'Klipp'), f'LAPRAS gehört jetzt dem Spieler: {team_lapras()}')
g.shot('smilla_danach')
ansprechen(UP)
sichere(g, HIER + '/spielstaende/52_kirchturm.sav')
print('Spielstand gesichert:', g.map(), g.pos(), flush=True)
# Weg B: LAPRAS zurückgeben
g.load(1); g.run(60)
vorher = team_lapras()
gg, s = smilla_kampf('smilla_b', B)
g.mash(btn=B)
check(g.var(VAR_WAHL) == 2 and vorher in (['KLIPP'], ['Klipp']) and team_lapras() == [], f'LAPRAS zurückgegeben: {g.var(VAR_WAHL)} {vorher} -> {team_lapras()}')
check(g.flag(FLAG_BADGE05) and g.var(STORY) == 47, 'Weg B: Orden und Stand 47')
g.p.kill()
print('FEHLER:', fehler if fehler else 'keine', flush=True)
sys.exit(1 if fehler else 0)
