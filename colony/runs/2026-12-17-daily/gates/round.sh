#!/bin/bash
# usage: round.sh <tag>   central gates on every entity of the run, one at a time
cd /home/claude/zero-divisors
G=colony/runs/2026-12-17-daily/gates
tag=$1
rm -f $G/$tag-round.done
while read n id; do
  nice -n 5 python3 -m tp.lint $id --store store > $G/$tag-lint-$n.log 2>&1; echo "exit $?" >> $G/$tag-lint-$n.log
  nice -n 5 python3 -m tp.checkone $id --store store > $G/$tag-checkone-$n.log 2>&1; echo "exit $?" >> $G/$tag-checkone-$n.log
  nice -n 5 python3 -m tp.mutants $id --store store > $G/$tag-mutants-$n.log 2>&1; echo "exit $?" >> $G/$tag-mutants-$n.log
  nice -n 5 python3 colony/check4.py store/claims/$id > $G/$tag-check4-$n.log 2>&1; echo "exit $?" >> $G/$tag-check4-$n.log
done < $G/ids.txt
nice -n 5 python3 -m tp check --store store --layers 1,2,3 --keep-going --author leon > $G/$tag-l123.log 2>&1; echo "exit $?" >> $G/$tag-l123.log
touch $G/$tag-round.done
