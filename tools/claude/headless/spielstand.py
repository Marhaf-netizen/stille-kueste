# Spielstände (wie „SICHERN“ im Spiel) statt Savestates: passen auch nach einem Neubau der ROM.
# Gespeicherte Stände liegen in tools/claude/headless/spielstaende/ (NN_name.sav, siehe README dort).
#
#   from spielstand import lade, sichere
#   g = lade('spielstaende/06_stand39.sav')       # startet die ROM und lädt über WEITER (Schrift sichtbar)
#   ... spielen ...
#   sichere(g, 'spielstaende/07_wattenhaven.sav')  # im Spiel sichern und Datei ablegen
#
# ROM/ELF wie bei gba.py: erstes Argument bzw. Umgebungsvariable ELF. Der Spielstand wird vor dem
# Start in eine Arbeitskopie unter /tmp kopiert, damit die Datei im Repository unverändert bleibt.
import os, shutil, tempfile
from gba import Game, A, B, START

def lade(sav, rom=None):
    arbeit = tempfile.mktemp(suffix='.sav', dir='/tmp')
    shutil.copy(sav, arbeit)
    os.environ['SAV'] = arbeit
    g = Game(*([rom] if rom else []))
    g.arbeit = arbeit
    g.run(400)
    for i in range(40):
        if g.overworld(): break
        g.key(START if i < 4 else A, 3, 40)
    g.run(60); g.mash(btn=B)
    return g

def sichere(g, ziel=None):
    """Startmenü, SICHERN (Platz 4, mit POKéDEX), Ja, ggf. Überschreiben ja; danach optional nach ziel kopieren."""
    g.cmd(f"w {g.sym['sStartMenuCursorPos']:x} 4")
    g.key(START, 3, 40); g.key(A, 3, 60)
    for _ in range(4): g.key(A, 3, 150)
    g.run(300); g.mash(btn=B); g.run(120)
    if ziel: shutil.copy(getattr(g, 'arbeit', os.environ.get('SAV')), ziel)
