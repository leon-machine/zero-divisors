"""Rationalise a float solution and certify it with exact interval arithmetic."""
import numpy as np, sys, time
from fractions import Fraction as Fr
from tex import obs, mats
from exact import *
def rat(x, den=1000): return Fr(round(x*den), den)
def certify(pr, ordering='NO', digits=30, verbose=True):
    """pr: seven Fractions (a0,a1,a2,b0,b1,b2,rho)."""
    pf = np.array([float(x) for x in pr])
    Me, G, N = mats(pf)
    we = np.linalg.eigvalsh(Me); we = we[np.argsort(abs(we))]
    wn = np.linalg.eigvalsh(N); wn = wn[np.argsort(abs(wn))]
    o = analyse(pr[0:3], pr[3:6], pr[6], [Fr(float(x)) for x in we], [Fr(float(x)) for x in wn], ordering, digits)
    ok, scale_ok, s2lo, s2hi = verdict(o)
    light2_ub = o['light'].sq().hi*s2lo       # (lightest mass)^2 in eV^2 at the smallest admissible scale: upper bound
    light2_lb = o['light'].sq().lo*max(W['D21'][0]/o['D21'].hi, W['D31'][0]/o['D31'].hi)
    if verbose:
        print('  windows ok:', ok, ' scale ok:', scale_ok)
        for k in ('em','mt','s12','s23','s13'): print('   ', k, o[k])
        print('    D21/D31', o['D21']/o['D31'], ' nu signs', o['signs'], ' charged signs', o['esigns'])
        print('    lightest mass at the smallest admissible scale: sqrt of [%.6g, %.6g] eV^2 -> [%.6g, %.6g] meV'%(float(light2_lb), float(light2_ub), float(light2_lb)**.5*1e3, float(light2_ub)**.5*1e3))
        print('    sum of masses there (meV): %.4f'%(float(o['msum'].hi)*float(s2lo)**.5*1e3))
    return ok and scale_ok, light2_ub, o
if __name__ == '__main__':
    t = time.time()
    p = [Fr(x) for x in sys.argv[1].split(',')]
    print(certify(p, sys.argv[2] if len(sys.argv) > 2 else 'NO')[:2], '%.2fs'%(time.time()-t))
