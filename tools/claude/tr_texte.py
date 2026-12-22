#!/usr/bin/env python3
"""Aufräumen: Beschreibungen von Attacken, Items und Fähigkeiten, Wesen und Pokédex auf Deutsch.

Quelle sind die deutschen Texte (Sprache 6) aus den PokeAPI-Tabellen (data/v2/csv):
move_flavor_text, moves, item_flavor_text, items, ability_flavor_text, abilities, nature_names,
natures, pokemon_species_names (Kategorie), pokemon_species_flavor_text (Pokédex).
Zuordnung über die Konstante (MOVE_TACKLE -> tackle) bzw. die nationale Nummer.
Für jeden Eintrag wird der älteste deutsche Text genommen, der in das Textfeld passt
(Gen 3 zuerst, weil die Felder für diese Texte gebaut sind); passt keiner, wird der kürzeste
satzweise gekürzt. Breiten in Pixeln der schmalsten Schrift: Attacken 2×150, Items 3×106, Fähigkeiten 1×142; die
Felder wählen dafür bei Bedarf eine schmalere Schrift (GetFontIdToFit). Schon deutsche Item-Texte (aus Laden und Fundorten) bleiben.
usage: tr_texte.py ROOT CSV_DIR
"""
import csv, re, sys, os, textwrap, collections
root, cdir = sys.argv[1], sys.argv[2]
DE = '6'
GEN = {'5': 3, '6': 3, '7': 3, '8': 4, '9': 4, '10': 4, '11': 5, '14': 5, '15': 6, '16': 6, '17': 7, '18': 7,
       '19': 7, '20': 8, '23': 8, '24': 8, '25': 9, '30': 9, '3': 2, '4': 2}

# Pixelbreiten der schmalsten Schrift (FONT_NARROWER) aus src/fonts.c und charmap.txt
def _breiten():
    f = open(root + '/src/fonts.c').read()
    m = re.search(r'gFontNarrowerLatinGlyphWidths\[\] = \{([^}]*)\}', f)
    w = [int(x) for x in re.findall(r'\d+', m.group(1))]
    cm = {}
    for l in open(root + '/charmap.txt', encoding='utf-8'):
        mm = re.match(r"'(.)'\s*=\s*([0-9A-F]{2})\s*$", l)
        if mm and mm.group(1) not in cm: cm[mm.group(1)] = int(mm.group(2), 16)
    return w, cm
GW, CM = _breiten()
def rows(n): return csv.DictReader(open(os.path.join(cdir, n + '.csv'), encoding='utf-8'))
def ident(c): return c.lower().replace('_', '-')
def clean(t):
    t = re.sub(r'(\w)-[ \t]*[\n\f][ \t]*([a-zäöüß])', r'\1\2', t)      # Trennstriche am Zeilenende
    t = re.sub(r'\s+', ' ', t.replace('\f', ' ').replace('\u00ad', '')).strip()
    t = t.replace('POKéMON', 'Pokémon').replace('Pokémon', 'POKéMON')
    t = t.replace('"', '“').replace('[POKEBLOCK]', 'POKéRIEGEL').replace('’', "'").replace('–', '-').replace('—', '-')
    return ''.join(c for c in t if c in CM)

def flavor(table, key, idtab, idcol='identifier'):
    ids = {r['id']: r[idcol] for r in rows(idtab)}
    d = collections.defaultdict(list)
    for r in rows(table):
        if r['language_id'] == DE and r[key] in ids:
            d[ids[r[key]]].append((GEN.get(r.get('version_group_id', ''), 9), clean(r['flavor_text'])))
    return d

def px(t):
    t = t.replace('POKéMON', 'POKéMON')
    return sum(GW[CM[c]] if c in CM and CM[c] < len(GW) else 6 for c in t)
def wrap_px(t, breite):
    z, akt = [], ''
    for wort in t.split(' '):
        neu = (akt + ' ' + wort).strip()
        if px(neu) <= breite: akt = neu
        else: z.append(akt); akt = wort
    z.append(akt)
    return [x for x in z if x]

