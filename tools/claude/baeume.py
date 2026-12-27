# v2.4.2: gemeinsame Baumkacheln fuer die Kartengeneratoren (Baum oben/unten immer paarweise).
# General (einbreite Baeume): Krone 0x00E/0x00F, Waldmitte 0x0C6/0x0C7, Fuss 0x016/0x017.
# Fallarbor/Salzhoeft (zweibreite Baeume, linke Haelfte auf gerader Spalte):
#   Krone 0x206/0x207, Waldmitte 0x26B/0x26C, Fuss 0x20E/0x20F (seit v2.5.1: Stamm mit Schatten auf dem
#   Boden wie auf Route 114 im ORAS-Satz; 0x273/0x274 ist dort nur noch Waldmitte und sah abgeschnitten aus).
# oben/unten: steht darueber/darunter ebenfalls Baum (am Kartenrand entscheidet der Generator).
# Pruefen mit tools/claude/baumcheck.py.

def general(x, y, oben, unten):
    l = x % 2 == 0
    if not unten: return 0x016 if l else 0x017
    if oben: return 0x0C6 if l else 0x0C7
    return 0x00E if l else 0x00F

def fallarbor(x, y, oben, unten):
    l = x % 2 == 0
    if not unten: return 0x20E if l else 0x20F
    if oben: return 0x26B if l else 0x26C
    return 0x206 if l else 0x207

def zweibreit(x, y, ist_baum):
    """Fallarbor-Baeume paarweise (linke Haelfte gerade Spalte). ist_baum(x, y): Feld ist Baum dieses Waldes.
    Felder ohne Partner bekommen einen einbreiten General-Baum, damit kein halber Baum entsteht."""
    p = x + 1 if x % 2 == 0 else x - 1
    paar = lambda yy: ist_baum(x, yy) and ist_baum(p, yy)
    einzel = lambda yy: ist_baum(x, yy) and not ist_baum(p, yy)
    if paar(y): return fallarbor(x, y, paar(y - 1), paar(y + 1))
    return general(x, y, einzel(y - 1), einzel(y + 1))
