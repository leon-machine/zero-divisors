import os,re,sys,ast
store='store'
src=open(sys.argv[1]).read()
tab=ast.literal_eval(src.split('POSTULATES = ',1)[1].split('\n}\n',1)[0]+'}')
pat=re.compile(r'descen|deposit|initial data|initial slice|Cauchy|slice|primordial|spectrum|curvature perturbation|inflat|Kasner|wall',re.I)
for pid,(v,c) in sorted(tab.items(), key=lambda x:x[1][1]):
    t=open(f'{store}/claims/{pid}/entity.md').read()
    body=t.split('\n---',1)[1] if '\n---' in t else t
    hits=sorted(set(m.group(0).lower() for m in pat.finditer(body)))
    if c!='D' and hits: print(c,pid,hits)
