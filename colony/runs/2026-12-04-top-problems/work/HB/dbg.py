import sys
sys.path.insert(0,'lib'); sys.path.insert(0,'store/claims/synthesis.split-of-q-under-the-edge-premise-and-the-window-reading')
import tp_premise; tp_premise.configure('store')
from fractions import Fraction as F
import check as C
from GA import mul
S,a,ad=C.modes(4)
occ=[C.fermi(q) for q in (2,3,7,12)]
rho=C.product_density(S,a,ad,occ)
c,s=F(3,5),F(4,5)
f,fd=C.combine([c,s,0,0],a),C.combine([c,s,0,0],ad)
nf=C.expect(S,rho,mul(fd,f,S)); print(nf,(1-nf)/nf)
f2, f2d = C.combine([c, 0, s, 0], a), C.combine([c, 0, s, 0], ad)
g2, g2d = C.combine([-s, 0, c, 0], a), C.combine([-s, 0, c, 0], ad)
print(C.expect(S,rho,mul(f2d,g2,S)), c*s*(occ[2]-occ[0]))
lo,hi=C.pi_bounds(); print(float(lo),float(hi))
l,h=C.exp_bounds(lo,hi,30); print(float(l),float(h))
l2,h2=C.exp_bounds(2*lo,2*hi,40); print(float(l2),float(h2))
a_,e_,b_=F(2),F(4),F(500)
p=(b_-e_)*(1+a_)/((b_-a_)*(1+e_)); print(p, p*C.fermi(a_)+(1-p)*C.fermi(b_))
for (a1,e1,b1) in ((F(2), F(4), F(500)), (F(1), F(23), F(535)), (F(3, 2), F(40), F(81))):
    for T in (F(1), F(535), F(1, 536), F(600) ** 2, F(7, 3)):
        p = (b1 - e1) * (1 + T * a1) / ((b1 - a1) * (1 + T * e1))
        n_even = F(1, 2) * C.fermi(T * a1) + F(1, 2) * C.fermi(T * b1)
        if not (n_even != C.fermi(T * e1) or p == F(1, 2)): print("even fail",a1,e1,b1,T)
T1=F(536); print(float(l2**2), float(T1*b_), float(h2), float(T1*a_))
