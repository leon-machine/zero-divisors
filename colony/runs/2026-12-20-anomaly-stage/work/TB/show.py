#!/usr/bin/env python3
"""show.py <id> [section ...] [--max N]: print status/version/links and chosen sections of a stored entity."""
import sys, os, re, glob
args=[a for a in sys.argv[1:] if not a.startswith('--')]
mx=4000
for a in sys.argv[1:]:
    if a.startswith('--max='): mx=int(a[6:])
eid=args[0]; secs=args[1:] or ['one-liner']
base=None
for root in ('store/claims','store/objects','store/predictions','store/questions','store/notes'):
    p=os.path.join(root,eid,'entity.md')
    if os.path.exists(p): base=p;break
if base is None:
    c=glob.glob('store/*/'+eid+'/entity.md')+glob.glob('store/*/'+eid+'.md')
    if not c: print('NOT FOUND',eid); sys.exit(1)
    base=c[0]
t=open(base).read()
m=re.match(r'---\n(.*?)\n---\n(.*)',t,re.S)
fm,body=m.group(1),m.group(2)
keep=[]
on=False
for line in fm.split('\n'):
    if re.match(r'(id|version|title|status|subject|kind|tags):',line): keep.append(line); on=False
    elif re.match(r'(derivations|kill|kill_condition|tests|contradicts|supports|kills|foundation|refuted_by|imported_from|statuses|namesakes):',line): keep.append(line); on=True
    elif re.match(r'\S',line): on=False
    elif on: keep.append(line)
print('\n'.join(keep))
parts=re.split(r'\n## ',('\n'+body))
for p in parts:
    name=p.split('\n',1)[0].strip()
    if name in secs or 'all' in secs:
        txt=p.split('\n',1)[1] if '\n' in p else ''
        print('## '+name+' ['+str(len(txt))+' chars]'); print(txt[:mx])
