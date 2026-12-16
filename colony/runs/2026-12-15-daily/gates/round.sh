#!/bin/bash
# usage: round.sh <prefix>   runs lint and check4 on every entity, one at a time
cd /home/claude/zero-divisors
G=colony/runs/2026-12-15-daily/gates
while read tag id; do
  nice -n 5 python3 -m tp.lint $id --store store > $G/$1lint-$tag.log 2>&1
  nice -n 5 python3 colony/check4.py store/claims/$id > $G/$1check4-$tag.log 2>&1
  echo "$tag check4 exit $?" >> $G/$1round.status
done < $G/ids.txt
touch $G/$1round.done
