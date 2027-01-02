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
#include "item.h"
#include "pokemon_storage_system.h"

#define LEIH_LAPRAS_OTID 30461

static const u8 sKlipp[] = _("KLIPP");

static bool32 LeihLapras_IstEsBox(struct BoxPokemon *mon)
{
    u8 name[PLAYER_NAME_LENGTH + 1];

    if (GetBoxMonData(mon, MON_DATA_SPECIES) != SPECIES_LAPRAS || GetBoxMonData(mon, MON_DATA_IS_EGG))
        return FALSE;
    if ((GetBoxMonData(mon, MON_DATA_OT_ID) & 0xFFFF) != LEIH_LAPRAS_OTID)
        return FALSE;
    GetBoxMonData(mon, MON_DATA_OT_NAME, name);
    return StringCompare(name, sKlipp) == 0;
}

bool32 LeihLapras_IstEs(struct Pokemon *mon)
{
    return LeihLapras_IstEsBox(&mon->box);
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

// v2.7: Nach dem fuenften Orden fragt KLIPP, ob das LAPRAS beim Spieler bleiben soll.
// Sucht das Leih-LAPRAS im Team und in den Boxen. *box/*pos: Fundort (box = TOTAL_BOXES_COUNT = Team).
static bool32 LeihLapras_Finde(u32 *box, u32 *pos)
{
    u32 i, j;

    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES) == SPECIES_NONE)
            break;
        if (LeihLapras_IstEs(&gParties[B_TRAINER_PLAYER][i]))
        {
            *box = TOTAL_BOXES_COUNT;
            *pos = i;
            return TRUE;
        }
    }
    for (i = 0; i < TOTAL_BOXES_COUNT; i++)
    {
        for (j = 0; j < IN_BOX_COUNT; j++)
        {
            if (LeihLapras_IstEsBox(GetBoxedMonPtr(i, j)))
            {
                *box = i;
                *pos = j;
                return TRUE;
            }
        }
    }
    return FALSE;
}

static struct BoxPokemon *LeihLapras_Ptr(u32 box, u32 pos)
{
    if (box == TOTAL_BOXES_COUNT)
        return &gParties[B_TRAINER_PLAYER][pos].box;
    return GetBoxedMonPtr(box, pos);
}

// special: VAR_RESULT = 0 nicht gefunden, 1 im Team, 2 in einer Box;
// VAR_0x8004 = TRUE, wenn es das einzige POKeMON im Team ist (dann kann es nicht zurueck).
void LeihLapras_Suchen(void)
{
    u32 box, pos;

    gSpecialVar_0x8004 = FALSE;
    if (!LeihLapras_Finde(&box, &pos))
    {
        gSpecialVar_Result = 0;
        return;
    }
    gSpecialVar_Result = (box == TOTAL_BOXES_COUNT) ? 1 : 2;
    if (box == TOTAL_BOXES_COUNT && CalculatePlayerPartyCount() <= 1)
        gSpecialVar_0x8004 = TRUE;
}

// special: Das LAPRAS bleibt beim Spieler und wird ein normales POKeMON: Originaltrainer ist jetzt der Spieler.
void LeihLapras_Behalten(void)
{
    u32 box, pos, otId, gender;
    struct BoxPokemon *mon;

    if (!LeihLapras_Finde(&box, &pos))
        return;
    mon = LeihLapras_Ptr(box, pos);
    otId = gSaveBlock2Ptr->playerTrainerId[0] | (gSaveBlock2Ptr->playerTrainerId[1] << 8)
         | (gSaveBlock2Ptr->playerTrainerId[2] << 16) | (gSaveBlock2Ptr->playerTrainerId[3] << 24);
    gender = gSaveBlock2Ptr->playerGender;
    SetBoxMonData(mon, MON_DATA_OT_NAME, gSaveBlock2Ptr->playerName);
    SetBoxMonOtIdSicher(mon, otId);      // v2.8: vorher MON_DATA_OT_ID direkt, das zerstoerte die Daten
    SetBoxMonData(mon, MON_DATA_OT_GENDER, &gender);
}

// v2.8: Spielstaende aus v2.7, in denen das behaltene LAPRAS durch den alten Fehler verschluesselt
// kaputt ist (unlesbare Attacken, Absturz beim Heilen): beim Laden reparieren. Betroffen sind nur
// POKeMON mit dem Spieler als Originaltrainer, deren Daten noch mit LEIH_LAPRAS_OTID verschluesselt sind.
static void LeihLapras_RepariereEins(struct BoxPokemon *mon, u32 otId)
{
    u32 gender = gSaveBlock2Ptr->playerGender;

    if (mon->otId != otId || !RepariereBoxMonOtId(mon, LEIH_LAPRAS_OTID))
        return;
    SetBoxMonData(mon, MON_DATA_OT_GENDER, &gender);
}

void LeihLapras_Reparieren(void)
{
    u32 i, j, otId;

    if (VarGet(VAR_LAPRAS_WAHL) != 1)
        return;
    otId = gSaveBlock2Ptr->playerTrainerId[0] | (gSaveBlock2Ptr->playerTrainerId[1] << 8)
         | (gSaveBlock2Ptr->playerTrainerId[2] << 16) | (gSaveBlock2Ptr->playerTrainerId[3] << 24);
    for (i = 0; i < PARTY_SIZE; i++)
        LeihLapras_RepariereEins(&gParties[B_TRAINER_PLAYER][i].box, otId);
    for (i = 0; i < TOTAL_BOXES_COUNT; i++)
        for (j = 0; j < IN_BOX_COUNT; j++)
            LeihLapras_RepariereEins(GetBoxedMonPtr(i, j), otId);
}

// special: Das LAPRAS schwimmt zu KLIPP zurueck. Ein getragenes Item kommt in den Beutel.
void LeihLapras_Zurueckgeben(void)
{
    u32 box, pos;
    u16 item;

    if (!LeihLapras_Finde(&box, &pos))
        return;
    item = GetBoxMonData(LeihLapras_Ptr(box, pos), MON_DATA_HELD_ITEM);
    if (item != ITEM_NONE)
        AddBagItem(item, 1);
    if (box == TOTAL_BOXES_COUNT)
    {
        ZeroMonData(&gParties[B_TRAINER_PLAYER][pos]);
        CompactPartySlots();
        CalculatePlayerPartyCount();
    }
    else
    {
        ZeroBoxMonAt(box, pos);
    }
}
