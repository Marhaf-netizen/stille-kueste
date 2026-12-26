#!/bin/bash
# v2.3.15: baut die Test-ROM fuer vater_test.py nach /tmp/v2315t.gba und stellt den Baum wieder her.
# In der Test-ROM liest src/vater_mon.c bei jeder Suche gVaterTest (vom Testskript per RAM gesetzt):
# 1 = POKEMON des Vaters wird KINGLER, 2 = wird KRABBY, 3 = verliert das Merkmal und bekommt einen
# fremden Originaltrainer (wie ein selbst gefangenes KRABBY); danach wird das Team geheilt. gVaterTestArt = Art des gefundenen (0 = keins).
# gVaterTestWeg: 1 = ueber das Merkmal gefunden, 2 = ueber den Altstand (dann nachgeruestet).
# gVaterTestWarp (src/overworld.c) = {Gruppe+1, Nummer, x, y}: Sprung auf eine Karte, sobald der Spieler frei ist.
set -e
cd "$(dirname "$0")/../../.."
cp src/vater_mon.c /tmp/vater_mon.c.bak; cp src/overworld.c /tmp/overworld.c.bak
python3 - <<'P'
p='src/overworld.c'; s=open(p).read()
s=s.replace('''void CB1_Overworld(void)
{
''', '''EWRAM_DATA u8 gVaterTestWarp[4] = {0};   // Test-ROM: Gruppe+1, Nummer, x, y; Sprung, sobald frei
void CB1_Overworld(void)
{
    if (gVaterTestWarp[0] != 0 && gMain.callback2 == CB2_Overworld && !ArePlayerFieldControlsLocked())
    {
        SetWarpDestination(gVaterTestWarp[0] - 1, gVaterTestWarp[1], WARP_ID_NONE, gVaterTestWarp[2], gVaterTestWarp[3]);
        gVaterTestWarp[0] = 0;
        DoWarp();
        ResetInitialPlayerAvatarState();
        return;
    }
''',1)
open(p,'w').write(s)
P
python3 - <<'P'
p='src/vater_mon.c'; s=open(p).read()
s=s.replace('static struct BoxPokemon *Finde(bool32 *imTeam)\n{', '''void HealPlayerParty(void);
EWRAM_DATA u8 gVaterTest = 0;
EWRAM_DATA u16 gVaterTestArt = 0;
EWRAM_DATA u8 gVaterTestWeg = 0;   // 1 = ueber das Merkmal gefunden, 2 = ueber den Altstand
static struct BoxPokemon *FindeEcht(bool32 *imTeam);
static struct BoxPokemon *Finde(bool32 *imTeam)
{
    struct BoxPokemon *mon = FindeEcht(imTeam);
    if (mon != NULL && gVaterTest != 0)
    {
        u32 art = gVaterTest == 1 ? SPECIES_KINGLER : SPECIES_KRABBY;
        u32 nein = FALSE, fremd = 12345;
        if (gVaterTest == 3)
        {
            SetBoxMonData(mon, MON_DATA_MODERN_FATEFUL_ENCOUNTER, &nein);
            SetBoxMonData(mon, MON_DATA_OT_ID, &fremd);
        }
        else
        {
            SetBoxMonData(mon, MON_DATA_SPECIES, &art);
        }
        if (*imTeam)
            CalculateMonStats((struct Pokemon *)mon);
        gVaterTest = 0;
        HealPlayerParty();
        mon = FindeEcht(imTeam);
    }
    gVaterTestArt = mon != NULL ? GetBoxMonData(mon, MON_DATA_SPECIES) : 0;
    return mon;
}
static struct BoxPokemon *FindeEcht(bool32 *imTeam)
{
    gVaterTestWeg = 1;''',1)
s=s.replace('            SetBoxMonData(mon, MON_DATA_MODERN_FATEFUL_ENCOUNTER, &an);\n', '            gVaterTestWeg = 2;\n            SetBoxMonData(mon, MON_DATA_MODERN_FATEFUL_ENCOUNTER, &an);\n', 1)
open(p,'w').write(s)
P
make -j8 > /tmp/buildt.log 2>&1 || { cp /tmp/vater_mon.c.bak src/vater_mon.c; cp /tmp/overworld.c.bak src/overworld.c; tail /tmp/buildt.log; exit 1; }
cp pokeemerald.gba /tmp/v2315t.gba; cp pokeemerald.elf /tmp/v2315t.elf
cp /tmp/vater_mon.c.bak src/vater_mon.c; cp /tmp/overworld.c.bak src/overworld.c; touch src/vater_mon.c src/overworld.c
echo TESTROM OK
