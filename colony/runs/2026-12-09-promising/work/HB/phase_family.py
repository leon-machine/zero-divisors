"""Scratch: 2x2 Mellin-fibre symbols [[c, z I s],[-conj(z) I s, 1-c]] with q = e^{-pi w} rational, z on the unit circle
(Gaussian rational).  Each is a self-adjoint projection with diagonal (c, 1-c); it equals the null vacuum's fibre
(z = 1) only for z = 1.  So the pure stationary gauge-invariant quasi-free states of the carrier whose halves are the
thermal states at 2 pi / kappa form (at least) a circle, not two points."""
import sys
sys.path.insert(0, 'lib')
from fractions import Fraction as F
import GA
qi = GA.qi
I = qi(0, 1)
def conj(a): return qi(a.re, -a.im)
def mm(A, B): return [[A[i][0]*B[0][j] + A[i][1]*B[1][j] for j in range(2)] for i in range(2)]
ok = True
for q in (F(1, 2), F(2, 3), F(5)):
    c = qi(1/(1+q*q)); s = qi(q/(1+q*q))
    for z in (qi(1), qi(-1), qi(F(3, 5), F(4, 5)), qi(0, 1), qi(F(5, 13), F(-12, 13))):
        C = [[c, z*I*s], [qi(0)-conj(z)*I*s, qi(1)-c]]
        P = mm(C, C)
        proj = all(P[i][j] == C[i][j] for i in range(2) for j in range(2))
        herm = C[1][0] == conj(C[0][1])
        same = C[0][1] == I*s
        ok = ok and proj and herm and (same == (z == qi(1)))
print(ok)
