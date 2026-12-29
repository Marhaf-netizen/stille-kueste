// Die Stille Kueste (v2.4): KLIPPs Leih-LAPRAS.
// KLIPP leiht dem Spieler auf der Funkhoehe sein LAPRAS (Lv 20 seit v2.5.12.2, vorher 30; Originaltrainer KLIPP, feste
// Trainer-ID LEIH_LAPRAS_OTID). Bis zum fuenften Orden geht SURFER nur, wenn dieses LAPRAS im Team
// ist (field_move.c, HasBadgeForFieldMove); freilassen laesst es sich nicht (pokemon_storage_system.c).
#include "global.h"
#include "event_data.h"
#include "leih_lapras.h"
#include "pokemon.h"
#include "random.h"
#include "string_util.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/species.h"
#include "move.h"

#define LEIH_LAPRAS_OTID 30461

static const u8 sKlipp[] = _("KLIPP");

bool32 LeihLapras_IstEs(struct Pokemon *mon)
{
    u8 name[PLAYER_NAME_LENGTH + 1];

    if (GetMonData(mon, MON_DATA_SPECIES) != SPECIES_LAPRAS || GetMonData(mon, MON_DATA_IS_EGG))
        return FALSE;
    if ((GetMonData(mon, MON_DATA_OT_ID) & 0xFFFF) != LEIH_LAPRAS_OTID)
        return FALSE;
    GetMonData(mon, MON_DATA_OT_NAME, name);
    return StringCompare(name, sKlipp) == 0;
}

bool32 LeihLapras_ImTeam(void)
{
    u32 i;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES) == SPECIES_NONE)
            break;
        if (LeihLapras_IstEs(&gParties[B_TRAINER_PLAYER][i]))
            return TRUE;
    }
    return FALSE;
}

// special: VAR_RESULT = MON_GIVEN_TO_PARTY, MON_GIVEN_TO_PC oder MON_CANT_GIVE
void LeihLapras_Geben(void)
{
    struct Pokemon mon;
    u8 name[PLAYER_NAME_LENGTH + 1];
    u32 gender = MALE;
    u32 ball = ITEM_POKE_BALL;
    u16 moves[MAX_MON_MOVES] = {MOVE_SURF, MOVE_ICE_SHARD, MOVE_SING, MOVE_LIFE_DEW};
    u32 i;

    CreateMonWithIVs(&mon, SPECIES_LAPRAS, 20, Random32(), OTID_STRUCT_PRESET(LEIH_LAPRAS_OTID), USE_RANDOM_IVS);
    for (i = 0; i < MAX_MON_MOVES; i++)
    {
        u32 pp = GetMovePP(moves[i]);
        SetMonData(&mon, MON_DATA_MOVE1 + i, &moves[i]);
        SetMonData(&mon, MON_DATA_PP1 + i, &pp);
    }
    StringCopy(name, sKlipp);
    SetMonData(&mon, MON_DATA_OT_NAME, name);
    SetMonData(&mon, MON_DATA_OT_GENDER, &gender);
    SetMonData(&mon, MON_DATA_POKEBALL, &ball);
    gSpecialVar_Result = GiveScriptedMonToPlayer(&mon, PARTY_SIZE);
    gSpecialVar_0x8006 = SPECIES_LAPRAS;
}

// special: VAR_RESULT = TRUE, wenn das Leih-LAPRAS im Team ist
void LeihLapras_PruefeTeam(void)
{
    gSpecialVar_Result = LeihLapras_ImTeam();
}
