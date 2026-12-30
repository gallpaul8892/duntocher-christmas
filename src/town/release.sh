#!/bin/bash
# town/release.sh "message": copies the finished game into the repo, pushes, and lists what changed for the artifact
set -e; G=/home/claude/game; D=${D:-/home/claude/bankies-world}; cd $D; git pull -q origin main || true
cp $G/index.html .; cp $G/src/* src/; mkdir -p real src/town/gen; for f in $G/town/out/*.{bin,webp,json,jpg}; do [ -f "$f" ] && { cmp -s "$f" real/$(basename $f) || cp "$f" real/; }; done
[ -d $G/town/out/m ] && { rm -rf real/m; cp -r $G/town/out/m real/m; }
[ -n "$NOROOMS" ] || for f in $G/rooms/ship/*; do b=$(basename $f); cmp -s "$f" real/$b || cp "$f" real/; done; for f in real/k_*.bin; do [ -f $G/rooms/ship/$(basename $f) ] || rm -f $f; done; rm -f real/m_*.bin real/p_*.bin real/g_*.webp real/far_*.bin real/map.webp; mkdir -p src/rooms/tex; cp $G/rooms/*.py src/rooms/; cp $G/rooms/tex/*.png src/rooms/tex/
for f in $G/real/out/t_*.webp $G/real/out/n_*.jpg $G/real/out/sky.webp $G/real/out/nsky.webp; do b=$(basename $f); [ -f $G/town/out/$b ] || cmp -s "$f" real/$b || cp "$f" real/; done
cp $G/town/*.{js,py,sh,md} src/town/ 2>/dev/null || true; cp $G/town/gen/*.{py,sh,c,json} src/town/gen/
A=$(git log -1 --format='%an'); E=$(git log -1 --format='%ae'); git add -A; git diff --cached --name-only | grep -v "^src/" > /tmp/changed.txt || true; git -c user.name="$A" -c user.email="$E" commit -qm "$1" && git push -q origin HEAD:main; git log --oneline -1; wc -l < /tmp/changed.txt; du -sh real | cut -f1
