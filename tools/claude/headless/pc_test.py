# v2.3.5.1: PC-Lagersystem mit deutschen Beschriftungen ansehen (Erinnerer und PC im Center).
# Braucht /tmp/fr_funkraum.sav aus funkraum_test.py (Spielstand im Funkraum, passt zu jeder ROM).
# usage: pc_test.py ROM   Screenshots: $SHOTS/pc/
import sys, os
os.environ['SHOTS'] = os.environ.get('SHOTS', '/home/claude/shots') + '/pc'
sys.argv = sys.argv[:2] + ['--nur', '-']
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/funkraum_test.py').read().split("if 'A' in NUR")[0])
def cb(): return g.u(g.sym['gMain'] + 4, 4) & ~1
def bis(name, k=A, n=80, wait=40):
    for _ in range(n):
        if cb() == g.sym[name] & ~1: g.run(90); return True
        g.key(k, 3, wait)
    return False
starte(sav='/tmp/fr_funkraum.sav')
setze_geld(20000)
# 1. Erinnerer: Box zur Auswahl
g.goto(6, 4); g.cmd(f'k {UP} 3'); g.run(20)
check(bis('CB2_PokeStorage'), 'Erinnerer: PC-Box offen'); g.shot('erinnerer_box')
g.key(UP, 3, 40); g.shot('erinnerer_oben')
bis('CB2_Overworld', k=B); g.mash(btn=B)
# 2. PC im Center unten: POKeMON BEWEGEN
runter('SlateportCity_PokemonCenter_1F')
g.goto(10, 2); g.cmd(f'k {UP} 3'); g.run(20); g.key(A, 3, 60)
for i in range(6): g.shot(f'pc_{i}'); g.key(A, 3, 60)   # PC an, JEMANDES PC
print('cb', hex(cb()), hex(g.sym['CB2_PokeStorage']))
g.run(120); g.shot('pc_menue0'); g.key(A, 3, 120); g.shot('pc_menue')
g.key(DOWN, 3, 30); g.key(DOWN, 3, 30); g.shot('pc_menue_bewegen'); g.key(A, 3, 60)
check(bis('CB2_PokeStorage', k=B, n=1) or bis('CB2_PokeStorage', k=0, n=10), 'PC: Lagersystem offen'); g.shot('pc_box')
for k, n in ((DOWN, 'pc_unten_team'), (RIGHT, 'pc_unten_schliessen')): g.key(k, 3, 40); g.key(DOWN, 3, 40) if 0 else None; g.shot(n)
print('FEHLER:', fehler if fehler else 'keine')
