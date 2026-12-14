#!/bin/bash
# usage: gc.sh id [section ...]   prints sections of entity.md (default: formal)
cd /home/claude/zero-divisors
f=store/claims/$1/entity.md
shift
secs="${@:-formal}"
python3 - "$f" $secs <<'P'
import sys,re
t=open(sys.argv[1]).read()
parts=re.split(r'^## (\w[\w-]*)\s*$', t, flags=re.M)
head=parts[0]
m=re.search(r'^title: (.*)$',head,re.M); print('TITLE:',m.group(1) if m else '')
m=re.search(r'^status: (.*)$',head,re.M); print('STATUS:',m.group(1) if m else '', '| version', re.search(r'^version: (.*)$',head,re.M).group(1))
d={parts[i]:parts[i+1] for i in range(1,len(parts)-1,2)}
for s in sys.argv[2:]:
    if s=='head': print(head)
    else: print('##',s); print(d.get(s,'(none)').strip())
P
