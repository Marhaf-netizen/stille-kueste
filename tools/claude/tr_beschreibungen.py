#!/usr/bin/env python3
"""Aufräumen (Rest): Beschreibungen von Attacken, Items und Fähigkeiten, für die es in der
PokeAPI keinen passenden deutschen Text gab (oder die hinter #if-Schaltern standen).
Die Texte stehen von Hand geschrieben in tools/claude/beschreibungen_de/{moves,items,abilities}.txt
(Zeilen „KONSTANTE | Text“). Das Skript ersetzt die ganze .description (auch #if/#else-Blöcke)
durch einen einzigen deutschen Text, umbrochen auf die Pixelbreite der schmalsten Schrift
(Attacken 2×150, Items 3×106, Fähigkeiten 1×142, wie in tr_texte.py). Mit --pruefen meldet es
alle Beschreibungen, die noch englisch aussehen oder nicht ins Feld passen.
usage: tr_beschreibungen.py ROOT [--pruefen]
"""
import re, sys, os
root = sys.argv[1]
pruefen = '--pruefen' in sys.argv
here = os.path.dirname(os.path.abspath(__file__))

f = open(root + '/src/fonts.c').read()
GW = [int(x) for x in re.findall(r'\d+', re.search(r'gFontNarrowerLatinGlyphWidths\[\] = \{([^}]*)\}', f).group(1))]
CM = {}
for l in open(root + '/charmap.txt', encoding='utf-8'):
    m = re.match(r"'(.)'\s*=\s*([0-9A-F]{2})\s*$", l)
    if m and m.group(1) not in CM: CM[m.group(1)] = int(m.group(2), 16)
def px(t): return sum(GW[CM[c]] if c in CM and CM[c] < len(GW) else 6 for c in t)
def wrap(t, b):
    z, akt = [], ''
    for w in t.split(' '):
        neu = (akt + ' ' + w).strip()
        if px(neu) <= b: akt = neu
        else: z.append(akt); akt = w
    return [x for x in z + [akt] if x]

EN = re.compile(r"\b(the|a|an|of|to|and|that|is|its|it|by|with|foe|foes|user|user's|may|raises|lowers|boosts|ups|powers|moves?|hits?|attacks?|when|if|for|this|from|or|can|be|are|their|target|turns?|damage|stat|Pokémon's|which|has|but|into|works|better|held|holder|restores|stats|evolves?)\b", re.I)
DE = re.compile(r'\b(der|die|das|und|ein|eine|einem|einen|eines|des|den|dem|wird|mit|von|im|zu|bei|nicht|sich|ist|auf|Ziel|Gegner|Anwender|Nutzer|Tragen|greift|Attacke|Runden|Item|Wert|evtl)\b')

def bloecke(L, mu):
    """liefert (Konstante, erste Zeile, letzte Zeile, Text des ersten Zweigs)"""
    res, cur = [], None
    for i, l in enumerate(L):
        m = re.match(r'    \[(' + mu + r'_[A-Z0-9_]+)\]\s*=', l)
        if m: cur = m.group(1); continue
        if cur and re.match(r'\s+\.description = ', l):
            j, tiefe, txt, zu, erster = i, 0, [], False, True
            while True:
                s = L[j]
                if re.match(r'\s*#if', s): tiefe += 1
                elif re.match(r'\s*#el', s): erster = False
                elif re.match(r'\s*#endif', s):
                    tiefe -= 1
                    if tiefe == 0 and zu: break
                if erster: txt += re.findall(r'"((?:[^"\\]|\\.)*)"', s)
                if re.search(r'\)\s*,\s*(//.*)?$', s):
                    zu = True
                    if tiefe == 0: break
                j += 1
            res.append((cur, i, j, ''.join(txt)))
            cur = None
    return res

TEILE = [('src/data/moves_info.h', 'MOVE', 'moves.txt', 150, 2),
         ('src/data/items.h', 'ITEM', 'items.txt', 106, 3),
         ('src/data/abilities.h', 'ABILITY', 'abilities.txt', 142, 1)]
