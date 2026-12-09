import re,sys,os
pat=re.compile(sys.argv[1]); W=int(sys.argv[2])
for i in sys.argv[3:]:
    import glob
    ds=glob.glob('store/claims/'+i+'*')
    for d in ds:
        print('##',os.path.basename(d))
        for f in ('entity.md','proof-main.tex'):
            p=d+'/'+f
            if not os.path.exists(p): continue
            for ln,l in enumerate(open(p),1):
                last=-10**9
                for m in pat.finditer(l):
                    if m.start()-last<W: continue
                    last=m.start()
                    s=max(0,m.start()-W); e=min(len(l),m.end()+W)
                    print(f' {f[0]}{ln}: {l[s:e].strip()}')
