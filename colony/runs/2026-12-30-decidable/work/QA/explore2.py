import numpy as np, sys, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import minimize, least_squares
from tex import *
seed = int(sys.argv[1]); sgn = int(sys.argv[2]); cap = float(sys.argv[3]); amax = float(sys.argv[4]); bsign = int(sys.argv[5]) if len(sys.argv)>5 else 0
lightmax = float(sys.argv[6]) if len(sys.argv)>6 else 1e-4
rng = np.random.default_rng(seed)
def P(q):
    p = np.array(q, float).copy(); p[6] = sgn*10**q[6]; return p
def cons(q):
    try:
        o = obs(P(q))
    except Exception:
        return -np.ones(13)
    c = []
    for k,(lo,hi) in (('em',REM),('mt',RMT),('r',RR),('s12',S12),('s23',S23),('s13',S13)):
        mid = 0.5*(lo+hi); half = 0.5*(hi-lo)
        c += [(o[k]-lo)/half, (hi-o[k])/half]
    c.append((lightmax - o['light'])/lightmax)
    c = np.array(c); c[~np.isfinite(c)] = -1
    return c
best = []
for trial in range(int(sys.argv[7]) if len(sys.argv)>7 else 150):
    tgt = dict(em=rng.uniform(*REM), mt=rng.uniform(*RMT), r=rng.uniform(*RR), s12=rng.uniform(*S12), s23=rng.uniform(*S23), s13=rng.uniform(*S13))
    q0 = np.concatenate([rng.uniform(-amax,amax,3), rng.uniform(-3,3,3), [rng.uniform(0,np.log10(cap))]])
    if bsign: q0[3] = bsign*abs(q0[3])
    bnds = [(-amax,amax)]*3 + [((0 if bsign>0 else -20),(0 if bsign<0 else 20))] + [(-20,20)]*2 + [(-2,np.log10(cap))]
    lo = np.array([b[0] for b in bnds]); hi = np.array([b[1] for b in bnds])
    try:
        s = least_squares(lambda q: np.concatenate([resid(P(q),'NO',tgt), [max(0, obs(P(q))['light']/lightmax-0.5)]]), q0, bounds=(lo,hi), max_nfev=200)
        if not np.max(abs(s.fun[:6])) < 1e-5: continue
        m = minimize(lambda q: q[3]**2, s.x, method='SLSQP', bounds=bnds, constraints=[{'type':'ineq','fun':cons}], options=dict(maxiter=300, ftol=1e-12))
    except Exception as e:
        continue
    q = m.x
    if np.min(cons(q)) > -1e-6:
        best.append((abs(q[3]), P(q)))
best.sort(key=lambda t: t[0])
print('sgn',sgn,'cap',cap,'amax',amax,'bsign',bsign,'n',len(best))
for l,p in best[:6]:
    o = obs(p)
    print('|b0|=%.5f'%l, np.array2string(p, precision=5, suppress_small=True), 'light meV %.4f'%(o['light']*1e3))
