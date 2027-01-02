// Die Stille Kueste (v2.7): KIRCHTURM von RUNGHOLT, Arena 5 mit SMILLA. Raetsel mit Ebbe und Flut.
// Die Sielraeder schalten VAR_KIRCHTURM_EBBE um; Kirchturm_Gezeiten tauscht danach die Kacheln der Karte
// (Karte aus tools/claude/gen_kirchturm.py, gespeichert bei Flut):
//   Becken: Flut Wasser (gesperrt)  <-> Ebbe Schlick (begehbar)
//   Bohlen: Flut Bohlen (begehbar)  <-> Ebbe Grube (gesperrt)
#include "global.h"
#include "event_data.h"
#include "fieldmap.h"
#include "constants/vars.h"

#define MT_BECKEN_FLUT 0x170
#define MT_BECKEN_EBBE 0x116
#define MT_BOHLEN_FLUT 0x1AB
#define MT_BOHLEN_EBBE 0x1A9

void Kirchturm_Gezeiten(void)
{
    bool32 ebbe = VarGet(VAR_KIRCHTURM_EBBE) != 0;
    s32 x, y;

    for (y = 0; y < gMapHeader.mapLayout->height; y++)
    {
        for (x = 0; x < gMapHeader.mapLayout->width; x++)
        {
            u32 id = MapGridGetMetatileIdAt(x + MAP_OFFSET, y + MAP_OFFSET);
            if (ebbe && id == MT_BECKEN_FLUT)
                MapGridSetMetatileIdAt(x + MAP_OFFSET, y + MAP_OFFSET, MT_BECKEN_EBBE);
            else if (ebbe && id == MT_BOHLEN_FLUT)
                MapGridSetMetatileIdAt(x + MAP_OFFSET, y + MAP_OFFSET, MT_BOHLEN_EBBE | MAPGRID_COLLISION_MASK);
            else if (!ebbe && id == MT_BECKEN_EBBE)
                MapGridSetMetatileIdAt(x + MAP_OFFSET, y + MAP_OFFSET, MT_BECKEN_FLUT | MAPGRID_COLLISION_MASK);
            else if (!ebbe && id == MT_BOHLEN_EBBE)
                MapGridSetMetatileIdAt(x + MAP_OFFSET, y + MAP_OFFSET, MT_BOHLEN_FLUT);
        }
    }
}
