"""RF: gauge block of the static logarithm from the stored heat-kernel Fact a4 alone, exact.
Constant phi, gauge parameter one, any field with curvature scalar R. Coefficients of (tr M^2, tr GS, tr S^2, R tr M, R tr S)."""
from fractions import Fraction as F
from itertools import product
d=lambda a,b:int(a==b)
# mixing -A^mu n.d_mu q: omega^mu_{nu q}=+n/2 delta, omega^mu_{q nu}=-n^T/2 delta. E=-P-omega.omega
# vectors: E=-Ric-(3/4)M ; scalars: E=-S+G  (M=M_V^2, tr M^2=tr G^2, tr M=tr G)
wwA=-F(1,4); wwq=-F(1,4)*4
eA=-1-wwA; eG=-wwq
assert (eA,eG)==(F(-3,4),1)
trM2=F(1,2)*(4*eA**2+eG**2)
GS=F(1,2)*(-2*eG); SS=F(1,2)
RM=F(1,2)*2*(-1)*eA + F(1,6)*(4*eA+eG); RS=-F(1,6)
# Omega on vectors from mixing: -1/4 (d_ma d_nb - d_na d_mb) M
om=lambda m,n,a,b:-F(1,4)*(d(m,a)*d(n,b)-d(n,a)*d(m,b))
R4=range(4)
trM2+=F(1,12)*sum(om(m,n,a,b)*om(m,n,b,a) for m,n,a,b in product(R4,repeat=4))
# cross with Riemann: check on S^3 x R : R_{abmn}=d_am d_bn-d_an d_bm on indices 1..3, R=6
Rm=lambda a,b,m,n:(d(a,m)*d(b,n)-d(a,n)*d(b,m)) if min(a,b,m,n)>0 else 0
Rs=sum(Rm(a,b,a,b) for a in R4 for b in R4); assert Rs==6
RM+=F(1,12)*2*sum(om(m,n,a,b)*Rm(b,a,m,n) for m,n,a,b in product(R4,repeat=4))/Rs
print('half-B gauge/scalar coefficients: trM^2',trM2,' tr GS',GS,' tr S^2',SS,' R trM',RM,' R trS',RS)
assert (trM2,GS,SS,RM,RS)==(F(3,2),-1,F(1,2),F(1,2),F(-1,6)); print('equals (1/2)B of clause (iii): 3/2, -1, 1/2, 1/2, -1/6')
