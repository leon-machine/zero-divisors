"""Global float sampling of the texture's solution set (exploration; not evidence).
usage: globalscan.py seed nb ordering scale_mode"""
import numpy as np, sys, time, warnings
warnings.filterwarnings('ignore')
from tex import *
from nusamp import nu_batch, derived, opnorm
seed = int(sys.argv[1]); nb = int(sys.argv[2]); ordering = sys.argv[3]; mode = sys.argv[4]
rng = np.random.default_rng(seed)
cc = np.load('charged_curve.npz')
def cvecs(pts):
    Me = J[None] + pts[:,0,None,None]*E[None] + pts[:,1,None,None]*O1[None] + pts[:,2,None,None]*O2[None]
    w, X = np.linalg.eigh(Me); idx = np.argsort(abs(w), axis=1)
    return np.take_along_axis(X, idx[:,None,:], axis=2)
CP = np.vstack([cc['P'][::4], cc['N'], cc['X2'][::2]])
CB = np.concatenate([np.zeros(len(cc['P'][::4])), np.ones(len(cc['N'])), 2*np.ones(len(cc['X2'][::2]))])
XE = cvecs(CP)       # (M,3,3)
lgrid = np.arange(0, 6.0001, 0.05)
RRn = RR if ordering == 'NO' else (R21[0]/R31[1], R21[1]/R31[0])
out = []
t0 = time.time()
CH = 20000
for c0 in range(0, nb, CH):
    n = min(CH, nb-c0)
    b = rng.uniform(-1, 1, (n,3))
    if mode == 'log':
        b *= 10**rng.uniform(-2.5, 0, (n,1))
    elif mode == 'mid':
        b *= 10**rng.uniform(-1, 0, (n,1))
    nrm = opnorm(b[:,0], b[:,1], b[:,2]); keep = nrm <= 1.0; b = b[keep]; n = len(b)
    for sgn in (1, -1):
        Rg = np.empty((n, len(lgrid)))
        for k, lr in enumerate(lgrid):
            w, X = nu_batch(b[:,0], b[:,1], b[:,2], np.full(n, sgn*10**lr))
            Rg[:,k] = derived(w, ordering)[0]
        Rt = rng.uniform(RRn[0], RRn[1], n)[:,None]
        cross = (Rg[:,:-1]-Rt)*(Rg[:,1:]-Rt) < 0
        i, k = np.nonzero(cross)
        if len(i) == 0: continue
        f = (np.log(Rt[i,0]) - np.log(Rg[i,k]))/(np.log(Rg[i,k+1]) - np.log(Rg[i,k]))
        lr = lgrid[k] + f*(lgrid[k+1]-lgrid[k])
        rho = sgn*10**lr
        w, X = nu_batch(b[i,0], b[i,1], b[i,2], rho)
        r, light, msum = derived(w, ordering)
        ok = (r >= RRn[0]) & (r <= RRn[1])
        i = i[ok]; rho = rho[ok]; X = X[ok]; light = light[ok]; msum = msum[ok]; w = w[ok]
        if ordering == 'IO':
            X = X[:, :, [1,2,0]]     # columns (nu1, nu2, nu3) with nu3 the lightest
        # match against charged curve: s13 = (x_e . n3)^2
        for j0 in range(0, len(i), 4000):
            sl = slice(j0, j0+4000)
            Ue3 = np.einsum('ma,na->nm', XE[:,:,0], X[sl,:,2])
            s13 = Ue3**2
            nn, mm = np.nonzero((s13 >= S13[0]) & (s13 <= S13[1]))
            if len(nn) == 0: continue
            Ue2 = np.einsum('ka,ka->k', XE[mm,:,0], X[sl][nn,:,1]); Um3 = np.einsum('ka,ka->k', XE[mm,:,1], X[sl][nn,:,2])
            s13k = s13[nn,mm]; s12 = Ue2**2/(1-s13k); s23 = Um3**2/(1-s13k)
            g = (s12 >= S12[0]) & (s12 <= S12[1]) & (s23 >= S23[0]) & (s23 <= S23[1])
            nn = nn[g]; mm = mm[g]
            ii = i[sl][nn]
            for q in range(len(nn)):
                out.append([*CP[mm[q]], *b[ii[q]], rho[sl][nn[q]], light[sl][nn[q]], msum[sl][nn[q]], CB[mm[q]], s12[g][q], s23[g][q], s13k[g][q]])
    print('chunk', c0, 'matches so far', len(out), '%.0fs'%(time.time()-t0), flush=True)
out = np.array(out)
np.save('gs_%s_%s_%d.npy'%(ordering, mode, seed), out)
print('saved', out.shape)
