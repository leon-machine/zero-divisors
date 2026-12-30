import numpy as np, sys, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import least_squares
from tex import *
rng = np.random.default_rng(0)
def cobs(a):
    Me = J + a[0]*E + a[1]*O1 + a[2]*O2
    w, X = np.linalg.eigh(Me); i = np.argsort(abs(w)); w = w[i]; X = X[:,i]
    return abs(w[0]/w[1]), abs(w[1]/w[2]), w, X
pts = []
amax = float(sys.argv[1]); n = int(sys.argv[2])
for t in range(n):
    a0 = rng.uniform(-amax, amax, 3)
    def f(a):
        em, mt, _, _ = cobs(a); return [np.log(em/0.004835), np.log(mt/0.0595)]
    try:
        s = least_squares(f, a0, max_nfev=200)
    except Exception: continue
    if np.max(abs(s.fun)) < 1e-9:
        pts.append(s.x)
pts = np.array(pts)
nrm = np.array([np.linalg.norm(a[0]*E+a[1]*O1+a[2]*O2, 2) for a in pts])
print(len(pts), 'points; with ||A||<=1:', (nrm<=1).sum())
np.save('charged_pts.npy', pts)
# electron-state overlap with (1,-1,0)/sqrt2 and summary
ov = []
for a in pts:
    em, mt, w, X = cobs(a)
    ov.append([ (X[:,0]@np.array([1,-1,0]))**2/2, X[2,0]**2, X[2,2]**2, np.sign(w[0]), np.sign(w[1]), np.sign(w[2]) ])
ov = np.array(ov)
sel = nrm<=1
import collections
print('a0 range (norm<=1):', pts[sel,0].min(), pts[sel,0].max())
h = np.histogram(pts[sel,0], bins=20); print(h)
print('electron overlap^2 with (1,-1,0)/sqrt2: min %.3f max %.3f'%(ov[sel,0].min(), ov[sel,0].max()))
# list a few with lowest overlap
idx = np.argsort(ov[:,0] + 10*(~sel))[:10]
for i in idx: print(np.round(pts[i],4), 'norm %.3f'%nrm[i], np.round(ov[i],3))
