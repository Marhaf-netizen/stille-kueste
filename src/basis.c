// Die Stille Kueste (v2.3.9): Basis des Spielers im Keller unter HINNERKs APOTHEKE (Fennhusen).
// Brutsaeulen: arbeiten mit dem Pension-Speicher (gSaveBlock1Ptr->daycare) und den Pension-Specials;
// Basis_Saeulen setzt die Figuren in den Glassaeulen (VAR_OBJ_GFX_ID_0/1 = Overworld-Sprite der Art,
// FLAG_BASIS_SAEULE1/2 gesetzt = Saeule leer, Figur versteckt).
// Analysegeraet: Basis_Analyse schreibt Gene (DVs), Fleisspunkte und den Typ von KRAFTRESERVE des
// Pokemon im Teamplatz VAR_0x8004 nach gStringVar4. Wesensumformer: Basis_Wesen* (verstecktes Wesen
// wie bei den Minzen, MON_DATA_HIDDEN_NATURE).
#include "global.h"
#include "event_data.h"
#include "battle_main.h"
#include "data.h"
#include "event_object_movement.h"
#include "pokemon.h"
#include "string_util.h"
#include "strings.h"
#include "constants/flags.h"
#include "constants/event_objects.h"
#include "constants/pokemon.h"
#include "constants/species.h"
#include "constants/vars.h"

// Setzt Grafik und Sichtbarkeit der beiden Figuren in den Brutsaeulen. Aendert VAR_RESULT nicht.
void Basis_Saeulen(void)
{
    u32 i;
    for (i = 0; i < DAYCARE_MON_COUNT && i < 2; i++)
    {
        struct BoxPokemon *mon = &gSaveBlock1Ptr->daycare.mons[i].mon;
        u32 species = GetBoxMonData(mon, MON_DATA_SPECIES);
        u32 flag = i == 0 ? FLAG_BASIS_SAEULE1 : FLAG_BASIS_SAEULE2;
        if (species == SPECIES_NONE || species >= NUM_SPECIES)
        {
            FlagSet(flag);
            VarSet(VAR_OBJ_GFX_ID_0 + i, OBJ_EVENT_GFX_SPECIES(KRABBY));
            continue;
        }
        VarSet(VAR_OBJ_GFX_ID_0 + i, GetGraphicsIdForMon(species, GetBoxMonData(mon, MON_DATA_IS_SHINY),
                                                         GetBoxMonGender(mon) == MON_FEMALE));
        FlagClear(flag);
    }
}

// VAR_RESULT: TRUE, wenn im Teamplatz VAR_0x8004 ein Ei (oder nichts) ist.
void Basis_IstEi(void)
{
    struct Pokemon *mon;
    if (gSpecialVar_0x8004 >= PARTY_SIZE)
    {
        gSpecialVar_Result = TRUE;
        return;
    }
    mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
    gSpecialVar_Result = GetMonData(mon, MON_DATA_SPECIES) == SPECIES_NONE || GetMonData(mon, MON_DATA_IS_EGG);
}

static u8 *Zahl(u8 *s, u32 n)
{
    return ConvertIntToDecimalStringN(s, n, STR_CONV_MODE_LEFT_ALIGN, 3);
}

static u8 *Werte(u8 *s, const u32 *w)
{
    static const u8 sKP[] = _("KP ");
    static const u8 sAng[] = _("  ANG ");
    static const u8 sVer[] = _("  VER ");
    static const u8 sSpAng[] = _("\lSP.ANG ");
    static const u8 sSpVer[] = _("  SP.VER ");
    static const u8 sInit[] = _("  INIT ");
    s = StringCopy(s, sKP);     s = Zahl(s, w[0]);
    s = StringCopy(s, sAng);    s = Zahl(s, w[1]);
    s = StringCopy(s, sVer);    s = Zahl(s, w[2]);
    s = StringCopy(s, sSpAng);  s = Zahl(s, w[3]);
    s = StringCopy(s, sSpVer);  s = Zahl(s, w[4]);
    s = StringCopy(s, sInit);   s = Zahl(s, w[5]);
    return s;
}

