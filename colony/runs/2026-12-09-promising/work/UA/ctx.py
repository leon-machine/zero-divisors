import re,sys,os
ids=[l.strip() for l in open('colony/runs/2026-12-09-promising/work/UA/mine.txt')]
lo,hi=int(sys.argv[1]),int(sys.argv[2])
pat=re.compile(r'e\^\{-?\s*I_\{?4\}?\s*\\?(theta|alpha|phi|chi|varphi|vartheta)|span\}?\\?\{1,\s*I_\{?4\}?\\?\}|(?i:gauge-invariant quasi-free)|(?i:I_\{?4\}?.{0,80}(massive|\bmass\b|Dirac)|(massive|\bmass\b|Dirac).{0,80}I_\{?4\}?)')
W=int(sys.argv[3]) if len(sys.argv)>3 else 110
for n,i in enumerate(ids[lo:hi],lo):
    print(f'## {n} {i}')
    for f in ('entity.md','proof-main.tex'):
        p='store/claims/'+i+'/'+f
        if not os.path.exists(p): continue
        for ln,l in enumerate(open(p),1):
            for m in pat.finditer(l):
                s=max(0,m.start()-W); e=min(len(l),m.end()+W)
                print(f' {f[0]}{ln}: {l[s:e].strip()}')