KURZ = [(r'^(Das POKéMON|Der Anwender|Der Träger|Das Pokémon) (\w)', lambda m: m.group(2).upper()),
        (r'Spezial-Verteidigung', 'Sp.-Vert.'), (r'Spezial-Angriff', 'Sp.-Angr.'), (r'Verteidigung', 'Vert.'),
        (r'Initiative', 'Init.'), (r'Angriffs?(?=\W)', 'Angr.'), (r'Genauigkeit', 'Genauigk.'),
        (r'Statuswert(e)?', 'Wert\\1'), (r' des Anwenders', ' des Nutzers'), (r'Anwender', 'Nutzer'),
        (r'Volltrefferquote', 'Volltreffer-Chance'), (r' außerdem', ''), (r' zudem', ''), (r' dabei', ''),
        (r' gleichzeitig', ''), (r' eventuell', ''), (r' möglicherweise', ''), (r' sehr', ''), (r' stark', ''),
        (r'POKéMON', 'PKMN')]
def kurz(t, stufe):
    for i, (a, b) in enumerate(KURZ[:stufe]): t = re.sub(a, b, t)
    return t

ABK = {'gegn', 'evtl', 'ggf', 'bzw', 'usw', 'wdh', 'eig', 'angr', 'vert', 'init', 'sp', 'd', 'u', 'v', 'z', 'b',
       'ca', 'max', 'min', 'lv', 'nr', 'st', 'gg', 'erh', 'verl', 'fluchtw', 'att', 'kampfw', 'statusw', 'genauig', 'genauigk'}
def saetze(t):
    teile, akt = [], ''
    for wort in t.split(' '):
        akt = (akt + ' ' + wort).strip()
        if re.search(r'[.!?]$', wort) and wort.rstrip('.!?').lower() not in ABK: teile.append(akt); akt = ''
    if akt: teile.append(akt)
    return teile

def passt(t, breite, zeilen):
    w = wrap_px(t, breite)
    return w if len(w) <= zeilen and all(px(x) <= breite for x in w) else None

def fit(kand, breite, zeilen):
    texte = []
    for _, t in sorted(kand):
        if t not in texte: texte.append(t)
    for stufe in range(len(KURZ) + 1):                 # ganze Texte, immer staerker abgekuerzt
        for t in texte:
            w = passt(kurz(t, stufe), breite, zeilen)
            if w: return w
    for stufe in range(len(KURZ) + 1):                 # nur ganze Saetze vom Anfang
        for t in texte:
            ss = saetze(t)
            for n in range(len(ss) - 1, 0, -1):
                w = passt(kurz(' '.join(ss[:n]), stufe), breite, zeilen)
                if w: return w
    return None

def ersetze(pfad, muster_name, lookup, breite, zeilen, behalten=None):
    """muster_name: Regex fuer den Block-Anfang `[KONST] =` ; ersetzt das erste .description danach."""
    s = open(pfad).read(); n = 0; fehlt = []
    teile = re.split(r'(\n    \[(' + muster_name + r'_[A-Z0-9_]+)\]\s*=)', s)
    out = [teile[0]]
    for i in range(1, len(teile), 3):
        kopf, konst, rumpf = teile[i], teile[i + 1], teile[i + 2]
        m = re.search(r'\.description = COMPOUND_STRING\(((?:\s*"(?:[^"\\]|\\.)*")+)\)', rumpf)
        key = ident(konst.split('_', 1)[1])
        if m and key in lookup:
            alt = ''.join(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(1)))
            if behalten and behalten(alt): out += [kopf, rumpf]; continue
            w = fit(lookup[key], breite, zeilen)
            if w:
                einr = re.search(r'\n(\s*)\.description', rumpf).group(1)
                neu = '.description = COMPOUND_STRING(' + ('\n' + einr + '    ').join(
                    '"' + z + ('\\n' if j < len(w) - 1 else '') + '"' for j, z in enumerate(w)) + ')'
                if len(w) > 1: neu = neu.replace('COMPOUND_STRING("', 'COMPOUND_STRING(\n' + einr + '    "', 1)
                rumpf = rumpf[:m.start()] + neu + rumpf[m.end():]; n += 1
            else: fehlt.append(key)
        out += [kopf, rumpf]
    open(pfad, 'w').write(''.join(out))
    return n, fehlt

