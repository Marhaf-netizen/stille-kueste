#!/bin/bash
E=/home/claude/tools/emu.sh
$E start "$1"; sleep 6; $E key Return; sleep 2; $E key Return; sleep 2; $E key x; sleep 6
for i in $(seq 1 26); do $E key x; sleep 1.5; done; $E key Return; sleep 1; $E key x; sleep 2.5
for i in $(seq 1 14); do $E key x; sleep 1.5; done; sleep 3
for i in $(seq 1 27); do $E key x; sleep 1.5; done
for i in 1 2 3 4 5 6; do $E key Down 0.25; done; sleep 1
for i in $(seq 1 10); do $E key Left 0.25; done; sleep 1
