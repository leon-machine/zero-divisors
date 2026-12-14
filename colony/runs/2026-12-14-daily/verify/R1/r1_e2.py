"""Referee R1, entity 2: own recomputation in exact arithmetic (GA.py, Fractions).

(a) adjugate identity det(e) e^{-1}(A) = e^T(A I) I^{-1} on all 16 blades for a non-symmetric rational e;
(b) the density det(e) curvature-scalar/2 computed the stored way (inverse, determinant) is a quadratic
    polynomial in t along e + t delta (third difference zero), with Omega and its derivatives arbitrary;
(c) its exact t-derivative equals -det(e) sum_b e^b . G(delta(hbar(e_b))) with my own Einstein map;
(d) the flat divergence of e^mu . G_d(e_a) (G of the part linear in the derivatives of Omega, at e = id)
    vanishes when the second derivatives of Omega are symmetric, and not otherwise.
"""
import sys
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA

SQ = (1, -1, -1, -1)
ETA = SQ
def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out
I = m(*[GA.gen(i) for i in range(4)])
IINV = GA.neg(I)                        # I^2 = -1
assert GA.eq(m(I, IINV), GA.sc(1))
BL = GA.all_blades(4)

def vecof(coeffs):
    return GA.add(*[GA.scal(c, GA.gen(i)) for i, c in enumerate(coeffs)]) if any(coeffs) else {}
def outer(M):
    """outermorphism of the matrix M (column j = image of e_j) as a map on multivectors"""
    def f(x):
        out = {}
        for b, c in x.items():
            img = GA.sc(c)
            for j in b:          # blade of orthogonal generators: product = wedge
                img = wedge(img, vecof([M[i][j] for i in range(4)]))
            out = GA.add(out, img)
        return out
    return f
def wedge(A, v):
    """A ^ v for a multivector A and a vector v: grade-raising part of A v, blade by blade"""
    out = {}
    for b, c in A.items():
        prod = m({b: c}, v)
        out = GA.add(out, {bb: cc for bb, cc in prod.items() if len(bb) == len(b) + 1})
    return out
