"""Scratch (TB). (a) the PG family at n(0) = 0: flat spacetime and de Sitter in the Schwarzschild module W.
(b) Kerr ring: corank-one limits of the rescaled cometric in the stored diagonal null-frame class."""
import sys
sys.path.insert(0, 'lib')
from fractions import Fraction as F
import GA
S13 = GA.sig(1, 3); E = [GA.gen(i) for i in range(4)]
UP = [E[0], GA.neg(E[1]), GA.neg(E[2]), GA.neg(E[3])]
def gram_pg(beta, s):
    hbT = lambda b: GA.sub(b, GA.scal(beta * GA.dot(b, E[1], S13), E[0]))
    fr = [GA.scal(s, UP[1]), UP[0], UP[2], UP[3]]
    return [[GA.dot(hbT(a), hbT(b), S13) for b in fr] for a in fr]
def det(Mx):
    n = len(Mx)
    if n == 1: return Mx[0][0]
    return sum((-1) ** j * Mx[0][j] * det([row[:j] + row[j + 1:] for row in Mx[1:]]) for j in range(n) if Mx[0][j])
# (a) flat: beta = 0. de Sitter: beta = c r, c^2 = Lambda/3 (rational c), so sqrt(r) beta = c s^3.
for c in [F(0), F(1, 2), F(3)]:
    for s in [F(1, 5), F(1, 3), F(2)]:
        r = s * s; beta = c * r
        Gm = gram_pg(beta, s)
        assert Gm == [[c * c * r ** 3 - r, -c * s ** 3, 0, 0], [-c * s ** 3, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]], Gm
        assert det(Gm) == -r
    G0 = [[F(0), F(0), 0, 0], [F(0), F(1), 0, 0], [0, 0, F(-1), 0], [0, 0, 0, F(-1)]]
    assert GA.field_rank(G0) == 3 and GA.field_kernel(G0)[0][1] == 0     # radical = rho (the conormal slot)
print("(a) flat and de Sitter in W: Gram [[c^2 r^3 - r, -c s^3],[.,1]] + diag(-1,-1), det = -r, corank one at r = 0, radical rho")

# (b) Kerr ring, cover coordinate rho > 0, pulse coefficient c = 2 M cos psi (rational samples, either sign, and 0).
# Frame (k, l, e1, e2), eta(k,l) = 1, e_i^2 = -1. Cometric eta^{-1} + (c / rho) k (x) k as a tensor; on the dual
# (covector) frame its Gram is: <k,l> = 1, <l,l>-slot carries c/rho, e_i: -1.  Rescale by rho^(a_k, a_l, a_1, a_2):
# entries: kl: rho^(a_k + a_l); pulse slot: c rho^(2 a_k - 1); the other null slot: 0 identically; e_i: -rho^(2 a_i).
def block(c, x, twoak, twoal):          # x = sqrt(rho), weights doubled
    return [[c * x ** (2 * twoak - 2), x ** (twoak + twoal)], [x ** (twoak + twoal), F(0)]]
# identically: det of the null block = -rho^(2(a_k + a_l)), independent of c: the pulse never changes the determinant
for c in [F(3), F(-2), F(0), F(1, 7)]:
    for x in [F(1, 2), F(1, 3)]:
        for tk in (0, 1, 2):
            for tl in (-2, -1, 0, 1, 2):
                B = block(c, x, tk, tl)
                assert det(B) == -(x ** (2 * (tk + tl)))
# pulse kept (finite nonzero where c != 0) iff a_k = 1/2.  Then:
#  a_l = -1/2: block [[c, 1],[1, 0]] nondegenerate for every c (stored exceptional regime).
#  a_l > -1/2: limit block [[c, 0],[0, 0]]: rank 1 where c != 0, rank 0 where c = 0 (corank TWO on the faces cos psi = 0)
#              radical = the null slot with identically zero diagonal; Schur complement S = -rho^(1 + 2 a_l) / c
for c in [F(3), F(-2), F(1, 7)]:
    for x in [F(1, 2), F(1, 3), F(1, 10)]:
        for tl in (0, 1, 2):
            B = block(c, x, 1, tl)
            S = B[1][1] - B[0][1] * B[1][0] / B[0][0]
            assert S == -(x ** (2 * (1 + tl))) / c           # = -rho^(1 + 2 a_l) / c
print("(b) Kerr: null block det = -rho^(2(a_k+a_l)); pulse kept iff a_k = 1/2; then S = -rho^(1+2a_l)/(2M cos psi)")
# first order in rho iff a_l = 0, and then the off-diagonal entry is rho^(1/2): not smooth in rho;
# smooth in x = sqrt(rho): block [[c, x],[x, 0]], S = -x^2 / c: order two in x.
# general: block [[A, B],[B, 0]] smooth in y with A(0) != 0, B(0) = 0: S = -B^2/A has even order >= 2.
