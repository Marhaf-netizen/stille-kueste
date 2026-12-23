#!/usr/bin/env python3
"""Aufräumen: restliche Kampftexte (src/battle_message.c) und Systemtexte (src/strings.c) auf Deutsch.
Übersetzungen stehen in kampftexte_de.json (Schlüssel = STRINGID_… oder Name der Textkonstante).
Dazu die Präfixe für Teams und Doppelkämpfe.
usage: tr_battle2.py ROOT
"""
import json, os, re, sys

root = sys.argv[1]
p = root + '/src/battle_message.c'
s = open(p, encoding='utf-8').read()
de = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/kampftexte_de.json', encoding='utf-8'))
de.update({
    'STRINGID_S': '',
    'sText_Your1': 'Deine Seite', 'sText_Opposing1': 'Die gegnerische Seite',
    'sText_Your2': 'deiner Seite', 'sText_Opposing2': 'der gegnerischen Seite',
    'sText_FoePkmnPrefix2': 'Gegn.', 'sText_FoePkmnPrefix3': 'gegn.', 'sText_FoePkmnPrefix4': 'Gegn.',
    'sText_AllyPkmnPrefix': 'Partner', 'sText_AllyPkmnPrefix2': 'Partner', 'sText_AllyPkmnPrefix3': 'Partner',
})


def esc(t):
    return t.replace('"', '\\"')


n = 0
for k, t in de.items():
    if k.startswith('STRINGID_'):
        pat = re.compile(r'(\[' + k + r'\]\s*=\s*COMPOUND_STRING\(")((?:[^"\\]|\\.)*)("\))')
    else:
        pat = re.compile(r'((?:static )?const u8 ' + k + r'\[\]\s*=\s*_\(")((?:[^"\\]|\\.)*)("\))')
    s, c = pat.subn(lambda m: m.group(1) + esc(t) + m.group(3), s, count=1)
    if c:
        n += 1
    else:
        print('nicht gefunden:', k)
open(p, 'w', encoding='utf-8').write(s)
print(n, 'Kampftexte ersetzt')

# Systemtexte (src/strings.c), Übersetzungen in systemtexte_de.json
p = root + '/src/strings.c'
s = open(p, encoding='utf-8').read()
de = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/systemtexte_de.json', encoding='utf-8'))
n = 0
for k, t in de.items():
    pat = re.compile(r'((?:static )?const u8 ' + k + r'\[\]\s*=\s*_\(")((?:[^"\\]|\\.)*)("\))')
    s, c = pat.subn(lambda m: m.group(1) + esc(t) + m.group(3), s, count=1)
    n += c
    if not c:
        print('nicht gefunden:', k)
open(p, 'w', encoding='utf-8').write(s)
print(n, 'Systemtexte ersetzt')
