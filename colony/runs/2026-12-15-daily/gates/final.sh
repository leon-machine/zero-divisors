#!/bin/bash
cd /home/claude/zero-divisors
G=colony/runs/2026-12-15-daily/gates
rm -f $G/final.status $G/final.done
while read tag id; do
  {
  echo "== lint";     nice -n 5 python3 -m tp.lint $id --store store; echo "exit $?"
  echo "== checkone"; nice -n 5 python3 -m tp.checkone $id --store store; echo "exit $?"
  echo "== mutants";  nice -n 5 python3 -m tp.mutants $id --store store; echo "exit $?"
  echo "== check4";   nice -n 5 python3 colony/check4.py store/claims/$id; echo "exit $?"
  } > $G/final-$tag.log 2>&1
  echo "$tag done" >> $G/final.status
done < $G/ids.txt
touch $G/final.done
