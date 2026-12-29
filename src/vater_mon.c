// Die Stille Kueste (v2.3.15): Das POKEMON des Vaters, egal ob KRABBY oder KINGLER.
// Erkennungsmerkmal: das Bit MON_DATA_MODERN_FATEFUL_ENCOUNTER (im Bericht nicht sichtbar),
// gesetzt in der Startszene direkt nach dem givemon (Special VaterMon_Markiere).
// Spielstaende von vor v2.3.15 haben das Bit nicht: Dort zaehlt ein KRABBY/KINGLER mit
// dem Spieler als Originaltrainer, Fanglevel 5 und Fangort MAPSEC_DEWFORD_TOWN (Grauwasser);
// das erste gefundene bekommt das Bit dann nachtraeglich. Ein selbst gefangenes KRABBY zaehlt nie.
#include "global.h"
#include "constants/characters.h"
#include "event_data.h"
#include "item.h"
#include "new_game.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "string_util.h"
#include "vater_mon.h"
#include "constants/region_map_sections.h"
#include "constants/event_objects.h"
#include "constants/items.h"
#include "constants/species.h"
#include "constants/vars.h"

static bool32 IstArt(struct BoxPokemon *mon)
{
    u32 art;
    if (!GetBoxMonData(mon, MON_DATA_SANITY_HAS_SPECIES) || GetBoxMonData(mon, MON_DATA_IS_EGG))
        return FALSE;
    art = GetBoxMonData(mon, MON_DATA_SPECIES);
    return GetBaseSpecies(art) == SPECIES_KRABBY || GetBaseSpecies(art) == SPECIES_KINGLER;
}

static bool32 HatMarke(struct BoxPokemon *mon)
{
    return IstArt(mon) && GetBoxMonData(mon, MON_DATA_MODERN_FATEFUL_ENCOUNTER);
}

static bool32 AlterStand(struct BoxPokemon *mon)
{
    return IstArt(mon)
        && GetBoxMonData(mon, MON_DATA_OT_ID) == GetTrainerId(gSaveBlock2Ptr->playerTrainerId)
        && GetBoxMonData(mon, MON_DATA_MET_LEVEL) == 5
        && GetBoxMonData(mon, MON_DATA_MET_LOCATION) == MAPSEC_DEWFORD_TOWN;
}

// Alle Plaetze in fester Reihenfolge: Team, Pension, Boxen.
static struct BoxPokemon *Platz(u32 i)
{
    if (i < PARTY_SIZE)
        return &gParties[B_TRAINER_PLAYER][i].box;
    i -= PARTY_SIZE;
    if (i < DAYCARE_MON_COUNT)
        return &gSaveBlock1Ptr->daycare.mons[i].mon;
    i -= DAYCARE_MON_COUNT;
    if (i < TOTAL_BOXES_COUNT * IN_BOX_COUNT)
        return GetBoxedMonPtr(i / IN_BOX_COUNT, i % IN_BOX_COUNT);
    return NULL;
}

#define PLAETZE (PARTY_SIZE + DAYCARE_MON_COUNT + TOTAL_BOXES_COUNT * IN_BOX_COUNT)

// Sucht das POKEMON des Vaters; *imTeam sagt, ob es im Team ist. NULL, wenn es fehlt.
static struct BoxPokemon *Finde(bool32 *imTeam)
{
    u32 i;
    struct BoxPokemon *mon;

    for (i = 0; i < PLAETZE; i++)
    {
        mon = Platz(i);
        if (mon != NULL && HatMarke(mon))
        {
            *imTeam = i < PARTY_SIZE;
            return mon;
        }
    }
    for (i = 0; i < PLAETZE; i++)
    {
        mon = Platz(i);
        if (mon != NULL && AlterStand(mon))
        {
            bool32 an = TRUE;
            SetBoxMonData(mon, MON_DATA_MODERN_FATEFUL_ENCOUNTER, &an);
            *imTeam = i < PARTY_SIZE;
            return mon;
        }
    }
    *imTeam = FALSE;
    return NULL;
}

// v2.3.17: Das POKEMON des Vaters traegt die Form mit Kerbe (eigene Bilder, sonst gleich).
// Spielstaende von vor v2.3.17 haben noch das normale KRABBY/KINGLER: Beim Laden (WEITER)
// bekommt es die Form, Werte, Attacken und alles andere bleiben.
void VaterMon_Nachruesten(void)
{
    bool32 imTeam;
    struct BoxPokemon *mon = Finde(&imTeam);
    u32 art, neu;

    if (mon == NULL)
        return;
    art = GetBoxMonData(mon, MON_DATA_SPECIES);
    if (art == SPECIES_KRABBY)
        neu = SPECIES_KRABBY_KERBE;
    else if (art == SPECIES_KINGLER)
        neu = SPECIES_KINGLER_KERBE;
    else
        return;
    SetBoxMonData(mon, MON_DATA_SPECIES, &neu);
    if (imTeam)
    {
        u32 i;
        for (i = 0; i < PARTY_SIZE; i++)
        {
            if (&gParties[B_TRAINER_PLAYER][i].box == mon)
                CalculateMonStats(&gParties[B_TRAINER_PLAYER][i]);
        }
    }
}

