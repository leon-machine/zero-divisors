import numpy as np, sys, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'verify/RM3')
import wide; from wide import *; from cont_lib import *; import cont_lib
from fractions import Fraction as F
wide.W[:]=[(a+.15*(b-a),b-.15*(b-a)) for a,b in [(.00483,.00484),(.0594,.0596),(.275,.345),(.435,.585),(.0203,.02376),(.073/2.55,.077/2.45)]]
def rat(x,rho): return [str(F(round(v*10**6),10**6)) for v in x[:6]]+[str(rho)]
def rep(t,x,sg): print(t,'norm %.4f'%nB(x[3:6]),'rho %.5f'%(sg*np.exp(x[6])),rat(x,F(round(sg*np.exp(x[6])*1000),1000)),np.round(obs(x[:3],x[3:6],sg*np.exp(x[6])),6),flush=True)
rng=np.random.default_rng(3)
def pushfix(x,sg,l1,obj,extra,n=8,cap=8):
    l0=x[6]
    for lr in np.linspace(l0,l1,n+1)[1:]:
        best=None
        for amp in (0,.01,.03):
            z=x+amp*rng.normal(size=7); z[6]=lr
            con=[{'type':'ineq','fun':lambda x:cons(x,sg,cap)},{'type':'ineq','fun':extra},{'type':'eq','fun':lambda x:x[6]-lr}]
            try: r=minimize(obj,z,method='SLSQP',constraints=con,options=dict(maxiter=500,ftol=1e-11))
            except Exception: continue
            if cons(r.x,sg,cap).min()>-1e-6 and np.min(extra(r.x))>-1e-6 and abs(r.x[6]-lr)<1e-6 and (best is None or obj(r.x)<obj(best)): best=r.x
        if best is None: print(' lost at rho',np.exp(lr)); return None
        x=best
    return x
N=lambda x:nB(x[3:6])
b=np.r_[.2854827,-.0127993,-.0171902,-2.6630036,.7825973,.8853333,np.log(4.702141)]
for r in (4.7,4.2,3.6,3.0): 
    y=pushfix(b,-1,np.log(r),N,lambda x:.07-light(-1)(x),4)
    if y is not None: rep('(1) stored branch',y,-1)
for s in ([-.24585,.09931,.07199,-2.19632,.68942,1.06858,np.log(15.10)],[-.14286,.36429,.25185,-1.36139,.58168,1.16026,np.log(224.98)],[-.14274,.36452,.25198,-1.08137,.47145,.93144,np.log(374.28)]):
    y=pushfix(np.array(s),1,np.log(66.),N,lambda x:.08-light(1)(x),10)
    if y is not None: rep('(2) rho=66',y,1)
