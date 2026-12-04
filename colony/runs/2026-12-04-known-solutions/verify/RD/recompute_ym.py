"""RD's own recomputation for the Yang-Mills entity, independent of its check.py.

Own Cl(1,3) (bitmask blades, sympy Rationals, exact), signature (+,-,-,-).
(1) Dirac line: Pi(Gamma_A(k1, w)) = (1 + lam) Pi(w) - lam (k2.w)/q^2 Pi(k1) with lam a symbol, and the mirror;
    Pi(Gamma_S(k1, w)) = 0 at nu = 0; scalar part of alpha-hat = Pi(k2)/q^2.
    Plus the hidden-hypothesis test: exchange colour factor lam f_abc X_c instead of lam [X_a, X_b].
(2) Four gauge quanta on a second, independent kinematic family: A_mu = J R + (mu - 1) C, and whether R lies in the
    span of the three contact structures (it decides the converse 'exactly when Jacobi and mu = 1' for non-Lie f).
"""
from itertools import product
import sympy as sp

ETA = [1, -1, -1, -1]


def bmul(a, b):
    # sign of e_a e_b for bitmask blades, metric diag(ETA)
    s = 1
    x = a >> 1
    while x:
        if bin(x & b).count("1") % 2:
            pass
        x >>= 1
    # standard reordering sign
    s = 1
    aa = a >> 1
    while aa:
        s *= (-1) ** bin(aa & b).count("1")
        aa >>= 1
    common = a & b
    for i in range(4):
        if common >> i & 1:
            s *= ETA[i]
    return s, a ^ b


def mul(A, B):
    out = {}
    for a, ca in A.items():
        for b, cb in B.items():
            s, r = bmul(a, b)
            out[r] = sp.expand(out.get(r, 0) + s * ca * cb)
    return {k: v for k, v in out.items() if v != 0}


def add(*As):
    out = {}
    for A in As:
        for k, v in A.items():
            out[k] = sp.expand(out.get(k, 0) + v)
    return {k: v for k, v in out.items() if v != 0}


def scal(c, A):
    return {k: sp.expand(c * v) for k, v in A.items() if sp.expand(c * v) != 0}


def vec(c):
    return {1 << i: sp.Rational(c[i]) for i in range(4) if c[i] != 0}


def S(c):
    return {0: sp.Rational(c)} if c != 0 else {}


def dot(u, w):
    return sum(ETA[i] * u.get(1 << i, 0) * w.get(1 << i, 0) for i in range(4))


def eq(A, B):
    return add(A, scal(-1, B)) == {}


E = [vec([int(i == j) for j in range(4)]) for i in range(4)]

# ---------------------------------------------------------------- (1) Dirac line
p, pp, m = vec([5, 1, 2, 2]), vec([-5, 1, 2, 2]), 4
k1, k2 = vec([5, 3, 4, 0]), vec([5, -3, -4, 0])
assert dot(p, p) == 16 and dot(pp, pp) == 16 and dot(k1, k1) == 0 and dot(k2, k2) == 0
assert eq(add(p, scal(-1, pp)), add(k1, k2))
q2 = 2 * dot(k1, k2)
lam, nu = sp.symbols("lam nu")


def Pi(X):
    return mul(mul(add(pp, S(m)), X), add(p, S(m)))


def G1(u, w):
    return scal(sp.Rational(1, -2 * dot(p, k1)), mul(mul(w, add(p, scal(-1, k1), S(m))), u))


def G2(u, w):
    return scal(sp.Rational(1, -2 * dot(p, k2)), mul(mul(u, add(p, scal(-1, k2), S(m))), w))


def V(u, w):
    return add(scal(dot(u, w), add(k1, scal(-1, k2))), scal(dot(u, add(k1, scal(2, k2))), w),
               scal(-dot(w, add(scal(2, k1), k2)), u))


def GA_(u, w):
    return add(scal(sp.Rational(1, 2), add(G2(u, w), scal(-1, G1(u, w)))), scal(lam / q2, V(u, w)))


def GS_(u, w):
    return add(scal(sp.Rational(1, 2), add(G1(u, w), G2(u, w))), S(0) if True else {}, scal(-nu * dot(u, w), {0: 1}))


ok = True
for w in E + [vec([1, 2, -1, 3])]:
    lhs = Pi(GA_(k1, w))
    rhs = add(scal(1 + lam, Pi(w)), scal(-lam * dot(k2, w) / q2, Pi(k1)))
    ok &= eq(lhs, rhs)
    lhs = Pi(GA_(w, k2))
    rhs = add(scal(-(1 + lam), Pi(w)), scal(lam * dot(k1, w) / q2, Pi(k2)))
    ok &= eq(lhs, rhs)
    ok &= eq(Pi(GS_(k1, w)), scal(-nu * dot(k1, w), Pi(S(1))))
    ok &= eq(Pi(GS_(w, k2)), scal(-nu * dot(k2, w), Pi(S(1))))
print("Dirac contraction identities (lam, nu symbolic):", ok)
alpha = scal(sp.Rational(1, q2), Pi(k2))
print("alpha-hat scalar part:", alpha.get(0, 0), "  q^2 =", q2)
print("Pi(k1 + k2) = 0:", Pi(add(k1, k2)) == {})
print("Pi(1) scalar part:", Pi(S(1)).get(0, 0))

