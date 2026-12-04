# Referee's own float simulation (not evidence, not a check): massless channel pair
#   d_v p = (lam W/2) q,  d_u q = -(lam W/2) p,  W = sqrt(f)/r, 2M = 1, r_* = r + ln(r-1) = (v-u)/2
# backward Goursat problem: p = X on v = v2, q = 0 on u = u1. Compare leak and deviation with L0 = lam^2 (rho0-1).
import numpy as np
def run(lam, rho0, T, h=0.004, shape="bump"):
    uF, u1 = 0.0, 14.0
    v2 = uF + 2*(rho0 + np.log(rho0-1)); v1 = v2 - T
    u = np.arange(uF, u1+h/2, h); nv = int(round(T/h))
    def Wf(uu, vv):
        rs = (vv-uu)/2
        # x + ln x = rs - 1, x = r - 1
        y = rs-1
        x = np.where(y<-2, np.exp(y), np.maximum(y,0.5))
        for _ in range(60):
            x = x - (x+np.log(x)-y)/(1+1/x)
            x = np.maximum(x, 1e-300)
        r = 1+x
        return np.sqrt(x/r)/r
    if shape=="bump":
        X = np.where((u>0)&(u<3), np.sin(np.pi*u/3)**2, 0.0)
    else:
        X = np.where((u>0)&(u<1), 1.0, 0.0)
    nX = np.sum(X**2)*h
    p = X.copy(); leak = 0.0
    v = v2
    # q on row v (from p on row v): integrate d_u q = -(lam W/2) p backward in u from u1
    def qrow(p, v):
        c = -(lam/2)*Wf(u, v)*p
        # q(u) = -int_u^{u1} c du'  (q(u1)=0)
        integ = np.concatenate([[0], np.cumsum((c[1:]+c[:-1])/2*h)])
        return -(integ[-1]-integ)
    q = qrow(p, v)
    for n in range(nv):
        leak_prev = q[0]**2
        # predictor-corrector step in -v
        k1 = (lam/2)*Wf(u, v)*q
        pp = p - h*k1
        qq = qrow(pp, v-h)
        k2 = (lam/2)*Wf(u, v-h)*qq
        p = p - h*(k1+k2)/2
        v -= h
        q = qrow(p, v)
        leak += (leak_prev+q[0]**2)/2*h
    dev = np.sqrt(np.sum((p-X)**2)*h)
    L0 = lam**2*(rho0-1)
    return leak/nX, L0, dev/np.sqrt(nX), L0/np.sqrt(2), (np.sum(p**2)*h+leak)/nX
for lam, rho0, T in [(1,1.05,10),(1,1.05,40),(1,1.2,10),(1,1.2,40),(2,1.05,40),(2,1.2,40),(3,1.5,40)]:
    for shape in ("bump","box"):
        a = run(lam, rho0, T, shape=shape)
        print(lam, rho0, T, shape, "leak/|X|^2=%.5f <= L0=%.4f ; dev/|X|=%.5f <= L0/sqrt2=%.4f ; unitarity %.5f" % a)
