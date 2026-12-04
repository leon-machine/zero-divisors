import yaml,os,sys,collections,pickle
S='store/claims'
cache='/tmp/tb_graph.pkl'
if os.path.exists(cache): g,meta=pickle.load(open(cache,'rb'))
else:
    g={};meta={}
    for d in os.listdir(S):
        p=os.path.join(S,d,'entity.md')
        if not os.path.exists(p): continue
        t=open(p).read()
        if not t.startswith('---'): continue
        fm=yaml.safe_load(t.split('---',2)[1])
        ed=[]
        for dv in fm.get('derivations') or []:
            for k in ('uses','assumes'):
                for u in dv.get(k) or []:
                    ed.append((str(u).split('@')[0],k))
        g[d]=ed; meta[d]=(fm.get('status'),fm.get('title'),fm.get('subject'))
    pickle.dump((g,meta),open(cache,'wb'))
def path(src,tgt='sheaf.tameness'):
    prev={src:None};q=collections.deque([src])
    while q:
        x=q.popleft()
        if x==tgt:
            out=[];
            while x: out.append(x); x=prev[x]
            return out[::-1]
        for y,_ in g.get(x,[]):
            if y not in prev: prev[y]=x;q.append(y)
if __name__=='__main__':
    for s in sys.argv[1:]:
        print(s,'\n   ',' -> '.join(path(s) or ['NONE']))
