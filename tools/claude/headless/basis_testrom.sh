#!/bin/bash
# v2.3.9: baut die Test-ROM fuer basis_test.py (Kabelbuendel gibt DITTO + 3 KRABBY) nach /tmp/v239t.gba und stellt den Baum wieder her
set -e
cd "$(dirname "$0")/../../.."
cp src/basis.c /tmp/basis.c.bak; cp data/specials.inc /tmp/specials.bak; cp data/scripts/basis.inc /tmp/basisinc.bak
cat >> src/basis.c <<'C'

#include "random.h"
void Basis_TestTeam(void)
{
    struct Pokemon mon;
    u32 i;
    CreateMonWithIVs(&mon, SPECIES_DITTO, 30, Random32(), OTID_STRUCT_PLAYER_ID, USE_RANDOM_IVS);
    GiveMonInitialMoveset(&mon);
    GiveScriptedMonToPlayer(&mon, PARTY_SIZE);
    for (i = 0; i < 3; i++)
    {
        CreateMonWithIVs(&mon, SPECIES_KRABBY, 20, Random32(), OTID_STRUCT_PLAYER_ID, USE_RANDOM_IVS);
        GiveMonInitialMoveset(&mon);
        GiveScriptedMonToPlayer(&mon, PARTY_SIZE);
    }
}
C
echo '	def_special Basis_TestTeam' >> data/specials.inc
python3 -c "
p='data/scripts/basis.inc'; s=open(p).read()
s=s.replace('Basis_EventScript_Simulator::\n\tmsgbox','Basis_EventScript_Simulator::\n\tspecial Basis_TestTeam\n\tmsgbox'); open(p,'w').write(s)"
make -j2 > /tmp/buildt.log 2>&1 || { cp /tmp/basis.c.bak src/basis.c; cp /tmp/specials.bak data/specials.inc; cp /tmp/basisinc.bak data/scripts/basis.inc; tail /tmp/buildt.log; exit 1; }
cp pokeemerald.gba /tmp/v239t.gba; cp pokeemerald.elf /tmp/v239t.elf
cp /tmp/basis.c.bak src/basis.c; cp /tmp/specials.bak data/specials.inc; cp /tmp/basisinc.bak data/scripts/basis.inc
touch src/basis.c data/scripts/basis.inc data/specials.inc
echo TESTROM OK
