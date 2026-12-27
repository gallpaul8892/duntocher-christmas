#!/bin/bash
# v.sh COLS WIDTH 'name x z yaw pitch dist' ... : shots on one sheet /tmp/s.jpg
C=$1; W=$2; shift 2; cd /home/claude/game; town/view.sh /tmp/v_ ${VW:-1200} ${VH:-700} "$@" 2>&1 | grep -v "^ \|^$\|warning" | head -${#@}0; F=(); for a in "$@"; do F+=(/tmp/v_${a%% *}.jpg); done; python3 town/sheet.py /tmp/s.jpg $C $W ${F[@]}
