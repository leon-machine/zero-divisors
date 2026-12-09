import re,sys,os
ids=open(os.path.join(os.path.dirname(__file__),'mine.txt')).read().split()
lo,hi=int(sys.argv[1]),int(sys.argv[2]); ctx=int(sys.argv[3]) if len(sys.argv)>3 else 95
pat=re.compile(r'I_\{?4\}?|gauge-invariant quasi-free|gauge.invarian',re.I)
for i in ids[lo:hi]:
    print('=====',i)
    seen=set()
    for fn in ('entity.md','proof-main.tex'):
        p=f'store/claims/{i}/{fn}'
        if not os.path.exists(p): continue
        for n,l in enumerate(open(p),1):
            last=-1
            for m in pat.finditer(l):
                if m.start()<last: continue
                s=l[max(0,m.start()-ctx):m.end()+ctx].strip()
                last=m.end()+ctx
                key=re.sub(r'\W','',s)[20:80]
                if key in seen: continue
                seen.add(key)
                print(f' {fn[0]}{n}: {s}')
