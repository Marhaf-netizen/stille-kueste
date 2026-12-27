// Die Stille Kueste (v2.4.1): Easter Egg "Das zurueckgelassene GLUMANDA".
// ULF, ein ehemaliges Mitglied der TIEFE, hat sein GLUMANDA am KLIPPENPFAD liegen lassen. Mit dem
// Ball aus seiner Kutte nimmt der Spieler es auf: GLUMANDA Lv 5 mit der versteckten Faehigkeit
// SOLARKRAFT und nur 1 KP; Originaltrainer bleibt ULF.
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "random.h"
#include "string_util.h"
#include "constants/items.h"
#include "constants/species.h"

#define ULF_OTID 13013

// special: VAR_RESULT = MON_GIVEN_TO_PARTY, MON_GIVEN_TO_PC oder MON_CANT_GIVE
void Glumanda_Geben(void)
{
    static const u8 sUlf[] = _("ULF");
    struct Pokemon mon;
    u8 name[PLAYER_NAME_LENGTH + 1];
    u32 gender = MALE;
    u32 ball = ITEM_POKE_BALL;
    u32 abilityNum = 2;     // versteckte Faehigkeit: SOLARKRAFT
    u32 kp = 1;

    CreateMonWithIVs(&mon, SPECIES_CHARMANDER, 5, Random32(), OTID_STRUCT_PRESET(ULF_OTID), USE_RANDOM_IVS);
    GiveMonInitialMoveset(&mon);
    SetMonData(&mon, MON_DATA_ABILITY_NUM, &abilityNum);
    StringCopy(name, sUlf);
    SetMonData(&mon, MON_DATA_OT_NAME, name);
    SetMonData(&mon, MON_DATA_OT_GENDER, &gender);
    SetMonData(&mon, MON_DATA_POKEBALL, &ball);
    CalculateMonStats(&mon);
    SetMonData(&mon, MON_DATA_HP, &kp);
    gSpecialVar_Result = GiveScriptedMonToPlayer(&mon, PARTY_SIZE);
    gSpecialVar_0x8006 = SPECIES_CHARMANDER;
}
