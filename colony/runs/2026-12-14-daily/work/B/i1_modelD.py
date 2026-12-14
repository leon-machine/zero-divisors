"""I1 scratch, T1.1: the identically conserved quadratic term Theta of stored model D is the first-order
field derivative of a cubic density. Momentum form: for symmetric maps eps1, eps2, eps3 and momenta
k1, k2, p = k1 + k2 (the third wave has momentum -p; the curvature is even in the momentum),
   trace( (R1 R2 + R2 R1) R_p[eps3] )  =  c * < eps3 , Theta_p >,      a.Theta_p(b) = (p^a).(R1R2+R2R1)(p^b),
with one constant c, where R_k[h](B) = -(1/2) k ^ h(B.k) and <h1,h2> = sum_a h1(e_a).h2(e^a).
Also T1.3: the density in the variable h-bar is not polynomial (one-parameter family)."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations
import GA
from GA import add, gen, mul, scal, sub

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
ER = [scal(F(ETA[i]), E[i]) for i in range(4)]         # reciprocal frame
BIV = [mul(E[i], E[j], S) for i, j in combinations(range(4), 2)]
BIVR = [mul(ER[j], ER[i], S) for i, j in combinations(range(4), 2)]   # reciprocal bivectors: BIVR_I . BIV_J = delta


def vec(c):
    out = {}
    for i in range(4):
        if c[i]:
            out = add(out, scal(F(c[i]), E[i]))
    return out


def grade(x, k):
    return {b: v for b, v in x.items() if len(b) == k}


def sp(x):
    return x.get((), F(0))


def wedge_vv(a, b):
    return grade(mul(a, b, S), 2)


def dot_Bv(B, v):
    """B . v for a bivector B and a vector v: grade 1 of (Bv - vB)/2."""
    return scal(F(1, 2), sub(mul(B, v, S), mul(v, B, S)))


def dotBB(A, B):
    return sp(mul(A, B, S))


def apply_map(h, v):
    """h: 4x4 list, h(e_j) = sum_i h[i][j] e_i; v a vector element."""
    comps = [sp(mul(v, ER[j], S)) for j in range(4)]     # v = sum_j comps[j] e_j
    out = {}
    for j in range(4):
        if comps[j]:
            for i in range(4):
                if h[i][j]:
                    out = add(out, scal(comps[j] * h[i][j], E[i]))
    return out


def sym_map(m):
    """make a map symmetric for the metric: h(a).b = a.h(b). m symmetric 4x4 of components h_ab = e_a.h(e_b)."""
    # h(e_b) = sum_a h_ab e^a = sum_a h_ab eta_a e_a
    return [[F(ETA[a]) * F(m[a][b]) for b in range(4)] for a in range(4)]


def curv(k, h):
    """the operator B -> -(1/2) k ^ h(B.k), as a 6x6 matrix on BIV (columns = images)."""
    cols = []
    for B in BIV:
        img = scal(F(-1, 2), wedge_vv(k, apply_map(h, dot_Bv(B, k))))
        cols.append([dotBB(BIVR[I], img) for I in range(6)])
    return [[cols[J][I] for J in range(6)] for I in range(6)]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(6)) for j in range(6)] for i in range(6)]


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(6)] for i in range(6)]


def op_apply(M, B):
    comps = [dotBB(BIVR[I], B) for I in range(6)]
    out = {}
    for I in range(6):
        c = sum(M[I][J] * comps[J] for J in range(6))
        if c:
            out = add(out, scal(c, BIV[I]))
    return out


SYMS = [[[1, 2, 0, 1], [2, 0, 1, 3], [0, 1, -1, 2], [1, 3, 2, 1]],
        [[0, 1, 1, 0], [1, 2, 0, -1], [1, 0, 3, 1], [0, -1, 1, 1]],
        [[2, 0, 1, 1], [0, 1, 2, 0], [1, 2, 0, 3], [1, 0, 3, -2]],
        [[1, 1, 1, 1], [1, -1, 0, 2], [1, 0, 2, 0], [1, 2, 0, 3]]]
MOMS = [((1, 0, 0, 1), (2, 1, 0, 0)), ((3, 2, 2, 1), (1, 0, 1, 0)), ((1, 2, 0, 3), (0, 1, 1, 1)), ((5, 3, 0, 4), (1, 0, 0, -1))]
ratios = set()
for (k1c, k2c) in MOMS:
    k1, k2 = vec(k1c), vec(k2c)
    p = add(k1, k2)
    for i in range(4):
        for j in range(4):
            for l in range(4):
                e1, e2, e3 = sym_map(SYMS[i]), sym_map(SYMS[j]), sym_map(SYMS[l])
                R1, R2, R3 = curv(k1, e1), curv(k2, e2), curv(p, e3)
                M = madd(mm(R1, R2), mm(R2, R1))
                tr = sum(mm(M, R3)[I][I] for I in range(6))
                # <eps3, Theta_p> = sum_a eps3(e_a) . Theta_p(e^a),  x.Theta_p(y) = (p^x).M(p^y)
                pairing = F(0)
                for a in range(4):
                    x = apply_map(e3, E[a])
                    pairing += dotBB(wedge_vv(p, x), op_apply(M, wedge_vv(p, ER[a])))
                if pairing != 0:
                    ratios.add(tr / pairing)
                else:
                    ratios.add('zero' if tr == 0 else 'MISMATCH')
print('T1.1 ratios trace / <eps3, Theta_p> over', len(MOMS) * 64, 'samples:', ratios)
# T1.3: e = (1 - t)^(-1) id for h-bar = (1 - t) id: the density, of degree two in e, is (1 - t)^(-2) times its
# value at t = 0: Taylor coefficients n + 1, never zero.
print('T1.3 Taylor coefficients of (1 - t)^(-2):', [n + 1 for n in range(8)])
