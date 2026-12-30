"""Centre a float solution inside the windows (maximise the least normalised margin) and rationalise it."""
import numpy as np, warnings, sys
warnings.filterwarnings('ignore')
from scipy.optimize import minimize
from fractions import Fraction as Fr
from tex import *
from refine import opn
def margins(p, ordering, lightmax=None, lightmin=None):
    o = obs(p, ordering); c = []
    for k,(lo,hi) in (('em',REM),('mt',RMT),('r',RR),('s12',S12),('s23',S23),('s13',S13)):
        half = 0.5*(hi-lo); c += [(o[k]-lo)/half, (hi-o[k])/half]
    if lightmax is not None: c.append((lightmax - o['light'])/lightmax)
    if lightmin is not None: c.append((o['light'] - lightmin)/lightmin)
    return np.array(c)
def centre(p0, ordering='NO', lightmax=None, lightmin=None, fix=(), cone=False, extra=None, maxit=300):
    """fix: indices held; cone: b0 tied to -(1-2 b2/b1)^2."""
    sgn = np.sign(p0[6]); free = [i for i in range(7) if i not in fix and not (cone and i == 3)]
    def P(z):
        p = np.array(p0, float).copy()
        for k, i in enumerate(free): p[i] = z[k] if i != 6 else sgn*10**z[k]
        if cone: p[3] = -(1 - 2*p[5]/p[4])**2
        return p
    z0 = np.array([p0[i] if i != 6 else np.log10(abs(p0[6])) for i in free] + [0.0])
    def cons(z):
        try: m = margins(P(z[:-1]), ordering, lightmax, lightmin)
        except Exception: return -np.ones(16)
        c = list(m - z[-1])
        if extra is not None: c += list(extra(P(z[:-1])))
        c = np.array(c); c[~np.isfinite(c)] = -1; return c
    m = minimize(lambda z: -z[-1], z0, method='SLSQP', constraints=[{'type':'ineq','fun':cons}], options=dict(maxiter=maxit, ftol=1e-12))
    return P(m.x[:-1]), m.x[-1]
def rationalise(p, dec=(6,6,6,5,5,5,3), cone=False):
    pr = [Fr(round(float(x)*10**d), 10**d) for x, d in zip(p, dec)]
    if cone: pr[3] = -(1 - 2*pr[5]/pr[4])**2
    return pr
