"""R1, E1: independent exact recomputations (Fractions, GA.py). Run: nice -n 10 python3 e1_recompute.py

A. Euler-type identity sum_ij R_ij L_ij = Na Nb on a polynomial of my own (helicity 2, level 2), with
   coefficients in span{1, I7} (pairs of Fractions); lowest level of F_{+2} and F_{-2}: dimension, energy.
B. A reducible control of my own: the subalgebra with lowering d/da1 d/db_j only. Its common kernel above
   level 0 is non-zero (the test must fail there).
C. Pol_n (homogeneous polynomial solutions of grad W(C) = 0 with values in the free curvatures) by my own
   route: the equation is written out with GA (e0 grad = d0 + sum sigma_j d_j, products sigma_l sigma_m
   decomposed by GA), then an exact rank by my own elimination; n = 0..4. Expected real dims 2 (n+1)(n+5).
D. The invariant form on levels 1 and 2 by a purely algebraic route (no fields): only the commutation
   relations of the tube-point theorem (i), D = 3 on constants, M_B = -rho(B) on constants, and
   <K_abar x, y> = -1/4 <x, P_a y>. Gram (real part, c = 1) on the 40 generators K_abar v and on the
   100 generators K_abar K_bbar v; expected signatures (24, 0, 16) and (42, 0, 58).
"""
import os
import sys
from fractions import Fraction as F
from itertools import combinations_with_replacement, product

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "..", "lib"))
import GA  # noqa: E402

out = []


def report(label, ok):
    out.append((label, ok))
    print(("OK   " if ok else "FAIL ") + label)


# ---------------------------------------------------------------- A: Euler identity
def lowerop(p, i, j):
    r = {}
    for k, c in p.items():
        if k[i] and k[2 + j]:
            m = list(k); m[i] -= 1; m[2 + j] -= 1
            r[tuple(m)] = r.get(tuple(m), (F(0), F(0)))
            r[tuple(m)] = (r[tuple(m)][0] + k[i] * k[2 + j] * c[0], r[tuple(m)][1] + k[i] * k[2 + j] * c[1])
    return r


def raiseop(p, i, j):
    r = {}
    for k, c in p.items():
        m = list(k); m[i] += 1; m[2 + j] += 1
        r[tuple(m)] = c
    return r


def padd(*ps):
    r = {}
    for p in ps:
        for k, c in p.items():
            a = r.get(k, (F(0), F(0)))
            r[k] = (a[0] + c[0], a[1] + c[1])
    return {k: c for k, c in r.items() if c != (F(0), F(0))}


# helicity 2 (Na - Nb = 4), level 2: bidegree (6, 2); my polynomial, I7-coefficients as second entry
p = {(4, 2, 1, 1): (F(3), F(-2, 7)), (1, 5, 0, 2): (F(-2), F(0)), (6, 0, 2, 0): (F(0), F(5, 3)),
     (3, 3, 1, 1): (F(1, 4), F(1))}
lhs = padd(*[raiseop(lowerop(p, i, j), i, j) for i in range(2) for j in range(2)])
rhs = {k: (12 * c[0], 12 * c[1]) for k, c in p.items()}
report("A1 Euler: sum R_ij L_ij p = Na Nb p = 12 p on my level-2 helicity-2 polynomial", lhs == rhs)
# the identity on every monomial of total degree <= 7 (a general operator identity, checked monomialwise)
ok = True
for k in product(range(5), repeat=4):
    q = {k: (F(1), F(0))}
    l = padd(*[raiseop(lowerop(q, i, j), i, j) for i in range(2) for j in range(2)])
    nanb = (k[0] + k[1]) * (k[2] + k[3])
    ok = ok and l == ({k: (F(nanb), F(0))} if nanb else {})
