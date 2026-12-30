"""Points of R_H outside the sampled norm: (1) stored charged branch; (2) rho=66; (3) both. Then certify with rational parameters
through the stored check's own exact routines (observe) and independently at 60 digits."""
import numpy as np, sys, re
sys.path.insert(0,'verify/RM3')
import wide; from wide import *
from cont_lib import *
wide.W[:]=[(a+.1*(b-a),b-.1*(b-a)) for a,b in [(.00483,.00484),(.0594,.0596),(.275,.345),(.435,.585),(.0203,.02376),(.073/2.55,.077/2.45)]]
rng=np.random.default_rng(7)
def report(t,x,sg): print(t,'norm %.4f'%nB(x[3:6]),'rho %.6f'%(sg*np.exp(x[6])),list(x[:6].round(7)),np.round(obs(x[:3],x[3:6],sg*np.exp(x[6])),6),flush=True)
def push(P,sg,obj,extra,caps,keep):
    for cap in caps:
        new=[]
        for x in P:
            for amp in (0,.01,.03,.05):
                try: y,ok=go(x+amp*rng.normal(size=7),sg,cap,obj,extra)
                except Exception: continue
                if ok and keep(y): new.append((obj(y),y))
        new.sort(key=lambda t:t[0]); P=[y for _,y in new[:6]]+P[:2]
        if new: report('cap %s'%cap,new[0][1],sg)
        else: print('cap',cap,'none')
    return P
b1=np.r_[.28551,-.01101,-.01644,-3.36576,.83643,1.10137,np.log(3.329)]
print('(1) smallest norm on the stored branch with m1<=0.09'); P=push([b1],-1,lambda x:nB(x[3:6]),lambda x:.09-light(-1)(x),(5,5),lambda y:y[0]>.2)
p2=np.r_[-.24585,.09931,.07199,-2.19632,.68942,1.06858,np.log(15.10)]; e=np.r_[-.14286,.36429,.25185,-1.36139,.58168,1.16026,np.log(224.98)]
print('(2) smallest norm at rho=66, m1<=0.09'); 
def ex66(x): return np.array([.09-light(1)(x),1e-7-abs(x[6]-np.log(66.))])
P2=[]
for s in (p2,e):
    x=s.copy()
    for lr in np.linspace(s[6],np.log(66.),6)[1:]:
        try:
            y,ok=go(x,1,4,lambda x:nB(x[3:6]),lambda x:np.array([.09-light(1)(x),1e-6-(x[6]-lr)**2])); 
            if ok: x=y
        except Exception: pass
    if abs(x[6]-np.log(66.))<2e-3: P2.append(x); report('  ',x,1)
print('(3) stored branch with rho>0: any fit at larger norm? least m1')
found=[]
for t in range(400):
    x=np.r_[.2857,rng.choice([-1,1])*.017,0,rng.uniform(-6,2),rng.uniform(-2,2),rng.uniform(-2.5,2.5),rng.uniform(0,8)]; x[2]=np.sign(x[1])*.019
    try: y,ok=go(x,1,8,lambda x:light(1)(x)*.1)if 0 else go(x,1,8,light(1))
    except Exception: continue
    if ok and y[0]>.2: found.append((light(1)(y),y))
found.sort(key=lambda t:t[0]); print(len(found)); [report('  m1 %.4f'%m,y,1) for m,y in found[:3]]
found.sort(key=lambda t:nB(t[1][3:6])); [report('  small norm: m1 %.4f'%m,y,1) for m,y in found[:2]]
