import numpy as np, sys, glob
from tex import *
files = sys.argv[1:]
A = np.vstack([np.load(f) for f in files if np.load(f).size])
a = A[:,0:3]; b = A[:,3:6]; rho = A[:,6]; light = A[:,7]*1e3; msum = A[:,8]*1e3; br = A[:,9]
nrm = np.array([np.abs(np.linalg.eigvalsh(x[0]*E+x[1]*O1+x[2]*O2)).max() for x in b])
print('matches', len(A), ' light meV min/max %.3g %.3g'%(light.min(), light.max()), ' sum meV min/max %.2f %.2f'%(msum.min(), msum.max()))
H = light <= 0.1
for nm, bi in (('P',0),('N',1),('X2',2)):
    for sg in (1,-1):
        for b0s in (1,-1):
            sel = (br==bi)&(np.sign(rho)==sg)&(np.sign(b[:,0])==b0s)
            if sel.sum()==0: print(nm, 'rho%+d'%sg, 'b0%+d'%b0s, 'none'); continue
            s = 'charged %s rho%+d b0%+d: n=%6d  light min %.3g max %.3g | '%(nm, sg, b0s, sel.sum(), light[sel].min(), light[sel].max())
            for cap in (1e3,1e4,1e6):
                hs = sel&H&(abs(rho)<=cap)
                s += ' cap%g: nH=%d'%(cap, hs.sum())
                if hs.sum(): s += ' min|b0|=%.3f min||B||=%.3f'%(abs(b[hs,0]).min(), nrm[hs].min())
            print(s)
