# X_nu = 0 scan: neutrino table over (b0, rho), charged curve points; vectorised
import numpy as np
from tex import *
pts = np.load('charged_pts.npy')
def cvec(a):
    Me = J + a[0]*E + a[1]*O1 + a[2]*O2
    w, X = np.linalg.eigh(Me); i = np.argsort(abs(w)); return X[:,i]
XE = np.array([cvec(a) for a in pts])          # (nc,3,3) columns e,mu,tau
b0s = np.linspace(-1.5, 1.5, 1201); lrs = np.linspace(-1, 6, 1401)
res = []
for sgn in (1,-1):
    B0, LR = np.meshgrid(b0s, lrs, indexing='ij'); B0 = B0.ravel(); RHO = sgn*10**LR.ravel()
    G = J[None] + B0[:,None,None]*E[None]
    K = Pi[None] + J[None]/(3*RHO[:,None,None])
    N = G @ K @ G
    w, X = np.linalg.eigh(N)
    idx = np.argsort(abs(w), axis=1)
    w = np.take_along_axis(w, idx, axis=1); X = np.take_along_axis(X, idx[:,None,:], axis=2)
    mu = abs(w)
    r = (mu[:,1]**2-mu[:,0]**2)/(mu[:,2]**2-mu[:,0]**2)
    ok = (r>=RR[0])&(r<=RR[1])
    print('sgn',sgn,'R-window candidates', ok.sum())
    Xn = X[ok]; B0k = B0[ok]; RHOk = RHO[ok]
    # U[c, n] = XE[c]^T Xn[n]
    U = np.einsum('cia,nib->cnab', XE, Xn)
    s13 = U[:,:,0,2]**2; s12 = U[:,:,0,1]**2/(1-s13); s23 = U[:,:,1,2]**2/(1-s13)
    good = (s13>=S13[0])&(s13<=S13[1])&(s12>=S12[0])&(s12<=S12[1])&(s23>=S23[0])&(s23<=S23[1])
    print('  full matches', good.sum())
    c, n = np.nonzero(good)
    for ci, ni in list(zip(c, n))[:0]:
        pass
    if good.sum():
        arr = np.array([[B0k[ni], RHOk[ni], *pts[ci], s12[ci,ni], s23[ci,ni], s13[ci,ni]] for ci,ni in zip(c,n)])
        o = np.argsort(abs(arr[:,0]))
        print('  |b0| range %.4f..%.4f, rho range %.4g..%.4g'%(abs(arr[:,0]).min(), abs(arr[:,0]).max(), arr[:,1].min(), arr[:,1].max()))
        for row in arr[o[:8]]: print('  ', np.round(row,4))
        np.save('x0_scan_%d.npy'%sgn, arr)
    # nearest misses: report best s13/s12/s23 combos
