"""Premise (TT) from a positive-norm free field on the free first-order curvature: exact checks.

Cl(1,3), signature (+,-,-,-), I4 = e0 e1 e2 e3. Stored first-order curvature R_k[h](B) = -1/2 k ^ h(B . k); the two
transverse trace-free maps n+, nx at a null k; the stored photon sum
  Pi(k)[A, B] = -<A (k^e0)>_0 <B (k^e0)>_0 + sum_i <A (k^ei)>_0 <B (k^ei)>_0,
equal on the cone to the sum over the two bivectors f_j = k m_j of <A f_j>_0 <B f_j>_0.

(i)   the degree-4 sum of the two directions, P4[A,B;C,D] = sum over n of <A R_k[n](B)>_0 <C R_k[n](D)>_0, equals
      1/4 [Pi(A,C) Pi(B,D) + Pi(A,D) Pi(B,C) - Pi(A,B) Pi(C,D)] = 1/4 [Pi(A,C) Pi(B,D) - Pi(A,I4 C) Pi(B,I4 D)] on the
      cone; it is even in k and homogeneous of degree 4;
(ii)  (the case of degree four of the stored every-degree theorem, kept as instances) P4(d)(1/Q) is nonzero at
      rational spacelike points, both polynomial forms give the same value, and the
      bracket ea P4(d) f + eta eb r P4(-d)[f(-.)] (ea, eb the signs of the norms of the two parts, r the ratio of
      their weights) vanishes exactly for r = 1 and eta = -ea eb;
(iii) a number bracket [a, a*]_eta = eps with a vector annihilated by a: norms eps^n n! for the commutator,
      1, 1, 0, 0, ... for the anticommutator;
(iv)  the forms on the two directions invariant under the rotation by twice the angle: one symmetric (the stored
      pairing, Gram 2, 0, 0, 2), one antisymmetric; the maps commuting with it: span of 1 and the action of I4;
(v)   the wave n+ cos(k.x) + eps nx sin(k.x) has curvature with one exponential only: exp(-I4 k.x) for
      eps = -sigma.
"""
from fractions import Fraction as F
from itertools import product

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
I4 = {(0, 1, 2, 3): F(1)}
BLADES2 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
BIV = [{b: F(1)} for b in BLADES2]
NB = len(BIV)
HALF = F(1, 2)
QUARTER = F(1, 4)

NULLS = [((3, 2, 2, 1), ((0, F(1, 3), F(-2, 3), F(2, 3)), (0, F(-2, 3), F(1, 3), F(2, 3)))),
         ((1, 0, 0, 1), ((0, 1, 0, 0), (0, 0, 1, 0))),
         ((-5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))),
         ((5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))))]
SPACELIKE = [(0, 1, 2, 3), (1, 3, 1, 2), (F(1, 2), 2, -1, F(3, 2)), (-2, 1, 4, -3)]
# quadruples of blade indices (A, B, C, D) for the locality test
QUADS = [(0, 0, 0, 0), (0, 1, 0, 1), (0, 3, 2, 5), (3, 3, 3, 3)]
RATIOS = (F(0), F(1, 2), F(1), F(2))   # ratio of the weight of the second part to that of the first
ROT_HALF = (F(4, 5), F(3, 5))
NMAX = 6


# ---------------------------------------------------------------------------------------------------------
# algebra helpers
# ---------------------------------------------------------------------------------------------------------
def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S)
    return out


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


def grade(x, g):
    return {b: c for b, c in x.items() if len(b) == g}


def wedge(a, b):
    return scal(HALF, sub(m(a, b), m(b, a)))


def vdot(a, b):
    return GA.dot(a, b, S)


def bdotv(B, a):
    return grade(scal(HALF, sub(m(B, a), m(a, B))), 1)


def sp(x, y):
    return m(x, y).get((), F(0))


def bcomp(x):
    return [x.get(b, F(0)) for b in BLADES2]


def from_comp(c):
    return {b: F(v) for b, v in zip(BLADES2, c) if v != 0}


def apply_map(M, B):
    c = bcomp(B)
    return from_comp([sum(M[i][j] * c[j] for j in range(NB)) for i in range(NB)])


JMAT = [[bcomp(m(I4, BIV[j]))[i] for j in range(NB)] for i in range(NB)]
IBIV = [m(I4, B) for B in BIV]


