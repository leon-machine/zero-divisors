"""Shared scratch machinery: Cl(1,3), maps of bivectors, the space of I4-linear symmetric trace-free maps."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA
from GA import add, sub, scal, mul, gen

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
REC = [scal(ETA[i], E[i]) for i in range(4)]
I4 = {(0, 1, 2, 3): F(1)}
BLADES2 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
BIV = [{b: F(1)} for b in BLADES2]
ODD = [(0,), (1,), (2,), (3,), (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S)
    return out


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


def grade(x, k):
    return {b: c for b, c in x.items() if len(b) == k}


def wedge(a, b):
    return scal(F(1, 2), sub(m(a, b), m(b, a)))


def vdot(a, b):
    return GA.dot(a, b, S)


def Bdotv(B, a):
    """B . a for a bivector B and a vector a: (B a - a B)/2."""
    return grade(scal(F(1, 2), sub(m(B, a), m(a, B))), 1)


def sp(x, y):
    """<x y>_0"""
    return m(x, y).get((), F(0))


def cpair(x, y):
    """(x, y)_C = <xy>_0 + <xy>_4 as (re, im) with im the coefficient of I4."""
    z = m(x, y)
    return z.get((), F(0)), z.get((0, 1, 2, 3), F(0))


GRAM = [[sp(a, b) for b in BIV] for a in BIV]          # diagonal: -1 on e0ei, ... computed
RECB = [scal(F(1) / GRAM[i][i], BIV[i]) for i in range(6)]   # reciprocal bivectors (Gram is diagonal)
assert all(GRAM[i][j] == 0 for i in range(6) for j in range(6) if i != j)


def bcomp(x):
    """components of a bivector on BIV."""
    return [x.get(b, F(0)) for b in BLADES2]


def from_comp(c):
    return {b: F(v) for b, v in zip(BLADES2, c) if v != 0}


def apply_map(M, B):
    """W(B) for the 6x6 matrix M: W(B_j) = sum_i M[i][j] B_i."""
    c = bcomp(B)
    return from_comp([sum(M[i][j] * c[j] for j in range(6)) for i in range(6)])


JMAT = [[bcomp(m(I4, BIV[j]))[i] for j in range(6)] for i in range(6)]    # matrix of B -> I4 B


def rank(rows):
    rows = [r for r in rows if any(x != 0 for x in r)]
    return GA.mat_rank(rows) if rows else 0


def kernel(rows, ncols):
    rows = [list(r) for r in rows if any(x != 0 for x in r)]
    if not rows:
        return [[F(1) if i == j else F(0) for i in range(ncols)] for j in range(ncols)]
    return [list(v) for v in GA.field_kernel(rows)]


def weyl_space():
    """Basis (as 6x6 matrices) of the real-linear maps of bivectors that commute with I4, are symmetric for
    <A W(B)>_0 and have sum_J B^J W(B_J) with zero scalar and pseudoscalar parts."""
    rows = []
    idx = lambda i, j: 6 * i + j
    # commute with I4: M J - J M = 0
    for i in range(6):
        for j in range(6):
            r = [F(0)] * 36
            for k in range(6):
                r[idx(i, k)] += JMAT[k][j]
                r[idx(k, j)] -= JMAT[i][k]
            rows.append(r)
    # symmetric: g_ii M[i][j] = g_jj M[j][i]
    for i in range(6):
        for j in range(i + 1, 6):
            r = [F(0)] * 36
            r[idx(i, j)] += GRAM[i][i]
            r[idx(j, i)] -= GRAM[j][j]
            rows.append(r)
    # traces: tr M = 0 and tr(J M) = 0
    r = [F(0)] * 36
    for i in range(6):
        r[idx(i, i)] += 1
    rows.append(r)
    r = [F(0)] * 36
    for i in range(6):
        for k in range(6):
            r[idx(k, i)] += JMAT[i][k]
    rows.append(r)
    ker = kernel(rows, 36)
    return [[[v[idx(i, j)] for j in range(6)] for i in range(6)] for v in ker]


def contraction_space():
    """Basis of the symmetric maps W with sum_a e^a W(e_a ^ b) = 0 for every b."""
    rows = []
    idx = lambda i, j: 6 * i + j
    for i in range(6):
        for j in range(i + 1, 6):
            r = [F(0)] * 36
            r[idx(i, j)] += GRAM[i][i]
            r[idx(j, i)] -= GRAM[j][j]
            rows.append(r)
    for b in range(4):
        # sum_a e^a W(e_a ^ e_b): linear in M; collect per output blade
        acc = {}
        for a in range(4):
            if a == b:
                continue
            c = bcomp(wedge(E[a], E[b]))
            for j in range(6):
                if c[j] == 0:
                    continue
                for i in range(6):
                    out = m(REC[a], BIV[i])
                    for bl, v in out.items():
                        acc.setdefault(bl, [F(0)] * 36)
                        acc[bl][idx(i, j)] += v * c[j]
        rows.extend(acc.values())
    ker = kernel(rows, 36)
    return [[[v[idx(i, j)] for j in range(6)] for i in range(6)] for v in ker]


def flat(M):
    return [M[i][j] for i in range(6) for j in range(6)]
