import sys, importlib.util
from fractions import Fraction as F
sys.path.insert(0,'lib')
import tp_premise; tp_premise.configure('store')
spec = importlib.util.spec_from_file_location('ck','store/claims/synthesis.first-order-field-with-one-scalar-mixing-in-two-frames/check.py')
ck = importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
globals().update(vars(ck))
var=variables()
for par in PARAMS:
    f0,c,z,m2=par; zz=z+6*c*c/f0
    for p in MOMENTA+[k for k,_ in NULLS]:
        imgs=[system(H,x,p,par) for H,x in var]
        print(par,p,Q(p), 11-rank([flat(X[0])+[X[1]] for X in imgs]), zz*Q(p)==z*m2)
A = mscal(7, dyad(unit(0))); B = mscal(11, dyad(unit(0)))
for p in STATIC:
    h,chi,hp=solve(B,F(0),p,PARAMS[0]); print(pair(A,h)/pair(A,field_of(B,p)))
p=(1,0,0,0); f0,c,z=F(23,24),F(1,12),F(1); par=(f0,c,z,F(0))
sdir=(madd(idmat(),dyad(unit(0)),-1),F(0)); xdir=(zero(),F(1))
print(pairing(sdir,system(*sdir,p,par)),pairing(sdir,system(*xdir,p,par)),pairing(xdir,system(*xdir,p,par)))
spatial=[H for H in sym_basis() if H[0]==[F(0)]*D]; print(len(spatial))
v=[(H,F(0)) for H in spatial]+[(zero(),F(1))]
K=[[pairing(a,system(b[0],b[1],p,par)) for b in v] for a in v]; print(rank(K))
