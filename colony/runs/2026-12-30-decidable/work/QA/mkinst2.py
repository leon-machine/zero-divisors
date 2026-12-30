import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import minimize
from fractions import Fraction as Fr
from tex import *
from refine import opn, refine
from certify import certify
WIN = (('em',REM),('mt',RMT),('r',RR),('s12',S12),('s23',S23),('s13',S13))
def dev(P_, o):
    return sum(((o[k]-0.5*(lo+hi))/(0.5*(hi-lo)))**2 for k,(lo,hi) in WIN)
def centre2(p0, cap=1e6, ordering='NO', **kw):
    return refine(np.array(p0, float), dev, cap, ordering=ordering, margin=0.0, **kw)
def rationalise(p, dec=(6,6,6,5,5,5,3)):
    return [Fr(round(float(x)*10**d), 10**d) for x, d in zip(p, dec)]
def show(name, pr, ordering='NO'):
    ok, l2, o = certify(pr, ordering, verbose=False)
    pf = np.array([float(x) for x in pr]); of = obs(pf, ordering)
    print(name, ','.join(str(x) for x in pr), '||B||=%.4f ||A||=%.4f'%(opn(pf), opn(pf,0)))
    print('   certified:', ok, ' lightest (float) %.6f meV, sum %.3f..%.3f meV'%(of['light']*1e3, of['sum'][0]*1e3, of['sum'][1]*1e3), 'nu signs', o['signs'], 'charged signs', o['esigns'], 'dev %.2f'%dev(pf, of))
    return ok
