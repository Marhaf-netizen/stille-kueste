#ifndef GUARD_VATER_MON_H
#define GUARD_VATER_MON_H

// Stille Kueste: das POKEMON des Vaters (src/vater_mon.c)
bool32 IstVaterMon(struct Pokemon *mon);
bool32 VaterMon_IstVater(struct Pokemon *mon);   // v2.5.12: schnell genug fuer die Schadensberechnung
void Medaillon_Entfernen(void);                  // v2.5.12: fuer v3.1.1 (Beutel, PC, alle Traeger)

#endif // GUARD_VATER_MON_H
