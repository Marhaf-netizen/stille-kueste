// Die Stille Kueste (v2.3.7): Vermisstenauftraege.
// Zettel vom VERMISSTENBRETT im FUNKRAUM liegen als eigene Items in der Tasche VERMISST (die
// fruehere Beeren-Tasche, POCKET_VERMISST). Je Auftrag eine Variable (VAR_AUFTRAG_*):
// 0 unbekannt, 1 Zettel genommen, 2 gefunden, 3 Lohn abgeholt. Die Figuren der Auftraege
// (vermisste Personen und Pokemon, Familien) blendet special Vermisst_Figuren ueber
// FLAG_VERMISST_* ein und aus; jede beteiligte Karte ruft es in ON_TRANSITION auf.
#include "global.h"
#include "event_data.h"
#include "item.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "random.h"
#include "string_util.h"
#include "constants/flags.h"
#include "constants/items.h"
#include "constants/pokemon.h"
#include "constants/species.h"
#include "constants/vars.h"

#define STORY VAR_UNUSED_0x404E

// Texte der Zettel stehen in data/maps/Funkraum/scripts.inc (dieselben wie am Brett)
extern const u8 Funkraum_Text_GrauWingull[];
extern const u8 Funkraum_Text_AnkerKai[];
extern const u8 Funkraum_Text_AnkerAbra[];
extern const u8 Funkraum_Text_FennUbbo[];
extern const u8 Funkraum_Text_SalzJork[];
extern const u8 Funkraum_Text_FunkWiebke[];
extern const u8 Trittbrett_Text_CodeZettel[];
extern const u8 Funkraum_Text_FennJelle[];
extern const u8 Funkraum_Text_FennFlocke[];
extern const u8 Funkraum_Text_FennBruno[];
extern const u8 Funkraum_Text_FunkBenno[];
extern const u8 Glumanda_Text_Zettel[];   // v2.4.1, data/scripts/glumanda.inc
extern const u8 Funkraum_Text_AnkerSchwalbini[];   // v2.5.20
void Trittbrett_Figuren(void);

const u8 *Vermisst_ZettelText(u32 itemId)
{
    switch (itemId)
    {
    case ITEM_ZETTEL_PIEPS:  return Funkraum_Text_GrauWingull;
    case ITEM_ZETTEL_KAI:    return Funkraum_Text_AnkerKai;
    case ITEM_ZETTEL_ABRA:   return Funkraum_Text_AnkerAbra;
    case ITEM_ZETTEL_UBBO:   return Funkraum_Text_FennUbbo;
    case ITEM_ZETTEL_JORK:   return Funkraum_Text_SalzJork;
    case ITEM_ZETTEL_WIEBKE: return Funkraum_Text_FunkWiebke;
    case ITEM_ZETTEL_CODE:   return Trittbrett_Text_CodeZettel;
    case ITEM_ZETTEL_JELLE:  return Funkraum_Text_FennJelle;
    case ITEM_ZETTEL_FLOCKE: return Funkraum_Text_FennFlocke;
    case ITEM_ZETTEL_BRUNO:  return Funkraum_Text_FennBruno;
    case ITEM_ZETTEL_BENNO:  return Funkraum_Text_FunkBenno;
    case ITEM_ZETTEL_ULF:    return Glumanda_Text_Zettel;
    case ITEM_ZETTEL_SCHWALBINI: return Funkraum_Text_AnkerSchwalbini;   // v2.5.20
    }
    return NULL;
}

static void Zeige(u32 flag, bool32 sichtbar)
{
    if (sichtbar)
        FlagClear(flag);
    else
        FlagSet(flag);
}

