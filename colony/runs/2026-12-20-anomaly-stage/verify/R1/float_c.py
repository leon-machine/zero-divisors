import numpy as np
from scipy.integrate import solve_ivp
from math import log, sqrt
def rhs(t,y):
    w,wd,la=y
    return [wd, -3*w*w*wd - w/4, w*w]
for Hk in (3.0,4.3,6.0):
    u=1/(216*Hk*Hk); w0=sqrt(Hk); wd0=(-1/6+u)/(2*w0)
    s=solve_ivp(rhs,[0,12000],[w0,wd0,0.0],rtol=1e-12,atol=1e-14,dense_output=True,max_step=0.05)
    out=[]
    for T in (2000,4000,8000,12000):
        ts=np.linspace(T-200,T,20001); Y=s.sol(ts)
        out.append((T,np.mean(Y[2]-(2/3)*np.log(ts))-3*Hk*Hk-log(Hk)/6))
    # extrapolate c + d/T using last two
    (T1,v1),(T2,v2)=out[-2],out[-1]
    d=(v1-v2)/(1/T1-1/T2); c=v2-d/T2
    print(Hk,[round(v,5) for _,v in out],'extrap',round(c,5),'shift d',round(d,2))
