#!/bin/bash
# v2.5.13.9: baut die Test-ROM fuer salzgrotte_umbau_test.py nach /tmp/v25139t.gba (+ .elf) und stellt den Baum
# wieder her. In der Test-ROM lehrt der Blick auf die Wandkarte im Center das erste POKeMON ZERTRUEMMERER und
# STAERKE (Attacke 3 und 4) und KLIPP leiht sein LAPRAS (bei vollem Team ersetzt es das letzte POKeMON).
# Orden setzt die Test-ROM nicht.
set -e
cd "$(dirname "$0")/../../.."
cp src/leih_lapras.c /tmp/ll.c.bak; cp data/specials.inc /tmp/specials.bak; cp data/event_scripts.s /tmp/evs.bak
zurueck() { cp /tmp/ll.c.bak src/leih_lapras.c; cp /tmp/specials.bak data/specials.inc; cp /tmp/evs.bak data/event_scripts.s
            touch src/leih_lapras.c data/specials.inc data/event_scripts.s; }
cat >> src/leih_lapras.c <<'C'

#include "constants/moves.h"
void Test_Salzgrotte(void)
{
    SetMonMoveSlot(&gPlayerParty[0], MOVE_ROCK_SMASH, 2);
    SetMonMoveSlot(&gPlayerParty[0], MOVE_STRENGTH, 3);
    if (!LeihLapras_ImTeam())
    {
        if (CalculatePlayerPartyCount() == PARTY_SIZE)
        {
            ZeroMonData(&gPlayerParty[PARTY_SIZE - 1]);
            CalculatePlayerPartyCount();
        }
        LeihLapras_Geben();
    }
}
C
echo '	def_special Test_Salzgrotte' >> data/specials.inc
python3 -c "
p='data/event_scripts.s'; s=open(p).read()
s=s.replace('EventScript_RegionMap::\n\tlockall\n','EventScript_RegionMap::\n\tlockall\n\tspecial Test_Salzgrotte\n',1); open(p,'w').write(s)"
grep -q "special Test_Salzgrotte" data/event_scripts.s
make -j4 > /tmp/buildt.log 2>&1 || { zurueck; tail /tmp/buildt.log; exit 1; }
cp pokeemerald.gba /tmp/v25139t.gba; cp pokeemerald.elf /tmp/v25139t.elf
zurueck
echo TESTROM OK
