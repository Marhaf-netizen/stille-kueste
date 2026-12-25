// Die Stille Kueste (v2.3.6): Strandgut-Pokemon gegen Spende.
// An der rechten Theke im FUNKRAUM pflegt TOMKE angespuelte Pokemon. Fuer 10.000 P gibt sie ein
// zufaelliges aus dem Pool (src/data/strandgut_pool.h, erzeugt von tools/claude/gen_strandgut.py):
// Level = 5 x Zahl der Orden, die Grundform wird gezogen und dann ueber alle Entwicklungen durch
// Level-Aufstieg gefuehrt, deren Level hoechstens das Spenden-Level ist. Entwicklungen mit Stein,
// Freundschaft, Tausch, Tageszeit oder anderer Sonderbedingung bleiben aus. Attacken wie ein
// wildes Pokemon dieses Levels.
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "random.h"
#include "constants/flags.h"
#include "constants/pokemon.h"

#include "data/strandgut_pool.h"

// Fuer Testskripte (headless/strandgut_test.py): die letzte Spende.
struct StrandgutLetzte
{
    u16 anzahl;
    u16 grundform;
    u16 art;
    u16 level;
    u16 attacken[MAX_MON_MOVES];
};
EWRAM_DATA struct StrandgutLetzte gStrandgutLetzte = {0};

static u32 GetLevel(void)
{
    u32 i, orden = 0;
    for (i = FLAG_BADGE01_GET; i <= FLAG_BADGE08_GET; i++)
    {
        if (FlagGet(i))
            orden++;
    }
    return orden * 5;
}

static bool32 HatPlatz(void)
{
    u32 box, pos;
    if (CalculatePlayerPartyCount() < PARTY_SIZE)
        return TRUE;
    for (box = 0; box < TOTAL_BOXES_COUNT; box++)
    {
        for (pos = 0; pos < IN_BOX_COUNT; pos++)
        {
            if (GetBoxMonDataAt(box, pos, MON_DATA_SPECIES) == SPECIES_NONE)
                return TRUE;
        }
    }
    return FALSE;
}

// Bedingungen, die nur vom Pokemon selbst abhaengen (Geschlecht, Wesen, Werte, PID) oder von der
// Region; alles andere gilt als Sonderbedingung, die Entwicklung bleibt dann aus.
static bool32 IstErlaubteBedingung(u32 bedingung)
{
    switch (bedingung)
    {
    case IF_GENDER:
    case IF_ATK_GT_DEF:
    case IF_ATK_EQ_DEF:
    case IF_ATK_LT_DEF:
    case IF_PID_UPPER_MODULO_10_GT:
    case IF_PID_UPPER_MODULO_10_EQ:
    case IF_PID_UPPER_MODULO_10_LT:
    case IF_PID_MODULO_100_GT:
    case IF_PID_MODULO_100_EQ:
    case IF_PID_MODULO_100_LT:
    case IF_NATURE:
    case IF_AMPED_NATURE:
    case IF_LOW_KEY_NATURE:
    case IF_REGION:
    case IF_NOT_REGION:
        return TRUE;
    }
    return FALSE;
}

// Naechste Stufe durch Level-Aufstieg bis zum Level des Pokemon, sonst SPECIES_NONE.
static u32 NaechsteStufe(struct Pokemon *mon, u32 level)
{
    const struct Evolution *evos = GetSpeciesEvolutions(GetMonData(mon, MON_DATA_SPECIES));
    u16 kandidaten[8];
    u32 i, j, n = 0;

    if (evos == NULL)
        return SPECIES_NONE;
    for (i = 0; evos[i].method != EVOLUTIONS_END && n < ARRAY_COUNT(kandidaten); i++)
    {
        if (evos[i].method != EVO_LEVEL || evos[i].param > level || !IsSpeciesEnabled(evos[i].targetSpecies))
            continue;
        if (evos[i].params != NULL)
        {
            bool32 erlaubt = TRUE;
            for (j = 0; evos[i].params[j].condition != CONDITIONS_END; j++)
            {
                if (!IstErlaubteBedingung(evos[i].params[j].condition))
                    erlaubt = FALSE;
            }
            if (!erlaubt || !DoesMonMeetAdditionalConditions(mon, evos[i].params, NULL, PARTY_SLOT_NONE, NULL, CHECK_EVO))
                continue;
        }
        kandidaten[n++] = evos[i].targetSpecies;
    }
    if (n == 0)
        return SPECIES_NONE;
    return kandidaten[Random() % n];
}

// VAR_RESULT: 0 = noch kein Orden, 1 = Team und Boxen voll, 2 = Spende moeglich.
// VAR_0x8005 = Level.
void Strandgut_Pruefen(void)
{
    u32 level = GetLevel();

    gSpecialVar_0x8005 = level;
    if (level == 0)
        gSpecialVar_Result = 0;
    else if (!HatPlatz())
        gSpecialVar_Result = 1;
    else
        gSpecialVar_Result = 2;
}

// Erzeugt das Pokemon und gibt es dem Spieler (Team oder Box, mit Pokedex-Eintrag).
// VAR_RESULT = MON_GIVEN_TO_PARTY, MON_GIVEN_TO_PC oder MON_CANT_GIVE; VAR_0x8006 = Art.
void Strandgut_Geben(void)
{
    struct Pokemon mon;
    u32 level = GetLevel();
    u32 grundform, art, naechste, personality, ivs, i;

    if (level == 0)
    {
        gSpecialVar_Result = MON_CANT_GIVE;
        return;
    }
    do
    {
        grundform = sStrandgutPool[Random() % ARRAY_COUNT(sStrandgutPool)];
    } while (!IsSpeciesEnabled(grundform));

    personality = Random32();
    CreateMonWithIVs(&mon, grundform, level, personality, OTID_STRUCT_PLAYER_ID, USE_RANDOM_IVS);
    art = grundform;
    for (i = 0; i < 4; i++)
    {
        naechste = NaechsteStufe(&mon, level);
        if (naechste == SPECIES_NONE)
            break;
        ivs = GetMonData(&mon, MON_DATA_IVS);
        personality = GetMonData(&mon, MON_DATA_PERSONALITY);
        CreateMonWithIVsPersonality(&mon, naechste, level, ivs, personality);
        art = naechste;
    }
    if (i == 0)
        GiveMonInitialMoveset(&mon);

    gStrandgutLetzte.anzahl++;
    gStrandgutLetzte.grundform = grundform;
    gStrandgutLetzte.art = art;
    gStrandgutLetzte.level = level;
    for (i = 0; i < MAX_MON_MOVES; i++)
        gStrandgutLetzte.attacken[i] = GetMonData(&mon, MON_DATA_MOVE1 + i);

    gSpecialVar_0x8006 = art;
    gSpecialVar_Result = GiveScriptedMonToPlayer(&mon, PARTY_SIZE);
}
