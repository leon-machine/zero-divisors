import re,sys,os
ids=[l.strip() for l in open('colony/runs/2026-12-09-promising/work/UA/mine.txt')]
pats={'ph':r'e\^\{-?\s*I_\{?4\}?\s*\\?(theta|alpha|phi|chi|varphi|vartheta)','sp':r'span\}?\\?\{1,\s*I_\{?4\}?\\?\}','gi':r'(?i)gauge-invariant quasi-free','nm':r'(?i)I_\{?4\}?.{0,80}(massive|\bmass\b|Dirac)|(massive|\bmass\b|Dirac).{0,80}I_\{?4\}?'}
for i in ids:
    d='store/claims/'+i
    subj='';
    c={k:0 for k in pats}; kw={k:0 for k in ['Dirac','quasi-free','Hadamard','one-particle','m_{0}','massive','Majorana','spinor']}
    for f in ('entity.md','proof-main.tex'):
        p=d+'/'+f
        if not os.path.exists(p): continue
        t=open(p).read()
        if f=='entity.md':
            m=re.search(r'^subject:\s*(\S+)',t,re.M); subj=m.group(1) if m else ''
        for k,v in pats.items(): c[k]+=len(re.findall(v,t))
        for k in kw: kw[k]+=t.count(k)
    print(i[:70].ljust(70),subj[:14].ljust(14),' '.join(f'{k}{v}' for k,v in c.items() if v),'|',' '.join(f'{k}:{v}' for k,v in kw.items() if v))
