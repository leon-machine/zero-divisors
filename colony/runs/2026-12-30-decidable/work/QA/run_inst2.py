import numpy as np
from mkinst2 import *
np.set_printoptions(linewidth=200, suppress=True, precision=6)
A = np.vstack([np.load('gs_NO_log_12.npy'), np.load('gs_NO_uni_11.npy')])
p = A[:,:7]; light = A[:,7]*1e3
nrm = np.array([opn(x) for x in p])
for cap in (1e2, 1e3, 1e4, 1e5, 1e6):
    sel = np.nonzero((p[:,6]>0)&(p[:,6]<=cap))[0]
    best = 9; bp = None
    for i in sel[np.argsort(light[sel])][:8]:
        P_, val, cmin = refine(p[i], lambda P_, o: o['light'], cap, lightmax=None, bmax=1.0, margin=0.0)
        if cmin > -1e-7 and val < best: best = val; bp = P_
    print('positive rho<=%g, ||B||<=1: sample min light %.4f, refined min %.5f meV at'%(cap, light[sel].min(), best*1e3), bp, '||B||=%.3f'%opn(bp), flush=True)
# IO instance
I = np.load('gs_IO_uni_13.npy')
for row in (I[np.argmin(I[:,7])], I[np.argmax(I[:,7])]):
    Q_, v, c = centre2(row[:7], ordering='IO', lightmax=None)
    print('IO dev %.3f cmin %.2g'%(v, c), Q_)
    show('IO', rationalise(Q_), 'IO')
    o = obs(Q_, 'IO'); mu = np.sort(o['mu']); s2 = max(R21[0]/(mu[2]**2-mu[1]**2), R31[0]/(mu[2]**2-mu[0]**2)); print('   masses meV', mu*np.sqrt(s2)*1e3)
