import numpy as np
from scipy.optimize import minimize
from fractions import Fraction as F
from nu_own import obs,norm
J=np.ones((3,3)); 
def tex(a): return J+np.array([[a[1],0,a[2]],[0,-a[1],-a[2]],[a[2],-a[2],a[0]]])
def ev(p):
    Me=tex(p[:3]);G=tex(p[3:6]);N=G@(np.eye(3)-J/3+J/(3*p[6]))@G
    l,x=np.linalg.eigh(Me);i=np.argsort(abs(l));l=abs(l[i]);x=x[:,i]
    n,y=np.linalg.eigh(N);j=np.argsort(abs(n));n=abs(n[j]);y=y[:,j];U=(x.T@y)**2
    c=1-U[0,2]; r=(n[1]**2-n[0]**2)/(n[2]**2-n[0]**2)
    m1=n[0]*np.sqrt(2.5e-3/(n[2]**2-n[0]**2))*1e3
    return np.array([l[0]/l[1],l[1]/l[2],U[0,1]/c,U[1,2]/c,U[0,2],r]),m1,np.linalg.norm(tex(p[3:6])-J,2)
p0=np.array([-.204779,-.314262,-.08524,.18909,.45027,-.56731,11.121])
from scipy.optimize import least_squares
sc=np.array([5e-6,3e-5,.01,.003,.0003,.0003])
def go(p,s23,target):
    f=lambda q:np.append((ev(q)[0]-np.array([.0048372,.0595,.31,s23,.0221,.030]))/sc, [(ev(q)[1]-target)/.05, 50*max(0,ev(q)[2]-.995)])
    return least_squares(f,p,x_scale=np.maximum(abs(p),.01))
best=None
for tgt in (44,43,42,41,40,38,35,30):
    p=p0.copy()
    for s in (.596,.59,.585,.58,.575,.57): 
        r=go(p,s,tgt); p=r.x
    v=ev(p); print(tgt,r.cost,v)
    if r.cost<.05:
        q=[F(round(z*10**7),10**7) for z in p]; o=obs(q[:3],q[3:6],q[6]); print(q, norm(q[:3]),norm(q[3:6])); [print('  ',k,w) for k,w in o.items()]; break
