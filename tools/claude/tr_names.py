#!/usr/bin/env python3
"""v0.4: Pokémon-, Attacken-, Item- und Fähigkeitsnamen auf Deutsch.

Aufruf: tr_names.py REPO_ROOT POKEAPI_CSV_DIR
Die CSV-Dateien stammen aus github.com/PokeAPI/pokeapi (data/v2/csv):
pokemon_species_names, move_names, item_names, ability_names.
Zuordnung über den englischen Namen (Sprache 9) -> Deutsch (Sprache 6).
Eigene Kürzungen für Namen, die die Längengrenzen überschreiten, stehen in
OVERRIDES. Nicht gefundene Namen bleiben englisch und werden gelistet.
"""
import csv, re, sys, os

root, csvdir = sys.argv[1], sys.argv[2]
EN, DE = '9', '6'

def norm(s):
    s = s.replace('’', "'").replace('‘', "'").lower()
    s = s.replace('é', 'e')
    s = re.sub(r'[^a-z0-9♀♂]', '', s)
    return s

def load(name):
    en, de = {}, {}
    with open(os.path.join(csvdir, name + '.csv'), encoding='utf-8') as f:
        for row in csv.DictReader(f):
            k = list(row.values())[0]
            if row['local_language_id'] == EN: en[k] = row['name']
            elif row['local_language_id'] == DE: de[k] = row['name']
    m = {}
    for k, e in en.items():
        if k in de and de[k]:
            m.setdefault(norm(e), de[k])
    return m

# Kürzungen / Korrekturen (Schlüssel: normalisierter englischer Name)
OVERRIDES = {
    'species': {},
    'moves': {},
    'items': {
        'abilitypatch': 'Fähigkeitspflaster',
        'scrollofdarkness': 'Unlichtschriftrolle',
    },
    'abilities': {},
}

charmap = set()
with open(os.path.join(root, 'charmap.txt'), encoding='utf-8') as f:
    for line in f:
        m = re.match(r"^'(.)'\s*=", line)
        if m: charmap.add(m.group(1))

def ok_chars(s):
    return all(c in charmap or c == ' ' for c in s)

def fix(de):
    de = de.replace('’', "'").replace('\u2019', "'")
    de = de.replace('\u00a0', ' ').replace('–', '-')
    de = re.sub(r'^Tera-Stück \((.*)\)$', r'Tera-Stück \1', de)
    return de.replace('"', '')

report = {}
def process(kind, csvname, files, pattern, maxlen):
    table = load(csvname)
    table.update({k: v for k, v in OVERRIDES[kind].items()})
    done, missing, toolong, badchar = 0, [], [], []
    rx = re.compile(pattern)
    for path in files:
        s = open(path, encoding='utf-8').read()
        def rep(m):
            nonlocal done
            en = m.group(2)
            key = norm(en)
            if key not in table:
                if en not in ('-', '-------', '???', '') and not en.startswith('TM') and not en.startswith('HM'):
                    missing.append(en)
                return m.group(0)
            de = fix(table[key])
            if de == en:
                return m.group(0)
            if maxlen and len(de) > maxlen:
                toolong.append((en, de))
                return m.group(0)
            if not ok_chars(de):
                badchar.append((en, de))
                return m.group(0)
            done += 1
            return m.group(1) + de + m.group(3)
        s = rx.sub(rep, s)
        open(path, 'w', encoding='utf-8').write(s)
    report[kind] = (done, sorted(set(missing)), sorted(set(toolong)), sorted(set(badchar)))

sp_dir = os.path.join(root, 'src/data/pokemon/species_info')
sp_files = [os.path.join(sp_dir, f) for f in sorted(os.listdir(sp_dir)) if f.endswith('.h')]
process('species', 'pokemon_species_names', sp_files, r'(\.speciesName = _\(")([^"]*)("\))', 12)
process('moves', 'move_names', [os.path.join(root, 'src/data/moves_info.h')],
        r'(\.name = COMPOUND_STRING\(")([^"]*)("\))', 27)
process('abilities', 'ability_names', [os.path.join(root, 'src/data/abilities.h')],
        r'(\.name = _\(")([^"]*)("\))', 16)
process('items', 'item_names', [os.path.join(root, 'src/data/items.h')],
        r'(\.name = ITEM_NAME\(")([^"]*)("\))', 19)

for k, (done, miss, long_, bad) in report.items():
    print(f'== {k}: {done} übersetzt, {len(miss)} ohne Eintrag, {len(long_)} zu lang, {len(bad)} Zeichenfehler')
    if '-v' in sys.argv:
        for x in miss: print('  MISS', x)
        for a, b in long_: print('  LONG', a, '->', b, len(b))
        for a, b in bad: print('  BAD ', a, '->', b)
