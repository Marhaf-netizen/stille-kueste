#include "global.h"
#include "bg.h"
#include "decompress.h"
#include "palette.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "gpu_regs.h"
#include "trig.h"
#include "main.h"
#include "intro.h"
#include "intro_frlg.h"
#include "m4a.h"
#include "expansion_intro.h"
#include "constants/rgb.h"
#include "constants/songs.h"

#if EXPANSION_INTRO == TRUE

// Stille Küste: Einspieler „MARHAF GAMES“ statt „POWERED BY PRET x RHH“.
// Ein Leuchtturm am Meer, sein Strahl kreist und lässt den Schriftzug
// aufleuchten. Bild aus tools/claude/gen_marhaf_intro.py.

#define COL_LAMP    6
#define COL_BEAM_R  7
#define COL_BEAM_L  8
#define COL_TEXT    9

#define INTRO_FRAMES 240
#define BEAM_SPEED   2      // Schritte der Sinustabelle pro Bild (256 = eine Umdrehung)
#define BEAM_START   192    // Strahl zeigt anfangs vom Betrachter weg

static const u32 sBgTiles_Marhaf[] = INCGFX_U32("graphics/expansion_intro/marhaf.png", ".4bpp.smol");
static const u32 sBgMap_Marhaf[] = INCGFX_U32("graphics/expansion_intro/marhaf.bin", ".smolTM");
static const u16 sBgPal_Marhaf[] = INCGFX_U16("graphics/expansion_intro/marhaf.png", ".gbapal");

static void VBlankCB_ExpansionIntro(void);

static const struct BgTemplate sBgTemplates_MarhafIntro[] =
{
    {
        .bg = 3,
        .charBaseIndex = 0,
        .mapBaseIndex = 22,
        .screenSize = 0,
        .paletteMode = 0,
    },
};

void CB2_ExpansionIntro(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

// Farbe zwischen a und b, t von 0 bis 256
static u16 MixColor(u32 r1, u32 g1, u32 b1, u32 r2, u32 g2, u32 b2, s32 t)
{
    if (t < 0)
        t = 0;
    if (t > 256)
        t = 256;
    return RGB(r1 + ((s32)(r2 - r1) * t) / 256,
               g1 + ((s32)(g2 - g1) * t) / 256,
               b1 + ((s32)(b2 - b1) * t) / 256);
}

static void SetIntroColor(u32 index, u16 color)
{
    gPlttBufferUnfaded[BG_PLTT_ID(0) + index] = color;
    gPlttBufferFaded[BG_PLTT_ID(0) + index] = color;
}

static void AnimateLighthouse(u32 frame)
{
    u8 angle = BEAM_START + frame * BEAM_SPEED;
    s32 side = Cos(angle, 256);     // > 0: Strahl rechts, < 0: links
    s32 front = Sin(angle, 256);    // > 0: Strahl zeigt zum Betrachter
    s32 text;

    SetIntroColor(COL_BEAM_R, MixColor(1, 1, 3, 12, 13, 18, side));
    SetIntroColor(COL_BEAM_L, MixColor(1, 1, 3, 12, 13, 18, -side));
    SetIntroColor(COL_LAMP, MixColor(20, 16, 8, 31, 31, 26, front));

    // Schrift: dunkel, bis der Strahl zum ersten Mal nach vorn zeigt, dann hell
    if (frame * BEAM_SPEED < 64)
        text = 0;
    else if (frame * BEAM_SPEED < 96)
        text = (frame * BEAM_SPEED - 64) * 8;
    else
        text = 200 + (front > 0 ? front / 4 : 0);
    SetIntroColor(COL_TEXT, MixColor(7, 7, 11, 31, 31, 31, text));
}

#define tState gTasks[taskId].data[0]
#define tFrameCounter gTasks[taskId].data[1]
void Task_HandleExpansionIntro(u8 taskId)
{
    switch (tState)
    {
    case 0:
        SetVBlankCallback(VBlankCB_ExpansionIntro);
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates_MarhafIntro, ARRAY_COUNT(sBgTemplates_MarhafIntro));
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_OBJ_1D_MAP);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        HideBg(0);
        HideBg(1);
        HideBg(2);
        DecompressDataWithHeaderVram(sBgTiles_Marhaf, (void *)BG_CHAR_ADDR(0));
        DecompressDataWithHeaderVram(sBgMap_Marhaf, (u16 *)BG_SCREEN_ADDR(22));
        LoadPalette(sBgPal_Marhaf, BG_PLTT_ID(0), PLTT_SIZE_4BPP);
        AnimateLighthouse(0);
        ShowBg(3);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        tState++;
        break;
    case 1:
        if (!gPaletteFade.active)
            tState++;
        break;
    case 2:
        AnimateLighthouse(tFrameCounter);
        if (tFrameCounter == INTRO_FRAMES)
        {
            tState++;
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        }
        else if (gMain.newKeys != 0)
        {
            CpuFill16(0, gPlttBufferFaded, sizeof(gPlttBufferFaded));
            tState++;
        }
        else
        {
            tFrameCounter++;
        }
        break;
    case 3:
        if (!gPaletteFade.active)
        {
            DestroyTask(taskId);
            if (IS_FRLG)
            {
                SetMainCallback2(CB2_SetUpIntroFrlg);
            }
            else
            {
                CreateTask(Task_Scene1_Load, 0);
                SetMainCallback2(MainCB2_Intro);
            }
        }
        break;
    }
}
#undef tState
#undef tFrameCounter

static void VBlankCB_ExpansionIntro(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

#endif //EXPANSION_INTRO
