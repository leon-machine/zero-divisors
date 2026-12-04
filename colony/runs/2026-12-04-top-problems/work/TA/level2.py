import yaml, glob, json, re, collections
W='colony/runs/2026-12-04-top-problems/work/TA/'
D=json.load(open(W+'deps.json')); direct=set(D['direct']); C=set(D['cone'])
ents={}
for f in glob.glob('store/claims/*/entity.md'):
    s=open(f).read(); d=yaml.safe_load(s.split('\n---',1)[0][3:]); ents[d['id']]=(d,s)
def prem(d):
    r=set()
    for der in d.get('derivations') or []:
        for x in (der.get('uses') or [])+(der.get('assumes') or []): r.add(x.split('@')[0])
    return r
lvl2=collections.defaultdict(set)
for i in C-direct:
    p=prem(ents[i][0])&direct
    if p: lvl2[i]=p
print('level-2 entities', len(lvl2))
bydep=collections.Counter()
for i,p in lvl2.items():
    for x in p: bydep[x]+=1
for x,n in bydep.most_common(): print(n,x)
print()
for i in sorted(lvl2):
    d=ents[i][0]
    print(f"{i} | {d['status']} | {d.get('subject')} | {d['title'][:80]} <= {', '.join(sorted(x.split('.',1)[1][:28] for x in lvl2[i]))}")
json.dump({k:sorted(v) for k,v in lvl2.items()}, open(W+'lvl2.json','w'), indent=0)
