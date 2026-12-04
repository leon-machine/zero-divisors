import os,re,sys,yaml,json,collections
S='store/claims'
past=collections.defaultdict(set); ass=collections.defaultdict(set); meta={}
for d in os.listdir(S):
    p=os.path.join(S,d,'entity.md')
    if not os.path.exists(p): continue
    t=open(p).read()
    m=re.match(r'---\n(.*?)\n---\n',t,re.S)
    try: fm=yaml.safe_load(m.group(1))
    except Exception as e: continue
    meta[d]=(fm.get('status'),fm.get('version'),fm.get('kind'))
    for dv in fm.get('derivations') or []:
        for k in ('uses','assumes'):
            for u in dv.get(k) or []:
                u=str(u).split('@')[0]; past[d].add(u)
                if k=='assumes': ass[d].add(u)
fut=collections.defaultdict(set)
for a,bs in past.items():
    for b in bs: fut[b].add(a)
def cone(x,g):
    seen=set(); st=[x]
    while st:
        y=st.pop()
        for z in g.get(y,()):
            if z not in seen: seen.add(z); st.append(z)
    return seen
json.dump({'past':{k:sorted(v) for k,v in past.items()},'ass':{k:sorted(v) for k,v in ass.items()},'meta':meta},open('colony/runs/2026-12-04-top-problems/work/bridge/graph.json','w'))
T={'tame':'sheaf.tameness','P':'singularity.p-univalence','HE':'synthesis.premise-boundary-state-regular-at-the-edge','Q':'singularity.q-joint-quasi-freeness-s-wave','KF':'synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields','S':'standard-model.slot-module-hypothesis','W':'synthesis.premise-window-reading-of-the-atom-ladders','R':'singularity.r-regularity-fixed-locus'}
F={k:cone(v,fut) for k,v in T.items()}
for k in T: print(k,meta.get(T[k]),len(F[k]),'direct',len(fut[T[k]]))
ks=list(T)
for i,a in enumerate(ks):
    for b in ks[i+1:]:
        print(a,b,'future-cone overlap',len(F[a]&F[b]))
for k in T:
    print(k,'in future cone of:',[j for j in T if T[k] in F[j]])
new=[l.strip() for l in open('colony/runs/2026-12-04-top-problems/work/bridge/new.txt')]
for n in new:
    pc=cone(n,past)
    print('\nNEW',n,meta.get(n)); print('  past cone holds targets:',[k for k in T if T[k] in pc]); print('  postulates in past cone:',sorted(x for x in pc if meta.get(x,(None,))[0]=='postulate'))
