// Die Stille Kueste: Lichtstrahl-Raetsel in der Leuchtturm-Arena (v0.9).
// Die Lampe an der Westwand schickt einen Strahl nach Osten. Elf Spiegel (seit v2.4.3, vorher fuenf)
// lassen sich zwischen "/" und "\" drehen (ein Bit je Spiegel in VAR_LEUCHTTURM_SPIEGEL, gespeichert
// als Abweichung von der Startstellung SPIEGEL_START, damit 0 die Anfangsstellung ist). Trifft der
// Strahl die Linse im Gitter, ist das Raetsel geloest. Karte und Metatiles erzeugt
// tools/claude/gen_leuchtturm.py; Positionen und Nummern muessen mit dem Skript uebereinstimmen.
#include "global.h"
#include "event_data.h"
#include "fieldmap.h"
#include "palette.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "constants/species.h"
#include "constants/rgb.h"
#include "constants/flags.h"
#include "constants/vars.h"

#define VAR_LEUCHTTURM_SPIEGEL  VAR_UNUSED_0x4083
#define VAR_LEUCHTFEUER_BITS    VAR_UNUSED_0x4091
#define FLAG_LEUCHTTURM_OFFEN   FLAG_UNUSED_0x030

#define MT_STRAHL       0x240   // + Maske
#define MT_SPIEGEL_A    0x250   // "/" + Maske
#define MT_SPIEGEL_B    0x260   // "\" + Maske
#define MT_GITTER_ZU    0x270
#define MT_GITTER_OFFEN 0x271

enum { N = 1, O = 2, S = 4, W = 8 };

#define BREITE 13
#define X_MIN 1
#define X_MAX 11
#define Y_MIN 7
#define Y_MAX 17

static const u8 sLampe[2] = {0, 13};
static const u8 sGitter[2] = {6, 6};
// v2.4.3: Der Strahl muss Spiegel 0 zweimal passieren (erst nach Norden, dann von unten nach Osten);
// drei Spiegel (8-10) sind Irrwege. Loesungen (Stellung, Bit = "\"): 0x044 und 0x045, nur die
// Spiegel 2 (9,9) und 6 (3,15) stehen auf "\", Spiegel 0 ist gleich (die Schleife laeuft andersherum).
// Pruefung: tools/claude/gen_leuchtturm.py --pruefen
#define SPIEGEL_START   0x6BB
#define SPIEGEL_LOESUNG 0x044
static const u8 sSpiegel[][2] = {{5, 13}, {3, 9}, {9, 9}, {9, 11}, {5, 11}, {5, 15}, {3, 15}, {6, 13},
                                 {6, 15}, {5, 17}, {9, 17}};
static const u8 sFaesser[][2] = {{11, 17}, {7, 14}, {2, 12}, {10, 7}, {2, 7},
                                 {2, 16}, {2, 17}, {10, 16}, {10, 17}};     // Faesser, dann Statuen

static s32 FindeSpiegel(s32 x, s32 y)
{
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sSpiegel); i++)
        if (sSpiegel[i][0] == x && sSpiegel[i][1] == y)
            return i;
    return -1;
}

static bool32 IstFass(s32 x, s32 y)
{
    u32 i;
    for (i = 0; i < ARRAY_COUNT(sFaesser); i++)
        if (sFaesser[i][0] == x && sFaesser[i][1] == y)
            return TRUE;
    return FALSE;
}

static u8 Kante(s32 dx, s32 dy)
{
    if (dx > 0) return O;
    if (dx < 0) return W;
    if (dy > 0) return S;
    return N;
}

