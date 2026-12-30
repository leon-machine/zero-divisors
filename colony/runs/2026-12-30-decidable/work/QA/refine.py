import numpy as np, sys, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import minimize
from tex import *
def opn(p, i=3): return np.abs(np.linalg.eigvalsh(p[i]*E+p[i+1]*O1+p[i+2]*O2)).max()
def refine(p0, objective, cap, lightmax=1e-4, lightmin=None, ordering='NO', amax=1.0, bmax=None, margin=0.02, extra=None):
    sgn = np.sign(p0[6])
    def P(q): return np.concatenate([q[:6], [sgn*10**q[6]]])
    def cons(q):
        try: o = obs(P(q), ordering)
        except Exception: return -np.ones(ncon[0])
        c = []
        for k,(lo,hi) in (('em',REM),('mt',RMT),('r',RR),('s12',S12),('s23',S23),('s13',S13)):
            half = 0.5*(hi-lo); c += [(o[k]-lo)/half - margin, (hi-o[k])/half - margin]
        if lightmax is not None: c.append((lightmax - o['light'])/lightmax - margin)
        if lightmin is not None: c.append((o['light'] - lightmin)/lightmin)
        c.append(np.log10(cap) - q[6]); c.append(q[6])
        c.append(amax - opn(P(q), 0))
        if bmax is not None: c.append(bmax - opn(P(q), 3))
        if extra is not None: c += list(extra(P(q)))
        c = np.array(c, float); c[~np.isfinite(c)] = -1
        ncon[0] = len(c)
        return c
    ncon = [20]
    q0 = np.concatenate([p0[:6], [np.log10(abs(p0[6]))]])
    cons(q0)
    def f(q):
        try:
            v = objective(P(q), obs(P(q), ordering))
            return v if np.isfinite(v) else 1e6
        except Exception:
            return 1e6
    best = q0
    for it in range(4):
        m = minimize(f, best, method='SLSQP', constraints=[{'type':'ineq','fun':cons}], options=dict(maxiter=400, ftol=1e-13))
        if np.min(cons(m.x)) > -1e-7 and f(m.x) <= f(best) + 1e-12: best = m.x
        else: break
    return P(best), f(best), np.min(cons(best))
if __name__ == '__main__':
    files = sys.argv[1].split(','); 
    A = np.vstack([np.load(f) for f in files])
    p = A[:,0:7]; light = A[:,7]; br = A[:,9]
    nrm = np.array([opn(x) for x in p])
    for sg in (-1, 1):
        for cap in (1e3, 1e4, 1e6):
            for name, objf, key in (('|b0|', lambda P_, o: abs(P_[3]), np.abs(p[:,3])), ('||B||', lambda P_, o: opn(P_), nrm)):
                sel = np.nonzero((np.sign(p[:,6])==sg)&(abs(p[:,6])<=cap)&(light<=1e-4))[0]
                if len(sel)==0: print('sign %+d cap %g %s: no (H) sample'%(sg,cap,name)); continue
                order = sel[np.argsort(key[sel])][:12]
                best = (9e9, None)
                for i in order:
                    try: P_, val, cmin = refine(p[i], objf, cap)
                    except Exception as e: continue
                    if cmin > -1e-7 and val < best[0]: best = (val, P_)
                if best[1] is None: print('sign %+d cap %g %s: refine failed'%(sg,cap,name)); continue
                o = obs(best[1])
                print('sign %+d cap %g min %s = %.4f at'%(sg,cap,name,best[0]), np.array2string(best[1], precision=5, suppress_small=True), '||B||=%.4f ||A||=%.3f light=%.4f meV'%(opn(best[1]), opn(best[1],0), o['light']*1e3), flush=True)
