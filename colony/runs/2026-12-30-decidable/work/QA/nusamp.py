import numpy as np, time
from tex import *
def nu_batch(b0,b1,b2,rho):
    n = len(b0)
    G = J[None] + b0[:,None,None]*E[None] + b1[:,None,None]*O1[None] + b2[:,None,None]*O2[None]
    K = Pi[None] + J[None]/(3*rho[:,None,None])
    N = G @ K @ G
    w, X = np.linalg.eigh(N)
    idx = np.argsort(abs(w), axis=1)
    w = np.take_along_axis(w, idx, axis=1); X = np.take_along_axis(X, idx[:,None,:], axis=2)
    return w, X
def derived(w, ordering='NO'):
    mu = abs(w)
    if ordering == 'NO':
        D21 = mu[:,1]**2-mu[:,0]**2; D31 = mu[:,2]**2-mu[:,0]**2; light = mu[:,0]
    else:
        D21 = mu[:,2]**2-mu[:,1]**2; D31 = mu[:,2]**2-mu[:,0]**2; light = mu[:,0]
    r = D21/D31
    s2lo = np.maximum(R21[0]/D21, R31[0]/D31)
    return r, light*np.sqrt(s2lo), mu.sum(axis=1)*np.sqrt(s2lo)
def opnorm(b0,b1,b2):
    B = b0[:,None,None]*E[None] + b1[:,None,None]*O1[None] + b2[:,None,None]*O2[None]
    return np.abs(np.linalg.eigvalsh(B)).max(axis=1)
if __name__ == '__main__':
    rng = np.random.default_rng(0)
    n = 2000000
    t0 = time.time()
    b = rng.uniform(-1,1,(n,3)); b[:,2] *= 0.8
    rho = 10**rng.uniform(0,6,n)*rng.choice([-1,1],n)
    w, X = nu_batch(b[:,0],b[:,1],b[:,2],rho)
    r, light, s = derived(w)
    nrm = opnorm(b[:,0],b[:,1],b[:,2])
    ok = (r>=RR[0])&(r<=RR[1])&(nrm<=1)
    print(time.time()-t0, 's; R-window & norm<=1:', ok.sum(), ' with light<=0.1meV:', (ok&(light<=1e-4)).sum())
    print('light quantiles in R-window (meV):', np.quantile(light[ok]*1e3, [0,0.01,0.1,0.5,0.9,0.99,1]))
