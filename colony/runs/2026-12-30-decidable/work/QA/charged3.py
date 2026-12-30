# dense charged-lepton curve at the central ratios, by tangent continuation from seed points
import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import fsolve
from tex import *
EM, MT = 0.004835, 0.0595
def F(a):
    Me = J + a[0]*E + a[1]*O1 + a[2]*O2
    w = np.sort(abs(np.linalg.eigvalsh(Me)))
    return np.array([np.log(w[0]/w[1]/EM), np.log(w[1]/w[2]/MT)])
def jac(a, h=1e-7):
    return np.array([(F(a+h*e)-F(a-h*e))/(2*h) for e in np.eye(3)]).T
def trace(a0, step=2e-4, nmax=40000, direction=1):
    pts = [a0.copy()]; a = a0.copy(); tprev = None
    for k in range(nmax):
        Jm = jac(a); t = np.linalg.svd(Jm)[2][-1]
        if tprev is None: t *= direction
        elif t@tprev < 0: t = -t
        tprev = t
        # adaptive step: smaller when curvature high (use electron vector change)
        an = a + step*t
        for it in range(5):
            Jm = jac(an); f = F(an)
            an = an - np.linalg.lstsq(Jm, f, rcond=None)[0]
        if not np.all(np.isfinite(an)) or np.max(abs(F(an)))>1e-9: break
        a = an; pts.append(a.copy())
        if k > 50 and np.linalg.norm(a - a0) < 0.7*step: break
        if np.max(abs(a)) > 3: break
    return np.array(pts)
if __name__ == "__main__":
    seedP = np.array([0.2855, 0.02, 0.01]); seedN = np.array([-0.2537, 0.0418, 0.0189])
    out = {}
    for name, s in (('P', seedP), ('N', seedN)):
        s = s.copy()
        for it in range(20):
            Jm = jac(s); s = s - np.linalg.lstsq(Jm, F(s), rcond=None)[0]
        pts = trace(s, step=(1e-4 if name=='P' else 3e-4))
        print(name, len(pts), 'closed' if np.linalg.norm(pts[-1]-pts[0])<1e-3 else 'open end at %s'%np.round(pts[-1],4), 'a0 range', pts[:,0].min(), pts[:,0].max(), '|a1|max', abs(pts[:,1]).max(), '|a2|max', abs(pts[:,2]).max())
        out[name] = pts
    np.savez('charged_curve.npz', **out)
