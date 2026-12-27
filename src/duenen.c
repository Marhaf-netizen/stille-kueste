// Die Stille Kueste (v2.5.1): WANDERDUENEN, CHEMIKER MAIK.
#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"

// special: VAR_RESULT = TRUE, wenn die Figur mit der lokalen ID VAR_0x8004 auf der Karte geladen ist.
// Ein Spielstand von vor v2.5.1 in WATTENHAVEN kennt MAIK noch nicht (Figurenliste aus dem Spielstand).
void Duenen_FigurDa(void)
{
    gSpecialVar_Result = GetObjectEventIdByLocalId(gSpecialVar_0x8004) < OBJECT_EVENTS_COUNT;
}
