import numpy as np, sys, warnings, json
warnings.filterwarnings('ignore')
from scipy.optimize import minimize, least_squares
from tex import *
seed = int(sys.argv[1]); sgn = int(sys.argv[2]); amax = float(sys.argv[3]); lightmax = float(sys.argv[4]); ntr = int(sys.argv[5])
rng = np.random.default_rng(seed)
def Bn(p):
    B = p[3]*E + p[4]*O1 + p[5]*O2
    return np.linalg.norm(B, 2)
def An(p):
    return np.linalg.norm(p[0]*E + p[1]*O1 + p[2]*O2, 2)
def run(rho):
    def P(q): return np.concatenate([q, [rho]])
    def cons(q):
        try: o = obs(P(q))
        except Exception: return -np.ones(14)
        c = []
        for k,(lo,hi) in (('em',REM),('mt',RMT),('r',RR),('s12',S12),('s23',S23),('s13',S13)):
            half = 0.5*(hi-lo); c += [(o[k]-lo)/half, (hi-o[k])/half]
        c.append((lightmax - o['light'])/lightmax)
        c.append(amax - An(P(q)))
        c = np.array(c); c[~np.isfinite(c)] = -1
        return c
    best = (9e9, None)
    for t in range(ntr):
        tgt = dict(em=rng.uniform(*REM), mt=rng.uniform(*RMT), r=rng.uniform(*RR), s12=rng.uniform(*S12), s23=rng.uniform(*S23), s13=rng.uniform(*S13))
        sc = 10**rng.uniform(-1.5, 0.7)
        q0 = np.concatenate([rng.uniform(-min(amax,1),min(amax,1),3), sc*rng.uniform(-1,1,3)])
        try:
            s = least_squares(lambda q: np.concatenate([resid(P(q),'NO',tgt), [max(0, obs(P(q))['light']/lightmax-0.5)]]), q0, max_nfev=150)
            if not np.max(abs(s.fun[:6])) < 1e-4: continue
            m = minimize(lambda q: Bn(P(q)), s.x, method='SLSQP', constraints=[{'type':'ineq','fun':cons}], options=dict(maxiter=200, ftol=1e-10))
        except Exception:
            continue
        if np.min(cons(m.x)) > -1e-6 and Bn(P(m.x)) < best[0]:
            best = (Bn(P(m.x)), P(m.x))
    return best
out = []
for lr in [float(x) for x in sys.argv[6].split(',')]:
    rho = sgn*10**lr
    b, p = run(rho)
    if p is None: print('rho %.4g: none'%rho); continue
    o = obs(p)
    print('rho %10.4g  min||B||=%.4f  b=(%.4f,%.4f,%.4f) a=(%.4f,%.4f,%.4f) light=%.4f meV'%(rho,b,p[3],p[4],p[5],p[0],p[1],p[2],o['light']*1e3), flush=True)
    out.append([rho,b]+list(p))
json.dump(out, open('e3_%d_%d_%g_%g.json'%(seed,sgn,amax,lightmax),'w'))
