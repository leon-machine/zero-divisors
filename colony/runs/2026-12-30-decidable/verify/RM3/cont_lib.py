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
