import yaml, glob, os, sys, json
T = sys.argv[1] if len(sys.argv)>1 else 'sheaf.tameness'
ents = {}
for f in glob.glob('store/claims/*/entity.md'):
    s = open(f).read()
    if not s.startswith('---'): continue
    fm = s.split('\n---',1)[0][3:]
    try: d = yaml.safe_load(fm)
    except Exception as e: print('ERR', f, e); continue
    ents[d['id']] = (d, s)
def strip(x): return x.split('@')[0]
fwd = {}
for i,(d,s) in ents.items():
    us=set(); asz=set()
    for der in d.get('derivations') or []:
        us |= {strip(x) for x in der.get('uses') or []}
        asz |= {strip(x) for x in der.get('assumes') or []}
    fo = d.get('founded_on') or []
    fwd[i] = (us, asz)
direct = {i:('assumes' if T in a else 'uses') for i,(u,a) in fwd.items() if T in u or T in a}
# future cone
rev = {}
for i,(u,a) in fwd.items():
    for x in u|a: rev.setdefault(x,set()).add(i)
def cone(x):
    seen=set(); st=[x]
    while st:
        y=st.pop()
        for z in rev.get(y,()):
            if z not in seen: seen.add(z); st.append(z)
    return seen
C = cone(T)
print('future cone', len(C), 'direct', len(direct))
for i in sorted(direct):
    d = ents[i][0]
    print(f"{direct[i]:7} {i} | v{d['version']} | {d['status']} | {d.get('subject')} | cone {len(cone(i))} | {d['title']}")
json.dump({'direct':direct,'cone':sorted(C)}, open('colony/runs/2026-12-04-top-problems/work/TA/deps.json','w'), indent=0)
