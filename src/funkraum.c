// Die Stille Kueste (v2.3.5): FUNKRAUM im Obergeschoss aller Pokemon-Center.
// Eine gemeinsame Karte (MAP_FUNKRAUM); die Treppe zurueck ist ein dynamischer Warp, den die
// Engine beim Hinaufgehen auf das Center setzt. Funkraum_Ort liest daraus den Ort.
#include "global.h"
#include "event_data.h"
#include "overworld.h"
#include "constants/maps.h"

static const u16 sCenter[] =
{
    MAP_DEWFORD_TOWN_POKEMON_CENTER_1F,     // 0 Grauwasser
    MAP_SLATEPORT_CITY_POKEMON_CENTER_1F,   // 1 Ankerbrueck
    MAP_FALLARBOR_TOWN_POKEMON_CENTER_1F,   // 2 Fennhusen
    MAP_VERDANTURF_TOWN_POKEMON_CENTER_1F,  // 3 Salzhoeft
    MAP_FORTREE_CITY_POKEMON_CENTER_1F,     // 4 Funkhoehe
};

static u32 GetOrt(void)
{
    u8 group = gSaveBlock1Ptr->dynamicWarp.mapGroup;
    u8 num = gSaveBlock1Ptr->dynamicWarp.mapNum;
    u32 i;

    for (i = 0; i < ARRAY_COUNT(sCenter); i++)
    {
        if (MAP_GROUP(sCenter[i]) == group && MAP_NUM(sCenter[i]) == num)
            return i;
    }
    return 0;
}

// VAR_RESULT = Ort (0-4)
void Funkraum_Ort(void)
{
    gSpecialVar_Result = GetOrt();
}

// Kartenname des Funkraums = der des Centers (Speichern, Karte). Laeuft in ON_TRANSITION und
// ON_RESUME und darf VAR_RESULT nicht veraendern (ON_RESUME laeuft z. B. nach dem
// Attacken-Erinnerer, dessen Ergebnis in VAR_RESULT steht).
void Funkraum_Kartenname(void)
{
    u16 map = sCenter[GetOrt()];
    gMapHeader.regionMapSectionId = Overworld_GetMapHeaderByGroupAndId(MAP_GROUP(map), MAP_NUM(map))->regionMapSectionId;
}