fehler = 0
for pfad, mu, datei, breite, zeilen in TEILE:
    L = open(root + '/' + pfad).read().split('\n')
    if pruefen:
        en = zu_breit = 0
        for k, i, j, t in bloecke(L, mu):
            if not t or k.endswith('_NONE'): continue
            if len(EN.findall(t.replace('\\n', ' '))) > len(DE.findall(t)) and not re.search('[äöüß]', t):
                en += 1; print('  englisch:', k, '|', t[:60])
            zz = t.split('\\n')
            if len(zz) > zeilen or any(px(z) > breite for z in zz):
                zu_breit += 1
        print(pfad, 'englisch', en, 'zu breit', zu_breit); continue
    texte = {}
    for l in open(os.path.join(here, 'beschreibungen_de', datei), encoding='utf-8'):
        if '|' in l and not l.startswith('#'):
            k, t = l.split('|', 1); texte[mu + '_' + k.strip()] = t.strip()
    n = 0
    for k, i, j, _ in reversed(bloecke(L, mu)):
        if k not in texte: continue
        w = wrap(texte[k], breite)
        if len(w) > zeilen or any(px(z) > breite for z in w):
            print('  passt nicht:', k, w, [px(z) for z in w]); fehler += 1; continue
        einr = re.match(r'(\s*)', L[i]).group(1)
        neu = [einr + '.description = COMPOUND_STRING(' + ('"' + w[0] + '"),' if len(w) == 1 else '')]
        if len(w) > 1:
            neu += [einr + '    "' + z + ('\\n"' if q < len(w) - 1 else '"),') for q, z in enumerate(w)]
        L[i:j + 1] = neu; n += 1; texte.pop(k)
    for k in texte: print('  nicht gefunden:', k); fehler += 1
    open(root + '/' + pfad, 'w').write('\n'.join(L))
    print(pfad, 'ersetzt', n)
# Pokédex-Einträge (normale Schrift, 4 Zeilen à 222 Pixel, wie in tr_texte.py)
GWN = [int(x) for x in re.findall(r'\d+', re.search(r'gFontNormalLatinGlyphWidths\[\] = \{([^}]*)\}', f).group(1))]
def pxn(t): return sum(GWN[CM[c]] if c in CM and CM[c] < len(GWN) else 6 for c in t)
def wrap_n(t, b):
    z, akt = [], ''
    for w in t.split(' '):
        neu = (akt + ' ' + w).strip()
        if pxn(neu) <= b: akt = neu
        else: z.append(akt); akt = w
    return [x for x in z + [akt] if x]
if not pruefen:
    dex = {}
    for l in open(os.path.join(here, 'beschreibungen_de', 'pokedex.txt'), encoding='utf-8'):
        if '|' in l and not l.startswith('#'):
            k, t = l.split('|', 1); dex['SPECIES_' + k.strip()] = t.strip()
    import glob
    n = 0
    for p in sorted(glob.glob(root + '/src/data/pokemon/species_info/*.h')):
        s = open(p).read()
        def block(m):
            global n, fehler
            k = m.group(1)
            if k not in dex: return m.group(0)
            w = wrap_n(dex.pop(k), 222)
            if len(w) > 4: print('  passt nicht:', k, w); fehler += 1; return m.group(0)
            neu = '.description = COMPOUND_STRING(\n' + '\n'.join('            "' + z + ('\\n' if i < len(w) - 1 else '') + '"' for i, z in enumerate(w)) + ')'
            b, c = re.subn(r'\.description = COMPOUND_STRING\((?:\s*"(?:[^"\\]|\\.)*")+\)', lambda _: neu, m.group(0), count=1)
            n += c; return b
        s = re.sub(r'\n    \[(SPECIES_\w+)\]\s*=\s*\{.*?\n    \},', block, s, flags=re.S)
        open(p, 'w').write(s)
    for k in dex: print('  nicht gefunden:', k); fehler += 1
    print('Pokédex ersetzt', n)
sys.exit(1 if fehler else 0)
