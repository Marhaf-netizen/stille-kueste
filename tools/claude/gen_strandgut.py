#!/usr/bin/env python3
"""Die Stille Kueste (v2.3.6): Pool der Strandgut-Pokemon fuer die Pflegestation im Funkraum.

Aufruf: python3 tools/claude/gen_strandgut.py ROOT [--json OUT.json]

Liest gSpeciesInfo aus dem vorverarbeiteten src/pokemon.c (arm-none-eabi-cpp mit denselben
Schaltern wie der Build, also gelten P_FAMILY_*- und Generationsschalter) und schreibt
src/data/strandgut_pool.h: alle Grundformen (Arten, die sich aus keiner anderen Art entwickeln)
ohne legendaere, mythische, Ultrabestien, Paradox-Pokemon und ohne Sonderformen (Mega,
Gigadynamax, Proto, Ultra, Totem, Tera, Regionalformen und jede andere Form, die nicht die
erste ihrer Formtabelle ist). Die Entwicklung zum Spenden-Level macht src/strandgut.c zur
Laufzeit aus den Artdaten.
Mit --json schreibt das Skript zusaetzlich Pool und Entwicklungen fuer headless/strandgut_test.py.
Nach Aenderungen an den Artdaten oder Schaltern neu laufen lassen.
"""
import json, os, re, subprocess, sys

AUSSCHLUSS = ['isRestrictedLegendary', 'isSubLegendary', 'isMythical', 'isUltraBeast', 'isParadox',
              'isTotem', 'isMegaEvolution', 'isPrimalReversion', 'isUltraBurst', 'isGigantamax',
              'isTeraForm', 'isAlolanForm', 'isGalarianForm', 'isHisuianForm', 'isPaldeanForm']


def vorverarbeiten(root):
    cmd = ['arm-none-eabi-cpp', '-iquote', 'include', '-Wno-trigraphs', '-DMODERN=1', '-DTESTING=0',
           '-DEMERALD', '-std=gnu17', 'src/pokemon.c']
    return subprocess.run(cmd, cwd=root, capture_output=True, text=True, check=True).stdout


def eintraege(s, i):
    """Die Eintraege {...} der obersten Ebene im Feld, dessen '{' bei s[i] steht."""
    tiefe, out, anf = 0, [], None
    while True:
        c = s[i]
        if c == '{':
            tiefe += 1
            if tiefe == 2:
                anf = i
        elif c == '}':
            if tiefe == 2:
                out.append(s[anf:i + 1])
            tiefe -= 1
            if tiefe == 0:
                return out
        i += 1


def bloecke(s, i):
    """Eintraege [SPECIES_X] = {...} des Felds, dessen '{' bei s[i] steht (Strings werden uebersprungen)."""
    tiefe, n = 0, len(s)
    while i < n:
        c = s[i]
        if c == '"':
            i += 1
            while s[i] != '"':
                i += 2 if s[i] == '\\' else 1
        elif c == '{':
            tiefe += 1
            if tiefe == 2:
                anf = i
        elif c == '}':
            if tiefe == 2:
                m = re.search(r'\[(SPECIES_\w+)\]\s*=\s*$', s[max(0, anf - 80):anf])
                if m:
                    yield m.group(1), s[anf:i + 1]
            tiefe -= 1
            if tiefe == 0:
                return
        i += 1


def lesen(text):
    text = '\n'.join(l for l in text.splitlines() if not l.startswith('#'))
    formen = {}
    for m in re.finditer(r'static const u16 (s\w+FormSpeciesIdTable)\[\] = \{(.*?)\};', text, re.S):
        formen[m.group(1)] = re.findall(r'SPECIES_\w+', m.group(2))
    start = text.index('{', text.index('const struct SpeciesInfo gSpeciesInfo[] ='))
    arten = {}
    for name, body in bloecke(text, start):
        a = {'flags': [f for f in AUSSCHLUSS if re.search(r'\.%s\s*=\s*(1|TRUE)\b' % f, body)]}
        d = re.search(r'\.natDexNum\s*=\s*(\w+)', body)
        a['dex'] = d.group(1) if d else None
        n = re.search(r'\.speciesName\s*=\s*_\("([^"]*)"\)', body)
        a['name'] = n.group(1) if n else ''
        f = re.search(r'\.formSpeciesIdTable\s*=\s*(s\w+)', body)
        a['formen'] = formen.get(f.group(1), []) if f else []
        a['evos'] = []
        e = re.search(r'\.evolutions\s*=\s*\(const struct Evolution\[\]\)\s*\{', body)
        if e:
            for eintrag in eintraege(body, e.end() - 1):
                em = re.match(r'\{\s*(EVO_\w+), ([^,]+), (SPECIES_\w+)', eintrag)
                if not em:
                    continue
                bed = re.findall(r'\{(IF_\w+)', eintrag)
                a['evos'].append({'methode': em.group(1), 'param': em.group(2).strip(),
                                  'ziel': em.group(3), 'bedingungen': bed})
        arten[name] = a
    return arten


def pool(arten):
    entwickelt = set()
    for a in arten.values():
        for e in a['evos']:
            if e['methode'] != 'EVO_NONE':
                entwickelt.add(e['ziel'])
                # alle Formen des Ziels zaehlen mit (Puponcho -> VIVILLON_ICY_SNOW, Form 0 ist MEADOW)
                entwickelt.update(arten.get(e['ziel'], {}).get('formen', []))
    # eigene Sonderformen ohne Formtabelle (KADABRA_HUT) zaehlen wie ihre entwickelte Nummer
    entw_dex = {arten[z]['dex'] for z in entwickelt if z in arten}
    p = []
    for name, a in arten.items():
        if name in ('SPECIES_NONE', 'SPECIES_EGG') or not a['dex'] or a['dex'] == 'NATIONAL_DEX_NONE':
            continue
        if a['flags'] or name in entwickelt or a['dex'] in entw_dex:
            continue
        if a['formen'] and a['formen'][0] != name:
            continue
        p.append(name)
    return p


def main():
    root = sys.argv[1]
    arten = lesen(vorverarbeiten(root))
    # Pruefung, dass die Entwicklungen gelesen wurden (sonst waere jede Art eine Grundform)
    assert any(e['ziel'] == 'SPECIES_RATICATE' for e in arten['SPECIES_RATTATA']['evos']), 'Entwicklungen nicht gelesen'
    p = pool(arten)
    assert 'SPECIES_RATTATA' in p and 'SPECIES_RATICATE' not in p and 'SPECIES_MEWTWO' not in p
    zeilen = ['// Erzeugt von tools/claude/gen_strandgut.py, nicht von Hand aendern.',
              '// Pool der Strandgut-Pokemon (v2.3.6): %d Grundformen ohne Legendaere, Mythische,' % len(p),
              '// Ultrabestien, Paradox-Pokemon und Sonderformen.',
              'static const u16 sStrandgutPool[] =', '{']
    zeilen += ['    %s, // %s' % (n, arten[n]['name']) for n in p]
    zeilen += ['};', '']
    open(os.path.join(root, 'src/data/strandgut_pool.h'), 'w').write('\n'.join(zeilen))
    print('%d Arten im Pool' % len(p))
    if '--json' in sys.argv:
        out = sys.argv[sys.argv.index('--json') + 1]
        json.dump({'pool': p, 'arten': arten}, open(out, 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main()
