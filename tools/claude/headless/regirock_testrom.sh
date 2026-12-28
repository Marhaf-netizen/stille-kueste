#!/bin/bash
# v2.5.2: baut die Test-ROM fuer regirock_test.py nach /tmp/v252t.gba (+ .elf) und stellt den Baum wieder her.
# In der Test-ROM ruft das Lesen der linken Tafel in der DUENENRUINE special Test_Ruine auf (gRuineTest per RAM):
#   1 = das erste POKeMON lernt ZERTRUEMMERER (Attacke 1), 2 = ein LITHOMITH Lv 34 mit ZERTRUEMMERER
#   kommt ins Team und wird an die erste Stelle getauscht (GESTEIN voran), 3 = erstes und letztes POKeMON tauschen,
#   4 = letztes POKeMON (das LITHOMITH) wieder aus dem Team.
#   Die Raetsel-Logik bleibt echt.
set -e
cd "$(dirname "$0")/../../.."
cp src/braille_puzzles.c /tmp/bp.c.bak; cp data/specials.inc /tmp/specials.bak; cp data/maps/DesertRuins/scripts.inc /tmp/dr.bak
zurueck() { cp /tmp/bp.c.bak src/braille_puzzles.c; cp /tmp/specials.bak data/specials.inc; cp /tmp/dr.bak data/maps/DesertRuins/scripts.inc
            touch src/braille_puzzles.c data/specials.inc data/maps/DesertRuins/scripts.inc; }
cat >> src/braille_puzzles.c <<'C'

#include "constants/moves.h"
EWRAM_DATA u8 gRuineTest = 0;
void Test_Ruine(void)
{
    struct Pokemon *p = gParties[B_TRAINER_PLAYER];
    if (gRuineTest == 1)
        SetMonMoveSlot(&p[0], MOVE_ROCK_SMASH, 0);
    else if (gRuineTest == 2)
    {
        u8 n;
        struct Pokemon tmp;
        CalculatePlayerPartyCount();
        n = gPartiesCount[B_TRAINER_PLAYER];
        if (n >= PARTY_SIZE) n = PARTY_SIZE - 1;
        CreateMon(&p[n], SPECIES_DWEBBLE, 34, 12345, OTID_STRUCT_PLAYER_ID);
        SetMonMoveSlot(&p[n], MOVE_ROCK_SMASH, 0);
        tmp = p[0]; p[0] = p[n]; p[n] = tmp;
        CalculatePlayerPartyCount();
    }
    else if (gRuineTest == 3)
    {
        struct Pokemon tmp;
        u8 n;
        CalculatePlayerPartyCount();
        n = gPartiesCount[B_TRAINER_PLAYER] - 1;
        tmp = p[0]; p[0] = p[n]; p[n] = tmp;
    }
    else if (gRuineTest == 4)
    {
        CalculatePlayerPartyCount();
        ZeroMonData(&p[gPartiesCount[B_TRAINER_PLAYER] - 1]);
        CalculatePlayerPartyCount();
    }
    gRuineTest = 0;
}
C
echo '	def_special Test_Ruine' >> data/specials.inc
python3 -c "
p='data/maps/DesertRuins/scripts.inc'; s=open(p).read()
s=s.replace('DesertRuins_EventScript_Tafel1::\n\tlockall\n','DesertRuins_EventScript_Tafel1::\n\tlockall\n\tspecial Test_Ruine\n',1); open(p,'w').write(s)"
grep -q "special Test_Ruine" data/maps/DesertRuins/scripts.inc
make -j2 > /tmp/buildt.log 2>&1 || { zurueck; tail /tmp/buildt.log; exit 1; }
cp pokeemerald.gba /tmp/v252t.gba; cp pokeemerald.elf /tmp/v252t.elf
zurueck
make -j2 > /tmp/buildz.log 2>&1
echo TESTROM OK
