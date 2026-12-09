import re,sys,os
pat=re.compile(r'I_\{?4\}?')
for i in sys.argv[2:]:
    print('=====',i); seen=set(); k=0
    for fn in ('entity.md','proof-main.tex'):
        p=f'store/claims/{i}/{fn}'
        if not os.path.exists(p): continue
        for n,l in enumerate(open(p),1):
            if l.lstrip().startswith(('note:','role:','defect:')): continue
            last=-1
            for m in pat.finditer(l):
                if m.start()<last: continue
                s=l[max(0,m.start()-80):m.end()+80].strip(); last=m.end()+80
                key=re.sub(r'\W','',s)[15:55]
                if key in seen: continue
                seen.add(key); k+=1
                if k<=int(sys.argv[1]): print(f' {fn[0]}{n}: {s}')
