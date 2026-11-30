import os,re,sys,ast
store=sys.argv[1]
out={}
for d in sorted(os.listdir(store+'/claims')):
    p=f'{store}/claims/{d}/entity.md'
    if not os.path.exists(p): continue
    t=open(p).read().split('\n---',1)[0]
    st=re.search(r'^status:\s*(\S+)',t,re.M); v=re.search(r'^version:\s*(\d+)',t,re.M)
    if st and st.group(1)=='postulate': out[d]=int(v.group(1))
print(len(out))
src=open(sys.argv[2]).read()
tab=ast.literal_eval(src.split('POSTULATES = ',1)[1].split('\n}\n',1)[0]+'}')
print('table',len(tab))
print('missing from table',[k for k in out if k not in tab])
print('extra in table',[k for k in tab if k not in out])
print('version diffs',[(k,out[k],tab[k][0]) for k in tab if k in out and out[k]!=tab[k][0]])
# other statuses
import collections
c=collections.Counter()
for d in os.listdir(store+'/claims'):
    p=f'{store}/claims/{d}/entity.md'
    if os.path.exists(p):
        m=re.search(r'^status:\s*(\S+)',open(p).read(),re.M)
        c[m.group(1) if m else None]+=1
print(c)
