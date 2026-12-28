#!/usr/bin/env python3
"""Zeichen der TIEFE auf Kleidung und Trainerbildern (v2.5.3).

Aufruf: tiefe_kleidung.py ROOT   (einmalig; vorher die Originalbilder aus git holen)
Entfernt die Reste des Aqua-Logos und setzt das kleine T-Anker-Zeichen auf:
Trainerbilder Aqua Grunt M/F, Aqua Admin F (GRETE), Aqua Admin M, Aqua Leader Archie
(Kopftuch und Brust) und Oberweltfiguren AQUA_MEMBER_M/_F und ARCHIE.
"""
import sys
from PIL import Image

GROSS = ["X.X.X",
         "XXXXX",
         "..X..",
         "X.X.X",
         ".XXX."]
KLEIN = [".XXXX.",
         "..XX..",
         "X.XX.X",
         ".XXXX."]


def stempel(px, muster, x0, y0, farbe, erlaubt):
    for dy, zeile in enumerate(muster):
        for dx, c in enumerate(zeile):
            if c == 'X':
                alt = px[x0 + dx, y0 + dy]
                if alt not in erlaubt:
                    print('  Warnung: Pixel', x0 + dx, y0 + dy, 'hat Farbe', alt)
                px[x0 + dx, y0 + dy] = farbe


def ersetze(px, box, alt, neu):
    x0, y0, x1, y1 = box
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if px[x, y] in alt:
                px[x, y] = neu


def main():
    root = sys.argv[1]
    fp = root + '/graphics/trainers/front_pics/'
    ow = root + '/graphics/object_events/pics/people/team_aqua/'
    tuch = {5, 6, 7}

    # Trainerbilder
    for name, x, y in (('aqua_grunt_m', 29, 8), ('aqua_grunt_f', 31, 4), ('aqua_admin_f', 30, 1)):
        im = Image.open(fp + name + '.png'); px = im.load()
        print(name); stempel(px, GROSS, x, y, 9, tuch); im.save(fp + name + '.png')

    im = Image.open(fp + 'aqua_admin_m.png'); px = im.load(); print('aqua_admin_m')
    ersetze(px, (25, 3, 31, 8), {9, 14}, 5)
    stempel(px, GROSS, 26, 4, 14, {5, 6})
    im.save(fp + 'aqua_admin_m.png')

    im = Image.open(fp + 'aqua_leader_archie.png'); px = im.load(); print('aqua_leader_archie')
    ersetze(px, (29, 3, 36, 6), {9, 14}, 12)
    stempel(px, GROSS, 30, 2, 14, {12, 13, 10})
    ersetze(px, (35, 29, 40, 32), {9, 14, 6}, 8)
    stempel(px, GROSS, 35, 28, 9, {8})
    im.save(fp + 'aqua_leader_archie.png')

    # Oberwelt: Bild 0 vorn, 3 und 4 vorn im Gehen (eine Zeile tiefer)
    for name, farbe, rest, grund in (('aqua_member_m', 11, {12, 11}, 13),
                                     ('aqua_member_f', 11, {12, 11}, 13)):
        im = Image.open(ow + name + '.png'); px = im.load(); print(name)
        for f, r0 in ((0, 14), (3, 15), (4, 15)):
            ersetze(px, (f * 16 + 5, r0 + 2, f * 16 + 10, r0 + 3), rest, grund)
            stempel(px, KLEIN, f * 16 + 5, r0, farbe, {12, 13, 11})
        im.save(ow + name + '.png')

    im = Image.open(ow + 'archie.png'); px = im.load(); print('archie')
    for f, r0 in ((0, 14), (3, 15), (4, 15), (2, 14), (7, 15), (8, 15)):
        ersetze(px, (f * 16 + 2, r0, f * 16 + 13, r0 + 1), {14}, 8)
        ersetze(px, (f * 16 + 2, r0 + 2, f * 16 + 13, r0 + 3), {14}, 9)
    for f, r0 in ((0, 14), (3, 15), (4, 15)):
        stempel(px, KLEIN, f * 16 + 5, r0, 14, {8, 9})
    im.save(ow + 'archie.png')


if __name__ == '__main__':
    main()
