#!/bin/bash
# v2.3.17: baut die Test-ROM fuer kerbe_test.py nach /tmp/v2317t.gba (ELF /tmp/v2317t.elf) und stellt den Baum wieder her.
# In der Test-ROM schreibt CB1_Overworld jedes Bild die Arten des Teams nach gKerbeArten[6] (Kampf-RAM ist erst
# im Kampf gefuellt). gKerbeTest (vom Testskript per RAM gesetzt), ausgefuehrt, sobald der Spieler frei ist:
# 1 = POKEMON des Vaters auf Lv 27 mit EP knapp vor Lv 28 (dann heilen),
# 2 = wilder Kampf gegen KARPADOR Lv 5,
# 3 = POKEMON des Vaters in Box 1 legen (Platz 1), 4 = zurueck ins Team holen,
# 5 = Sprung nach Grauwasser an den Steg, 6 = KRABBY-Figur am Steg (Szene mit dem Geraet) einblenden.
set -e
cd "$(dirname "$0")/../../.."
cp src/overworld.c /tmp/overworld.c.bak
python3 - <<'P'
p='src/overworld.c'; s=open(p).read()
s=s.replace('''void CB1_Overworld(void)
{
''', '''#include "battle_setup.h"
#include "pokemon_storage_system.h"
#include "wild_encounter.h"
#include "event_object_movement.h"
#include "constants/map_event_ids.h"
bool32 IstVaterMon(struct Pokemon *mon);
void HealPlayerParty(void);
EWRAM_DATA u16 gKerbeArten[PARTY_SIZE] = {0};
EWRAM_DATA u8 gKerbeTest = 0;
static void KerbeTest(void)
{
    u32 i, t = gKerbeTest;
    gKerbeTest = 0;
    if (t == 2)
    {
        CreateWildMon(SPECIES_MAGIKARP, 5);
        BattleSetup_StartWildBattle();
        return;
    }
    if (t == 5)
    {
        SetWarpDestination(MAP_GROUP(MAP_GRAUWASSER), MAP_NUM(MAP_GRAUWASSER), WARP_ID_NONE, 13, 10);
        DoWarp();
        ResetInitialPlayerAvatarState();
        return;
    }
    if (t == 6)
    {
        FlagClear(FLAG_UNUSED_0x033);
        TrySpawnObjectEvent(LOCALID_GRAUWASSER_KRABBY, MAP_NUM(MAP_GRAUWASSER), MAP_GROUP(MAP_GRAUWASSER));
        return;
    }
    if (t == 4)
    {
        struct BoxPokemon *b = GetBoxedMonPtr(0, 0);
        if (GetBoxMonData(b, MON_DATA_SPECIES) != SPECIES_NONE && CalculatePlayerPartyCount() < PARTY_SIZE)
        {
            BoxMonToMon(b, &gParties[B_TRAINER_PLAYER][CalculatePlayerPartyCount()]);
            ZeroBoxMonAt(0, 0);
            CompactPartySlots();
        }
        return;
    }
    for (i = 0; i < PARTY_SIZE; i++)
    {
        struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][i];
        if (!IstVaterMon(mon))
            continue;
        if (t == 1)
        {
            u32 exp = gExperienceTables[gSpeciesInfo[GetMonData(mon, MON_DATA_SPECIES)].growthRate][28] - 1;
            SetMonData(mon, MON_DATA_EXP, &exp);
            CalculateMonStats(mon);
            HealPlayerParty();
        }
        else if (t == 3)
        {
            SetBoxMonAt(0, 0, &mon->box);
            ZeroMonData(mon);
            CompactPartySlots();
        }
        return;
    }
}
void CB1_Overworld(void)
{
    {
        u32 k;
        for (k = 0; k < PARTY_SIZE; k++)
            gKerbeArten[k] = GetMonData(&gParties[B_TRAINER_PLAYER][k], MON_DATA_SPECIES);
    }
    if (gKerbeTest != 0 && gMain.callback2 == CB2_Overworld && !ArePlayerFieldControlsLocked())
    {
        KerbeTest();
        return;
    }
''',1)
open(p,'w').write(s)
P
make -j2 > /tmp/buildt.log 2>&1 || { cp /tmp/overworld.c.bak src/overworld.c; tail -30 /tmp/buildt.log; exit 1; }
cp pokeemerald.gba /tmp/v2317t.gba; cp pokeemerald.elf /tmp/v2317t.elf
cp /tmp/overworld.c.bak src/overworld.c; touch src/overworld.c
echo TESTROM OK
