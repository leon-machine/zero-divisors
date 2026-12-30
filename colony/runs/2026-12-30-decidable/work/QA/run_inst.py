import numpy as np
from mkinst2 import *
np.set_printoptions(linewidth=200, suppress=True, precision=6)
A = np.vstack([np.load('gs_NO_log_12.npy'), np.load('gs_NO_uni_11.npy')])
p = A[:,:7]; light = A[:,7]*1e3; br = A[:,9]; msum = A[:,8]*1e3
nrm = np.array([opn(x) for x in p])
# 2. b0 > 0 with (H)
sel = np.nonzero((p[:,3]>0)&(light<=0.1))[0]; i = sel[np.argmin(light[sel])]; print('seed b0>0', p[i], light[i])
P_, val, cmin = centre2(p[i], lightmax=0.9e-4, extra=lambda x: [x[3]]); print(' dev %.3f cmin %.2g'%(val, cmin), P_)
show('H with b0>0', rationalise(P_, dec=(6,6,6,6,6,6,0)))
P2, val, cmin = refine(p[i], lambda P_, o: np.log10(abs(P_[6])), 1e6, lightmax=1e-4, extra=lambda x: [x[3]]); print(' min rho with b0>0 and (H): %.4g'%10**val, P2, cmin, '||B||=%.3f'%opn(P2))
sel = np.nonzero((p[:,3]>0)&(light<=0.1)&(p[:,6]<0))[0]; i = sel[np.argmin(abs(p[sel,6]))]
P2, val, cmin = refine(p[i], lambda P_, o: np.log10(abs(P_[6])), 1e6, lightmax=1e-4, extra=lambda x: [x[3]]); print(' min |rho| (rho<0) with b0>0 and (H): %.4g'%10**val, P2, cmin, '||B||=%.3f'%opn(P2))
# 3. largest lightest mass
i = np.argmax(light); print('seed max light', p[i], light[i], msum[i])
P_, val, cmin = refine(p[i], lambda P_, o: -o['light'], 1e6, lightmax=None, bmax=1.0); print(' refined max light %.3f meV'%(-val*1e3), P_, cmin)
Q_, v2, c2 = centre2(P_, lightmax=None, lightmin=0.85*(-val), bmax=1.0); print(' dev %.3f cmin %.2g'%(v2, c2))
show('heavy lightest', rationalise(Q_))
# 4. branch P: smallest lightest mass
sel = np.nonzero(br==0)[0]; i = sel[np.argmin(light[sel])]; print('seed P min light', p[i], light[i])
P_, val, cmin = refine(p[i], lambda P_, o: o['light'], 1e6, lightmax=None, bmax=1.0, extra=lambda x: [x[0]-0.2]); print(' refined min light on P %.4f meV'%(val*1e3), P_, cmin, '||B||=%.3f'%opn(P_))
Q_, v2, c2 = centre2(P_, lightmax=1.25*val, bmax=1.0, extra=lambda x: [x[0]-0.2]); print(' dev %.3f cmin %.2g'%(v2, c2))
show('branch P light', rationalise(Q_))
sel = np.nonzero(br==0)[0]; i = sel[np.argmin(nrm[sel])]
Q_, v2, c2 = centre2(p[i], lightmax=None, bmax=nrm[i]*1.05, extra=lambda x: [x[0]-0.2]); print('P small norm: dev %.3f cmin %.2g'%(v2, c2))
show('branch P small norm', rationalise(Q_, dec=(6,6,6,6,6,6,2)))
# 5. stored scale
for key, nm in ((abs(p[:,3]), '|b0|'), (nrm, '||B||')):
    sel = np.nonzero((p[:,6]>0)&(p[:,6]<=1e3)&(key<=0.286))[0]
    print('positive rho<=1e3, %s<=0.286: n=%d min light %.4f meV'%(nm, len(sel), light[sel].min() if len(sel) else -1))
    best = 9; bp = None
    for i in sel[np.argsort(light[sel])][:6]:
        ex = (lambda x: [0.286-abs(x[3])]) if nm == '|b0|' else (lambda x: [0.286-opn(x)])
        P_, val, cmin = refine(p[i], lambda P_, o: o['light'], 1e3, lightmax=None, extra=ex)
        if cmin > -1e-7 and val < best: best = val; bp = P_
    if bp is not None: print(' refined: min light %.4f meV at'%(best*1e3), bp, '||B||=%.3f'%opn(bp))
