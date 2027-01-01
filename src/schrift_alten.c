// Die Stille Kueste (v2.5.13.7): SCHRIFT DER ALTEN in der SALZGROTTE.
// Die Tafel auf B1F sagt: "Ganz im Osten, am Ende des Ufers, steh still und schweige." Tritt der Spieler
// auf das Ende des Gangs (46,12 oder 46,13), startet das Koordinaten-Skript diese Aufgabe: Bleibt er dort
// gut zehn Sekunden stehen (ohne dass ein Skript laeuft), startet Salzgrotte_B1F_EventScript_StilleOffen.
// Ein Schritt weg bricht ab; beim naechsten Betreten beginnt das Zaehlen von vorn. Das Skript sperrt den
// Trigger mit VAR_TEMP_4 = 1 (sonst liefe er jedes Bild neu), die Aufgabe gibt ihn beim Weggehen frei.
#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "script.h"
#include "task.h"
#include "constants/maps.h"

extern const u8 Salzgrotte_B1F_EventScript_StilleOffen[];

#define STILLE_FRAMES 600

enum { tX, tY, tZaehler };

static void Task_Stille(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (gSaveBlock1Ptr->location.mapGroup != MAP_GROUP(MAP_SALZGROTTE_B1F)
     || gSaveBlock1Ptr->location.mapNum != MAP_NUM(MAP_SALZGROTTE_B1F)
     || gSaveBlock1Ptr->pos.x != data[tX] || gSaveBlock1Ptr->pos.y != data[tY])
    {
        VarSet(VAR_TEMP_4, 0);      // Trigger am Ufer-Ende wieder scharf (VAR_TEMP_4 sperrt ihn, s. Skript)
        DestroyTask(taskId);
        return;
    }
    // Waehrend ein Skript laeuft oder ein Menue offen ist, zaehlt die Zeit nicht
    // (ein Schritt weg aendert sofort die Position)
    if (ScriptContext_IsEnabled() || ArePlayerFieldControlsLocked())
        return;
    if (++data[tZaehler] >= STILLE_FRAMES)
    {
        DestroyTask(taskId);
        ScriptContext_SetupScript(Salzgrotte_B1F_EventScript_StilleOffen);
    }
}

// special: startet (oder erneuert) das Zaehlen an der aktuellen Stelle
void Salzgrotte_StilleStarten(void)
{
    u8 taskId = FindTaskIdByFunc(Task_Stille);

    if (taskId != TASK_NONE)
        DestroyTask(taskId);
    taskId = CreateTask(Task_Stille, 80);
    gTasks[taskId].data[tX] = gSaveBlock1Ptr->pos.x;
    gTasks[taskId].data[tY] = gSaveBlock1Ptr->pos.y;
    gTasks[taskId].data[tZaehler] = 0;
}
