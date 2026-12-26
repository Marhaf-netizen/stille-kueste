# v2.3.14: Kampf gegen VATER EIK in der Halle der Harmonie wiederholen, ab /tmp/vor_eik.state (lindenhag_test.py
# legt ihn an: Spieler vor EIK, alle drei Stationen bestanden). KRABBY kaempft allein mit vollen KP und den Attacken
# eines Spielers (Lehmschuss, Blubbstrahl, Haertner, Metallklaue); --level L rechnet Krabbys Werte auf Level L um,
# --traenke T simulierte Supertraenke (60 KP, kosten den Zug).
# Mit --sav DATEI (Spielstand vor EIK, im Spiel gesichert) legt das Skript den Zustand fuer die angegebene ROM selbst an.
# usage: eik_test.py [ROM] [N] [--level L] [--traenke T] [--sav DATEI]   (ohne --sav: ROM und ELF passend zum Zustand)
import sys, random
from gba import *
import edda_hilfe
ROM = [a for a in sys.argv[1:] if a.endswith('.gba')]
zahlen = [a for a in sys.argv[1:] if a.isdigit() and sys.argv[sys.argv.index(a) - 1] not in ('--level', '--traenke')]
SAV = sys.argv[sys.argv.index('--sav') + 1] if '--sav' in sys.argv else None
import os
if SAV: os.environ['SAV'] = SAV
N = int(zahlen[0]) if zahlen else 10
L = int(sys.argv[sys.argv.index('--level') + 1]) if '--level' in sys.argv else 0
T = int(sys.argv[sys.argv.index('--traenke') + 1]) if '--traenke' in sys.argv else 0
EIK = (204, 269, 274)                              # Tannza, Pudox, Blanas
EIK_FLAG = 0x500 + 270                             # TRAINER_WINONA_1
LEHM, BLUBB, HAERTNER, KLAUE = 341, 61, 106, 232
g = Game(*ROM)
ZUSTAND = '/tmp/vor_eik.state'
if SAV:                                            # ueber WEITER laden, Blick nach oben, Zustand sichern
    ZUSTAND = '/tmp/vor_eik_sav.state'
    g.run(400)
    for i in range(40):
        if g.overworld(): break
        g.key(START if i < 4 else A, 3, 40)
    g.run(60); g.mash(btn=B); g.cmd(f'k {UP} 3'); g.run(30)
    print('Spielstand:', g.map(), g.pos(), flush=True)
    g.cmd(f'F {ZUSTAND}')
edda_hilfe.EDDA = EIK
edda_hilfe.install(g, L, False, T)
basis = g.choose
def choose():
    a = g.sym['gBattleMons']
    if g.voll or g.mon(0)[1] != [LEHM, BLUBB, HAERTNER, KLAUE]:
        if g.voll: edda_hilfe.w16(g, a + 42, g.mon(0)[4]); g.voll = False   # volle KP und volle AP
        for i, m in enumerate((LEHM, BLUBB, HAERTNER, KLAUE)): edda_hilfe.w16(g, a + 12 + 2 * i, m)
        for i, pp in enumerate((15, 30, 30, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
    vorher = g.traenke; basis()
    if g.traenke == vorher and g.mem(a + 37 + 3, 1)[0]:
        # Metallklaue (Lehmschuss und Blubbstrahl sind gegen PFLANZE nicht sehr effektiv)
        g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {3:x}")
g.choose = choose
win = 0; rest = []
for i in range(N):
    g.cmd(f'G {ZUSTAND}'); g.run(random.randint(1, 300))
    g.battles = []; g.traenke = T; g.voll = True
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {random.randrange(256):x}')
    g.key(A, 3, 60)
    for _ in range(3000):                          # bis zum Ende des Kampfs (danach kommt die Starterwahl)
        if g.flag(EIK_FLAG) or (g.battles and g.battles[-1][0] == 2): break
        b = not g.overworld()
        if b and g.mon(0)[3] and g.mon(1)[3]: g.choose(); g.last = [g.mon(0)[2:], g.mon(1)[0], g.mon(1)[2:]]
        if getattr(g, 'war', False) and not b: g.battles.append((g.outcome(), *g.last))
        g.war = b
        g.key(A, 3, 14)
    ok = bool(g.flag(EIK_FLAG)); win += ok
    print(i, 'Sieg' if ok else 'Niederlage', g.last, flush=True)
print(f'Level {L or "wie gespielt"}, Supertraenke {T}: {win} von {N} gewonnen')
