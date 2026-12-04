import json,collections
g=json.load(open('colony/runs/2026-12-04-top-problems/work/bridge/graph.json'))
past={k:set(v) for k,v in g['past'].items()}; ass={k:set(v) for k,v in g['ass'].items()}; meta=g['meta']
fut=collections.defaultdict(set)
for a,bs in past.items():
    for b in bs: fut[b].add(a)
def cone(x,gr):
    seen=set(); st=[x]
    while st:
        y=st.pop()
        for z in gr.get(y,()):
            if z not in seen: seen.add(z); st.append(z)
    return seen
def path(a,b):
    # path from a back to b through past edges
    prev={a:None}; q=[a]
    while q:
        y=q.pop(0)
        if y==b: break
        for z in past.get(y,()):
            if z not in prev: prev[z]=y; q.append(z)
    p=[];y=b
    while y: p.append(y); y=prev.get(y)
    return p[::-1]
P='singularity.p-univalence';HE='synthesis.premise-boundary-state-regular-at-the-edge';Q='singularity.q-joint-quasi-freeness-s-wave';KF='synthesis.krein-form-premise-indefinite-inner-product-for-gauge-fields';T='sheaf.tameness';S='standard-model.slot-module-hypothesis'
FP,FH,FQ,FK,FT=[cone(x,fut) for x in (P,HE,Q,KF,T)]
print('P direct:'); 
for d in sorted(fut[P]): print('  ',d,'| in HE cone' if d in FH else '| NOT in HE cone', '| assumes' if P in ass.get(d,()) else '| uses')
print('P cone not in HE cone:',len(FP-FH))
print('Q direct:')
for d in sorted(fut[Q]): print('  ',d,'| in HE cone' if d in FH else '| NOT in HE cone')
print('Q cone not in HE cone:',len(FQ-FH))
print('KF direct:')
for d in sorted(fut[KF]): print('  ',d, 'assumes' if KF in ass.get(d,()) else 'uses')
SB='synthesis.rotation-weight-of-the-slot-operators-and-the-spin-route-to-slot-statistics'
print('SB uses',sorted(past[SB]))
for t in (P,HE,S): print(' path',path(SB,t))
KB='synthesis.positive-physical-space-is-a-rank-condition-kept-by-formal-deformations-and-lost-at-rank-drops'
for t in (T,S,KF): print(' KBpath',path(KB,t))
TBk='synthesis.kerr-ring-in-the-corank-one-profile-two-tame-annuli-joined-at-corank-two-faces'
print(' TBpath',path(TBk,T))
ws=[k for k in meta if 'wedge-reflection' in k or 'locality-of-the-attached' in k or 'spin-statistics' in k]
for w in ws: print(w,meta[w],'assumes',sorted(ass.get(w,())))
# entities whose only postulate-in-past-cone change
allp={k for k,v in meta.items() if v[0]=='postulate'}
only=[x for x in FT if (cone(x,past)&allp)=={T}]
print('entities in tameness cone whose ONLY postulate is tameness:',len(only))
print('tameness cone & no other target:',len(FT-FP-FH-FQ-FK-cone(S,fut)))