MANUELL = {
    'src/data/abilities.h': {
        'fluffy': 'Halber Schaden bei Kontakt.', 'gluttony': 'Isst Beeren schon früher.',
        'gooey': 'Kontakt senkt INIT. des Gegners.', 'infiltrator': 'Durchdringt Schutzwände.',
        'merciless': 'Volltreffer gg. vergiftete Ziele.', 'pickpocket': 'Stiehlt bei Kontakt das Item.', 'prankster': 'Status-Attacken zuerst.',
        'rattled': 'Angst erhöht die INIT.', 'regenerator': 'Heilt KP beim Auswechseln.',
        'sheer-force': 'Stärker ohne Zusatzeffekte.', 'skill-link': 'Serien-Attacken treffen voll.',
        'stakeout': 'Stärker gg. Eingewechselte.', 'steadfast': 'Zurückschrecken erhöht INIT.',
        'tough-claws': 'Stärkt Kontakt-Attacken.', 'unburden': 'Item weg, INIT. steigt.',
        'unnerve': 'Gegner essen keine Beeren.', 'weak-armor': 'Treffer: VERT. runter, INIT. rauf.',
        'none': 'Keine Fähigkeit.',
    },
    'src/data/moves_info.h': {
        'assurance': ['Doppelte Stärke, wenn das', 'Ziel schon getroffen wurde.'],
        'payback': ['Doppelte Stärke, wenn der', 'Gegner zuerst angreift.'],
        'pluck': ['Pickt nach dem Ziel und', 'isst dessen Beere.'],
        'power-trip': ['Je mehr Werte erhöht sind,', 'desto stärker.'],
        'shell-smash': ['Senkt VERT. und SP. VER, erhöht', 'ANGR., SP. ANG und INIT. stark.'],
        'smack-down': ['Wirft einen Stein und holt', 'fliegende Ziele zu Boden.'],
        'snarl': ['Brüllt das Ziel an und', 'senkt dessen SP. ANG.'],
        'soak': ['Durchnässt das Ziel. Es', 'wird zum Typ WASSER.'],
        'toxic-spikes': ['Streut giftige Stacheln, die', 'Eingewechselte vergiften.'],
        'vise-grip': ['Packt das Ziel mit großen,', 'kräftigen Scheren.'],
        'whirlpool': ['Fängt das Ziel in einem', 'Strudel und schadet ihm.'],
    },
}

def manuell(pfad, muster):
    s = open(pfad).read(); n = 0
    for key, t in MANUELL[pfad.split(root + '/')[1]].items():
        konst = muster + '_' + key.upper().replace('-', '_')
        m = re.search(r'(\[' + konst + r'\]\s*=\s*\{.*?)\.description = COMPOUND_STRING\((?:\s*"(?:[^"\\]|\\.)*"|\s*[A-Z_]+)+\)', s, re.S)
        if not m or '[' + muster + '_' in m.group(1)[3:]: print('  nicht gefunden', konst); continue
        z = [t] if isinstance(t, str) else t
        neu = '.description = COMPOUND_STRING(' + ' '.join('"' + x + ('\\n' if i < len(z) - 1 else '') + '"' for i, x in enumerate(z)) + ')'
        s = s[:m.end(1)] + neu + s[m.end():]; n += 1
    open(pfad, 'w').write(s); return n

deutsch = lambda t: bool(re.search(r'[äöüÄÖÜß]|\b(der|die|das|und|ein|eine|einem|eines|des|den|wird|zurück|für|mit|von)\b', t))

n, f = ersetze(root + '/src/data/moves_info.h', 'MOVE', flavor('move_flavor_text', 'move_id', 'moves'), 150, 2)
print('Attacken', n, 'ohne Text', len(f), f[:15])
n, f = ersetze(root + '/src/data/items.h', 'ITEM', flavor('item_flavor_text', 'item_id', 'items'), 106, 3, behalten=deutsch)
print('Items', n, 'ohne Text', len(f), f[:15])
n, f = ersetze(root + '/src/data/abilities.h', 'ABILITY', flavor('ability_flavor_text', 'ability_id', 'abilities'), 142, 1)
print('Fähigkeiten', n, 'ohne Text', len(f), f[:15])

