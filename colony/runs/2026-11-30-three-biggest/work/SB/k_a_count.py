"""K-a: the count question, exact. Units of 1/(360 (4 pi)^2).
Weights (Weyl-square in units of the scalar's 3, Euler): scalar (1,1), Weyl (3, 11/2), vector (12, 62),
weight-zero fourth-order scalar (-8, -28) [stored Fact (c) / Boyle-Turok Eq. (16)]; vacuum: 1, -2, 2, 2."""
from fractions import Fraction as F
import sys
sys.path.insert(0, 'lib')

aS, aW, aV, aZ = F(1), F(11, 2), F(62), F(-28)
cS, cW, cV, cZ = F(1), F(3), F(12), F(-8)
vS, vW, vV, vZ = F(1), F(-2), F(2), F(2)

nW, nV = 48, 12
print("Euler weight fermions+vectors:", nW*aW + nV*aV, " Weyl-square (c units):", nW*cW + nV*cV)
# for each n0, the n' required by a and by c
sols = []
for n0 in range(0, 200):
    na = (n0*aS + nW*aW + nV*aV) / (-aZ)
    nc = (n0*cS + nW*cW + nV*cV) / (-cZ)
    if na == nc:
        sols.append((n0, na))
print("n0 in [0,200) with equal requirement:", sols)
n0 = 8
print("n0=8: a needs", (n0*aS + nW*aW + nV*aV)/(-aZ), " c needs", (n0*cS + nW*cW + nV*cV)/(-cZ))
# difference of the two conditions: (a) - (c): n0 cancels
print("a - c condition:", (nW*(aW-cW) + nV*(aV-cV)), "=", (cZ - aZ), "* n'")
# vacuum energy at (0, 36)
print("vacuum bracket at n0=0,n'=36:", 0*vS + nW*vW + nV*vV + 36*vZ, "; at n0=8:", 8 + nW*vW + nV*vV + 36*vZ)
# general solution of the three conditions in (n0, nW, n') given nV
# unknown x = (n0, nW, n'); equations M x = -col*nV
import GA
M = [[aS, aW, aZ], [cS, cW, cZ], [vS, vW, vZ]]
rhs = [-aV, -cV, -vV]
# solve by Cramer
def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
d = det3(M)
sol = []
for j in range(3):
    Mj = [[(rhs[i] if k == j else M[i][k]) for k in range(3)] for i in range(3)]
    sol.append(det3(Mj)/d)
print("det", d, " solution per vector (n0, nW, n'):", sol)
# with elementary scalars forced (n0 = 8): can any (nW, nV, n') integers cancel all three? two eqs a,c in n': need
# 8 + 5.5 nW + 62 nV = 28 n', 8 + 3 nW + 12 nV = 8 n', 8 - 2 nW + 2 nV + 2 n' = 0
M2 = [[aW, aV, aZ], [cW, cV, cZ], [vW, vV, vZ]]
rhs2 = [-8*aS, -8*cS, -8*vS]
d2 = det3(M2)
print("det for (nW,nV,n') at fixed n0:", d2, "(zero: the three conditions are dependent on that plane)")
# rank check: the homogeneous solution (4,1,3) spans the kernel; is rhs2 in the image?
print("rank M2:", GA.mat_rank(M2), " rank augmented:", GA.mat_rank([M2[i] + [rhs2[i]] for i in range(3)]))
