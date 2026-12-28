#!/usr/bin/env python3
"""Entwicklungs-Items: Wo gibt es sie im erreichbaren Spiel? (v2.5.4)

Aufruf: tools/claude/itemcheck.py ROOT [--md DATEI] [--alle]

Sucht ab der Startkarte (MAP_DEWFORD_TOWN_HOUSE2) alle erreichbaren Karten:
Warps, Kartenverbindungen und MAP_-Konstanten in Skripten, die von einer
erreichbaren Karte aus aufgerufen werden (goto, call, Labels). Dann meldet es
fuer jedes Entwicklungs-Item (alle ITEM_ aus den .evolutions der Arten) die
Fundorte: Baelle (Common_EventScript_FindItem), versteckte Items (hidden_item),
Skripte (giveitem, finditem, additem, setvar ... ITEM_) und Laeden (.2byte).
Dazu, welche schon erreichbaren POKeMON das Item brauchen.
Ohne --md wird die Tabelle nur ausgegeben; mit --md wird der Abschnitt
"## Entwicklungs-Items" in DATEI ersetzt oder angehaengt.
Items ohne Fundort brauchen einen Eintrag in GEPLANT (Paket und Ort).
Rueckgabewert 1, wenn ein Item weder Fundort noch Plan hat (mit --alle immer 0).
"""
import collections, glob, json, os, re, sys

START = 'MAP_DEWFORD_TOWN_HOUSE2'
# Kein Item im eigentlichen Sinn oder nicht als Fund gedacht
AUSGENOMMEN = {'ITEM_COUNT', 'ITEM_POKE_BALL', 'ITEM_GIMMIGHOUL_COIN', 'ITEM_LEADERS_CREST'}
# Geschenke ausserhalb der wilden Begegnungen (siehe POKEMON_VERFUEGBAR.md)
GESCHENKE = ['SPECIES_KRABBY', 'SPECIES_ABRA', 'SPECIES_BULBASAUR', 'SPECIES_TREECKO',
             'SPECIES_TURTWIG', 'SPECIES_CHIKORITA', 'SPECIES_ROWLET', 'SPECIES_CHARMANDER',
             'SPECIES_LAPRAS']
# Geplante Fundorte fuer Items, deren Ort noch nicht gebaut ist (v2.5.4, steht auch
# in der Roadmap von docs/SPIELBIBEL.md bzw. in docs/SPIELBIBEL_VOLL.md)
GEPLANT = {}
for _ort, _items in [
    ('v2.6 RUNGHOLT (Ruinen und Priel)', 'REAPER_CLOTH CRACKED_POT CHIPPED_POT PRISM_SCALE'),
    ('v2.8 KLOSTER STILLWASSER', 'SHINY_STONE OVAL_STONE SACHET WHIPPED_DREAM UNREMARKABLE_TEACUP MASTERPIECE_TEACUP'),
    ('v2.9.1 GLUTMOOR', 'MAGMARIZER PEAT_BLOCK BLACK_AUGURITE AUSPICIOUS_ARMOR MALICIOUS_ARMOR'),
    ('Akt 3 KRÄHENKAI', 'ELECTIRIZER DUBIOUS_DISC METAL_ALLOY'),
    ('Akt 3 KAP NORDFEUER', 'DAWN_STONE RAZOR_CLAW'),
    ('Akt 3 SCHNEEHEIDE', 'ICE_STONE'),
    ('Nachspiel: SAMMLER in WATTENHAVEN', 'SWEET_APPLE TART_APPLE SYRUPY_APPLE GALARICA_CUFF GALARICA_WREATH '
     'SCROLL_OF_DARKNESS SCROLL_OF_WATERS STRAWBERRY_SWEET LOVE_SWEET BERRY_SWEET CLOVER_SWEET '
     'FLOWER_SWEET STAR_SWEET RIBBON_SWEET'),
]:
    for _i in _items.split():
        GEPLANT['ITEM_' + _i] = _ort
LABEL_RE = re.compile(r'^([A-Za-z_]\w*):{1,2}', re.M)
ENDE_RE = re.compile(r'^\s*(end|return|goto|releaseall\s*$|step_end)\b', re.M)


def lade_karten(root):
    karten = {}
    for f in glob.glob(os.path.join(root, 'data/maps/*/map.json')):
        d = json.load(open(f, encoding='utf-8'))
        d['_dir'] = os.path.dirname(f)
        karten[d['id']] = d
    return karten


