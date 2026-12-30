# X_nu = 0: neutrino sector first stage only (m1 = 0 exactly); all mixing from the charged-lepton second stage
import numpy as np, sys, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import least_squares
from tex import *
rng = np.random.default_rng(int(sys.argv[1]))
def hinge(o):
    c = []
    for k,(lo,hi) in (('em',REM),('mt',RMT),('r',RR),('s12',S12),('s23',S23),('s13',S13)):
        half = 0.5*(hi-lo); mid = 0.5*(lo+hi)
        c.append(max(0, abs(o[k]-mid)/half - 0.8))
    return np.array(c)
found = []
for t in range(int(sys.argv[2])):
    sgn = rng.choice([-1,1])
    q0 = np.concatenate([rng.uniform(-1,1,3), [rng.uniform(-1.5,1.5)], [rng.uniform(0,4)]])
    def f(q):
        p = np.array([q[0],q[1],q[2],q[3],0,0,sgn*10**q[4]])
        try: return hinge(obs(p))
        except Exception: return np.ones(6)*5
    s = least_squares(f, q0, max_nfev=300)
    if np.max(s.fun) < 1e-9:
        q = s.x; p = np.array([q[0],q[1],q[2],q[3],0,0,sgn*10**q[4]])
        found.append(p)
print(len(found))
found.sort(key=lambda p: abs(p[3]))
for p in found[:40]:
    o = obs(p)
    print(np.array2string(p, precision=4, suppress_small=True), 'An=%.3f'%np.linalg.norm(p[0]*E+p[1]*O1+p[2]*O2,2), 's12 %.3f s23 %.3f s13 %.4f r %.4f'%(o['s12'],o['s23'],o['s13'],o['r']), o['signs'])
np.save('x0_sols_%s.npy'%sys.argv[1], np.array(found))
