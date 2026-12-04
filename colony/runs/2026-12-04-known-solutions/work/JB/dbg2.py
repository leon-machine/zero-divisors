import sys
sys.path.insert(0,'/home/claude/phys-graph/lib')
import tp_premise; tp_premise.configure('/home/claude/phys-graph/store')
from check import *
i=0;pt=POINTS[0];L=F(6)
S = Setup(pt, 3)
P = S.legendre(L, F(2), F(-3))
f, fp, r = S.f, S.fp, S.r
H0, H1, H2, j0, j1, K, G = [S.generic(COEF[(i + n) % 7]) for n in range(7)]
c = -G / 2
b = f * (j1 + r * r * G.d(1) / 2)
a = -(j0 + r * r * G.d(0) / 2) / f
B0 = {bl: F(COEF[(i + 2) % 7][n + 1]) for n, bl in enumerate(BIV)}
v = [val(x) for x in (H0, H1, H2, j0, j1, K, G)]
k = fadd(symmetric_field(S, even_metric(S, P, *v)), val_rotation(S, B0))
k1 = fadd(k, values(displacement(S, even_displacement(S, P, a, b, c))))
H0n = H0 - fp * b / f - 2 * a.d(0)
H1n = H1 - f * a.d(1) + b.d(0) / f
H2n = H2 - fp * b / f + 2 * b.d(1)
Kn = K + 2 * b / r
closed = (H0 - fp * (j1 + r * r * G.d(1) / 2) + (2 * j0.d(0) + r * r * G.d(0).d(0)) / f,
          H1 + f * ((j0 + r * r * G.d(0) / 2) / f).d(1) + j1.d(0) + r * r * G.d(0).d(1) / 2,
          H2 - fp * (j1 + r * r * G.d(1) / 2) + 2 * (f * (j1 + r * r * G.d(1) / 2)).d(1),
          K + 2 * f * (j1 + r * r * G.d(1) / 2) / r)
print([str(val(x)) for x in (H0n, H1n, H2n, Kn)] , [str(val(x)) for x in closed])
target = rw_even(S, P, val(H0n), val(H1n), val(H2n), val(Kn))
B = reciprocal_wedge(S, fadd(k1, target, -1))
print(meq(fadd(k1, val_rotation(S, B), -1), target), len(B))
print(metric_change(S,k1)); print(metric_change(S,target))
print(reciprocal_wedge(S, target), -val(H1n)*val(P)/2)
