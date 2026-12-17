#!/bin/bash
# Spielt bis Grauwasser am Abend (v0.5): Intro, Haus, Strand, Marin-Kampf, Sonnenuntergang.
# Timing kann abweichen, mit Screenshots kontrollieren.
E="$(dirname "$0")/emu.sh"
bash "$(dirname "$0")/replay_to_beach.sh" "$1" >/dev/null 2>&1
for i in $(seq 1 18); do $E key x; sleep 1.2; done          # Rest der Hausszene
for i in 1 2 3 4; do $E key Down 0.25; done; sleep 2        # raus nach Grauwasser
for i in 1 2; do $E key Down 0.25; done
for i in $(seq 1 12); do $E key Left 0.25; done; sleep 1    # zum Strand, Marin
for i in $(seq 1 95); do $E key x; sleep 1.2; done          # Dialog, Kampf, Sonnenuntergang
sleep 2; $E key Right 0.25; $E key Right 0.25; sleep 2      # zurueck nach Grauwasser
for i in 1 2 3; do $E key x; sleep 1.3; done; sleep 1      # Abendtext
