#!/bin/bash
# v2.5.13.7: baut die Test-ROM fuer schrift_alten_test.py nach /tmp/v25137t.gba (+ .elf) und stellt den Baum
# wieder her. special Test_Schrift haengt an der Wandkarte im Center und an der Quelle der NEBELGROTTE:
#   NEBELGROTTE: 1. Aufruf gibt den SCHRIFTLESER, 2. Aufruf lehrt das erste POKeMON STAERKE (Attacke 4)
#                und setzt Orden 3.
#   sonst:       1. Aufruf lehrt ZERTRUEMMERER/STAERKE (Attacke 3/4) und leiht LAPRAS, 2. Aufruf gibt den
#                SCHRIFTLESER.
set -e
cd "$(dirname "$0")/../../.."
cp src/leih_lapras.c /tmp/ll.c.bak; cp data/specials.inc /tmp/specials.bak; cp data/event_scripts.s /tmp/evs.bak
cp data/maps/Nebelgrotte/scripts.inc /tmp/nebel.bak
zurueck() { cp /tmp/ll.c.bak src/leih_lapras.c; cp /tmp/specials.bak data/specials.inc; cp /tmp/evs.bak data/event_scripts.s
            cp /tmp/nebel.bak data/maps/Nebelgrotte/scripts.inc
            touch src/leih_lapras.c data/specials.inc data/event_scripts.s data/maps/Nebelgrotte/scripts.inc; }
cat >> src/leih_lapras.c <<'C'

#include "constants/moves.h"
#include "constants/items.h"
#include "constants/maps.h"
#include "event_data.h"
#include "item.h"
static bool32 KannStaerke(void)
{
    u32 i;
    for (i = 0; i < MAX_MON_MOVES; i++)
        if (GetMonData(&gPlayerParty[0], MON_DATA_MOVE1 + i) == MOVE_STRENGTH) return TRUE;
    return FALSE;
}
void Test_Schrift(void)
{
    bool32 nebel = gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_NEBELGROTTE)
                && gSaveBlock1Ptr->location.mapNum == MAP_NUM(MAP_NEBELGROTTE);
    bool32 leser = CheckBagHasItem(ITEM_SCHRIFTLESER, 1);
    if (nebel ? !leser : KannStaerke())
    {
        AddBagItem(ITEM_SCHRIFTLESER, 1);
        return;
    }
    SetMonMoveSlot(&gPlayerParty[0], MOVE_STRENGTH, 3);
    if (nebel)
    {
        FlagSet(FLAG_BADGE03_GET);
        return;
    }
    SetMonMoveSlot(&gPlayerParty[0], MOVE_ROCK_SMASH, 2);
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
echo '	def_special Test_Schrift' >> data/specials.inc
python3 -c "
p='data/event_scripts.s'; s=open(p).read()
s=s.replace('EventScript_RegionMap::\n\tlockall\n','EventScript_RegionMap::\n\tlockall\n\tspecial Test_Schrift\n',1); open(p,'w').write(s)
p='data/maps/Nebelgrotte/scripts.inc'; s=open(p).read()
s=s.replace('Nebelgrotte_EventScript_Spring::\n\tlockall\n','Nebelgrotte_EventScript_Spring::\n\tlockall\n\tspecial Test_Schrift\n',1); open(p,'w').write(s)"
grep -q "special Test_Schrift" data/event_scripts.s
grep -q "special Test_Schrift" data/maps/Nebelgrotte/scripts.inc
make -j4 > /tmp/buildt.log 2>&1 || { zurueck; tail /tmp/buildt.log; exit 1; }
cp pokeemerald.gba /tmp/v25137t.gba; cp pokeemerald.elf /tmp/v25137t.elf
zurueck
echo TESTROM OK
