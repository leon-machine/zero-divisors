import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import minimize
from mkinst2 import *
np.set_printoptions(linewidth=200, suppress=True, precision=6)
def fixed_b(p0, b, ordering='NO'):
    sgn = np.sign(p0[6])
    def P(z): return np.array([z[0], z[1], z[2], b[0], b[1], b[2], sgn*10**z[3]])
    def f(z):
        try:
            v = dev(P(z), obs(P(z), ordering)); return v if np.isfinite(v) else 1e6
        except Exception: return 1e6
    z0 = np.array([p0[0], p0[1], p0[2], np.log10(abs(p0[6]))])
    m = minimize(f, z0, method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
    return P(m.x), m.fun
for name, p0 in (('H- small norm', [-0.246198,-0.080181,-0.062509,-0.26502,0.50962,0.11914,-40.598]),
                 ('H+ cap1e4', [-0.141941,0.366129,0.252897,-0.25,0.11134,0.21895,10000.]),
                 ('H+ cap1e3', [-0.142321,0.365381,0.252474,-0.72,0.31611,0.62497,1000.]),
                 ('H- small b0', [-0.000234,-0.642267,-0.30835,-0.07,0.9075,0.28644,-4.691])):
    p0 = np.array(p0)
    P_, val, cmin = refine(p0, lambda P_, o: o['light'], 1e6, lightmax=None, margin=0.1)
    print(name, 'min light %.3g meV'%(val*1e3), P_, 'cone b0 would be %.6f'%(-(1-2*P_[5]/P_[4])**2))
    b1 = Fr(round(P_[4]*1000), 1000); b2 = Fr(round(P_[5]*1000), 1000); b0 = -(1 - 2*b2/b1)**2
    Q_, d = fixed_b(P_, [float(b0), float(b1), float(b2)])
    pr = rationalise(Q_, dec=(6,6,6,5,5,5,2 if abs(Q_[6]) < 100 else 0)); pr[3:6] = [b0, b1, b2]
    print('  dev %.3f'%d, 'b =', b0, b1, b2)
    ok = show('  massless '+name, pr)
