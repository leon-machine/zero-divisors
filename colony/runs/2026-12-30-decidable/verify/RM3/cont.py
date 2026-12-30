"""Continuation from sampled / certified fitting points: minimise m1 at growing norm cap (stored branch); lower rho at m1<=0.09."""
import numpy as np, sys
sys.path.insert(0,'verify/RM3')
from wide import *
from scipy.optimize import minimize
def cons(x,sg,cap,acap=1.0):
    rho=sg*np.exp(x[6]); o=obs(x[:3],x[3:6],rho); c=[]
    for v,(l,h) in zip(o,W): c+= [(v-l)/(h-l),(h-v)/(h-l)]
    c.append(cap-nB(x[3:6])); c.append(acap-abs(np.linalg.eigvalsh(x[0]*E+x[1]*O1+x[2]*O2)).max())
    return np.array(c)
def go(x,sg,cap,obj,extra=None):
    con=[{'type':'ineq','fun':lambda x:cons(x,sg,cap)}]
    if extra: con.append({'type':'ineq','fun':extra})
    r=minimize(obj,x,method='SLSQP',constraints=con,options=dict(maxiter=400,ftol=1e-12))
    ok=cons(r.x,sg,cap).min()>-1e-6 and (extra is None or np.min(extra(r.x))>-1e-6)
    return r.x,ok
def light(sg): return lambda x: obs(x[:3],x[3:6],sg*np.exp(x[6]))[6]
s=np.vstack([np.load('work/QA/gs_NO_uni_1.npy'),np.load('work/QA/gs_NO_uni_11.npy')])
s=s[(s[:,9]==0)]; s=s[np.argsort(s[:,7])]; rng=np.random.default_rng(5)
seeds=np.vstack([s[:20],s[rng.integers(0,len(s),60)]])
print('STORED BRANCH, min m1 by norm cap')
pool=[np.r_[z[:6],np.log(-z[6])] for z in seeds]
for cap in (1,1.1,1.25,1.5,2,2.5,3,4,6):
    new=[]
    for x in pool:
        for amp in (0,.02):
            try: y,ok=go(x+amp*rng.normal(size=7),-1,cap,light(-1))
            except Exception: continue
            if ok and y[0]>.2: new.append((light(-1)(y),y))
    if not new: print(cap,'none'); continue
    new.sort(key=lambda t:t[0]); pool=[y for _,y in new[:12]]+[x for x in pool[:3]]
    m,y=new[0]; print(cap,'m1 %.5f'%m,'norm %.4f rho %.3f'%(nB(y[3:6]),-np.exp(y[6])),y[:6].round(5),np.round(obs(y[:3],y[3:6],-np.exp(y[6])),5),flush=True)
print('POSITIVE rho, m1<=0.09: lowest rho by norm cap, from the certified point (e)')
P=[np.r_[-.142321,.365381,.252474,-.72,.31611,.62497,np.log(1000.)],np.r_[-.141941,.366129,.252897,-.25,.11134,.21895,np.log(1e4)]]
for cap in (1,1.23,1.5,2,2.5,3,4,6,10):
    new=[]
    for x in P:
        for amp in (0,.01,.03,.03):
            try: y,ok=go(x+amp*rng.normal(size=7),1,cap,lambda x:x[6],lambda x:.09-light(1)(x))
            except Exception: continue
            if ok: new.append((y[6],y))
    if not new: print(cap,'none'); continue
    new.sort(key=lambda t:t[0]); P=[y for _,y in new[:8]]+P[:2]
    m,y=new[0]; print(cap,'rho %.2f'%np.exp(m),'norm %.4f'%nB(y[3:6]),y[:6].round(5),np.round(obs(y[:3],y[3:6],np.exp(m)),5),flush=True)