# hidden hypothesis: with the exchange colour factor lam * f_abc X_c, closure of the non-ghost part needs
# [X_a, X_b] + lam f_abc X_c = 0.  Test with X = so(3) generators of a real 3-dim module scaled by t:
# X_a = t L_a, [X_a, X_b] = t^2 eps_abc L_c = t eps_abc X_c: closes only if lam = -t, i.e. f = structure constants of X.
t = sp.symbols("t")


def L(a):
    M = sp.zeros(3, 3)
    for b in range(3):
        for c in range(3):
            M[b, c] = -sp.LeviCivita(a, b, c)
    return M


comm = (t * L(0)) * (t * L(1)) - (t * L(1)) * (t * L(0))
print("[X_0, X_1] = t * eps_01c X_c:", sp.simplify(comm - t * (t * L(2))) == sp.zeros(3, 3))
# coefficient of Pi(w) (with k2.w = 0) in the colour-antisymmetric non-ghost part:
#   [X_a,X_b] * 1 + lam * f_abc X_c * 1  ->  with f = eps: t*eps X + lam*eps X = (t + lam) eps X
print("non-ghost coefficient vanishes iff lam = -t: lam_sol =", sp.solve(t + lam, lam))

# ---------------------------------------------------------------- (2) four gauge quanta, second kinematic family
K = [vec([3, 1, 2, 2]), vec([3, -1, -2, -2]), vec([-3, 2, 1, 2]), vec([-3, -2, -1, -2])]
assert all(dot(k, k) == 0 for k in K) and add(*K) == {}


def perp_basis(k):
    # rational basis of k-perp: k itself and two more
    cands = [vec(c) for c in ([0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0])]
    basis = [k]
    M = sp.Matrix([[k.get(1 << i, 0) for i in range(4)]])
    for c in cands:
        # project c into k-perp along a null partner: c - (k.c)/(k.kb) kb, kb = parity image of k
        kb = vec([k.get(1, 0), -k.get(2, 0), -k.get(4, 0), -k.get(8, 0)])
        v = add(c, scal(-sp.Rational(dot(k, c), dot(k, kb)), kb))
        assert dot(k, v) == 0
        M2 = M.col_join(sp.Matrix([[v.get(1 << i, 0) for i in range(4)]]))
        if M2.rank() > M.rank():
            M, basis = M2, basis + [v]
        if len(basis) == 3:
            break
    return basis


PB = [perp_basis(k) for k in K]


def Vij(i, j, e):
    ki, kj, ei, ej = K[i], K[j], e[i], e[j]
    return add(scal(dot(ei, ej), add(ki, scal(-1, kj))), scal(dot(ei, add(ki, scal(2, kj))), ej),
               scal(-dot(ej, add(scal(2, ki), kj)), ei))


def amp(e, c, mu):
    cs, ct, cu = c
    d = lambda i, j: dot(e[i], e[j])
    ex = lambda i, j, l, n: sp.Rational(1, 1) * dot(Vij(i, j, e), Vij(l, n, e)) / (2 * dot(K[i], K[j]))
    A = cs * ex(0, 1, 2, 3) + ct * ex(0, 2, 1, 3) + cu * ex(0, 3, 1, 2)
    A += mu * (cs * (d(0, 2) * d(1, 3) - d(0, 3) * d(1, 2)) + ct * (d(0, 1) * d(2, 3) - d(0, 3) * d(1, 2))
               + cu * (d(0, 1) * d(2, 3) - d(0, 2) * d(1, 3)))
    return sp.expand(A)


def R(e):
    k = K
    return (dot(e[2], e[3]) * dot(add(k[2], scal(-1, k[3])), e[1]) + dot(e[3], e[1]) * dot(add(k[3], scal(-1, k[1])), e[2])
            + dot(e[1], e[2]) * dot(add(k[1], scal(-1, k[2])), e[3]))


def contacts(e):
    d = lambda i, j: dot(e[i], e[j])
    return (d(0, 2) * d(1, 3) - d(0, 3) * d(1, 2), d(0, 1) * d(2, 3) - d(0, 3) * d(1, 2),
            d(0, 1) * d(2, 3) - d(0, 2) * d(1, 3))


cs, ct, cu, mu = sp.symbols("cs ct cu mu")
ok4 = True
rows = []
for i2, i3, i4 in product(range(3), repeat=3):
    e = [K[0], PB[1][i2], PB[2][i3], PB[3][i4]]
    C = contacts(e)
    lhs = amp(e, (cs, ct, cu), mu)
    rhs = sp.expand((cs - ct + cu) * R(e) + (mu - 1) * (cs * C[0] + ct * C[1] + cu * C[2]))
    ok4 &= sp.simplify(lhs - rhs) == 0
    rows.append([R(e)] + list(C))
print("four quanta, second family: A = J R + (mu - 1) C on all 27 triples:", ok4)
print("rank of [R, C_s, C_t, C_u] over the 27 triples:", sp.Matrix(rows).rank(),
      "(4 means R is independent of the contact structures)")
print("rank of the contact structures alone:", sp.Matrix([r[1:] for r in rows]).rank(),
      "; C_s - C_t + C_u identically zero:", all(r[1] - r[2] + r[3] == 0 for r in rows))
