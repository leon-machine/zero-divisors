import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import least_squares, fsolve
from tex import *
pts = np.load('charged_pts.npy')
def cobs(a):
    Me = J + a[0]*E + a[1]*O1 + a[2]*O2
    w, X = np.linalg.eigh(Me); i = np.argsort(abs(w)); w = w[i]; X = X[:,i]
    return abs(w[0]/w[1]), abs(w[1]/w[2]), w, X
# characterise branches: plot-free summary. sort pts by angle psi=atan2(a2,a1) and a0
neg = pts[pts[:,0] < 0.1]; pos = pts[pts[:,0] >= 0.1]
print('pos branch: a0 %.5f..%.5f |a1|max %.4f |a2|max %.4f'%(pos[:,0].min(), pos[:,0].max(), abs(pos[:,1]).max(), abs(pos[:,2]).max()))
ovp = [ (cobs(a)[3][:,0]@np.array([1,-1,0]))**2/2 for a in pos]
print('pos branch electron overlap^2 with odd line: %.4f..%.4f'%(min(ovp), max(ovp)))
sg = set()
for a in pos[:50]:
    sg.add(tuple(np.sign(cobs(a)[2]).astype(int)))
print('pos branch eigen signs (e,mu,tau):', sg)
# neg branch: relation of a1,a2 to a0
neg = neg[np.argsort(neg[:,0])]
for a in neg[::40]:
    em, mt, w, X = cobs(a)
    print(np.round(a,4), 'signs', np.sign(w).astype(int), 'x_e', np.round(X[:,0]*np.sign(X[0,0]),3), 'x_tau', np.round(X[:,2]*np.sign(X[0,2]),3))
