// Headless-GBA fuer automatische Tests (libmgba). Befehle ueber stdin:
//   r N          N Frames laufen lassen
//   k MASK N     Tasten (GBA-Bitmaske) N Frames halten, danach loslassen
//   s DATEI.ppm  Bildschirmfoto
//   m ADR N      N Bytes lesen (hex)
//   w ADR BYTE   Byte schreiben
//   F / G DATEI Savestate in Datei sichern / laden (nur fuer dieselbe ROM)
//   S N / L N    Savestate im Speicher sichern / laden (N = 0..15)
#include <mgba/core/core.h>
#include <mgba/core/log.h>
#include <mgba/core/config.h>
#include <mgba/core/serialize.h>
#include <mgba-util/vfs.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdarg.h>
#include <fcntl.h>
static void nolog(struct mLogger *l, int c, enum mLogLevel v, const char *f, va_list a) {}
static struct mLogger lg = { .log = nolog };
static color_t buf[240 * 160];
int main(int argc, char **argv)
{
    char line[512], path[400];
    static void *st[16];
    struct mCore *c = mCoreFind(argv[1]);
    mLogSetDefaultLogger(&lg);
    if (!c) return 1;
    c->init(c);
    mCoreInitConfig(c, NULL);
    c->setVideoBuffer(c, buf, 240);
    mCoreLoadFile(c, argv[1]);
    if (argc > 2) c->loadSave(c, VFileOpen(argv[2], O_RDWR | O_CREAT));
    c->reset(c);
    size_t sz = c->stateSize(c);
    while (fgets(line, sizeof line, stdin)) {
        unsigned a = 0, b = 0;
        switch (line[0]) {
        case 'r': a = atoi(line + 1); while (a--) c->runFrame(c); puts("ok"); break;
        case 'k': sscanf(line + 1, "%u %u", &a, &b); c->setKeys(c, a); while (b--) c->runFrame(c); c->setKeys(c, 0); puts("ok"); break;
        case 's': {
            sscanf(line + 1, "%399s", path);
            FILE *f = fopen(path, "wb");
            fprintf(f, "P6 240 160 255\n");
            for (int i = 0; i < 240 * 160; i++) {
                unsigned v = buf[i];
#ifdef COLOR_16_BIT
                fputc((v & 31) << 3, f); fputc(((v >> 5) & 31) << 3, f); fputc(((v >> 10) & 31) << 3, f);
#else
                fputc(v & 255, f); fputc((v >> 8) & 255, f); fputc((v >> 16) & 255, f);
#endif
            }
            fclose(f); puts("ok"); break; }
        case 'm': sscanf(line + 1, "%x %u", &a, &b); for (unsigned i = 0; i < b; i++) printf("%02x", c->busRead8(c, a + i)); puts(""); break;
        case 'w': sscanf(line + 1, "%x %x", &a, &b); c->busWrite8(c, a, b); puts("ok"); break;
        case 'S': a = atoi(line + 1); if (!st[a]) st[a] = malloc(sz); c->saveState(c, st[a]); puts("ok"); break;
        case 'F': { sscanf(line + 1, "%399s", path); void *t = malloc(sz); c->saveState(c, t);
            FILE *f = fopen(path, "wb"); fwrite(t, 1, sz, f); fclose(f); free(t); puts("ok"); break; }
        case 'G': { sscanf(line + 1, "%399s", path); void *t = malloc(sz); FILE *f = fopen(path, "rb");
            if (f) { if (fread(t, 1, sz, f) == sz) c->loadState(c, t); fclose(f); } free(t); puts("ok"); break; }
        case 'L': a = atoi(line + 1); c->loadState(c, st[a]); puts("ok"); break;
        }
        fflush(stdout);
    }
}
