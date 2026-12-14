"""Free fields at every helicity: the derivative of 1/Q, the bracket, the soft source, the sign of the form.

Cl(1,3), signature (+,-,-,-), f = 1/Q on the vectors, grad the vector derivative. Polynomials in the four
components of a vector are dictionaries from exponent tuples to Fractions.

(i)   P(grad) f = (-2)^d d! H_P / Q^(d+1), H_P the harmonic part of P, as an identity of polynomials, for sums of
      degrees 1, 2, 3, 4 and 6 built from the stored spinor and photon sums;
(ii)  the bracket at spacelike separation, its two terms computed separately, vanishes exactly when
      w1 + eta (-1)^d w2 = 0; the multiplicities (n+1)(n+2|s|+1) of the stored oscillator model at helicities
      1, 3/2, 2 and 3; the degree-four sample is the sum over the two free directions of the stored curvature;
(iii) the soft factor of rank three under the rotors that fix a null momentum, and the ranks that leave one
      coupling at rank two and none at rank three (that the factor must be unchanged by those rotors is the
      clause's hypothesis; the check computes the change and what its vanishing forces);
(iv)  the exchange through a pair whose form has sign sigma has the sign of sigma.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
I4 = mul(mul(E[0], E[1], S), mul(E[2], E[3], S), S)
ONE = (0, 0, 0, 0)

# sample data (module level)
BIVS = [(1, 2, 0, -1, 3, 1), (2, -1, 1, 0, 1, 4), (0, 1, 1, 2, -2, 1), (1, 0, 3, -1, 1, 1), (3, 1, -1, 1, 0, 2),
        (1, 1, 2, 0, -3, 1)]
U_FORM = (2, 1, 0, -1)                    # the linear form k -> 2 k^0 + k^1 - k^3
W_FORM = (1, 0, 3, 0)
NULLS = [(3, 2, 2, 1), (1, 0, 0, 1), (5, 3, 0, 4), (-3, 2, 2, 1), (9, 4, 4, 7)]
SPACELIKE = [(0, 1, 0, 0), (1, 2, 0, 0), (1, 1, 2, 3), (2, -1, 3, 1)]
FRAMES = [((1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)),
          ((5, 3, 0, 4), (0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))),
          ((-5, 3, 0, 4), (0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))]
WEIGHTS = [(1, 1), (-1, -1), (1, 0), (1, -1), (1, 2), (-1, 1), (2, 1)]
# a reaction A + B -> A + B in the frame of the centre of momentum: masses squared 144 and 11
BODIES = [(13, 3, 4, 0), (6, -3, -4, 0), (13, 0, -4, 3), (6, 0, 4, -3)]
BACKWARD = [(13, 3, 4, 0), (6, -3, -4, 0), (13, -3, -4, 0), (6, 3, 4, 0)]
SIGNS = [1, 1, -1, -1]
KINDS = [0, 1, 0, 1]
BRACKET_DEGREES = (3, 4, 6)
BRACKET_POINTS = [(0, 1, 0, 0), (1, 2, 0, 0), (2, -1, 3, 1)]


# ---------------------------------------------------------------------------------------------------------
# polynomials in four variables
# ---------------------------------------------------------------------------------------------------------
def padd(a, b, c=1):
    out = dict(a)
    for m, v in b.items():
        out[m] = out.get(m, 0) + c * v
        if out[m] == 0:
            del out[m]
    return out


def pmul(a, b):
    out = {}
    for m, v in a.items():
        for n, w in b.items():
            key = tuple(x + y for x, y in zip(m, n))
            out[key] = out.get(key, 0) + v * w
    return {key: v for key, v in out.items() if v != 0}


def pscal(c, a):
    return {m: c * v for m, v in a.items() if c * v != 0}


def pdiff(a, i):
    out = {}
    for m, v in a.items():
        if m[i]:
            key = list(m)
            key[i] -= 1
            out[tuple(key)] = out.get(tuple(key), 0) + v * m[i]
    return out


def peval(a, x):
    return sum(v * F(x[0]) ** m[0] * F(x[1]) ** m[1] * F(x[2]) ** m[2] * F(x[3]) ** m[3] for m, v in a.items())


def var(i):
    return {tuple(1 if j == i else 0 for j in range(4)): F(1)}


def linear(c):
    out = {}
    for i in range(4):
        if c[i]:
            out = padd(out, pscal(F(c[i]), var(i)))
    return out


def qpoly():
    out = {}
    for i in range(4):
        out = padd(out, pscal(F(ETA[i]), pmul(var(i), var(i))))
    return out


QP = qpoly()


def box(a):
    out = {}
    for i in range(4):
        out = padd(out, pscal(F(ETA[i]), pdiff(pdiff(a, i), i)))
    return out


def degree(a):
    return max(sum(m) for m in a) if a else -1


def fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def harmonic_part(P):
    """sum_j (-1)^j (d-j)! / (4^j j! d!) Q^j box^j P."""
    d = degree(P)
    H, cur, qj = {}, dict(P), {ONE: F(1)}
    for j in range(d // 2 + 1):
        H = padd(H, pscal(F((-1) ** j * fact(d - j), 4 ** j * fact(j) * fact(d)), pmul(qj, cur)))
        cur = box(cur)
        qj = pmul(qj, QP)
    return H


def numerators():
    """grad^alpha (1/Q) = N_alpha / Q^(|alpha|+1), grad^mu = eta^mu d/dxi^mu; the N_alpha by the quotient rule."""
    memo = {ONE: {ONE: F(1)}}

    def num(alpha):
        if alpha in memo:
            return memo[alpha]
        i = next(j for j in range(4) if alpha[j])
        prev = list(alpha)
        prev[i] -= 1
        prev = tuple(prev)
        n, m = num(prev), sum(prev) + 1
        out = padd(pmul(pdiff(n, i), QP), pscal(F(-m), pmul(n, pdiff(QP, i))))
        memo[alpha] = pscal(F(ETA[i]), out)
        return memo[alpha]
    return num


NUM = numerators()


def grad_numerator(P):
    """the numerator of P(grad)(1/Q) over Q^(d+1), for P homogeneous of degree d."""
    out = {}
    for m, v in P.items():
        out = padd(out, pscal(v, NUM(m)))
    return out


# ---------------------------------------------------------------------------------------------------------
# the stored sums
# ---------------------------------------------------------------------------------------------------------
def sc0(x):
    return x.get((), F(0))


def wedge(a, b):
    return scal(F(1, 2), sub(mul(a, b, S), mul(b, a, S)))


def biv(c):
    out, idx = {}, 0
    for i in range(4):
        for j in range(i + 1, 4):
            if c[idx]:
                out = add(out, scal(F(c[idx]), mul(E[i], E[j], S)))
            idx += 1
    return out


def lin_form(A, mu):
    """k -> <A (k ^ gamma_mu)>_0 as a polynomial in the components of k."""
    out = {}
    for nu in range(4):
        c = sc0(mul(A, wedge(E[nu], E[mu]), S))
        if c:
            out = padd(out, pscal(c, var(nu)))
    return out


def photon_sum(A, B):
    """the stored quadratic: - <A(k^g0)><B(k^g0)> + sum_i <A(k^gi)><B(k^gi)>."""
    out = {}
    for mu in range(4):
        out = padd(out, pscal(F(-ETA[mu]), pmul(lin_form(A, mu), lin_form(B, mu))))
    return out


def hermitian(A, B):
    """the pair (p, q): p the photon sum, q the photon sum with I4 B, the part odd under a change of handedness."""
    return (photon_sum(A, B), photon_sum(A, mul(I4, B, S)))


def cmul(x, y):
    return (padd(pmul(x[0], y[0]), pmul(x[1], y[1]), -1), padd(pmul(x[0], y[1]), pmul(x[1], y[0])))


def sample_sums():
    A1, C1, A2, C2, A3, C3 = [biv(c) for c in BIVS]
    h1, h2, h3 = hermitian(A1, C1), hermitian(A2, C2), hermitian(A3, C3)
    ku, kw = linear(U_FORM), linear(W_FORM)
    return {1: ku, 2: h1[0], 3: padd(pmul(ku, h1[0]), pmul(kw, h1[1])), 4: cmul(h1, h2)[0],
            6: cmul(cmul(h1, h2), h3)[0]}


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x}


def dot(a, b):
    return GA.dot(a, b, S)


def g1(x):
    return {b: c for b, c in x.items() if len(b) == 1}


def vdotB(a, B):
    return g1(scal(F(1, 2), sub(mul(a, B, S), mul(B, a, S))))


def riem(which, m1, m2, k, B):
    """the stored first-order curvature -1/2 k ^ n(B . k) of n_+ (which = 0) or n_x (which = 1)."""
    a = GA.neg(vdotB(k, B))
    if which == 0:
        img = sub(scal(dot(a, m1), m1), scal(dot(a, m2), m2))
    else:
        img = add(scal(dot(a, m1), m2), scal(dot(a, m2), m1))
    return scal(F(-1, 2), wedge(k, img))


def rank(rows):
    return GA.mat_rank([list(r) for r in rows]) if rows else 0


# ---------------------------------------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------------------------------------
def check_derivative_of_the_inverse_square_is_the_harmonic_part():
    premise("synthesis.locality-of-the-attached-free-fields-fixes-their-statistics")
    premise("field-theory.fock-space-maxwell-modes")
    ok = True
    sums = sample_sums()
    ok = ok and sorted(sums) == [1, 2, 3, 4, 6]
    pinned = {1: F(-2), 2: F(20), 3: F(464), 4: F(2352), 6: F(813504)}       # P(grad) f at xi = gamma_1
    on_cone = {1: F(7), 2: F(75), 3: F(1200), 4: F(450), 6: F(-78000)}       # P at the null vector (3, 2, 2, 1)
    nonzero = {1: 3, 2: 4, 3: 4, 4: 4, 6: 4}        # spacelike sample points where P(grad) f is not zero
    for d, P in sums.items():
        ok = ok and degree(P) == d and all(sum(m) == d for m in P)
        H = harmonic_part(P)
        ok = ok and box(H) == {} and all(peval(P, k) == peval(H, k) for k in NULLS)
        ok = ok and peval(P, NULLS[0]) == on_cone[d]
        num = grad_numerator(P)
        ok = ok and padd(num, pscal(F((-2) ** d * fact(d)), H), -1) == {}
        ok = ok and all(peval(P, tuple(-x for x in k)) == (-1) ** d * peval(P, k) for k in NULLS)
        val = peval(num, SPACELIKE[0]) / peval(QP, SPACELIKE[0]) ** (d + 1)
        ok = ok and val == pinned[d]
        ok = ok and len([x for x in SPACELIKE if peval(num, x)]) == nonzero[d]
        # a sum that vanishes on the cone has no harmonic part and gives zero
        PQ = pmul(QP, P)
        ok = ok and harmonic_part(PQ) == {} and grad_numerator(PQ) == {}
    # the first two derivatives of the stored proof: -2 xi / Q^2 and 8 xi xi / Q^3 - 2 g / Q^2
    ok = ok and NUM((1, 0, 0, 0)) == pscal(F(-2), var(0)) and NUM((0, 1, 0, 0)) == pscal(F(-2), var(1))
    ok = ok and NUM((1, 1, 0, 0)) == pscal(F(8), pmul(var(0), var(1)))
    ok = ok and NUM((2, 0, 0, 0)) == padd(pscal(F(8), pmul(var(0), var(0))), pscal(F(-2), QP))
    ok = ok and box({ONE: F(1)}) == {} and padd(box(QP), {ONE: F(8)}, -1) == {}
    GA.check("P(grad)(1/Q) = (-2)^d d! H_P / Q^(d+1) as a polynomial identity for sums of degree 1, 2, 3, 4 and 6 "
             "built from the stored spinor and photon sums; H_P is harmonic and equals P on the null cone; values "
             "-2, 20, 464, 2352, 813504 at xi = gamma_1; Q times a sum gives zero", ok)
    return ok


def check_bracket_vanishes_for_exactly_one_sign_at_every_degree():
    premise("synthesis.locality-of-the-attached-free-fields-fixes-their-statistics")
    premise("synthesis.imported-free-field-spin-statistics-and-guido-longo-theorem")
    premise("field-theory.twistor-attachment")
    ok = True
    sums = sample_sums()
    for d in BRACKET_DEGREES:
        num = grad_numerator(sums[d])
        for x in BRACKET_POINTS:
            first = peval(num, x)
            second = peval(num, tuple(-c for c in x))              # the term from the reflected function
            ok = ok and first != 0 and second == (-1) ** d * first
            for w1, w2 in WEIGHTS:
                for eta in (1, -1):
                    bracket = w1 * first + eta * w2 * second
                    ok = ok and ((bracket == 0) == (w1 + eta * (-1) ** d * w2 == 0))
    # the local cases among the sampled weights
    local = {d: sorted((w1, w2, eta) for w1, w2 in WEIGHTS for eta in (1, -1) if w1 + eta * (-1) ** d * w2 == 0)
             for d in (3, 4)}
    ok = ok and local[3] == [(-1, -1, 1), (-1, 1, -1), (1, -1, -1), (1, 1, 1)]
    ok = ok and local[4] == [(-1, -1, -1), (-1, 1, 1), (1, -1, 1), (1, 1, -1)]
    # the oscillator model: energy (Na + Nb)/2 + 1, helicity (Na - Nb)/2, two oscillators of each kind
    def multiplicity(two_s, n):
        na, nb = n + two_s, n
        return sum(1 for a1 in range(na + 1) for b1 in range(nb + 1))
    table = {two_s: [multiplicity(two_s, n) for n in range(4)] for two_s in (2, 3, 4, 6)}
    ok = ok and table[2] == [3, 8, 15, 24] and table[3] == [4, 10, 18, 28]
    ok = ok and table[4] == [5, 12, 21, 32] and table[6] == [7, 16, 27, 40]
    ok = ok and all(table[t][n] == (n + 1) * (n + t + 1) for t in table for n in range(4))
    GA.check("at degrees 3, 4 and 6 the bracket w1 P(grad)f(xi) + eta w2 P(grad)f(-xi) vanishes at spacelike points "
             "exactly when w1 + eta (-1)^d w2 = 0: anticommutator at degree 3, commutator at 4 and 6 for equal "
             "weights of either sign, never for one part alone; multiplicities (n+1)(n+2|s|+1) of the oscillator "
             "model at helicities 1, 3/2, 2, 3", ok)
    return ok


def check_degree_four_sample_is_the_sum_over_the_two_free_directions():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    premise("field-theory.fock-space-maxwell-modes")
    ok = True
    A1, C1, A2, C2 = [biv(c) for c in BIVS[:4]]
    P4 = sample_sums()[4]
    pinned = [F(-6), F(5733, 2), F(1323, 2)]
    for (kc, m1c, m2c), want in zip(FRAMES, pinned):
        k, m1, m2 = vec(kc), vec(m1c), vec(m2c)
        ok = ok and dot(k, k) == 0 and dot(k, m1) == 0 and dot(k, m2) == 0 and dot(m1, m2) == 0
        tot = F(0)
        for which in (0, 1):
            tot += sc0(mul(A1, riem(which, m1, m2, k, A2), S)) * sc0(mul(C1, riem(which, m1, m2, k, C2), S))
        ok = ok and tot == want and 4 * tot == peval(P4, kc)
    GA.check("the degree-four sample, the real part of a product of two Hermitian photon sums, is four times the "
             "sum over n_+ and n_x of <A R[n](B)><C R[n](D)> at three null momenta (values -6, 5733/2, 1323/2)", ok)
    return ok


def check_soft_source_of_rank_three_has_no_coupling():
    premise("synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models")
    premise("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-is-the-trace-free-channel")
    ok = True

    def mdot(x, y):
        return sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(4))

    def num(re, im=0):
        return add(scal(F(re), {(): F(1)}), scal(F(im), I4))

    def nmul(x, y):
        return mul(x, y, S)
    ok = ok and [mdot(p, p) for p in BODIES] == [144, 11, 144, 11]
    ok = ok and all(BODIES[0][i] + BODIES[1][i] == BODIES[2][i] + BODIES[3][i] for i in range(4))
    # the rotor 1 + k v / 2 carries m to m + (v.m) k
    kc, m1c, m2c = FRAMES[1]
    vc = (0, F(2), F(1), F(-3, 2))
    k, m1, m2, v = vec(kc), vec(m1c), vec(m2c), vec(vc)
    ok = ok and dot(v, k) == 0
    R = add({(): F(1)}, scal(F(1, 2), mul(k, v, S)))
    Rrev = GA.reverse(R)
    ok = ok and GA.eq(mul(R, Rrev, S), {(): F(1)})
    moved = [mul(mul(R, m, S), Rrev, S) for m in (m1, m2)]
    ok = ok and all(GA.eq(mv, add(m, scal(dot(v, m), k))) for mv, m in zip(moved, (m1, m2)))
    gam = num(dot(v, m1), dot(v, m2))
    # the soft factor sum s kappa zeta^3 / (p.k), zeta = p.m1 + I4 p.m2, for couplings kappa of the two kinds
    def soft(kappa, ms):
        tot = {}
        for p, s, kd in zip(BODIES, SIGNS, KINDS):
            z = num(dot(vec(p), ms[0]), dot(vec(p), ms[1]))
            tot = add(tot, scal(F(s) * kappa[kd] / mdot(p, kc), nmul(z, nmul(z, z))))
        return tot

    def sums(kappa):
        s2, s1, s0 = {}, {}, {}
        for p, s, kd in zip(BODIES, SIGNS, KINDS):
            z = num(dot(vec(p), m1), dot(vec(p), m2))
            c = F(s) * kappa[kd]
            s2 = add(s2, scal(c, nmul(z, z)))
            s1 = add(s1, scal(c * mdot(p, kc), z))
            s0 = add(s0, scal(c * mdot(p, kc) ** 2, {(): F(1)}))
        return s2, s1, s0
    for kappa in [(F(1), F(1)), (F(2), F(-3)), (F(1), F(0))]:
        change = sub(soft(kappa, moved), soft(kappa, (m1, m2)))
        s2, s1, s0 = sums(kappa)
        want = add(scal(F(3), nmul(gam, s2)), scal(F(3), nmul(nmul(gam, gam), s1)),
                   nmul(nmul(gam, nmul(gam, gam)), s0))
        ok = ok and GA.eq(change, want) and not GA.is_zero(change)
    # ranks: rank two (helicity two) leaves one coupling, rank three (helicity three) none
    def col_vec(bodies, kd):
        return [sum(s * F(p[i]) for p, s, x in zip(bodies, SIGNS, KINDS) if x == kd) for i in range(4)]

    def col_map(bodies, kd):
        return [sum(s * F(p[i]) * F(p[j]) for p, s, x in zip(bodies, SIGNS, KINDS) if x == kd)
                for i in range(4) for j in range(4)]
    ident = [F(ETA[i]) if i == j else F(0) for i in range(4) for j in range(4)]
    cols = [col_vec(BODIES, kd) for kd in sorted(set(KINDS))]
    ok = ok and cols == [[0, 3, 8, -3], [0, -3, -8, 3]] and rank(cols) == 1
    ok = ok and [a + b for a, b in zip(col_vec(BODIES, 0), col_vec(BODIES, 1))] == [0, 0, 0, 0]
    ok = ok and rank([col_map(BODIES, 0), col_map(BODIES, 1), ident]) == 3
    # backward scattering in the frame of the centre of momentum is the one exception: p1 + p3 parallel to p2 + p4
    ok = ok and rank([col_map(BACKWARD, 0), col_map(BACKWARD, 1), ident]) == 2
    ok = ok and [6 * x - 13 * y for x, y in zip(col_map(BACKWARD, 0), col_map(BACKWARD, 1))] == \
        [0, 936, 1248, 0, 936, 0, 0, 0, 1248, 0, 0, 0, 0, 0, 0, 0]
    ok = ok and [6 * x + 13 * y for x, y in zip(col_map(BACKWARD, 0), col_map(BACKWARD, 1))] == [0] * 16
    # a symmetric form with zero null fluxes is a multiple of the form of the identity
    sym = [(i, j) for i in range(4) for j in range(i, 4)]
    nulls = [(1, 1, 0, 0), (1, -1, 0, 0), (1, 0, 1, 0), (1, 0, -1, 0), (1, 0, 0, 1), (1, 0, 0, -1), (5, 3, 4, 0),
             (5, 3, 0, 4), (5, 0, 3, 4), (3, 2, 2, 1), (9, 4, 4, 7), (3, 1, 2, 2)]
    rows = [[(1 if i == j else 2) * F(n[i]) * F(n[j]) for (i, j) in sym] for n in nulls]
    ok = ok and all(mdot(n, n) == 0 for n in nulls) and rank(rows) == 9
    ok = ok and all(sum(r[c] * (ETA[i] if i == j else 0) for c, (i, j) in enumerate(sym)) == 0 for r in rows)
    GA.check("the rotor 1 + kv/2 shifts zeta by gamma (p.k) and the rank-three soft factor by "
             "3 gamma S2 + 3 gamma^2 S1 + gamma^3 S0; for A + B -> A + B the vectors leave one coupling (rank 1) and "
             "the maps with the identity leave none (rank 3; rank 2 only for backward scattering); zero null "
             "fluxes leave a multiple of the identity (rank 9 of 10)", ok)
    return ok


def check_sign_of_the_form_is_the_sign_of_the_exchange():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    premise("field-theory.fock-space-maxwell-modes")
    ok = True
    om, g, t1, t2 = F(3), F(2), F(5, 7), F(-2, 3)
    tau = t1 + t2

    def lin(*terms):
        out = {}
        for c, p in terms:
            for n, x in p.items():
                out[n] = out.get(n, 0) + c * x
        return {n: x for n, x in out.items() if x != 0}
    mutual = {}
    for sigma in (1, -1):
        def a(p):
            return {n - 1: sigma * n * c for n, c in p.items() if n >= 1}

        def ad(p):
            return {n + 1: c for n, c in p.items()}

        def form(n):
            return F(sigma ** n * fact(n))
        lam = sigma * g * tau / om

        def b(p):
            return lin((1, a(p)), (lam, p))

        def bd(p):
            return lin((1, ad(p)), (lam, p))
        for n in range(7):
            e = {n: F(1)}
            ok = ok and lin((1, a(ad(e))), (-1, ad(a(e)))) == {n: F(sigma)}
            ok = ok and lin((1, b(bd(e))), (-1, bd(b(e)))) == {n: F(sigma)}
            ok = ok and form(n + 1) == sigma * (n + 1) * form(n)             # <z^(n+1), a* z^n> = <a z^(n+1), z^n>
            H = lin((sigma * om, ad(a(e))), (g * tau, a(e)), (g * tau, ad(e)))
            ok = ok and H == lin((sigma * om, bd(b(e))), (-sigma * g * g * tau * tau / om, e))
            # the free part raises the level by om for either sign
            ok = ok and lin((sigma * om, ad(a(ad(e)))), (-sigma * om, ad(ad(a(e))))) == {n + 1: om}
        mutual[sigma] = -sigma * 2 * g * g * t1 * t2 / om
        ok = ok and [form(n) for n in range(4)] == [1, sigma, 2, 6 * sigma]
    ok = ok and mutual[1] == F(80, 63) and mutual[-1] == F(-80, 63)
    # the stored bilinear on conserved sources at a null momentum is the sum of two squares (clause (iv))
    kc, m1c, m2c = FRAMES[0]

    def mdot(x, y):
        return sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(4))

    def outer(x, y):
        return [[F(x[i]) * F(y[j]) + F(y[i]) * F(x[j]) for j in range(4)] for i in range(4)]

    def madd(*ms):
        return [[sum(m[i][j] for m in ms) for j in range(4)] for i in range(4)]

    def pair(A, B):
        return sum(ETA[i] * ETA[j] * A[i][j] * B[i][j] for i in range(4) for j in range(4))

    def trace(A):
        return sum(ETA[i] * A[i][i] for i in range(4))
    T1 = madd(outer(m1c, m1c), outer(m1c, m2c), outer(kc, m2c))
    T2 = madd(outer(m1c, m1c), outer(m1c, m1c), outer(m2c, m2c), outer(m1c, m2c), outer(m1c, m2c), outer(m1c, m2c),
              outer(kc, kc))
    npl = [[F(m1c[i]) * F(m1c[j]) - F(m2c[i]) * F(m2c[j]) for j in range(4)] for i in range(4)]
    ncr = [[F(m1c[i]) * F(m2c[j]) + F(m2c[i]) * F(m1c[j]) for j in range(4)] for i in range(4)]
    for T in (T1, T2):
        ok = ok and all(sum(T[i][j] * ETA[j] * F(kc[j]) for j in range(4)) == 0 for i in range(4))

    def bil(A, B):
        return pair(A, B) - F(1, 2) * trace(A) * trace(B)
    for A, B in [(T1, T1), (T2, T2), (T1, T2)]:
        ok = ok and bil(A, B) == F(1, 2) * pair(A, npl) * pair(B, npl) + F(1, 2) * pair(A, ncr) * pair(B, ncr)
    ok = ok and bil(T1, T1) == 4 and bil(T2, T2) == 20 and bil(T1, T2) == 8
    GA.check("for [a, a*] = sigma with the form sigma^n n! the generator sigma om a*a + g tau (a + a*) is "
             "sigma om b*b - sigma g^2 tau^2 / om, so the mutual value of two sources at the sample is 80/63 for "
             "sigma = 1 and -80/63 for sigma = -1: its sign follows the form; the stored bilinear on conserved sources at null momentum "
             "is the positive sum of two squares (values 4, 20, 8)", ok)
    return ok