static u32 KraftreserveTyp(const u32 *iv)
{
    u32 bits = (iv[0] & 1) | ((iv[1] & 1) << 1) | ((iv[2] & 1) << 2) | ((iv[5] & 1) << 3)
             | ((iv[3] & 1) << 4) | ((iv[4] & 1) << 5);
    u32 typen[NUMBER_OF_MON_TYPES];
    u32 i, n = 0;
    for (i = 0; i < NUMBER_OF_MON_TYPES; i++)
    {
        if (gTypesInfo[i].isHiddenPowerType)
            typen[n++] = i;
    }
    if (n == 0)
        return TYPE_NORMAL;
    return typen[((n - 1) * bits) / 63];
}

// Text des Analysegeraets fuer das Pokemon im Teamplatz VAR_0x8004 nach gStringVar4.
// Reihenfolge der Werte wie im Bericht: KP, Angriff, Verteidigung, Sp.-Angriff, Sp.-Verteidigung, Initiative.
void Basis_Analyse(void)
{
    static const u8 sGene[] = _("GENE von ");
    static const u8 sGeneEnde[] = _(":\n");
    static const u8 sSumme[] = _("\pSumme der Gene: ");
    static const u8 sVon186[] = _(" von 186.\n");
    static const u8 sTop[] = _("Ein seltenes, starkes Erbe.");
    static const u8 sGut[] = _("Ein gutes Erbe.");
    static const u8 sMittel[] = _("Ein gewöhnliches Erbe.");
    static const u8 sSchwach[] = _("Ein schwaches Erbe.");
    static const u8 sFP[] = _("\pFLEISSPUNKTE aus Kämpfen:\n");
    static const u8 sFPSumme[] = _("\pFleißpunkte: ");
    static const u8 sVon510[] = _(" von 510.\n");
    static const u8 sKraft[] = _("KRAFTRESERVE hätte Typ ");
    static const u8 sPunkt[] = _(".");
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
    u32 iv[NUM_STATS], ev[NUM_STATS];
    u32 i, summeIv = 0, summeEv = 0;
    u8 *s = gStringVar4;

    iv[0] = GetMonData(mon, MON_DATA_HP_IV);
    iv[1] = GetMonData(mon, MON_DATA_ATK_IV);
    iv[2] = GetMonData(mon, MON_DATA_DEF_IV);
    iv[3] = GetMonData(mon, MON_DATA_SPATK_IV);
    iv[4] = GetMonData(mon, MON_DATA_SPDEF_IV);
    iv[5] = GetMonData(mon, MON_DATA_SPEED_IV);
    ev[0] = GetMonData(mon, MON_DATA_HP_EV);
    ev[1] = GetMonData(mon, MON_DATA_ATK_EV);
    ev[2] = GetMonData(mon, MON_DATA_DEF_EV);
    ev[3] = GetMonData(mon, MON_DATA_SPATK_EV);
    ev[4] = GetMonData(mon, MON_DATA_SPDEF_EV);
    ev[5] = GetMonData(mon, MON_DATA_SPEED_EV);
    for (i = 0; i < NUM_STATS; i++)
    {
        summeIv += iv[i];
        summeEv += ev[i];
    }

    s = StringCopy(s, sGene);
    GetMonData(mon, MON_DATA_NICKNAME, gStringVar1);
    StringGet_Nickname(gStringVar1);
    s = StringCopy(s, gStringVar1);
    s = StringCopy(s, sGeneEnde);
    s = Werte(s, iv);
    s = StringCopy(s, sSumme);
    s = Zahl(s, summeIv);
    s = StringCopy(s, sVon186);
    s = StringCopy(s, summeIv >= 150 ? sTop : summeIv >= 115 ? sGut : summeIv >= 75 ? sMittel : sSchwach);
    s = StringCopy(s, sFP);
    s = Werte(s, ev);
    s = StringCopy(s, sFPSumme);
    s = Zahl(s, summeEv);
    s = StringCopy(s, sVon510);
    s = StringCopy(s, sKraft);
    s = StringCopy(s, gTypesInfo[KraftreserveTyp(iv)].name);
    s = StringCopy(s, sPunkt);
}

