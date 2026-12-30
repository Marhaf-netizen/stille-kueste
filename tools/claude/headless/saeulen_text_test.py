# v2.5.13.11: Text der BRUTSAEULEN im Labor (ZUSTAND) ohne Fenster pruefen.
# Start: spielstaende/22_ep_teiler.sav (KELLER, Basis offen). Das Team wird im RAM auf vier gleiche POKeMON
# erweitert (Kopien von Platz 1), zwei kommen in die Saeulen; gleiches Geschlecht -> "Nicht kompatibel ...".
# usage: saeulen_text_test.py [ROM]   Screenshots: $SHOTS/saeule/
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/saeule'
ROM = next((a for a in sys.argv[1:] if a.endswith('.gba')), None)
from gba import A, B, UP, DOWN
from spielstand import lade
g = lade(HIER + '/spielstaende/22_ep_teiler.sav', ROM)
a = g.sym['gParties']; m = g.mem(a, 100)
for slot in (1, 2, 3):
    for i, b in enumerate(m): g.cmd(f'w {a + slot * 100 + i:x} {b:x}')
g.cmd(f"w {g.sym['gPartiesCount']:x} 4")
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def bis(name, k=A, n=80, wait=40):
    for _ in range(n):
        if cb() == g.sym[name] & ~1: g.run(60); return True
        g.key(k, 3, wait)
    return False
def vor(k, xy): g.goto(*xy); g.run(10); g.cmd(f'k {k} 3'); g.run(20)
vor(UP, (28, 3)); g.key(A, 3, 60); g.mash(limit=6)
ok = bis('CB2_PokeStorage'); g.key(A, 3, 60); g.key(A, 3, 60)
bis('CB2_Overworld', k=B, n=1, wait=10); g.mash()
team = g.u(g.sym['gPartiesCount'], 1)
vor(UP, (28, 3)); g.key(A, 3, 150)
for k in (DOWN, DOWN, A): g.key(k, 3, 30)
texte = []
for i in range(14):
    g.run(30); g.shot(f'zustand_{i:02d}')
    t = g.mem(g.sym['gStringVar4'], 64)
    texte.append(t)
    g.key(A, 3, 30)
erwartet = 'Nicht kompatibel'
# gStringVar4 steht im Spielzeichensatz: "N" = 0xC8, "i" = 0xDD, "c" = 0xD7, "h" = 0xDC, "t" = 0xE8
ok2 = any(t[:5] == bytes([0xC8, 0xDD, 0xD7, 0xDC, 0xE8]) for t in texte)
print(('OK     ' if ok and team == 2 else 'FEHLER ') + f'zwei POKeMON in den Saeulen (Team {team})')
print(('OK     ' if ok2 else 'FEHLER ') + f'ZUSTAND zeigt den neuen Text "Nicht kompatibel ..."')
sys.exit(0 if ok and team == 2 and ok2 else 1)
