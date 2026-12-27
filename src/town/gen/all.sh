#!/bin/bash
# all.sh night|day [fast] : geometry, light, far view, for the whole town
cd /home/claude/game/town/gen; m=$1; k=${m:0:1}; f=$2
python3 genall.py $m > ../tmp/gen_$k.log 2>&1; python3 bakeall.py $m $f > ../tmp/bake_$k.log 2>&1; MODE=$m python3 far.py > ../tmp/far_$k.log 2>&1; echo done $m $(date +%T) >> ../tmp/all.log
