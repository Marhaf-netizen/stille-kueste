#!/bin/bash
# v2.3.11: baut die Test-ROM fuer regionskarte_test.py nach /tmp/v2311t.gba und stellt den Baum wieder her.
# In der Test-ROM gibt der Blick auf die Wandkarte im Center den Orden 6 und dem ersten Pokemon
# die Attacke FLIEGEN (die VM selbst kommt erst mit v2.3.12). Seit v2.3.12 braucht FLIEGEN Orden 4, darum
# setzt die Test-ROM auch FLAG_BADGE04_GET.
set -e
cd "$(dirname "$0")/../../.."
cp src/field_region_map.c /tmp/frm.c.bak; cp data/specials.inc /tmp/specials.bak; cp data/event_scripts.s /tmp/evs.bak
cat >> src/field_region_map.c <<'C'

#include "pokemon.h"
#include "constants/moves.h"
void Test_Fliegen(void)
{
    FlagSet(FLAG_BADGE04_GET);
    FlagSet(FLAG_BADGE06_GET);
    SetMonMoveSlot(&gPlayerParty[0], MOVE_FLY, 3);
}
C
echo '	def_special Test_Fliegen' >> data/specials.inc
python3 -c "
p='data/event_scripts.s'; s=open(p).read()
s=s.replace('EventScript_RegionMap::\n\tlockall\n','EventScript_RegionMap::\n\tlockall\n\tspecial Test_Fliegen\n',1); open(p,'w').write(s)"
grep -q "special Test_Fliegen" data/event_scripts.s
make -j2 > /tmp/buildt.log 2>&1 || { cp /tmp/frm.c.bak src/field_region_map.c; cp /tmp/specials.bak data/specials.inc; cp /tmp/evs.bak data/event_scripts.s; tail /tmp/buildt.log; exit 1; }
cp pokeemerald.gba /tmp/v2311t.gba; cp pokeemerald.elf /tmp/v2311t.elf
cp /tmp/frm.c.bak src/field_region_map.c; cp /tmp/specials.bak data/specials.inc; cp /tmp/evs.bak data/event_scripts.s
touch src/field_region_map.c data/specials.inc data/event_scripts.s
echo TESTROM OK