// Setzt alle Versteck-Flags der Auftragsfiguren nach Story-Stand und Auftragsstand.
// Aendert VAR_RESULT nicht (darf auch aus ON_RESUME aufgerufen werden).
void Vermisst_Figuren(void)
{
    u32 story = VarGet(STORY);
    bool32 nachEdda = story >= 13;                    // Funkraum ist erst nach EDDAs Orden offen
    bool32 nacht = story >= 31 && story <= 32;        // Neumondnacht in Salzhoeft

    Zeige(FLAG_VERMISST_TJADE, nachEdda);
    Zeige(FLAG_VERMISST_PIEPS_HEIM, nachEdda && VarGet(VAR_AUFTRAG_PIEPS) >= 3);
    Zeige(FLAG_VERMISST_PIEPS, nachEdda && VarGet(VAR_AUFTRAG_PIEPS) < 2);
    Zeige(FLAG_VERMISST_KAI_KLIPPE, nachEdda && VarGet(VAR_AUFTRAG_KAI) < 2);
    Zeige(FLAG_VERMISST_KAI_HEIM, VarGet(VAR_AUFTRAG_KAI) >= 2);
    Zeige(FLAG_VERMISST_ABRA, nachEdda && VarGet(VAR_AUFTRAG_ABRA) < 2);
    Zeige(FLAG_VERMISST_UBBO, VarGet(VAR_AUFTRAG_UBBO) < 3);
    Zeige(FLAG_VERMISST_JORK_LAGER, VarGet(VAR_AUFTRAG_JORK) < 2);
    Zeige(FLAG_VERMISST_JORK_HEIM, VarGet(VAR_AUFTRAG_JORK) >= 2 && !nacht);
    Trittbrett_Figuren();                             // v2.3.8: Fennhusen und HINNERKs Keller
    // v2.5.20: SCHWALBINI von ROLF sitzt im WUENSCHELWALD (ab Orden 2), danach im FAHRRADLADEN
    Zeige(FLAG_VERMISST_SCHWALBINI, FlagGet(FLAG_BADGE02_GET) && VarGet(VAR_AUFTRAG_SCHWALBINI) < 2);
    Zeige(FLAG_VERMISST_SCHWALBINI_HEIM, VarGet(VAR_AUFTRAG_SCHWALBINI) >= 2);
    // v2.3.9: BENNO versteckt sich in der Windheide (ab Akt 2), danach zu Hause in der Funkhoehe;
    // in der Basis steht er nur, bis der WESENSUMFORMER eingebaut ist.
    Zeige(FLAG_VERMISST_BENNO, story >= 33 && VarGet(VAR_AUFTRAG_BENNO) < 2);
    Zeige(FLAG_VERMISST_BENNO_HEIM, VarGet(VAR_AUFTRAG_BENNO) == 2
                                    || (VarGet(VAR_AUFTRAG_BENNO) >= 3 && FlagGet(FLAG_BASIS_UMFORMER)));
    Zeige(FLAG_BASIS_BENNO, VarGet(VAR_AUFTRAG_BENNO) >= 3 && !FlagGet(FLAG_BASIS_UMFORMER));
}

// VAR_RESULT: TRUE, wenn im Team oder in einer Box noch Platz ist.
void Vermisst_HatPlatz(void)
{
    u32 box, pos;

    gSpecialVar_Result = TRUE;
    if (CalculatePlayerPartyCount() < PARTY_SIZE)
        return;
    for (box = 0; box < TOTAL_BOXES_COUNT; box++)
    {
        for (pos = 0; pos < IN_BOX_COUNT; pos++)
        {
            if (GetBoxMonDataAt(box, pos, MON_DATA_SPECIES) == SPECIES_NONE)
                return;
        }
    }
    gSpecialVar_Result = FALSE;
}

// LENE schenkt dem Spieler ihr ABRA (Lv 10, Originaltrainerin LENE, damit es mit einem Orden
// noch gehorcht). VAR_RESULT = MON_GIVEN_TO_PARTY, MON_GIVEN_TO_PC oder MON_CANT_GIVE.
void Vermisst_GibAbra(void)
{
    static const u8 sLene[] = _("LENE");
    struct Pokemon mon;
    u8 name[PLAYER_NAME_LENGTH + 1];
    u32 gender = FEMALE;
    u32 ball = ITEM_POKE_BALL;

    CreateMonWithIVs(&mon, SPECIES_ABRA, 10, Random32(), OTID_STRUCT_PRESET(48211), USE_RANDOM_IVS);
    GiveMonInitialMoveset(&mon);
    StringCopy(name, sLene);
    SetMonData(&mon, MON_DATA_OT_NAME, name);
    SetMonData(&mon, MON_DATA_OT_GENDER, &gender);
    SetMonData(&mon, MON_DATA_POKEBALL, &ball);
    gSpecialVar_Result = GiveScriptedMonToPlayer(&mon, PARTY_SIZE);
    gSpecialVar_0x8006 = SPECIES_ABRA;
}

// Alte Spielstaende (bis v2.3.6): Was noch in der frueheren Beeren-Tasche liegt und kein Zettel
// ist, wandert in die Item-Tasche. Wird beim Laden (WEITER) aufgerufen.
void Vermisst_SpielstandUmziehen(void)
{
    u32 i;
    bool32 geaendert = FALSE;
    struct BagPocket *tasche = &gBagPockets[POCKET_VERMISST];

    for (i = 0; i < tasche->capacity; i++)
    {
        struct ItemSlot slot = BagPocket_GetSlotData(tasche, i);
        if (slot.itemId == ITEM_NONE || GetItemPocket(slot.itemId) == POCKET_VERMISST)
            continue;
        BagPocket_SetSlotItemIdAndCount(tasche, i, ITEM_NONE, 0);
        AddBagItem(slot.itemId, slot.quantity);
        geaendert = TRUE;
    }
    if (geaendert)
        CompactItemsInBagPocket(POCKET_VERMISST);
}