// Strahl verfolgen, Masken eintragen, gibt TRUE zurueck, wenn die Linse getroffen wird
static bool32 VerfolgeStrahl(u8 masken[][BREITE], u16 zustand)
{
    s32 x = sLampe[0], y = sLampe[1], dx = 1, dy = 0, t, schritte;
    for (schritte = 0; schritte < 200; schritte++)
    {
        s32 i;
        x += dx;
        y += dy;
        if (x == sGitter[0] && y == sGitter[1])
            return TRUE;
        if (x < X_MIN || x > X_MAX || y < Y_MIN || y > Y_MAX || IstFass(x, y))
            return FALSE;
        masken[y][x] |= Kante(-dx, -dy);
        i = FindeSpiegel(x, y);
        if (i >= 0)
        {
            if (zustand & (1 << i))     // "\"
                t = dx, dx = dy, dy = t;
            else                        // "/"
                t = dx, dx = -dy, dy = -t;
        }
        masken[y][x] |= Kante(dx, dy);
    }
    return FALSE;
}

void Leuchtturm_ZeichneStrahl(void)
{
    u8 masken[Y_MAX + 1][BREITE] = {0};
    u16 zustand = VarGet(VAR_LEUCHTTURM_SPIEGEL) ^ SPIEGEL_START;
    bool32 treffer = VerfolgeStrahl(masken, zustand);
    // Alte Spielstaende (Raetsel aus v0.9 schon geloest): Spiegel in die neue Loesung stellen
    if (FlagGet(FLAG_LEUCHTTURM_OFFEN) && !treffer)
    {
        u8 leer[Y_MAX + 1][BREITE] = {0};
        memcpy(masken, leer, sizeof(leer));
        zustand = SPIEGEL_LOESUNG;
        VarSet(VAR_LEUCHTTURM_SPIEGEL, zustand ^ SPIEGEL_START);
        treffer = VerfolgeStrahl(masken, zustand);
    }
    s32 x, y;

    for (y = Y_MIN; y <= Y_MAX; y++)
    {
        for (x = X_MIN; x <= X_MAX; x++)
        {
            s32 i = FindeSpiegel(x, y);
            u16 mt;
            if (IstFass(x, y))          // Faesser und Statuen aus der Karte (auch nach dem Laden eines Spielstands)
                mt = gMapHeader.mapLayout->map[x + y * gMapHeader.mapLayout->width];
            else if (i >= 0)
                mt = ((zustand & (1 << i)) ? MT_SPIEGEL_B : MT_SPIEGEL_A) + masken[y][x] + MAPGRID_IMPASSABLE;
            else if (masken[y][x])
                mt = MT_STRAHL + masken[y][x];
            else
                mt = gMapHeader.mapLayout->map[x + y * gMapHeader.mapLayout->width];
            MapGridSetMetatileIdAt(x + MAP_OFFSET, y + MAP_OFFSET, mt);
        }
    }
    if (FlagGet(FLAG_LEUCHTTURM_OFFEN))
        MapGridSetMetatileIdAt(sGitter[0] + MAP_OFFSET, sGitter[1] + MAP_OFFSET, MT_GITTER_OFFEN);
    else
        MapGridSetMetatileIdAt(sGitter[0] + MAP_OFFSET, sGitter[1] + MAP_OFFSET, MT_GITTER_ZU + MAPGRID_IMPASSABLE);
    gSpecialVar_Result = treffer;
}

// VAR_0x8004 = Nummer des Spiegels
void Leuchtturm_DreheSpiegel(void)
{
    VarSet(VAR_LEUCHTTURM_SPIEGEL, VarGet(VAR_LEUCHTTURM_SPIEGEL) ^ (1 << gSpecialVar_0x8004));
}

// v1.0, Turmspitze: das gruene Licht auf dem Meer. VAR_0x8004 = Staerke 1..16 (Mischung zu Gruen),
// 0 = Farben wiederherstellen. Gemischt wird von den Farben vor dem ersten Aufruf aus (samt Abendtoenung);
// die Paletten 13-15 (Textfenster) bleiben unberuehrt.
#define GRUEN_PALETTEN (PALETTES_ALL & ~0xE000)
static EWRAM_DATA u16 sFarbenVorher[PLTT_BUFFER_SIZE] = {0};
static EWRAM_DATA bool8 sGruenAktiv = FALSE;

