import re,sys,os
ids=open(os.path.join(os.path.dirname(__file__),'mine.txt')).read().split()
lo,hi=int(sys.argv[1]),int(sys.argv[2]); ctx=int(sys.argv[3]); mx=int(sys.argv[4]); tier=sys.argv[5]
pat=re.compile(r'I_\{?4\}?|gauge-invariant quasi-free',re.I)
hot=re.compile(r'Dirac|massive|m_\{?0\}?\b|gauge-invariant quasi-free|quasi-free|spinor|one-particle|m > 0|mass m',re.I)
for i in ids[lo:hi]:
    txt=''.join(open(f'store/claims/{i}/{fn}').read() for fn in ('entity.md','proof-main.tex') if os.path.exists(f'store/claims/{i}/{fn}'))
    ishot=bool(re.search(r'Dirac|massive|gauge-invariant quasi-free|m_\{?0\}?\b',txt))
    if (tier=='hot')!=ishot: continue
    print('=====',i)
    seen=set(); out=[]
    for fn in ('entity.md','proof-main.tex'):
        p=f'store/claims/{i}/{fn}'
        if not os.path.exists(p): continue
        for n,l in enumerate(open(p),1):
            if l.lstrip().startswith(('note:','role:','- note','evidence:','defect:')) : continue
            last=-1
            for m in pat.finditer(l):
                if m.start()<last: continue
                s=l[max(0,m.start()-ctx):m.end()+ctx].strip()
                last=m.end()+ctx
                key=re.sub(r'\W','',s)[15:60]
                if key in seen: continue
                seen.add(key)
                sc=(2 if hot.search(s) else 0)+(1 if re.search(r'e\^\{-?\\?p?m?\s*I_|span',s) else 0)
                out.append((-sc,len(out),f' {fn[0]}{n}: {s}'))
    out.sort()
    for o in sorted(out[:mx],key=lambda t:t[1]): print(o[2])
