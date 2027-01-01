# v2.5.15: Angel-Tabellen (fishing_mons) fuer alle eigenen Karten mit Wasser (Wunsch des Nutzers, 29.12.2026).
# Plaetze wie in Smaragd: 0-1 ANGEL (70/30), 2-4 PROFIANGEL (60/20/20), 5-9 SUPERANGEL (40/40/15/4/1).
# Level je Karte aus der Levelkurve (Basis b = ungefaehr das niedrigste wilde Level der Gegend).
# Regeln: kein wildes LANTURN/LAMPI (Story), kein KRABBY (Altstand-Regel Grauwasser). SUPERANGEL erst ab
# Orden 6 (Angelwettbewerb v3.1.2), deshalb dort mindestens Lv 30.
# Laeuft mehrfach ohne Schaden (ersetzt die fishing_mons dieser Karten).
# usage: gen_angeln.py ROOT
import sys, json
root = sys.argv[1]
p = root + '/src/data/wild_encounters.json'
d = json.load(open(p))
enc = d['wild_encounter_groups'][0]['encounters']

KUESTE = {  # Karte: (Basis-Level, PROFIANGEL-Plaetze 3 und 4)
    'MAP_GRAUWASSER':        (4,  'SHELLDER', 'FINNEON'),
    'MAP_GRAUWASSER_STRAND': (4,  'SHELLDER', 'FINNEON'),
    'MAP_KLIPPENPFAD':       (6,  'REMORAID', 'SHELLDER'),
    'MAP_ANKERBRUECK':       (8,  'REMORAID', 'FINNEON'),
    'MAP_DEICHWEG':          (10, 'SHELLDER', 'FINNEON'),
    'MAP_WINDHEIDE':         (22, 'REMORAID', 'SHELLDER'),
    'MAP_FUNKHOEHE':         (23, 'REMORAID', 'FINNEON'),
    'MAP_SEEWEG':            (24, 'REMORAID', 'FINNEON'),
    'MAP_WATTENHAVEN':       (25, 'SHELLDER', 'REMORAID'),
    'MAP_WANDERDUENEN':      (25, 'REMORAID', 'FINNEON'),
}
SUESS = {   # Teiche, Moorwasser, Hoehlenseen
    'MAP_FENNHUSEN':         12,
    'MAP_NEBELGROTTE':       8,
    'MAP_SALZGROTTE_B1F':    23,
}
def m(s, a, b): return {'min_level': a, 'max_level': b, 'species': 'SPECIES_' + s}
def kueste(b, g3, g4):
    s = max(b + 10, 30)
    return [m('MAGIKARP', b, b + 2), m('TENTACOOL', b, b + 2),
            m('HORSEA', b + 2, b + 5), m(g3, b + 2, b + 5), m(g4, b + 2, b + 5),
            m('GYARADOS', s, s + 5), m('WAILMER', s, s + 5), m('SHARPEDO', s, s + 5), m('DRATINI', s - 5, s), m('FEEBAS', s - 10, s - 5)]
def suess(b):
    s = max(b + 10, 30)
    return [m('MAGIKARP', b, b + 2), m('BARBOACH', b, b + 2),
            m('BARBOACH', b + 2, b + 5), m('GOLDEEN', b + 2, b + 5), m('MARILL', b + 2, b + 5),
            m('GYARADOS', s, s + 5), m('WHISCASH', s, s + 5), m('SEAKING', s, s + 5), m('DRATINI', s - 5, s), m('FEEBAS', s - 10, s - 5)]
TAB = {k: kueste(*v) for k, v in KUESTE.items()}
TAB.update({k: suess(v) for k, v in SUESS.items()})
for k, mons in TAB.items():
    assert not any(x['species'] in ('SPECIES_LANTURN', 'SPECIES_CHINCHOU', 'SPECIES_KRABBY') for x in mons)
    e = [e for e in enc if e.get('map') == k]
    if not e:
        lab = 'g' + ''.join(w.capitalize() for w in k[4:].split('_'))
        e = [{'map': k, 'base_label': lab}]; enc.append(e[0])
    e[0]['fishing_mons'] = {'encounter_rate': 30, 'mons': mons}
    print(k, e[0]['base_label'], mons[0]['min_level'])
open(p, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
