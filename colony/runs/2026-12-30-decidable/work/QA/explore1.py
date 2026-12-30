import numpy as np, sys
from scipy.optimize import least_squares
from tex import *
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
ordering = sys.argv[2] if len(sys.argv)>2 else 'NO'
sols = []
for trial in range(600):
    sgn = rng.choice([-1,1])
    lr = rng.uniform(0, 6)
    p0 = np.concatenate([rng.uniform(-2,2,6), [lr]])
    def f(q):
        p = np.array(q); p = p.copy(); p[6] = sgn*10**q[6]
        try:
            return resid(p, ordering)
        except Exception:
            return np.ones(6)*10
    try:
        s = least_squares(f, p0, method='trf', max_nfev=300, x_scale='jac')
    except Exception:
        continue
    if np.max(abs(s.fun)) < 1e-6:
        p = s.x.copy(); p[6] = sgn*10**p[6]
        if abs(p[6])<=1e7 and np.all(abs(p[:6])<50):
            o = obs(p, ordering)
            sols.append((o['light'], p))
sols.sort(key=lambda t: t[0])
print(len(sols), 'solutions')
np.save(f'sols_{ordering}_{sys.argv[1] if len(sys.argv)>1 else 0}.npy', np.array([np.concatenate([[l],p]) for l,p in sols]))
for l,p in sols[:25]:
    print('light(meV)=%.4f'%(l*1e3), np.array2string(p, precision=4, suppress_small=True))
