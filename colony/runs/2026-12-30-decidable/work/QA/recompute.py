"""Fix round: the computed figures again, with the windows of each normal-ordering analysis separately
(IC19: s23 [0.430, 0.596], s13 [0.02023, 0.02376]; IC24: s23 [0.435, 0.585], s13 [0.02030, 0.02388])."""
import numpy as np, warnings
warnings.filterwarnings('ignore')
import refine as R
import tex as T
from refine import refine, opn
from tex import obs
np.set_printoptions(linewidth=200, suppress=True, precision=5)
AN = {'IC19': ((0.430, 0.596), (0.02023, 0.02376)), 'IC24': ((0.435, 0.585), (0.02030, 0.02388))}
A = np.vstack([np.load('gs_NO_log_12.npy'), np.load('gs_NO_uni_11.npy')])
p = A[:,:7]; light = A[:,7]*1e3; br = A[:,9]; s23 = A[:,11]; s13 = A[:,12]
nrm = np.array([opn(x) for x in p])
def setwin(an):
    R.S23, R.S13 = AN[an]
def valid(an):
    (a,b),(c,d) = AN[an]
    return (s23>=a)&(s23<=b)&(s13>=c)&(s13<=d)
V = valid('IC19') | valid('IC24')
print('samples valid in a normal-ordering analysis: %d of %d'%(V.sum(), len(V)))
def best(sel, key, objective, cap, ntry=8, **kw):
    out = (None, None, None)
    for an in AN:
        setwin(an)
        idx = np.nonzero(sel & valid(an))[0]
        if len(idx) == 0: continue
        for i in idx[np.argsort(key[idx])][:ntry]:
            try: P_, val, cmin = refine(p[i], objective, cap, **kw)
            except Exception: continue
            if cmin > -1e-7 and (out[0] is None or val < out[0]): out = (val, P_, an)
    return out
H = light <= 0.1
fb0 = lambda P_, o: abs(P_[3]); fnorm = lambda P_, o: opn(P_); flight = lambda P_, o: o['light']
print('--- A/B: smallest |b0| and norm with m1 <= 0.1 meV')
for sg in (-1, 1):
    for cap in (1e3, 1e4, 1e6):
        sel = (np.sign(p[:,6])==sg)&(abs(p[:,6])<=cap)&H
        for nm, f, key in (('|b0|', fb0, abs(p[:,3])), ('||B||', fnorm, nrm)):
            v, P_, an = best(sel, key, f, cap)
            if v is None: print('sign %+d cap %g %s: none'%(sg, cap, nm)); continue
            print('sign %+d cap %g min %s = %.4f (%s) rho=%.4g ||B||=%.4f light=%.4f'%(sg, cap, nm, v, an, P_[6], opn(P_), obs(P_)['light']*1e3), flush=True)
print('--- continuation of the positive sign to cap 1e3 (norm above 1)')
for an in AN:
    setwin(an)
    sel = (p[:,6]>0)&(p[:,6]<=1e4)&H&valid(an)
    if sel.sum()==0: print(an, 'no seed'); continue
    i = np.nonzero(sel)[0][np.argmin(abs(p[sel,3]))]
    q, val, cmin = refine(p[i], fb0, 1e4)
    for cap in (10**3.75, 10**3.5, 10**3.25, 1e3):
        z = q.copy(); f = np.sqrt(abs(z[6])/cap); z[3:6] *= f; z[6] = cap*0.999
        P_, val, cmin = refine(z, fb0, cap)
        if cmin > -1e-7: q = P_
    print(an, 'cap 1e3: |b0|=%.4f ||B||=%.4f cmin=%.2g rho=%.4g'%(abs(q[3]), opn(q), cmin, q[6]), flush=True)
print('--- C: smallest m1, rho > 0, norm <= 1')
for cap in (1e2, 1e3, 1e4):
    sel = (p[:,6]>0)&(p[:,6]<=cap)
    v, P_, an = best(sel, light, flight, cap, lightmax=None, bmax=1.0, margin=0.0)
    print('cap %g: %.5f meV (%s) at'%(cap, v*1e3, an), P_, flush=True)
print('--- D: stored size, positive rho <= 1e3')
for nm, key, ex in (('|b0|<=0.286', abs(p[:,3]), lambda x: [0.286-abs(x[3])]), ('||B||<=0.286', nrm, lambda x: [0.286-opn(x)])):
    sel = (p[:,6]>0)&(p[:,6]<=1e3)&(key<=0.286)
    v, P_, an = best(sel, light, flight, 1e3, lightmax=None, extra=ex, margin=0.0)
    print(nm, ': %.4f meV (%s)'%(v*1e3, an), P_, flush=True)
print('--- E: stored charged branch')
selP = (br==0)&V
print('P samples: n=%d, with rho>0: %d; rho range %.4g..%.4g; min light %.4f'%(selP.sum(), (selP&(p[:,6]>0)).sum(), p[selP,6].min(), p[selP,6].max(), light[selP].min()))
v, P_, an = best(br==0, light, flight, 1e6, lightmax=None, bmax=1.0, extra=lambda x: [x[0]-0.2], margin=0.0)
print('min m1 on P, norm<=1: %.4f meV (%s)'%(v*1e3, an), P_, '||B||=%.3f'%opn(P_), flush=True)
print('--- F: b0 > 0 with (H)')
sel = (p[:,3]>0)&H&V
print('n=%d, min |rho| = %.4g'%(sel.sum(), abs(p[sel,6]).min() if sel.sum() else -1))
print('--- G: largest m1, norm <= 1')
v, P_, an = best(nrm<=1.0, -light, lambda P_, o: -o['light'], 1e6, lightmax=None, bmax=1.0, margin=0.0)
print('max m1: %.3f meV (%s)'%(-v*1e3, an), P_, 'sum %.2f'%(obs(P_)['sum'][0]*1e3), flush=True)
print('--- H: rho ranges')
for sg in (1,-1):
    sel = V&(np.sign(p[:,6])==sg)
    print('sign %+d: smallest |rho| in the sample %.4g'%(sg, abs(p[sel,6]).min()))
print('H region on negative sign, small |rho| component: |rho| range', abs(p[V&H&(p[:,6]<0)&(abs(p[:,6])<100),6]).min(), abs(p[V&H&(p[:,6]<0)&(abs(p[:,6])<100),6]).max())
