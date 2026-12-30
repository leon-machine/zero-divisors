import numpy as np, warnings
warnings.filterwarnings('ignore')
from charged3 import trace, F, jac
from tex import *
d = dict(np.load('charged_curve.npz'))
pts = np.load('charged_pts.npy')
def dist(p, C): return np.min(np.linalg.norm(C - p, axis=1))
names = list(d.keys())
k = 0
while True:
    allc = np.vstack(list(d.values()))
    un = [p for p in pts if dist(p, allc) > 2e-3]
    print('unmatched', len(un))
    if not un or k > 8: break
    s = un[0]
    c = trace(s, step=3e-4)
    k += 1; d['X%d'%k] = c
    w = np.linalg.eigvalsh(J + s[0]*E + s[1]*O1 + s[2]*O2); w = w[np.argsort(abs(w))]
    print(' new branch', len(c), 'closed' if np.linalg.norm(c[-1]-c[0])<1e-3 else 'open', 'a0', c[:,0].min(), c[:,0].max(), 'signs', np.sign(w))
np.savez('charged_curve.npz', **d)
for n,c in d.items():
    s = c[0]; w = np.linalg.eigvalsh(J + s[0]*E + s[1]*O1 + s[2]*O2); w = w[np.argsort(abs(w))]
    print(n, len(c), 'signs', np.sign(w), 'a0 %.4f..%.4f'%(c[:,0].min(), c[:,0].max()), 'max opnorm %.3f'%max(np.abs(np.linalg.eigvalsh(a[0]*E+a[1]*O1+a[2]*O2)).max() for a in c[::50]))
