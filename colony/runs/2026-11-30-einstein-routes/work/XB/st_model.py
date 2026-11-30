"""Scratch: first-order scalar-tensor model through a scalar with curvature coupling xi about (flat, phi=v).
Units 8 pi G = 1. Reuses the four-models check engine."""
import sys, importlib.util
from fractions import Fraction as F
sys.path.insert(0, 'lib')
spec = importlib.util.spec_from_file_location('fm', 'store/claims/synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models/check.py')
fm = importlib.util.module_from_spec(spec); spec.loader.exec_module(fm)
from GA import *
D=4
def cone(p): return fm.madd(fm.mscal(fm.Q(p), fm.idmat()), fm.dyad(p), -1)
def R(H,p): return fm.scalar_curv(H,p)
def op(H, chi, p, xi, v, m2):
    f0 = 1 - xi*v*v
    return fm.madd(fm.mscal(f0, fm.einstein(H,p)), cone(p), 2*xi*v*chi), (fm.Q(p)-m2)*chi + xi*v*R(H,p)
ok=True
sb=fm.sym_basis()
for (xi,v,m2) in [(F(1,6),F(1,2),F(3)),(F(1,3),F(1),F(0)),(F(-1,2),F(2,3),F(5))]:
    f0=1-xi*v*v; Z=1+6*xi*xi*v*v/f0
    for p in [(3,1,0,2),(0,1,2,2),(1,0,0,0),(2,1,1,0)]:
        Qp=fm.Q(p)
        # R_p[h] = Q tau - p.h(p), symmetric, displacement invariance, conservation
        basis=[(H,F(0)) for H in sb]+[([[F(0)]*4 for _ in range(4)],F(1))]
        imgs=[op(H,c,p,xi,v,m2) for H,c in basis]
        def pr(a,b): return fm.pair(a[0],b[0])+2*a[1]*b[1]
        ok&=all(pr(basis[i],imgs[j])==pr(basis[j],imgs[i]) for i in range(11) for j in range(i))
        ok&=all(fm.mapvec(X[0],p)==[0]*4 for X in imgs)
        for j in range(4):
            X=op(fm.outer(p,fm.unit(j)),F(0),p,xi,v,m2); ok&=fm.flat(X[0])==[0]*16 and X[1]==0
        # solve for conserved source T and scalar source j
        T=fm.conserved_part([[F(x) for x in r] for r in fm.GENERIC],p); T1=fm.conserved_part([[F(x) for x in r] for r in fm.GENERIC2],p)
        for j in (F(0),F(2)):
            if Z*Qp-m2==0: continue
            chi=(j+xi*v*fm.trace(T)/f0)/(Z*Qp-m2)
            hp=fm.mscal(1/f0, fm.field_of(T,p))
            h=fm.madd(hp, fm.idmat(), 2*xi*v/f0*chi)
            X=op(h,chi,p,xi,v,m2)
            ok&= X[0]==T and X[1]==j
            ex=F(1,2)*fm.pair(T1,h)
            ok&= ex==fm.bilinear(T1,T)/(f0*Qp)+ (xi*v/f0)*fm.trace(T1)*chi
            if j==0:
                beta=(xi*xi*v*v/(f0*Z))*Qp/(Qp-m2/Z)
                ok&= ex==(fm.bilinear(T1,T)+beta*fm.trace(T1)*fm.trace(T))/(f0*Qp)
        print(xi,v,m2,p,ok)
    # Weyl invariance of the scalar's own part at xi=1/6,m=0 (drop the 1 in f0)
# null momentum: free directions still in kernel, coupling 1/f0
for k,(m1,m2v) in fm.NULLS[:3]:
    for e in fm.tt_maps(m1,m2v):
        X=op(e,F(0),k,F(1,6),F(1,2),F(3)); ok&=fm.flat(X[0])==[0]*16 and X[1]==0
print(ok)
