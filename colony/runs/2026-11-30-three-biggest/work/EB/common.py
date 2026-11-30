"""Scratch helpers (EB): Cl(1,3) vectors, symmetric maps as matrices, stored first-order symbols."""
import sys
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/leon-machine/zero-divisors/lib')
import GA
from GA import add, gen, mul, scal, sub

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
REC = [scal(ETA[i], E[i]) for i in range(4)]


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x}


def comps(v):
    return [v.get((i,), F(0)) for i in range(4)]


def dot(a, b):
    return GA.dot(a, b, S)


def mdot(x, y):
    return sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(4))


def g1(x):
    return {b: c for b, c in x.items() if len(b) == 1}


def wedge(a, b):
    return scal(F(1, 2), sub(mul(a, b, S), mul(b, a, S)))


def vdotB(a, B):
    return g1(scal(F(1, 2), sub(mul(a, B, S), mul(B, a, S))))


def apply(H, a):
    """h(a) = sum H[m][n] (a.e_m) e_n  (the stored convention)."""
    out = {}
    for m in range(4):
        am = dot(a, E[m])
        if am == 0:
            continue
        for n in range(4):
            if H[m][n]:
                out = add(out, scal(am * H[m][n], E[n]))
    return out


def mat_of(fn):
    """matrix H of a linear map fn in the stored convention: H[m][n] = coefficient of e_n in fn(e^m)."""
    H = [[F(0)] * 4 for _ in range(4)]
    for m in range(4):
        img = fn(REC[m])
        for n in range(4):
            H[m][n] = img.get((n,), F(0))
    return H


def outer(x, y):
    """the symmetric map a -> (a.x) y + (a.y) x, x, y component lists."""
    return [[F(x[m]) * F(y[n]) + F(y[m]) * F(x[n]) for n in range(4)] for m in range(4)]


def dyad(x):
    """a -> (a.x) x."""
    return [[F(x[m]) * F(x[n]) for n in range(4)] for m in range(4)]


def idmat():
    return [[F(ETA[m]) if m == n else F(0) for n in range(4)] for m in range(4)]


def madd(A, B, c=1):
    return [[A[m][n] + c * B[m][n] for n in range(4)] for m in range(4)]


def mscal(c, A):
    return [[c * x for x in row] for row in A]


def trace(M):
    return sum(ETA[a] * M[a][a] for a in range(4))


def pair(A, B):
    return sum(ETA[a] * ETA[n] * A[a][n] * B[a][n] for a in range(4) for n in range(4))


def mapvec(M, x):
    """components of M applied to the vector with components x."""
    return comps(apply(M, vec(x)))


def riem(H, k, B):
    """stored first-order curvature R_k[h](B) = -1/2 k ^ h(B.k)."""
    kv = vec(k)
    return scal(F(-1, 2), wedge(kv, apply(H, GA.neg(vdotB(kv, B)))))


def ricci_mat(H, k):
    R = [[F(0)] * 4 for _ in range(4)]
    for m in range(4):
        img = {}
        for b in range(4):
            img = add(img, vdotB(REC[b], riem(H, k, wedge(E[b], REC[m]))))
        for n in range(4):
            R[m][n] = dot(img, REC[n])
    return R


def einstein(H, k):
    R = ricci_mat(H, k)
    t = trace(R)
    return [[R[m][n] - (F(1, 2) * t * ETA[m] if m == n else 0) for n in range(4)] for m in range(4)]


def scalar_curv(H, k):
    return trace(ricci_mat(H, k))


def Q(k):
    return mdot(k, k)


def sym_basis():
    out = []
    for m in range(4):
        for n in range(m, 4):
            H = [[F(0)] * 4 for _ in range(4)]
            H[m][n] = F(1)
            H[n][m] = F(1)
            out.append(H)
    return out


def flat(M):
    return [M[m][n] for m in range(4) for n in range(4)]


def rank(rows):
    return GA.mat_rank([list(r) for r in rows]) if rows else 0


def tt_maps(m1, m2):
    """eps_+(a) = (a.m1) m1 - (a.m2) m2, eps_x(a) = (a.m1) m2 + (a.m2) m1."""
    plus = madd(dyad(m1), dyad(m2), -1)
    cross = outer(m1, m2)
    return plus, cross


def rotor_act_vec(R, a):
    return g1(mul(mul(R, a, S), GA.reverse(R), S))


def rotor_act_map(R, H):
    """(R.h)(a) = R h(R~ a R) R~."""
    Rt = GA.reverse(R)
    return mat_of(lambda a: rotor_act_vec(R, apply(H, g1(mul(mul(Rt, a, S), R, S)))))


def null_rotor(k, v):
    """1 + k v / 2 for null k and v orthogonal to k."""
    return add(GA.sc(1), scal(F(1, 2), mul(vec(k), vec(v), S)))
