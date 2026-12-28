# Die Stille Küste – Arbeitsanweisung für Claude

Dies ist ein deutscher Pokémon-ROM-Hack auf Basis von pokeemerald-expansion.
Die inhaltliche Vorgabe steht in `docs/SPIELBIBEL.md`. Sie ist verbindlich:
Story, Orte, Figuren, Balancing und die Roadmap mit den Aufgabenpaketen.
Ab Paket v1.4 (Akt 1 des vollen Spiels) stehen Story, Orte, Figuren und
Balancing in `docs/SPIELBIBEL_VOLL.md`; diese Datei vor jedem Paket mitlesen.

## Nur ein Lauf gleichzeitig (Wunsch des Nutzers, 27.12.2026)

Geplante und von Hand gestartete Läufe dürfen nie parallel arbeiten. Die Sperre ist der
Branch `lauf-sperre` auf GitHub mit genau einem leeren Commit: Nachricht „Lauf: …“ =
besetzt, „Frei: …“ = frei; die Commit-Zeit ist der Zeitpunkt. Gelöscht wird der Branch
nie (das lehnt die Umgebung ab), er wird nur mit `push -f` überschrieben.

So setzt man die Sperre auf TEXT („Lauf: <Paket>, <Datum Uhrzeit>“ bzw. „Frei: …“):
`git checkout -q --orphan lauf-sperre-neu && git rm -rfq --cached . ;
git commit -q --allow-empty -m "TEXT" && git push -q -f origin lauf-sperre-neu:lauf-sperre;
git checkout -q -f main && git branch -D -q lauf-sperre-neu`

0. **Vor allem anderen** (gleich nach dem Klonen, vor Umgebung und Build) prüfen:
   `git fetch origin && git log -1 --format='%s|%ct' origin/lauf-sperre`.
   - Beginnt die Nachricht mit „Lauf:“ und ist der Commit jünger als 4 Stunden:
     **sofort aufhören**, nichts bauen, nichts committen. Dem Nutzer nur kurz melden:
     „Ein anderer Lauf arbeitet gerade (seit HH:MM, Paket …), dieser Lauf hat nichts getan.“
   - Sonst (frei, kein Branch oder älter als 4 Stunden = abgebrochener Lauf) die Sperre
     auf „Lauf: <Paket>, <Datum Uhrzeit>“ setzen.
   - **Vor jedem Push auf `main`** erneut `git fetch origin` und prüfen, dass
     `origin/main` das eigene Paket nicht schon abgehakt hat; sonst nicht pushen,
     sondern melden.
   - **Am Ende des Laufs** (auch bei Abbruch oder Zwischenstand) die Sperre auf
     „Frei: <Paket> fertig, <Datum Uhrzeit>“ setzen.

## Arbeitsweise pro Sitzung

1. `docs/SPIELBIBEL.md` lesen und das erste offene Paket (`- [ ]`) unter
   „Roadmap und Aufgabenpakete“ wählen. Nur dieses Paket bearbeiten.
2. Umgebung einrichten (siehe unten) und einmal bauen.
3. Paket umsetzen. Alle Texte, die der Spieler sieht, auf Deutsch,
   höchstens 32 Zeichen pro Zeile.
4. Testen (sparsam, Regeln seit 26.12.2026, siehe „Testregeln“ unten): nur das
   Neue, ab einem gespeicherten Spielstand aus `tools/claude/headless/spielstaende/`.
   Neue Karten vorher mit `tools/claude/render_map.py` rendern.
5. Fertig heißt: baut fehlerfrei, läuft im Emulator, Texte deutsch.
6. In `docs/SPIELBIBEL.md` das Paket abhaken, neu belegte Variablen und Flags
   unter „Technik und Konventionen“ eintragen, Stand der Orte aktualisieren.
7. Commit mit kurzer deutscher Nachricht (Version im Text, z. B. „v0.4: …“), push auf `main`. Tags werden vom Proxy abgelehnt, daher keine Tags.
8. Die gebaute ROM als `Stille_Kueste_vX.Y.gba` an den Nutzer schicken
   und in 3–5 Sätzen sagen, was neu ist und was offen blieb.

Neue Wünsche des Nutzers „für später“ als eigenes Paket (`- [ ]`, mit Datum und
„Wunsch des Nutzers“) an der Stelle der Roadmap eintragen, wo es inhaltlich passt,
nicht einfach ans Ende, und gleich committen und pushen (Wunsch vom 27.12.2026).

Entscheidungen, die die Story oder die Bibel ändern würden, nicht selbst
treffen: als offene Frage in die Tabelle „Offene Entscheidungen“ eintragen
und mit dem Vorschlag weiterbauen.

Antworten des Nutzers auf offene Fragen (Wunsch des Nutzers, 28.12.2026): Sobald der
Nutzer in einer Sitzung eine Frage beantwortet, die Zeile in „Offene Entscheidungen“ auf
„Entschieden (Nutzer, Datum): …“ setzen. Verlangt die Antwort Arbeit an Fertigem (z. B.
anders färben, ein Vorschlag wird abgelehnt), ist das ein eigenes Paket
(`- [ ] vX.Y.Z Nachtrag: …`, mit Datum und „Entscheidung des Nutzers“) direkt hinter dem
nächsten offenen Paket der Roadmap, damit es der nächste Lauf erledigt; ist in der
Sitzung Zeit, gleich umsetzen und abhaken. Sofort committen und pushen. Jeder Lauf liest
zu Beginn die Tabelle mit: Ein „Entschieden (Nutzer …)“, das dem Stand im Spiel
widerspricht und noch kein Paket hat, bekommt eines nach dieser Regel.

## Testregeln (Wunsch des Nutzers, 26.12.2026: Ressourcen sparen)

- **Normales Paket:** Kein voller Durchlauf. Getestet wird nur das Neue mit einem
  eigenen Testskript, das von einem Spielstand aus `tools/claude/headless/spielstaende/`
  startet (`spielstand.py`: `lade`, `sichere`). Spielstände passen auch nach einem
  Neubau, Savestates (/tmp/*.state) nicht.
- **Alte Tests nur bei Bedarf:** nur die Testskripte, deren Bereich das Paket berührt
  (z. B. Funkraum, Center, Beutel, Basis, Karte). Sonst nicht.
- **Screenshots:** höchstens etwa 10 Bilder pro Paket ansehen, nur fertige Textboxen
  und ein bis zwei Bilder pro Szene, gern als Übersicht mit `montage`.
- **Am Ende jedes Pakets:** einen Spielstand direkt nach den neuen Inhalten anlegen
  (nächste Nummer, z. B. `07_wattenhaven.sav`), in `spielstaende/README.md` eintragen
  und mit committen. Muss der Testbot neue Pflicht-Szenen spielen, `durchspielen.py`
  bzw. `akt*.py` trotzdem ergänzen, aber nicht laufen lassen.
- **Prüfpaket (alle 5 Pakete, steht in der Roadmap):** voller Durchlauf mit
  `durchspielen.py` vom Intro bis zum aktuellen Story-Ende, alle Testskripte, gefundene
  Fehler beheben, alle Spielstände in `spielstaende/` aus dem Durchlauf erneuern.
- **Ausnahme:** Ändert ein Paket Startszene, Intro oder das Spielstand-Format, zusätzlich
  einmal vom Spielstart bis ins Dorf testen.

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
- `headless/spielstand.py` lädt und sichert Spielstände aus `headless/spielstaende/`
  (Start für die Tests eines Pakets).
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
