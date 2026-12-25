# v2.3.8: Kampf gegen HINNERK im Keller der APOTHEKE wiederholen, ab /tmp/vor_hinnerk.state (akt1.py legt ihn
# an: Spieler vor der Kellertuer, Stand 2). Das Skript setzt VAR_TRITTBRETT auf 3 (Code schon eingegeben),
# KRABBY kaempft allein mit vollen KP und den Attacken eines Spielers (Lehmschuss, Blubbstrahl, Haertner,
# Metallklaue); --level L rechnet Krabbys Werte auf Level L um, --traenke T simulierte Supertraenke (60 KP).
# usage: hinnerk_test.py [ROM] [N] [--level L] [--traenke T]   (ROM und ELF muessen zum Zustand passen)
import sys, random
from gba import *
import edda_hilfe
ROM = [a for a in sys.argv[1:] if a.endswith('.gba')]
zahlen = [a for a in sys.argv[1:] if a.isdigit() and sys.argv[sys.argv.index(a) - 1] not in ('--level', '--traenke')]
N = int(zahlen[0]) if zahlen else 10
L = int(sys.argv[sys.argv.index('--level') + 1]) if '--level' in sys.argv else 0
T = int(sys.argv[sys.argv.index('--traenke') + 1]) if '--traenke' in sys.argv else 0
HINNERK = (81, 100, 88)                            # Magnetilo, Voltobal, Sleima
LEHM, BLUBB, HAERTNER, KLAUE = 341, 61, 106, 232
g = Game(*ROM)
edda_hilfe.EDDA = HINNERK
edda_hilfe.install(g, L, False, T)
basis = g.choose
def choose():
    a = g.sym['gBattleMons']
    if g.voll or g.mon(0)[1] != [LEHM, BLUBB, HAERTNER, KLAUE]:
        if g.voll: edda_hilfe.w16(g, a + 42, g.mon(0)[4]); g.voll = False   # volle KP und volle AP
        for i, m in enumerate((LEHM, BLUBB, HAERTNER, KLAUE)): edda_hilfe.w16(g, a + 12 + 2 * i, m)
        for i, pp in enumerate((15, 30, 30, 35)): g.cmd(f'w {a + 37 + i:x} {pp:x}')
    vorher = g.traenke; basis()
    if g.traenke == vorher and g.mem(a + 37, 1)[0]: g.cmd(f"w {g.sym['gMoveSelectionCursor']:x} {3 if g.mon(1)[0] == 88 else 0:x}")   # Metallklaue gegen Sleima
g.choose = choose
win = 0
for i in range(N):
    g.cmd('G /tmp/vor_hinnerk.state'); g.run(random.randint(1, 300))
    a = g.sb1() + g.varoff + (0x40DB - 0x4000) * 2; g.cmd(f'w {a:x} 3')
    if i == 0: print('Team:', g.u(g.sym['gPartiesCount'], 1), 'Pokemon', flush=True)
    g.battles = []; g.traenke = T; g.voll = True
    r = g.sym['gRngValue']
    for k in range(16): g.cmd(f'w {r + k:x} {random.randrange(256):x}')
    g.key(A, 3, 60); g.mash()
    ok = g.var(0x40DB) >= 4; win += ok
    print(i, 'Sieg' if ok else 'Niederlage', g.battles[-1:], flush=True)
print(f'Level {L or "wie gespielt"}, Supertraenke {T}: {win} von {N} gewonnen')