def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    return sum(((-1) ** j) * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(n))
def inv(M):
    n = len(M); A = [list(r) + [F(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c] != 0); A[c], A[p] = A[p], A[c]
        pv = A[c][c]; A[c] = [x / pv for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c]; A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return [r[n:] for r in A]
def adj(M):
    # e^T(e_j) = sum_k N[k][j] e_k with N[k][j] = eta_jj M[j][k] / eta_kk  (a . e^T(b) = e(a) . b)
    return [[F(ETA[j]) * M[j][k] / ETA[k] for j in range(4)] for k in range(4)]

ok = True
def rep(label, cond):
    global ok
    ok &= bool(cond); GA.check(label, bool(cond))

e = [[F(2), F(1, 3), F(0), F(-1)], [F(1, 2), F(1), F(2), F(0)], [F(-1), F(0), F(3), F(1, 5)], [F(0), F(1), F(-2, 7), F(1)]]
rep('e is not symmetric and not eta-self-adjoint', e != [list(r) for r in zip(*e)] and adj(e) != e)
de = det(e); einv = inv(e)
lhs_ok = True
for b in BL:
    A = {b: F(1)}
    lhs = GA.scal(de, outer(einv)(A))
    rhs = m(outer(adj(e))(m(A, I)), IINV)
    lhs_ok &= GA.eq(lhs, rhs)
rep('(a) det(e) e^{-1}(A) = e^T(A I) I^{-1} on all 16 blades (grades 0 to 4)', lhs_ok)
# the version with e and e^T exchanged on one side fails (so the identity is not blind to the adjoint)
bad = all(GA.eq(GA.scal(de, outer(einv)({b: F(1)})), m(outer(e)(m({b: F(1)}, I)), IINV)) for b in BL)
rep('(a) the same with e in place of e^T fails', not bad)

# curvature data: Omega(e_mu) bivectors and d_nu Omega(e_mu), arbitrary rationals
BIVB = list(combinations(range(4), 2))
def biv(cs):
    return {b: F(c) for b, c in zip(BIVB, cs) if c != 0}
import itertools
seq = itertools.cycle([3, -1, 2, 5, -4, 1, 0, 7, -2, 1, 6, -3, 2, -5, 4, 1, -1, 3])
OM = [biv([next(seq) for _ in range(6)]) for mu in range(4)]
seq2 = itertools.cycle([1, 4, -2, 0, 3, -6, 5, 2, -1, -3, 2, 7, -4, 1, 1, 2, -2, 5, 3])
DOM = [[biv([F(next(seq2), 3) for _ in range(6)]) for mu in range(4)] for nu in range(4)]   # DOM[nu][mu] = d_nu Omega(e_mu)
def comm(A, B):
    return GA.scal(F(1, 2), GA.sub(m(A, B), m(B, A)))
def Rbasis(quad=True):
    R = {}
    for (mu, nu) in BIVB:
        r = GA.sub(DOM[mu][nu], DOM[nu][mu])
        if quad:
            r = GA.add(r, comm(OM[mu], OM[nu]))
        R[(mu, nu)] = r
    return R
def Rmap(Rb):
    def R(B):
        out = {}
        for b, c in B.items():
            assert len(b) == 2
            out = GA.add(out, GA.scal(c, Rb[b]))
        return out
    return R
def dotvB(a, B):      # a . B for vector a, bivector B
    return {k: v for k, v in GA.scal(F(1, 2), GA.sub(m(a, B), m(B, a))).items() if len(k) == 1}
def recip(i):
    return GA.scal(F(1, ETA[i]), GA.gen(i))
def einstein(hb, R):
    """returns (G as a function of vectors, scalar), curv(B) = -R(hbar(B))"""
    H = outer(hb)
    curv = lambda B: GA.neg(R(H(B)))
    def ric(b):
        out = {}
        for a in range(4):
            Bv = {k: v for k, v in m(GA.gen(a), b).items() if len(k) == 2}   # e_a ^ b
            out = GA.add(out, dotvB(recip(a), curv(Bv)))
        return out
    scal_ = sum(GA.mul(recip(b), ric(GA.gen(b)), SQ).get((), F(0)) for b in range(4))
    G = lambda a: GA.sub(ric(a), GA.scal(scal_ / 2, a))
    return G, scal_
def density(E, R):
    G, s = einstein(inv(E), R)
    return det(E) * s / 2

R = Rmap(Rbasis())
delta = [[F(0), F(1), F(-1, 2), F(0)], [F(2), F(0), F(0), F(1)], [F(0), F(-1), F(1, 3), F(0)], [F(1), F(0), F(0), F(-2)]]
def line(t):
    return [[e[i][j] + t * delta[i][j] for j in range(4)] for i in range(4)]
vals = [density(line(F(t)), R) for t in range(4)]
third = vals[3] - 3 * vals[2] + 3 * vals[1] - vals[0]
rep('(b) the stored density along e + t delta is quadratic in t (third difference 0), Omega arbitrary', third == 0)
deriv = (-3 * vals[0] + 4 * vals[1] - vals[2]) / 2
hb = inv(e)
G, s = einstein(hb, R)
rhs = F(0)
for b in range(4):
    hb_eb = [hb[i][b] for i in range(4)]
    dv = [sum(delta[i][k] * hb_eb[k] for k in range(4)) for i in range(4)]
    rhs += GA.mul(recip(b), G(vecof(dv)), SQ).get((), F(0))
rhs = -de * rhs
rep('(c) d/dt density = -det(e) sum_b e^b . G(delta(hbar(e_b))) at a non-torsion-free Omega', deriv == rhs)
rep('(c) with the opposite sign it fails (value nonzero)', deriv != 0)
# G is not symmetric here
Gs = [[GA.mul(GA.gen(a), G(GA.gen(b)), SQ).get((), F(0)) for b in range(4)] for a in range(4)]
rep('(c) the Einstein map at this sample is not symmetric', any(Gs[a][b] != Gs[b][a] for a in range(4) for b in range(4)))

# (d) divergence of e^mu . G_d(e_a) at e = id with Omega quadratic in x
def div_term(D2, a):
    """sum_mu d_mu (e^mu . G_d(e_a)) where d_rho Omega(e_sigma) is linear in x with d_mu d_rho Omega(e_sigma) = D2[mu][rho][sigma]"""
    total = F(0)
    ID = [[F(int(i == j)) for j in range(4)] for i in range(4)]
    for mu in range(4):
        # d_mu of the first-derivative array: replace DOM[rho][sigma] by D2[mu][rho][sigma]
        Rb = {}
        for (r_, s_) in BIVB:
            Rb[(r_, s_)] = GA.sub(D2[mu][r_][s_], D2[mu][s_][r_])
        Gd, _ = einstein(ID, Rmap(Rb))
        total += GA.mul(recip(mu), Gd(GA.gen(a)), SQ).get((), F(0))
    return total
seq3 = itertools.cycle([2, -1, 3, 1, -2, 4, 0, 5, -3, 1, 2, -4, 6, 1, -1])
RAW = {(mu, rho, sig): biv([next(seq3) for _ in range(6)]) for mu in range(4) for rho in range(4) for sig in range(4)}
SYM = [[[GA.add(RAW[(mu, rho, sig)], RAW[(rho, mu, sig)]) for sig in range(4)] for rho in range(4)] for mu in range(4)]
NSY = [[[{} for sig in range(4)] for rho in range(4)] for mu in range(4)]
NSY[0][2][1] = {(0, 2): F(1)}   # only d_0 d_2 Omega(e_1) nonzero: not symmetric in (mu, rho)
rep('(d) flat divergence vanishes for symmetric second derivatives, all four components',
    all(div_term(SYM, a) == 0 for a in range(4)))
rep('(d) and does not vanish for a non-symmetric array', any(div_term(NSY, a) != 0 for a in range(4)))
print('ALL OK' if ok else 'SOMETHING FAILED')