def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def madd(A, B, c=1):
    return [[A[i][j] + c * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def msc(c, A):
    return [[c * x for x in row] for row in A]


def transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def mdot(x, y):
    return sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(4))


def h_apply(H, v):
    out = {}
    for a in range(4):
        va = vdot(v, E[a])
        for b in range(4):
            if va != 0 and H[a][b] != 0:
                out = add(out, scal(va * H[a][b], E[b]))
    return out


def riem(H, k):
    kv = vec(k)
    cols = [bcomp(scal(-HALF, wedge(kv, h_apply(H, bdotv(BIV[j], kv))))) for j in range(NB)]
    return [[cols[j][i] for j in range(NB)] for i in range(NB)]


def outer(x, y):
    return [[F(x[a]) * F(y[b]) + F(y[a]) * F(x[b]) for b in range(4)] for a in range(4)]


def n_plus(m1, m2):
    return madd(msc(HALF, outer(m1, m1)), msc(HALF, outer(m2, m2)), -1)


def n_cross(m1, m2):
    return outer(m1, m2)


def hpair(A, B):
    """the stored pairing of symmetric maps, sum_a h1(e_a) . h2(e^a), on 4 x 4 matrices of upper components."""
    return sum(ETA[a] * ETA[b] * A[a][b] * B[a][b] for a in range(4) for b in range(4))


def sigma_of(k, m1, m2):
    f1, f2 = m(vec(k), vec(m1)), m(vec(k), vec(m2))
    return [s for s in (1, -1) if GA.eq(f2, scal(s, m(I4, f1)))]


# ---------------------------------------------------------------------------------------------------------
# polarisation sums
# ---------------------------------------------------------------------------------------------------------
def photon_sum(k, A, B):
    """the stored quadratic polynomial Pi(k)[A, B]."""
    kv = vec(k)
    out = -sp(A, wedge(kv, E[0])) * sp(B, wedge(kv, E[0]))
    for j in (1, 2, 3):
        out += sp(A, wedge(kv, E[j])) * sp(B, wedge(kv, E[j]))
    return out


def photon_table(k, second):
    return [[photon_sum(k, BIV[i], second[j]) for j in range(NB)] for i in range(NB)]


def transverse_table(k, m1, m2):
    fs = [m(vec(k), vec(m1)), m(vec(k), vec(m2))]
    return [[sum(sp(BIV[i], f) * sp(BIV[j], f) for f in fs) for j in range(NB)] for i in range(NB)]


def curvature_tables(k, m1, m2):
    """for n = n+, nx the table <B_i R_k[n](B_j)>_0."""
    out = []
    for H in (n_plus(m1, m2), n_cross(m1, m2)):
        R = riem(H, k)
        out.append([[sp(BIV[i], apply_map(R, BIV[j])) for j in range(NB)] for i in range(NB)])
    return out


def p4_first(P, a, b, c, d):
    return QUARTER * (P[a][c] * P[b][d] + P[a][d] * P[b][c] - P[a][b] * P[c][d])


def p4_second(P, PI, a, b, c, d):
    return QUARTER * (P[a][c] * P[b][d] - PI[a][c] * PI[b][d])


def cone_data(k, m1, m2):
    """(agreement of the three forms on all quadruples of blades, number of nonzero values, parity and degree)."""
    P, PI = photon_table(k, BIV), photon_table(k, IBIV)
    T = curvature_tables(k, m1, m2)
    Pm = photon_table(tuple(-x for x in k), BIV)
    P2 = photon_table(tuple(2 * x for x in k), BIV)
    agree, nonzero, even, degree = True, 0, True, set()
    for a, b, c, d in product(range(NB), repeat=4):
        phys = sum(t[a][b] * t[c][d] for t in T)
        agree = agree and phys == p4_first(P, a, b, c, d) == p4_second(P, PI, a, b, c, d)
        even = even and p4_first(Pm, a, b, c, d) == phys
        if phys != 0:
            nonzero += 1
            degree.add(p4_first(P2, a, b, c, d) / phys)
    return agree, nonzero, even, degree, P == transverse_table(k, m1, m2)


# ---------------------------------------------------------------------------------------------------------
# exact derivatives of 1/Q and the bracket at spacelike separation
# ---------------------------------------------------------------------------------------------------------
def padd(p, q, c=1):
    out = dict(p)
    for e, v in q.items():
        out[e] = out.get(e, 0) + c * v
    return {e: v for e, v in out.items() if v != 0}


def pmul(p, q):
    out = {}
    for e1, v1 in p.items():
        for e2, v2 in q.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            out[e] = out.get(e, 0) + v1 * v2
    return {e: v for e, v in out.items() if v != 0}


def pd(p, mu):
    out = {}
    for e, v in p.items():
        if e[mu]:
            f = list(e)
            f[mu] -= 1
            out[tuple(f)] = out.get(tuple(f), 0) + v * e[mu]
    return out


def peval(p, x):
    tot = F(0)
    for e, v in p.items():
        t = F(v)
        for j in range(4):
            t *= F(x[j]) ** e[j]
        tot += t
    return tot


QP = {tuple(2 if i == mu else 0 for i in range(4)): F(ETA[mu]) for mu in range(4)}
ONE = {(0, 0, 0, 0): F(1)}
DER = {}


def deriv(x, idxs):
    """d_{mu1} ... d_{mur} (1/Q) at x, by repeated exact differentiation of N / Q^p."""
    key = tuple(sorted(idxs))
    if key not in DER:
        N, p = ONE, 1
        for mu in key:
            N, p = padd(pmul(pd(N, mu), QP), pmul(N, pd(QP, mu)), -p), p + 1
        DER[key] = (N, p)
    N, p = DER[key]
    return peval(N, x) / peval(QP, x) ** p


def quad_coeffs(second, a, b):
    """coefficients M[mu][nu] of the quadratic Pi(k)[B_a, second_b] = sum M k^mu k^nu."""
    def P(k):
        return photon_sum(k, BIV[a], second[b])
    e = [tuple(1 if i == mu else 0 for i in range(4)) for mu in range(4)]
    M = [[F(0)] * 4 for _ in range(4)]
    for mu in range(4):
        M[mu][mu] = P(e[mu])
    for mu in range(4):
        for nu in range(mu + 1, 4):
            s = tuple(e[mu][i] + e[nu][i] for i in range(4))
            M[mu][nu] = M[nu][mu] = HALF * (P(s) - P(e[mu]) - P(e[nu]))
    return M


def quartic(a, b, c, d, form):
    """coefficient tensor of the quartic polynomial extending P4[B_a, B_b; B_c, B_d] off the cone."""
    q = lambda x, y: quad_coeffs(BIV, x, y)
    qi = lambda x, y: quad_coeffs(IBIV, x, y)
    if form == "first":
        terms = [(1, q(a, c), q(b, d)), (1, q(a, d), q(b, c)), (-1, q(a, b), q(c, d))]
    else:
        terms = [(1, q(a, c), q(b, d)), (-1, qi(a, c), qi(b, d))]
    T = {}
    for mu, nu, rho, sig in product(range(4), repeat=4):
        v = QUARTER * sum(s * X[mu][nu] * Y[rho][sig] for s, X, Y in terms)
        if v != 0:
            T[(mu, nu, rho, sig)] = v
    return T


def apply_quartic(T, x, sign):
    """P4(sign d) g at x for g(y) = 1/Q(sign y): each factor sign d contributes sign, each derivative of g another."""
    y = tuple(sign * F(c) for c in x)
    tot = F(0)
    for idxs, v in T.items():
        up = 1
        for j in idxs:
            up *= ETA[j] * sign * sign
        tot += v * up * deriv(y, idxs)
    return tot


def is_spacelike(x):
    return mdot(x, x) < 0


def box_of_f(x):
    return sum(ETA[mu] * deriv(x, (mu, mu)) for mu in range(4))


def local_cases(t1, t2, ratios):
    """the cases (sign of the norms of the first part, of the second part, eta, ratio of the weights) for which the
    bracket ea t1 + eta eb r t2 vanishes."""
    return sorted((ea, eb, eta, r) for ea in (1, -1) for eb in (1, -1) for eta in (1, -1) for r in ratios
                  if ea * t1 + eta * eb * r * t2 == 0)


# ---------------------------------------------------------------------------------------------------------
# a number bracket and a vector annihilated by a
# ---------------------------------------------------------------------------------------------------------
def vacuum_value(word, eta, eps=1):
    """<Omega, word Omega> for a word in a ('a') and a* ('c'), with a c = eps - eta c a, a Omega = 0 and c the
    adjoint of a (so <Omega, c ... > = 0): by moving every a to the right."""
    terms = {word: F(1)}
    total = F(0)
    while terms:
        w, coef = terms.popitem()
        if w == "":
            total += coef
            continue
        if w[-1] == "a" or w[0] == "c":
            continue
        j = w.index("ac")
        for nw, nc in ((w[:j] + w[j + 2:], eps * coef), (w[:j] + "ca" + w[j + 2:], -eta * coef)):
            terms[nw] = terms.get(nw, F(0)) + nc
    return total


def norms(eta, nmax, eps=1):
    return [vacuum_value("a" * n + "c" * n, eta, eps) for n in range(nmax)]


def factorials(nmax):
    out, f = [], 1
    for n in range(nmax):
        out.append(f)
        f *= n + 1
    return out


def poly_norms(nmax):
    """<z^n, z^n> computed on polynomials from a = d/dz, a* = z: <z^n, z^n> = <z^(n-1), a z^n>."""
    out = [F(1)]
    for n in range(1, nmax):
        p = GA.pderiv([F(0)] * n + [F(1)])           # a z^n = n z^(n-1)
        out.append(p[n - 1] * out[n - 1])
    return out


# ---------------------------------------------------------------------------------------------------------
# forms on the two directions
# ---------------------------------------------------------------------------------------------------------
def kernel_dim(rows, ncols):
    rows = [list(r) for r in rows if any(x != 0 for x in r)]
    return ncols - (GA.mat_rank(rows) if rows else 0)


def invariant_form_dims(rho):
    """dimensions of the spaces of 2 x 2 matrices G with rho^T G rho = G: (all, symmetric, antisymmetric), and of
    the matrices commuting with rho."""
    basis = []
    for i in range(2):
        for j in range(2):
            G = [[F(0)] * 2 for _ in range(2)]
            G[i][j] = F(1)
            basis.append(G)
    inv = [[x for row in madd(mmul(mmul(transpose(rho), G), rho), G, -1) for x in row] for G in basis]
    inv = transpose(inv)                           # rows: equations, columns: the four unknowns
    sym = inv + [[0, 1, -1, 0]]
    alt = inv + [[1, 0, 0, 0], [0, 0, 0, 1], [0, 1, 1, 0]]
    com = transpose([[x for row in madd(mmul(G, rho), mmul(rho, G), -1) for x in row] for G in basis])
    return kernel_dim(inv, 4), kernel_dim(sym, 4), kernel_dim(alt, 4), kernel_dim(com, 4)


# ---------------------------------------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------------------------------------
def check_degree_four_sum_of_the_two_free_directions_is_built_from_the_photon_sum():
    premise("synthesis.locality-of-the-attached-free-fields-fixes-their-statistics")
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    ok, counts = True, []
    for k, (m1, m2) in NULLS:
        agree, nonzero, even, degree, transverse = cone_data(k, m1, m2)
        ok = ok and mdot(k, k) == 0 and agree and even and transverse and degree == {16}
        counts.append(nonzero)
    ok = ok and counts == [1144, 128, 648, 648]
    GA.check("on all 1296 quadruples of blades at four null momenta the sum over n+, nx of <A R[n] B><C R[n] D> equals "
             "both polynomial forms in the stored photon sum (nonzero on 1144, 128, 648, 648 quadruples), is unchanged "
             "under k -> -k and scales by 16 under k -> 2k; the photon sum equals the transverse sum on the cone", ok)
    return ok


def check_locality_at_degree_four_selects_the_commutator_when_the_norm_is_positive():
    premise("synthesis.locality-of-the-attached-free-fields-fixes-their-statistics")
    premise("synthesis.free-fields-at-every-helicity-locality-the-sign-of-the-form-and-the-soft-source")
    premise("synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem")
    ok = all(is_spacelike(x) and not box_of_f(x) for x in SPACELIKE)
    values = []
    for a, b, c, d in QUADS:
        T1, T2 = quartic(a, b, c, d, "first"), quartic(a, b, c, d, "second")
        for x in SPACELIKE:
            t1, t2 = apply_quartic(T1, x, 1), apply_quartic(T1, x, -1)
            ok = ok and bool(t1) and t1 == apply_quartic(T2, x, 1)
            # local exactly for equal weights with eta = -(sign of the first part)(sign of the second part):
            # norms of one sign with the commutator, norms of opposite signs with the anticommutator
            ok = ok and local_cases(t1, t2, RATIOS) == [(-1, -1, -1, 1), (-1, 1, 1, 1), (1, -1, 1, 1), (1, 1, -1, 1)]
            values.append(t1)
    ok = ok and values[:4] == [F(-59, 16807), F(1136, 371293), F(386, 16807), F(-467, 161051)]
    ok = ok and len(values) == 16
    GA.check("P4(d)(1/Q) for A = B = C = D = e0 e1 at four spacelike points: -59/16807, 1136/371293, 386/16807, "
             "-467/161051; nonzero for four quadruples; the bracket vanishes exactly for equal weights with the "
             "commutator when the two parts have norms of one sign and with the anticommutator when of opposite signs", ok)
    return ok


def check_number_bracket_with_a_vacuum_gives_the_polynomial_form_only_for_the_commutator():
    premise("field-theory.imported-statistics-no-go-palatial-algebra")
    premise("field-theory.fock-space-maxwell-modes")
    ccr, car = norms(-1, NMAX), norms(1, NMAX)
    ok = ccr == [1, 1, 2, 6, 24, 120] and car == [1, 1, 0, 0, 0, 0]
    ok = ok and ccr == factorials(NMAX) == poly_norms(NMAX)
    # a commutator of the other sign, a a* = -1 + a* a: the norms alternate, the form is indefinite
    ok = ok and norms(-1, NMAX, -1) == [1, -1, 2, -6, 24, -120]
    # different powers are orthogonal
    ok = ok and vacuum_value("aa" + "ccc", -1) == 0 and vacuum_value("aaa" + "cc", -1) == 0
    GA.check("from a a* = 1 + a* a and a vector annihilated by a: <a*^n, a*^n> = n! for n < 6, the stored form on "
             "polynomials; from a a* = 1 - a* a the norms are 1, 1, 0, 0, 0, 0; from a a* = -1 + a* a they are "
             "1, -1, 2, -6, 24, -120", ok)
    return ok


def check_invariant_forms_on_the_two_free_directions_are_one_symmetric_and_one_antisymmetric():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    ca, sa = ROT_HALF
    ct, st = ca * ca - sa * sa, 2 * ca * sa
    c2, s2 = ct * ct - st * st, 2 * ct * st
    rho = [[c2, -s2], [s2, c2]]                    # columns: the images of n+, nx under the rotation by 2 theta
    ok = invariant_form_dims(rho) == (2, 1, 1, 2)
    for k, (m1, m2) in NULLS:
        np_, nx_ = n_plus(m1, m2), n_cross(m1, m2)
        gram = [[hpair(x, y) for y in (np_, nx_)] for x in (np_, nx_)]
        ok = ok and gram == [[2, 0], [0, 2]]
        ok = ok and mmul(mmul(transpose(rho), gram), rho) == gram
        # the action of I4 on the line, read on the two directions: a quarter turn, commuting with the rotation
        sig = sigma_of(k, m1, m2)[0]
        Rp, Rx = riem(np_, k), riem(nx_, k)
        ok = ok and mmul(JMAT, Rp) == msc(sig, Rx) and mmul(JMAT, Rx) == msc(-sig, Rp)
        J = [[0, -sig], [sig, 0]]
        ok = ok and mmul(J, J) == [[-1, 0], [0, -1]] and mmul(J, rho) == mmul(rho, J)
    GA.check("forms on the two free directions invariant under the rotation by twice the angle: dimension 2, one "
             "symmetric (the stored pairing, Gram 2, 0, 0, 2) and one antisymmetric; the maps commuting with the "
             "rotation have dimension 2, spanned by 1 and the action of I4 on the curvature line", ok)
    return ok


def check_helicity_two_wave_keeps_one_exponential_in_the_riemann_silberstein_form():
    premise("field-theory.fock-space-maxwell-modes")
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    ok, sigmas, kept = True, [], []
    for k, (m1, m2) in NULLS:
        sig = sigma_of(k, m1, m2)[0]
        sigmas.append(sig)
        Rp, Rx = riem(n_plus(m1, m2), k), riem(n_cross(m1, m2), k)
        for eps in (1, -1):
            # h = n+ cos(k.x) + eps nx sin(k.x) has curvature X cos + Y sin with X = -R[n+], Y = -eps R[nx];
            # its exp(-I4 k.x) and exp(+I4 k.x) coefficients are (X + I4 Y)/2 and (X - I4 Y)/2
            X, Y = msc(-1, Rp), msc(-eps, Rx)
            neg, pos = madd(X, mmul(JMAT, Y)), madd(X, mmul(JMAT, Y), -1)
            zero_neg = not any(x for row in neg for x in row)
            zero_pos = not any(x for row in pos for x in row)
            ok = ok and zero_neg != zero_pos
            if zero_pos:
                kept.append(eps)
    ok = ok and sigmas == [1, -1, -1, 1] and kept == [-s for s in sigmas] and len(kept) == 4
    GA.check("the wave n+ cos(k.x) + eps nx sin(k.x) has curvature with a single exponential, exp(-I4 k.x) exactly "
             "for eps = -sigma, at four null momenta", ok)
    return ok


if __name__ == "__main__":
    check_degree_four_sum_of_the_two_free_directions_is_built_from_the_photon_sum()
    check_locality_at_degree_four_selects_the_commutator_when_the_norm_is_positive()
    check_number_bracket_with_a_vacuum_gives_the_polynomial_form_only_for_the_commutator()
    check_invariant_forms_on_the_two_free_directions_are_one_symmetric_and_one_antisymmetric()
    check_helicity_two_wave_keeps_one_exponential_in_the_riemann_silberstein_form()
