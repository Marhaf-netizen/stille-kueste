// Die Stille Kueste (v2.3.8): Nebenquest "Der Trittbrettfahrer" in Fennhusen.
// VAR_TRITTBRETT: 0 LORENZEN nicht gesprochen, 1 gesprochen, 2 ZETTEL MIT CODE erhalten,
// 3 Kellertuer offen, 4 Kellerszene vorbei (HINNERK tot, Keller ist die BASIS des Spielers).
// Die Faelle am Vermisstenbrett (JELLE, FLOCKE, BRUNO) laufen ueber VAR_AUFTRAG_* wie in v2.3.7.
#include "global.h"
#include "event_data.h"
#include "palette.h"
#include "pokemon.h"
#include "constants/flags.h"
#include "constants/rgb.h"
#include "constants/species.h"
#include "constants/vars.h"

#define STORY VAR_UNUSED_0x404E

static void Zeige(u32 flag, bool32 sichtbar)
{
    if (sichtbar)
        FlagClear(flag);
    else
        FlagSet(flag);
}

// Setzt die Versteck-Flags der Quest-Figuren (aus Vermisst_Figuren). Aendert VAR_RESULT nicht.
void Trittbrett_Figuren(void)
{
    u32 story = VarGet(STORY);
    u32 stand = VarGet(VAR_TRITTBRETT);
    bool32 ab = story >= 24;                          // ab der Moorlaterne (zweiter Orden)

    Zeige(FLAG_TRITT_LORENZEN, ab && stand < 4);
    Zeige(FLAG_TRITT_ANTJE, ab);
    Zeige(FLAG_TRITT_SOENKE, ab);
    Zeige(FLAG_TRITT_JELLE_HEIM, VarGet(VAR_AUFTRAG_JELLE) >= 2);
    Zeige(FLAG_TRITT_FLOCKE_HEIM, VarGet(VAR_AUFTRAG_FLOCKE) >= 2);
    Zeige(FLAG_TRITT_BRUNO_HEIM, VarGet(VAR_AUFTRAG_BRUNO) >= 2);
    Zeige(FLAG_TRITT_HINNERK, stand < 4);
    Zeige(FLAG_TRITT_KAEFIGE, stand < 4);
    Zeige(FLAG_TRITT_JELLE_KELLER, stand < 4);
    Zeige(FLAG_TRITT_LEICHE, FALSE);                  // die drei kommen nur in der Szene per addobject
    Zeige(FLAG_TRITT_KRABBY, FALSE);
    Zeige(FLAG_TRITT_LORENZEN_KELLER, FALSE);
}

// VAR_RESULT = TRUE, wenn KRABBY (oder KINGLER) im Team ist.
void Trittbrett_HatKrabby(void)
{
    u32 i;

    gSpecialVar_Result = FALSE;
    for (i = 0; i < CalculatePlayerPartyCount(); i++)
    {
        u32 art = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES_OR_EGG);
        if (art == SPECIES_KRABBY || art == SPECIES_KINGLER)
            gSpecialVar_Result = TRUE;
    }
}

// Bildschirm blitzt rot auf (Ein) und klingt wieder ab (Aus); im Skript danach kurz warten.
void Trittbrett_RotEin(void)
{
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 12, RGB(31, 0, 0));
}

void Trittbrett_RotAus(void)
{
    BeginNormalPaletteFade(PALETTES_ALL, 2, 12, 0, RGB(31, 0, 0));
}