print('von Hand:', manuell(root + '/src/data/abilities.h', 'ABILITY'), manuell(root + '/src/data/moves_info.h', 'MOVE'))

# Wesen
nat = {r['id']: r['identifier'] for r in rows('natures')}
natde = {nat[r['nature_id']]: r['name'] for r in rows('nature_names') if r['local_language_id'] == DE}
p = root + '/src/pokemon.c'; s = open(p).read(); k = 0
for m in list(re.finditer(r'\[NATURE_([A-Z]+)\] =\s*\{\s*\.name = COMPOUND_STRING\("([^"]*)"\)', s)):
    de = natde.get(m.group(1).lower())
    if de: s = s.replace(m.group(0), m.group(0).replace(f'COMPOUND_STRING("{m.group(2)}")', f'COMPOUND_STRING("{de}")')); k += 1
open(p, 'w').write(s); print('Wesen', k)

# ---------------------------------------------------------------- Pokédex: Kategorie und Eintrag
GWN = [int(x) for x in re.findall(r'\d+', re.search(r'gFontNormalLatinGlyphWidths\[\] = \{([^}]*)\}', open(root + '/src/fonts.c').read()).group(1))]
def pxn(t): return sum(GWN[CM[c]] if c in CM and CM[c] < len(GWN) else 6 for c in t)
def wrap_n(t, breite):
    z, akt = [], ''
    for wort in t.split(' '):
        neu = (akt + ' ' + wort).strip()
        if pxn(neu) <= breite: akt = neu
        else: z.append(akt); akt = wort
    return [x for x in z + [akt] if x]
genus = {r['pokemon_species_id']: r['genus'] for r in rows('pokemon_species_names') if r['local_language_id'] == DE}
vg = {r['id']: r['version_group_id'] for r in rows('versions')}
dex = collections.defaultdict(list)
for r in rows('pokemon_species_flavor_text'):
    if r['language_id'] == DE:
        v = r['version_id']; rang = 0 if v == '9' else 100 - int(v)     # Smaragd zuerst, dann die neuesten
        dex[r['species_id']].append((rang, clean(r['flavor_text'])))
nat = {}
for l in open(root + '/include/constants/pokedex.h'):
    m = re.match(r'\s*NATIONAL_DEX_(\w+),?', l)
    if m and m.group(1) not in nat: nat[m.group(1)] = len(nat)        # NATIONAL_DEX_NONE = 0
import glob
nk = nd = 0; lang = []
for p in sorted(glob.glob(root + '/src/data/pokemon/species_info/gen_*_families.h')):
    s = open(p).read()
    def block(m):
        global nk, nd
        b = m.group(0)
        num = re.search(r'\.natDexNum = NATIONAL_DEX_(\w+)', b)
        if not num or num.group(1) not in nat: return b
        sid = str(nat[num.group(1)])
        g = genus.get(sid, '').replace('-Pokémon', '').replace(' Pokémon', '').strip()
        if g and len(g) <= 16 and all(c in CM for c in g):
            b, k = re.subn(r'\.categoryName = _\("[^"]*"\)', f'.categoryName = _("{g}")', b, count=1); nk += k
        elif g: lang.append(g)
        kand = sorted(dex.get(sid, []))
        for _, t in kand:
            w = wrap_n(t, 222)
            if len(w) <= 4:
                neu = '.description = COMPOUND_STRING(\n' + '\n'.join('            "' + z + ('\\n' if i < len(w) - 1 else '') + '"' for i, z in enumerate(w)) + ')'
                b, k = re.subn(r'\.description = COMPOUND_STRING\((?:\s*"(?:[^"\\]|\\.)*")+\)', lambda _: neu, b, count=1); nd += k
                break
        return b
    s = re.sub(r'\n    \[SPECIES_\w+\]\s*=\s*\{.*?\n    \},', block, s, flags=re.S)
    open(p, 'w').write(s)
print('Pokédex: Kategorien', nk, 'Einträge', nd, 'zu lange Kategorien', len(lang), lang[:8])
