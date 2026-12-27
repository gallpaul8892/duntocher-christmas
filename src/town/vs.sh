#!/bin/bash
# vs.sh COLS WIDTH 'Street name,frac[,side[,turn]]' ... street views
C=$1; W=$2; shift 2; cd /home/claude/game/town; A=(); i=0; while read -r l; do n=$(echo "$l" | awk '{print $(NF-2),$(NF-1),$NF}'); A+=("$(printf \\$(printf %03o $((97+i)))) $n ${P:-.03} 0"); i=$((i+1)); done < <(python3 spot.py "$@"); printf '%s\n' "$@" | nl; ./v.sh $C $W "${A[@]}"
