#!/bin/bash
# usage: perturb.sh <tag> <entity-id> <python-regex-old> <new>   (one literal replacement, must match exactly once)
LAB=/home/claude/phys-graph
tag=$1; id=$2
mkdir -p $tag
python3 - "$LAB/store/claims/$id/check.py" "$tag/check.py" "$3" "$4" <<'PY'
import sys
src=open(sys.argv[1]).read()
old,new=sys.argv[3],sys.argv[4]
n=src.count(old)
assert n==1, f"pattern occurs {n} times"
open(sys.argv[2],'w').write(src.replace(old,new))
PY
[ $? -eq 0 ] || { echo "$tag: PATTERN ERROR"; exit 1; }
echo "--- $tag: '$3' -> '$4'"
(cd $LAB && nice -n 5 python3 colony/runcheck.py colony/runs/2026-12-04-top-problems/verify/RSK/$tag/check.py 2>&1 | grep -E '^(PASS|FAIL|ERROR) check_' | cut -c1-100)