bool32 IstVaterMon(struct Pokemon *mon)
{
    bool32 imTeam;
    return Finde(&imTeam) == &mon->box;
}

// Startszene: markiert das gerade per givemon erhaltene POKEMON (letzter Teamplatz).
void VaterMon_Markiere(void)
{
    u32 n = CalculatePlayerPartyCount();
    bool32 an = TRUE;
    if (n > 0)
        SetMonData(&gParties[B_TRAINER_PLAYER][n - 1], MON_DATA_MODERN_FATEFUL_ENCOUNTER, &an);
}

// VAR_RESULT = TRUE, wenn das POKEMON des Vaters im Team ist.
void VaterMon_ImTeam(void)
{
    bool32 imTeam;
    Finde(&imTeam);
    gSpecialVar_Result = imTeam;
}

// STR_VAR_1 = Artname in Grossbuchstaben (KRABBY oder KINGLER), VAR_0x8009 = Art fuer
// playmoncry. Fehlt es (freigelassen), bleibt es beim KRABBY. Aendert VAR_RESULT nicht.
void VaterMon_Puffern(void)
{
    bool32 imTeam;
    struct BoxPokemon *mon = Finde(&imTeam);
    u32 art = mon != NULL ? GetBoxMonData(mon, MON_DATA_SPECIES) : SPECIES_KRABBY;
    u8 *s;

    if (GetBaseSpecies(art) == SPECIES_KINGLER)
        art = SPECIES_KINGLER;
    else
        art = SPECIES_KRABBY;
    gSpecialVar_0x8009 = art;
    StringCopy(gStringVar1, GetSpeciesName(art));
    for (s = gStringVar1; *s != EOS; s++)
    {
        if (*s >= CHAR_a && *s <= CHAR_z)
            *s = *s - CHAR_a + CHAR_A;
    }
}

// VAR_OBJ_GFX_ID_2 = Figur des POKEMON des Vaters (fuer Szenen mit OBJ_EVENT_GFX_VAR_2).
void VaterMon_Figur(void)
{
    VaterMon_Puffern();
    VarSet(VAR_OBJ_GFX_ID_2, gSpecialVar_0x8009 == SPECIES_KINGLER ? OBJ_EVENT_GFX_SPECIES(KINGLER_KERBE)
                                                                  : OBJ_EVENT_GFX_SPECIES(KRABBY_KERBE));
}

// v2.5.12: Ist dieses POKEMON das des Vaters? Fuer die Schadensberechnung (VATERS MEDAILLON),
// darum zuerst die billigen Pruefungen am POKEMON selbst; nur ein Altstand ohne Merkmal
// durchsucht einmal alle Plaetze (und bekommt dabei das Merkmal).
// Spaeter (v3.0.3) kommt METALLER in IstArt dazu.
bool32 VaterMon_IstVater(struct Pokemon *mon)
{
    if (mon == NULL || !IstArt(&mon->box))
        return FALSE;
    if (GetBoxMonData(&mon->box, MON_DATA_MODERN_FATEFUL_ENCOUNTER))
        return TRUE;
    if (AlterStand(&mon->box))
        return IstVaterMon(mon);
    return FALSE;
}

// v2.5.12, fuer v3.1.1 (ALWIN baut das MEDAILLON um): nimmt VATERS MEDAILLON aus dem Beutel,
// aus dem PC und jedem POKEMON, das es traegt (Team, Pension, Boxen).
void Medaillon_Entfernen(void)
{
    u32 i;
    u16 keins = ITEM_NONE;
    struct BoxPokemon *mon;

    while (CheckBagHasItem(ITEM_MEDAILLON, 1))
        RemoveBagItem(ITEM_MEDAILLON, 1);
    for (i = 0; i < PC_ITEMS_COUNT; i++)
    {
        if (gSaveBlock1Ptr->pcItems[i].itemId == ITEM_MEDAILLON)
            RemovePCItem(i, gSaveBlock1Ptr->pcItems[i].quantity);
    }
    CompactPCItems();
    for (i = 0; i < PLAETZE; i++)
    {
        mon = Platz(i);
        if (mon != NULL && GetBoxMonData(mon, MON_DATA_SANITY_HAS_SPECIES)
         && GetBoxMonData(mon, MON_DATA_HELD_ITEM) == ITEM_MEDAILLON)
            SetBoxMonData(mon, MON_DATA_HELD_ITEM, &keins);
    }
}