// Wesensumformer. VAR_0x8004 = Teamplatz, VAR_0x8005 = gewaehltes Wesen (0-24).
// Basis_WesenPruefen: VAR_RESULT TRUE, wenn das Pokemon dieses Wesen schon hat; STR_VAR_1 = Name,
// STR_VAR_2 = neues Wesen, STR_VAR_3 = altes Wesen.
void Basis_WesenPruefen(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
    u32 alt = GetMonData(mon, MON_DATA_HIDDEN_NATURE);
    GetMonData(mon, MON_DATA_NICKNAME, gStringVar1);
    StringGet_Nickname(gStringVar1);
    StringCopy(gStringVar2, gNaturesInfo[gSpecialVar_0x8005 % NUM_NATURES].name);
    StringCopy(gStringVar3, gNaturesInfo[alt % NUM_NATURES].name);
    gSpecialVar_Result = (alt == gSpecialVar_0x8005);
}

void Basis_WesenSetzen(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
    u32 wesen = gSpecialVar_0x8005 % NUM_NATURES;
    SetMonData(mon, MON_DATA_HIDDEN_NATURE, &wesen);
    CalculateMonStats(mon);
}

// v2.8: FAEHIGKEITSWANDLER (von RIEKE, KLOSTER STILLWASSER). VAR_0x8004 = Teamplatz, VAR_0x8005 = Platz
// der Faehigkeit (0, 1 normal, 2 versteckt; MON_DATA_ABILITY_NUM).
// Basis_FaehigkeitNamen: STR_VAR_1-3 = Faehigkeiten der drei Plaetze ("-" fuer leer).
static const u8 sKeineFaehigkeit[] = _("-");
void Basis_FaehigkeitNamen(void)
{
    u32 species = GetMonData(&gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004], MON_DATA_SPECIES);
    u8 *ziel[3] = {gStringVar1, gStringVar2, gStringVar3};
    u32 i;
    for (i = 0; i < 3; i++)
    {
        enum Ability ab = GetSpeciesAbility(species, i);
        StringCopy(ziel[i], ab == ABILITY_NONE ? sKeineFaehigkeit : gAbilitiesInfo[ab].name);
    }
}

// Basis_FaehigkeitPruefen: VAR_RESULT 0 = moeglich, 1 = hat diese Faehigkeit schon, 2 = Platz leer;
// STR_VAR_1 = Name, STR_VAR_2 = neue Faehigkeit, STR_VAR_3 = jetzige Faehigkeit.
void Basis_FaehigkeitPruefen(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
    u32 species = GetMonData(mon, MON_DATA_SPECIES);
    enum Ability neu = GetSpeciesAbility(species, gSpecialVar_0x8005 % 3);
    enum Ability alt = GetMonAbility(mon);
    GetMonData(mon, MON_DATA_NICKNAME, gStringVar1);
    StringGet_Nickname(gStringVar1);
    StringCopy(gStringVar2, neu == ABILITY_NONE ? sKeineFaehigkeit : gAbilitiesInfo[neu].name);
    StringCopy(gStringVar3, gAbilitiesInfo[alt].name);
    if (neu == ABILITY_NONE)
        gSpecialVar_Result = 2;
    else if (neu == alt)
        gSpecialVar_Result = 1;
    else
        gSpecialVar_Result = 0;
}

void Basis_FaehigkeitSetzen(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];
    u32 platz = gSpecialVar_0x8005 % 3;
    SetMonData(mon, MON_DATA_ABILITY_NUM, &platz);
}