def lade_skripte(root):
    """Label -> (Text des Blocks, Name des naechsten Labels)."""
    bloecke = {}
    dateien = glob.glob(os.path.join(root, 'data/maps/*/scripts.inc')) + \
        glob.glob(os.path.join(root, 'data/scripts/*.inc'))
    for f in dateien:
        t = open(f, encoding='utf-8', errors='replace').read()
        ms = list(LABEL_RE.finditer(t))
        for i, m in enumerate(ms):
            ende = ms[i + 1].start() if i + 1 < len(ms) else len(t)
            nxt = ms[i + 1].group(1) if i + 1 < len(ms) else None
            bloecke.setdefault(m.group(1), (t[m.end():ende], nxt, f))
    return bloecke


def ohne_kommentar(z):
    z = re.sub(r'@.*', '', z)
    z = re.sub(r'//.*', '', z)
    return re.sub(r'"[^"]*"', '', z)


def skript_huelle(start, bloecke):
    """Alle von start aus erreichbaren Labels (inkl. Durchfallen)."""
    gesehen, stapel = set(), list(start)
    while stapel:
        lab = stapel.pop()
        if lab in gesehen or lab not in bloecke:
            continue
        gesehen.add(lab)
        text, nxt, _ = bloecke[lab]
        code = '\n'.join(ohne_kommentar(z) for z in text.split('\n'))
        for tok in re.findall(r'\b[A-Za-z_]\w*\b', code):
            if tok in bloecke and tok not in gesehen:
                stapel.append(tok)
        zeilen = [z.strip() for z in code.split('\n') if z.strip()]
        if nxt and zeilen and not re.match(r'(end|return|goto|step_end)\b', zeilen[-1]) \
                and not zeilen[-1].startswith('.'):
            stapel.append(nxt)
    return gesehen


def erreichbar(root):
    karten = lade_karten(root)
    bloecke = lade_skripte(root)
    besucht, stapel, vorg = set(), [START], {}
    skripte_je_karte = {}
    while stapel:
        m = stapel.pop()
        if m in besucht or m not in karten:
            continue
        besucht.add(m)
        d = karten[m]
        ziele = [w['dest_map'] for w in d.get('warp_events') or []]
        ziele += [c['map'] for c in d.get('connections') or []]
        name = os.path.basename(d['_dir'])
        start = [name + '_MapScripts']
        for ev in (d.get('object_events') or []) + (d.get('coord_events') or []) + \
                (d.get('bg_events') or []):
            if ev.get('script'):
                start.append(ev['script'])
        labs = skript_huelle(start, bloecke)
        skripte_je_karte[m] = labs
        for lab in labs:
            ziele += re.findall(r'\bMAP_[A-Z0-9_]+\b', ohne_kommentar(bloecke[lab][0]))
        for z in ziele:
            if z in karten and z not in besucht:
                vorg.setdefault(z, m)
                stapel.append(z)
    return karten, bloecke, besucht, skripte_je_karte


def fundorte(root):
    karten, bloecke, besucht, skr = erreichbar(root)
    funde = collections.defaultdict(list)
    for m in sorted(besucht):
        d = karten[m]
        name = d.get('name', m)
        for o in d.get('object_events') or []:
            it = o.get('trainer_sight_or_berry_tree_id', '')
            if o.get('script') == 'Common_EventScript_FindItem' and it.startswith('ITEM_'):
                funde[it].append((name, 'Ball', '(%d,%d)' % (o['x'], o['y'])))
        for b in d.get('bg_events') or []:
            if b.get('type') == 'hidden_item':
                funde[b['item']].append((name, 'versteckt', '(%d,%d)' % (b['x'], b['y'])))
        for lab in sorted(skr[m]):
            for z in bloecke[lab][0].split('\n'):
                z = ohne_kommentar(z)
                for it in re.findall(r'\bITEM_[A-Z0-9_]+\b', z):
                    if re.match(r'\s*\.2byte', z):
                        art = 'Laden'
                    elif re.match(r'\s*(giveitem|finditem|additem|setvar|giveitem_msg|bufferitemname)\b', z):
                        art = 'Skript'
                    else:
                        continue
                    e = (name, art, lab)
                    if e not in funde[it]:
                        funde[it].append(e)
    return karten, besucht, funde


def klammer_ende(t, i, auf='(', zu=')'):
    tiefe = 0
    for j in range(i, len(t)):
        if t[j] == auf:
            tiefe += 1
        elif t[j] == zu:
            tiefe -= 1
            if tiefe == 0:
                return j
    return len(t)


