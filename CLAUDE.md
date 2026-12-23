# Die Stille Küste – Arbeitsanweisung für Claude

Dies ist ein deutscher Pokémon-ROM-Hack auf Basis von pokeemerald-expansion.
Die inhaltliche Vorgabe steht in `docs/SPIELBIBEL.md`. Sie ist verbindlich:
Story, Orte, Figuren, Balancing und die Roadmap mit den Aufgabenpaketen.
Ab Paket v1.3 (Akt 1 des vollen Spiels) stehen Story, Orte, Figuren und
Balancing in `docs/SPIELBIBEL_VOLL.md`; diese Datei vor jedem Paket mitlesen.

## Arbeitsweise pro Sitzung

1. `docs/SPIELBIBEL.md` lesen und das erste offene Paket (`- [ ]`) unter
   „Roadmap und Aufgabenpakete“ wählen. Nur dieses Paket bearbeiten.
2. Umgebung einrichten (siehe unten) und einmal bauen.
3. Paket umsetzen. Alle Texte, die der Spieler sieht, auf Deutsch,
   höchstens 32 Zeichen pro Zeile.
4. Testen: im Emulator vom Spielstart bis zur neuen Szene spielen und
   Screenshots prüfen. Neue Karten vorher mit `tools/claude/render_map.py` rendern.
5. Fertig heißt: baut fehlerfrei, läuft im Emulator, Texte deutsch.
6. In `docs/SPIELBIBEL.md` das Paket abhaken, neu belegte Variablen und Flags
   unter „Technik und Konventionen“ eintragen, Stand der Orte aktualisieren.
7. Commit mit kurzer deutscher Nachricht (Version im Text, z. B. „v0.4: …“), push auf `main`. Tags werden vom Proxy abgelehnt, daher keine Tags.
8. Die gebaute ROM als `Stille_Kueste_vX.Y.gba` an den Nutzer schicken
   und in 3–5 Sätzen sagen, was neu ist und was offen blieb.

Entscheidungen, die die Story oder die Bibel ändern würden, nicht selbst
treffen: als offene Frage in die Tabelle „Offene Entscheidungen“ eintragen
und mit dem Vorschlag weiterbauen.

## Umgebung

```bash
apt-get update && apt-get install -y gcc-arm-none-eabi binutils-arm-none-eabi \
  libpng-dev mgba-sdl xvfb xdotool imagemagick
make -j2            # dauert beim ersten Mal ca. 5 Minuten
```

Ergebnis: `pokeemerald.gba` (32 MB).

## Testwerkzeuge (`tools/claude/`)

- `emu.sh start ROM` startet mGBA auf einem virtuellen Bildschirm.
  `emu.sh key x|z|Return|Up|Down|Left|Right [Sekunden]` drückt Tasten
  (x = A, z = B, Return = Start). `emu.sh shot NAME` speichert einen
  Screenshot nach `/home/claude/shots/NAME.png`. `emu.sh stop` beendet alles.
- `replay_to_beach.sh ROM` spielt Intro und Startszene automatisch durch
  (Timing kann abweichen, mit Screenshots kontrollieren).
- `headless/durchspielen.py` spielt ohne Fenster in wenigen Minuten alles durch
  (Bauanleitung in `headless/gba.py`); bevorzugt vor `emu.sh` nutzen.
- `render_map.py ROOT LAYOUT_ID OUT.png [--grid]` rendert eine Karte;
  `--grid` markiert Kollisionen rot.
- `tr_core.py`, `tr_battle.py`: bereits angewendete Übersetzungen als Referenz.

Savestates sind nach einem Neubau nicht kompatibel, immer neu durchspielen.

## Wichtige Stellen im Code

- Intro-Texte: `data/text/birch_speech.inc`
- Startort: `src/new_game.c` (`WarpToTruck`)
- Startszene: `data/maps/DewfordTown_House2/scripts.inc`
- Strand: `data/maps/GrauwasserStrand/`, `data/layouts/GrauwasserStrand/`
- Neue Kartenskripte in `data/event_scripts.s` einbinden.
- Trainer: `src/data/trainers.party`; Klassennamen in `src/battle_main.c`
- Kampftexte: `src/battle_message.c`; Systemtexte: `src/strings.c`
