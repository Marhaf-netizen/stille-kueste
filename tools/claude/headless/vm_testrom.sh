#!/bin/bash
# v2.3.12: baut die Test-ROM fuer vm_test.py nach /tmp/v2312t.gba (+ .elf) und stellt den Baum wieder her.
# In der Test-ROM lehrt der Blick auf die Wandkarte im Center das erste Pokemon vier Feldattacken:
#   VAR_TEMP_F = 0: ZERSCHNEIDER, ZERTRUEMMERER, STAERKE, BLITZ
#   VAR_TEMP_F = 1: ZERSCHNEIDER, ZERTRUEMMERER, STAERKE, FLIEGEN
# Orden setzt die Test-ROM nicht (die Orden-Pruefung soll echt bleiben).
set -e
cd "$(dirname "$0")/../../.."
cp src/field_region_map.c /tmp/frm.c.bak; cp data/specials.inc /tmp/specials.bak; cp data/event_scripts.s /tmp/evs.bak
zurueck() { cp /tmp/frm.c.bak src/field_region_map.c; cp /tmp/specials.bak data/specials.inc; cp /tmp/evs.bak data/event_scripts.s
            touch src/field_region_map.c data/specials.inc data/event_scripts.s; }
cat >> src/field_region_map.c <<'C'

#include "pokemon.h"
#include "constants/moves.h"
void Test_VM(void)
{
    SetMonMoveSlot(&gPlayerParty[0], MOVE_CUT, 0);
    SetMonMoveSlot(&gPlayerParty[0], MOVE_ROCK_SMASH, 1);
    SetMonMoveSlot(&gPlayerParty[0], MOVE_STRENGTH, 2);
    SetMonMoveSlot(&gPlayerParty[0], VarGet(VAR_TEMP_F) ? MOVE_FLY : MOVE_FLASH, 3);
}
C
echo '	def_special Test_VM' >> data/specials.inc
python3 -c "
p='data/event_scripts.s'; s=open(p).read()
s=s.replace('EventScript_RegionMap::\n\tlockall\n','EventScript_RegionMap::\n\tlockall\n\tspecial Test_VM\n',1); open(p,'w').write(s)"
grep -q "special Test_VM" data/event_scripts.s
make -j2 > /tmp/buildt.log 2>&1 || { zurueck; tail /tmp/buildt.log; exit 1; }
cp pokeemerald.gba /tmp/v2312t.gba; cp pokeemerald.elf /tmp/v2312t.elf
zurueck
echo TESTROM OK
