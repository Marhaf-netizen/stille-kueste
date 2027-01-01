# v2.6.1: Hilfe fuer den vollen Durchlauf (Pruefpaket): Der Testbot spielt nur mit dem POKeMON des Vaters,
# die Gegner sind seit v2.4 auf ein Team ausgelegt. Statt eines Testteams bekommt sein POKeMON im Kampf
# feste Werte 400 (Angriff, Verteidigung, Initiative, Sp.-Angriff, Sp.-Verteidigung), wie in den neueren
# Testskripten. Die KP bleiben echt, Niederlagen sind also weiter moeglich.
# Einsatz: import testbot_stark; testbot_stark.an()   (wirkt auf alle Game-Objekte)
from gba import Game
_orig = Game.choose
def _choose(self):
    a = self.sym['gBattleMons']
    if self.u(a + 4, 2) != 400:
        for o in (2, 4, 6, 8, 10): self.cmd(f'w {a + o:x} 90'); self.cmd(f'w {a + o + 1:x} 1')
    return _orig(self)
def an(): Game.choose = _choose
