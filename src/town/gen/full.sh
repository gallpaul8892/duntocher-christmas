#!/bin/bash
cd /home/claude/game/town/gen
for m in night day; do k=${m:0:1}; python3 bakeall.py $m > ../tmp/bake_$k.log 2>&1; MODE=$m python3 far.py > ../tmp/far_$k.log 2>&1; echo full $m $(date +%T) >> ../tmp/all.log; done