static void ToeneBild(u16 farbe)
{
    if (gSpecialVar_0x8004)
    {
        if (!sGruenAktiv)
            CpuCopy16(gPlttBufferFaded, sFarbenVorher, sizeof(sFarbenVorher));
        sGruenAktiv = TRUE;
        BlendPalettesFine(GRUEN_PALETTEN, sFarbenVorher, gPlttBufferFaded, gSpecialVar_0x8004, farbe);
    }
    else if (sGruenAktiv)
    {
        CpuCopy16(sFarbenVorher, gPlttBufferFaded, sizeof(sFarbenVorher));
        sGruenAktiv = FALSE;
    }
}

void Leuchtturm_GruenesLicht(void)
{
    ToeneBild(RGB(6, 27, 15));
}

// v1.3: Der Lichtstrahl des fremden Geraets (Pokedex des Vaters) am Boot in Grauwasser.
// VAR_0x8004 = Staerke 1-16, 0 = zurueck; Textfenster (Paletten 13-15) bleiben unberuehrt.
void Geraet_Lichtstrahl(void)
{
    ToeneBild(RGB(24, 31, 31));
}

static void TrageEin(enum Species species)
{
    u32 num = SpeciesToNationalPokedexNum(species);
    if (species == SPECIES_NONE || species >= NUM_SPECIES || num == 0)
        return;
    GetSetPokedexFlag(num, FLAG_SET_SEEN);
    GetSetPokedexFlag(num, FLAG_SET_CAUGHT);
}

// v2.4.4 (Wunsch des Nutzers, 27.12.2026): Jedes POKeMON, das der Spieler besitzt (Team und PC,
// ohne Eier), steht als gefangen im Pokedex. Auch fuer alte Spielstaende (CB2_ContinueSavedGame).
void Pokedex_EigeneEintragen(void)
{
    u32 i, j;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        if (!GetMonData(&gPlayerParty[i], MON_DATA_IS_EGG))
            TrageEin(GetMonData(&gPlayerParty[i], MON_DATA_SPECIES));
    }
    for (i = 0; i < TOTAL_BOXES_COUNT; i++)
    {
        for (j = 0; j < IN_BOX_COUNT; j++)
        {
            struct BoxPokemon *mon = GetBoxedMonPtr(i, j);
            if (!GetBoxMonData(mon, MON_DATA_IS_EGG))
                TrageEin(GetBoxMonData(mon, MON_DATA_SPECIES));
        }
    }
}

// v1.3: Der Pokedex stellt sich beim Fund auf den neuen Besitzer ein. Gesehene POKeMON von vorher
// zaehlen nicht; seit v2.4.4 werden alle POKeMON des Spielers (Team und PC) als gefangen eingetragen.
void Geraet_PokedexNeu(void)
{
    u32 i;
    for (i = 0; i < NUM_DEX_FLAG_BYTES; i++)
    {
        gSaveBlock1Ptr->dexCaught[i] = 0;
        gSaveBlock1Ptr->dexSeen[i] = 0;
    }
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_KRABBY), FLAG_SET_SEEN);
    GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_KRABBY), FLAG_SET_CAUGHT);
    Pokedex_EigeneEintragen();
    EnableNationalPokedex();
}

// v1.7: Gemeinsames Leuchtfeuer-Skript. Warmes Aufleuchten, wenn ein Feuer wieder brennt
// (VAR_0x8004 = Staerke 1-16, 0 = zurueck; Textfenster bleiben unberuehrt).
void Leuchtfeuer_Licht(void)
{
    ToeneBild(RGB(31, 23, 8));
}

// VAR_0x8005 = Nummer des Feuers (0-15). Ergebnis TRUE, wenn es zum ersten Mal entzuendet wird.
void Leuchtfeuer_Merken(void)
{
    u16 bits = VarGet(VAR_LEUCHTFEUER_BITS);
    u16 bit = 1 << (gSpecialVar_0x8005 & 15);
    gSpecialVar_Result = !(bits & bit);
    VarSet(VAR_LEUCHTFEUER_BITS, bits | bit);
}