def evo_items(root):
    """ITEM -> Liste (Art, Ziel) aus den .evolutions; und Art -> Ziele."""
    braucht = collections.defaultdict(list)
    kinder = collections.defaultdict(set)
    for f in glob.glob(os.path.join(root, 'src/data/pokemon/species_info/*.h')):
        t = open(f, encoding='utf-8').read()
        arten = [(m.start(), m.group(1)) for m in re.finditer(r'\[(SPECIES_\w+)\]\s*=', t)]
        for m in re.finditer(r'\.evolutions\s*=\s*EVOLUTION\(', t):
            cur = None
            for pos, a in arten:
                if pos < m.start():
                    cur = a
            body = t[m.end() - 1:klammer_ende(t, m.end() - 1) + 1]
            i = 0
            while True:
                i = body.find('{', i)
                if i < 0:
                    break
                j = klammer_ende(body, i, '{', '}')
                eintrag = body[i:j + 1]
                i = j + 1
                ziel = re.findall(r'SPECIES_\w+', eintrag)
                if not ziel:
                    continue
                kinder[cur].add(ziel[0])
                for it in set(re.findall(r'ITEM_\w+', eintrag)):
                    braucht[it].append((cur, ziel[0]))
    return braucht, kinder


def verfuegbare_arten(root, besucht, kinder):
    d = json.load(open(os.path.join(root, 'src/data/wild_encounters.json')))
    arten = set(GESCHENKE)
    for g in d['wild_encounter_groups']:
        for e in g['encounters']:
            if e.get('map') not in besucht:
                continue
            for k, v in e.items():
                if isinstance(v, dict) and 'mons' in v:
                    arten.update(x['species'] for x in v['mons'])
    # alle Entwicklungen dazunehmen (Level oder Item: Item zaehlt, sobald vorhanden)
    stapel = list(arten)
    while stapel:
        a = stapel.pop()
        for k in kinder.get(a, ()):
            if k not in arten:
                arten.add(k)
                stapel.append(k)
    return arten


def item_namen(root):
    namen = {}
    t = open(os.path.join(root, 'src/data/items.h'), encoding='utf-8').read()
    for m in re.finditer(r'\[(ITEM_\w+)\]\s*=\s*\{.*?\.name\s*=\s*(?:ITEM_NAME|_)\("([^"]*)"\)', t, re.S):
        namen[m.group(1)] = m.group(2)
    return namen


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    root = sys.argv[1]
    md = sys.argv[sys.argv.index('--md') + 1] if '--md' in sys.argv else None
    karten, besucht, funde = fundorte(root)
    braucht, kinder = evo_items(root)
    arten = verfuegbare_arten(root, besucht, kinder)
    namen = item_namen(root)
    sp = lambda s: s.replace('SPECIES_', '').title()
    zeilen, fehlt, geplant = [], [], []
    for it in sorted(braucht, key=lambda i: namen.get(i, i)):
        if it in AUSGENOMMEN:
            continue
        orte = funde.get(it, [])
        im_spiel = sorted({sp(a) for a, z in braucht[it] if a in arten})
        ort_txt = '; '.join('%s (%s%s)' % (n, a, '' if a in ('Skript', 'Laden') else ' ' + p)
                            for n, a, p in orte)
        if not orte and it in GEPLANT:
            ort_txt = 'geplant: ' + GEPLANT[it]
            geplant.append(it)
        elif not orte:
            ort_txt = '**fehlt**'
            fehlt.append(it)
        zeilen.append('| %s | %s | %s | %s |' % (namen.get(it, it), it, ort_txt,
                                                  ', '.join(im_spiel) or '–'))
    kopf = ['## Entwicklungs-Items (erzeugt von `tools/claude/itemcheck.py`)', '',
            '%d Karten sind vom Spielstart aus erreichbar. Fundorte im erreichbaren Spiel; '
            '„schon im Spiel“ nennt die erreichbaren POKéMON (wild, Geschenk oder deren '
            'Entwicklung), die das Item brauchen. Nicht mitgezählt: %s.' % (
                len(besucht), ', '.join(sorted(namen.get(i, i) for i in AUSGENOMMEN if i in namen) )),
            '', '| Item | Konstante | Fundorte | schon im Spiel |', '| --- | --- | --- | --- |']
    text = '\n'.join(kopf + zeilen) + '\n'
    print(text)
    print('Erreichbare Karten: %d, Items mit Fundort: %d, nur geplant: %d, ohne Fundort und Plan: %d %s' % (
        len(besucht), len(zeilen) - len(fehlt) - len(geplant), len(geplant), len(fehlt), ' '.join(fehlt)))
    if md:
        alt = open(md, encoding='utf-8').read() if os.path.exists(md) else ''
        i = alt.find('## Entwicklungs-Items')
        if i >= 0:
            j = alt.find('\n## ', i + 5)
            alt = alt[:i] + text + (alt[j:] if j >= 0 else '')
        else:
            alt = alt.rstrip('\n') + '\n\n' + text
        open(md, 'w', encoding='utf-8').write(alt)
    sys.exit(1 if fehlt and '--alle' not in sys.argv else 0)


if __name__ == '__main__':
    main()
