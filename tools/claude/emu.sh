#!/bin/bash
# usage: emu.sh start ROM | key KEY [ms] | shot NAME | ff SECONDS | stop
export DISPLAY=:99
case "$1" in
 start) pkill -f "Xvfb :99"; pkill -f /usr/games/mgba; sleep 0.5
   Xvfb :99 -screen 0 480x320x24 >/dev/null 2>&1 & sleep 1
   SDL_AUDIODRIVER=dummy /usr/games/mgba -2 "$2" >/tmp/mgba.log 2>&1 & sleep 3
   xdotool search --name mGBA | head -1 > /tmp/mgba.win ;;
 key) W=$(cat /tmp/mgba.win); xdotool windowactivate --sync $W 2>/dev/null; xdotool keydown --window $W $2; sleep ${3:-0.12}; xdotool keyup --window $W $2; sleep 0.25 ;;
 ff) W=$(cat /tmp/mgba.win); xdotool keydown --window $W Tab; sleep $2; xdotool keyup --window $W Tab ;;
 shot) import -window root /home/claude/shots/$2.png ;;
 stop) pkill -f /usr/games/mgba; pkill -f "Xvfb :99" ;;
esac
