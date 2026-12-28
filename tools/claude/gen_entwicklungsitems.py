#!/usr/bin/env python3
"""v2.5.4: Entwicklungs-Items auf den fertigen Karten verteilen.

Aufruf: tools/claude/gen_entwicklungsitems.py ROOT

Setzt Baelle (Common_EventScript_FindItem) und versteckte Items in die
map.json-Dateien und die Steine in den Laden von WATTENHAVEN
(MossdeepCity_Mart). Darf wiederholt laufen: Eintraege mit demselben Flag
werden ersetzt, Laden-Eintraege nur einmal eingefuegt.
Fundorte pruefen: tools/claude/itemcheck.py ROOT
"""
import json, os, re, sys

# (Karte, Art, x, y, Item, Flag)
FUNDE = [
    ('Nebelgrotte',         'ball', 3, 40, 'ITEM_MOON_STONE',     'FLAG_UNUSED_0x28B'),
    ('Salzhoeft_Lagerhaus', 'ball', 8, 12, 'ITEM_METAL_COAT',     'FLAG_UNUSED_0x28C'),
    ('Salzhoeft_Lagerhaus', 'hid',  4, 2,  'ITEM_UPGRADE',        'FLAG_UNUSED_0x28D'),
    ('Wattenhaven',         'hid',  3, 20, 'ITEM_DRAGON_SCALE',   'FLAG_UNUSED_0x28E'),
    ('Wattenhaven',         'hid',  7, 10, 'ITEM_DEEP_SEA_TOOTH', 'FLAG_UNUSED_0x28F'),
    ('Wattenhaven',         'hid', 14, 22, 'ITEM_DEEP_SEA_SCALE', 'FLAG_UNUSED_0x290'),
    ('Seeweg',              'ball', 17, 49, 'ITEM_PROTECTOR',     'FLAG_UNUSED_0x291'),
    ('Seeweg',              'hid', 13, 54, 'ITEM_KINGS_ROCK',     'FLAG_UNUSED_0x292'),
    ('Wanderduenen',        'ball', 18, 29, 'ITEM_SUN_STONE',     'FLAG_UNUSED_0x293'),
    ('Wanderduenen',        'hid', 36, 26, 'ITEM_RAZOR_FANG',     'FLAG_UNUSED_0x294'),
    ('DesertRuins',         'hid',  4, 28, 'ITEM_DUSK_STONE',     'FLAG_UNUSED_0x295'),
]

LADEN = ('MossdeepCity_Mart', ['ITEM_FIRE_STONE', 'ITEM_WATER_STONE', 'ITEM_LEAF_STONE',
                               'ITEM_THUNDER_STONE', 'ITEM_MOON_STONE', 'ITEM_SUN_STONE',
                               'ITEM_DUSK_STONE'])


def main(root):
    karten = {}
    for karte, art, x, y, item, flag in FUNDE:
        p = os.path.join(root, 'data/maps', karte, 'map.json')
        d = karten.setdefault(p, json.load(open(p, encoding='utf-8')))
        d['object_events'] = [o for o in d['object_events'] if o.get('flag') != flag]
        d['bg_events'] = [b for b in d['bg_events'] if b.get('flag') != flag]
        if art == 'ball':
            d['object_events'].append({
                'graphics_id': 'OBJ_EVENT_GFX_ITEM_BALL', 'x': x, 'y': y, 'elevation': 3,
                'movement_type': 'MOVEMENT_TYPE_LOOK_AROUND',
                'movement_range_x': 0, 'movement_range_y': 0,
                'trainer_type': 'TRAINER_TYPE_NONE',
                'trainer_sight_or_berry_tree_id': item,
                'script': 'Common_EventScript_FindItem', 'flag': flag})
        else:
            d['bg_events'].append({'type': 'hidden_item', 'x': x, 'y': y, 'elevation': 3,
                                   'item': item, 'flag': flag})
    for p, d in karten.items():
        with open(p, 'w', encoding='utf-8') as f:
            json.dump(d, f, indent=2, ensure_ascii=False)
            f.write('\n')
    p = os.path.join(root, 'data/maps', LADEN[0], 'scripts.inc')
    t = open(p, encoding='utf-8').read()
    neu = ''.join('\t.2byte %s\n' % i for i in LADEN[1] if not re.search(r'\.2byte %s\b' % i, t))
    if neu:
        t = re.sub(r'(\tpokemartlistend)', neu.replace('\\', '\\\\') + r'\1', t, count=1)
        open(p, 'w', encoding='utf-8').write(t)
    print('%d Funde, Laden: %s' % (len(FUNDE), 'ergänzt' if neu else 'schon vollständig'))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