report("A2 Euler identity on all monomials with exponents <= 4", ok)
# lowest level of F_{+-2}
for twos in (4, -4):
    na, nb = (twos, 0) if twos > 0 else (0, -twos)
    mons = [(i, na - i, j, nb - j) for i in range(na + 1) for j in range(nb + 1)]
    E = F(na + nb, 2) + 1
    killed = all(not lowerop({m: (F(1), F(0))}, i, j) for m in mons for i in range(2) for j in range(2))
    report("A3 lowest level of F_%+d: dim %d, E = %s, killed by all L_ij" % (twos // 2, len(mons), E),
           len(mons) == 5 and E == 3 and killed)


# ---------------------------------------------------------------- own elimination
def rank(rows):
    m = [list(r) for r in rows if any(r)]
    rk, col = 0, 0
    ncols = len(m[0]) if m else 0
    for col in range(ncols):
        piv = next((i for i in range(rk, len(m)) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        pv = m[rk][col]
        for i in range(rk + 1, len(m)):
            if m[i][col] != 0:
                f = m[i][col] / pv
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk


# ---------------------------------------------------------------- B: reducible control
def level_mons(twos, n):
    na, nb = (n + twos, n) if twos >= 0 else (n, n - twos)
    return [(i, na - i, j, nb - j) for i in range(na + 1) for j in range(nb + 1)]


res = []
for n in (1, 2, 3):
    src, tgt = level_mons(4, n), level_mons(4, n - 1)
    tix = {m: r for r, m in enumerate(tgt)}
    cols = []
    for k in src:
        col = [F(0)] * (2 * len(tgt))
        for j in range(2):          # only L_1j = d/da1 d/db_j
            r = lowerop({k: (F(1), F(0))}, 0, j)
            for m, c in r.items():
                col[j * len(tgt) + tix[m]] += c[0]
        cols.append(col)
    res.append(len(src) - rank(cols))
# kernel = monomials free of a1 (a2^(n+4) b^n): n + 1 of them
report("B  control (L_11, L_12 only): kernel above level 0 has dims %s = (2, 3, 4), test fails as it must" % res,
       res == [2, 3, 4])

# ---------------------------------------------------------------- C: Pol_n by my own route
S = GA.sig(1, 3)
e = [GA.gen(i) for i in range(4)]
I4 = GA.mul(GA.mul(e[0], e[1], S), GA.mul(e[2], e[3], S), S)
sig = [GA.mul(e[j], e[0], S) for j in (1, 2, 3)]


def cplx_coeffs(X):
    """X = s + s' I4 + sum_m c_m sigma_m with complex (span{1,I4}) c_m: return (s, [c_m]) as pairs."""
    s = (X.get((), F(0)), X.get((0, 1, 2, 3), F(0)))
    cs = []
    for m in range(3):
        z = GA.mul(sig[m], X, S)                 # <sigma_m X>_0 + <sigma_m X>_4 = c_m
        cs.append((z.get((), F(0)), z.get((0, 1, 2, 3), F(0))))
    # sanity: reconstruct
    rec = GA.add(GA.sc(s[0]), GA.scal(s[1], I4),
                 *[GA.add(GA.scal(c[0], sig[m]), GA.scal(c[1], GA.mul(I4, sig[m], S))) for m, c in enumerate(cs)])
    assert GA.eq(rec, X), X
    return s, cs


# e0 grad = d0 + sum_j sigma_j d_j (e^j = -e_j for j >= 1)
assert all(GA.eq(GA.mul(e[0], GA.scal(-1, e[j]), S), sig[j - 1]) for j in (1, 2, 3))
SS = [[cplx_coeffs(GA.mul(sig[l], sig[m], S)) for m in range(3)] for l in range(3)]


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


TF = []
for (i, j) in ((0, 1), (0, 2), (1, 2)):
    mm = [[0] * 3 for _ in range(3)]; mm[i][j] = mm[j][i] = 1; TF.append(mm)
TF.append([[1, 0, 0], [0, -1, 0], [0, 0, 0]])
TF.append([[0, 0, 0], [0, 1, 0], [0, 0, -1]])


def mons4(n):
    r = []
    for c in combinations_with_replacement(range(4), n):
        k = [0] * 4
        for i in c:
            k[i] += 1
        r.append(tuple(k))
    return r


def pol_dim(n):
    if n == 0:
        return 10
    mons, eqm = mons4(n), mons4(n - 1)
    eix = {m: r for r, m in enumerate(eqm)}
    cols = []
    for mon in mons:
        for B in TF:
            for unit in ((F(1), F(0)), (F(0), F(1))):
                # field: W(sigma_k) = sum_j unit * B[j][k] * x^mon * sigma_j ; equation per k:
                # e0 grad F_k = sum_m d0 f_mk sigma_m + sum_{l,m} d_l f_mk sigma_l sigma_m = 0
                col = [F(0)] * (3 * len(eqm) * 8)
                for k in range(3):
                    for mu in range(4):
                        if not mon[mu]:
                            continue
                        dm = list(mon); dm[mu] -= 1
                        base = (k * len(eqm) + eix[tuple(dm)]) * 8
                        for m in range(3):
                            f = (unit[0] * B[m][k] * mon[mu], unit[1] * B[m][k] * mon[mu])
                            if f == (0, 0):
                                continue
                            if mu == 0:
                                col[base + 2 + 2 * m] += f[0]; col[base + 3 + 2 * m] += f[1]
                            else:
                                s, cs = SS[mu - 1][m]
                                z = cmul(f, s); col[base] += z[0]; col[base + 1] += z[1]
                                for q in range(3):
                                    z = cmul(f, cs[q]); col[base + 2 + 2 * q] += z[0]; col[base + 3 + 2 * q] += z[1]
                cols.append(col)
    return len(cols) - rank(cols)


dims = [pol_dim(n) for n in range(5)]
report("C  Pol_n real dims n = 0..4 by own route: %s = 2 (n+1)(n+5)" % dims,
       dims == [2 * (n + 1) * (n + 5) for n in range(5)])

# ---------------------------------------------------------------- D: the form by commutators only
ETA = (1, -1, -1, -1)
ZERO = None


def cz():
    return (F(0), F(0))


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def csc(r, a):
    return (r * a[0], r * a[1])


def biv_cross(B, X):
    return GA.scal(F(1, 2), GA.sub(GA.mul(B, X, S), GA.mul(X, B, S)))


def Wzero():
    return [[cz() for _ in range(3)] for _ in range(3)]   # w[j][k]: W(sigma_k) = sum_j w_jk sigma_j


def Wadd(A, B):
    return [[cadd(A[j][k], B[j][k]) for k in range(3)] for j in range(3)]


def Wsc(r, A):
    return [[csc(r, A[j][k]) for k in range(3)] for j in range(3)]


def W_apply(W, cs):
    """W(sum_k c_k sigma_k) as coefficients over sigma_j."""
    return [_csum([cmul(W[j][k], cs[k]) for k in range(3)]) for j in range(3)]


def _csum(xs):
    r = cz()
    for x in xs:
        r = cadd(r, x)
    return r


CROSS = {}


def cross_sig(B, m):
    """B x sigma_m in complex sigma coefficients."""
    s, cs = cplx_coeffs(biv_cross(B, sig[m]))
    assert s == cz()
    return cs


def rho(B, W):
    """(rho(B)W)(C) = B x W(C) - W(B x C), C = sigma_k. B x (I4 sigma) = I4 (B x sigma)."""
    Bx = [cross_sig(B, m) for m in range(3)]                 # B x sigma_m = sum_j Bx[m][j] sigma_j
    R = Wzero()
    for k in range(3):
        first = _cvec([[cmul(W[m][k], Bx[m][j]) for m in range(3)] for j in range(3)])
        second = W_apply(W, Bx[k])
        for j in range(3):
            R[j][k] = cadd(first[j], csc(-1, second[j]))
    return R


def _cvec(rows):
    return [_csum(r) for r in rows]


def vec(a):
    return GA.add(*[GA.scal(F(a[mu]), e[mu]) for mu in range(4)])


def wedge(a, b):
    A, B = vec(a), vec(b)
    return GA.scal(F(1, 2), GA.sub(GA.mul(A, B, S), GA.mul(B, A, S)))


def vdot(a, b):
    return sum(ETA[m] * F(a[m]) * F(b[m]) for m in range(4))


def biv_dot_vec(B, b):
    """B . b = (B b - b B)/2 as a component vector."""
    v = GA.scal(F(1, 2), GA.sub(GA.mul(B, vec(b), S), GA.mul(vec(b), B, S)))
    return tuple(v.get((m,), F(0)) for m in range(4))


FR = [tuple(1 if i == j else 0 for i in range(4)) for j in range(4)]


# level-1 formal vector: list of 4 W (coefficient of K_{e_mu}); level 2: dict (mu, nu) -> W
def K_on_0(x, w):
    return [Wsc(F(x[mu]), w) for mu in range(4)]


def M_on_0(B, w):
    return Wsc(F(-1), rho(B, w))


def M_on_1(B, u):
    r = [Wzero() for _ in range(4)]
    for mu in range(4):
        r[mu] = Wadd(r[mu], M_on_0(B, u[mu]))                 # K_mu M_B w_mu
        y = biv_dot_vec(B, FR[mu])                            # - K_{B.e_mu} w_mu
        for nu in range(4):
            if y[nu]:
                r[nu] = Wadd(r[nu], Wsc(-y[nu], u[mu]))
    return r


def PK_on_0(b, x, w):
    """[P_b, K_x] w = -2 (x.b) D w + 2 M_{x^b} w, D = 3 on constants."""
    return Wadd(Wsc(-6 * vdot(x, b), w), Wsc(F(2), M_on_0(wedge(x, b), w)))


def PK_on_1(b, x, u):
    r = [Wsc(-2 * vdot(x, b) * 4, u[mu]) for mu in range(4)]  # D = 4 on level 1
    m = M_on_1(wedge(x, b), u)
    return [Wadd(r[mu], Wsc(F(2), m[mu])) for mu in range(4)]


def P_on_1(b, u):
    r = Wzero()
    for mu in range(4):
        r = Wadd(r, PK_on_0(b, FR[mu], u[mu]))
    return r


def P_on_2(b, T):
    r = [Wzero() for _ in range(4)]
    for (mu, nu), w in T.items():
        t1 = PK_on_1(b, FR[mu], K_on_0(FR[nu], w))           # [P_b, K_mu] K_nu w
        t2 = PK_on_0(b, FR[nu], w)                           # K_mu [P_b, K_nu] w
        for la in range(4):
            r[la] = Wadd(r[la], t1[la])
        r[mu] = Wadd(r[mu], t2)
    return r


def h0(V, W):
    return _csum([cmul((V[j][k][0], -V[j][k][1]), W[j][k]) for j in range(3) for k in range(3)])


def bar(a):
    return (a[0], -a[1], -a[2], -a[3])


vals = []
for unit in ((F(1), F(0)), (F(0), F(1))):
    for B in TF:
        vals.append([[csc(F(B[j][k]), unit) for k in range(3)] for j in range(3)])

# level 1
gens1 = [(a, v) for a in range(4) for v in vals]
G1 = []
for (a, v) in gens1:
    row = []
    for (b, w) in gens1:
        y = P_on_1(FR[a], K_on_0(bar(FR[b]), w))
        row.append(F(-1, 4) * h0(v, y)[0])
    G1.append(row)
sym1 = all(G1[i][j] == G1[j][i] for i in range(40) for j in range(i))
s1 = GA.congruence_signature(G1)
report("D1 level one, 40 generators: Gram symmetric %s, signature %s" % (sym1, s1), sym1 and tuple(s1) == (24, 0, 16))

# level 2
pairs = [(a, b) for a in range(4) for b in range(a, 4)]
gens2 = [(a, b, v) for (a, b) in pairs for v in vals]
G2 = []
for (a, b, v) in gens2:
    row = []
    for (c, d, w) in gens2:
        cb, db = bar(FR[c]), bar(FR[d])
        T = {}
        for mu in range(4):
            for nu in range(4):
                if cb[mu] and db[nu]:
                    T[(mu, nu)] = Wsc(F(cb[mu] * db[nu]), w)
        y = P_on_1(FR[b], P_on_2(FR[a], T))
        row.append(F(1, 16) * h0(v, y)[0])
    G2.append(row)
sym2 = all(G2[i][j] == G2[j][i] for i in range(100) for j in range(i))
s2 = GA.congruence_signature(G2)
report("D2 level two, 100 generators: Gram symmetric %s, signature %s" % (sym2, s2), sym2 and tuple(s2) == (42, 0, 58))

print("ALL OK" if all(ok for _, ok in out) else "SOME FAILED")
