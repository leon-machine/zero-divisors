"""A one-form with values in the conformal spinors on a gravitational field: exact checks.

Cl(2,4) on the generators 0..5 with squares (+,-,-,-,+,-): spacetime is 0..3, n_0 = (e_4 + e_5)/2,
n_inf = e_4 - e_5, n_0 . n_inf = 1.  A gravitational field is a coframe matrix of polynomials in the labels,
Omega solved from the torsion equation by lib/gtg.py; fields carry Taylor jets at the origin.  Fractions only.
The spinors are elements of the even subalgebra, on which the connection acts by left multiplication: an
identity that holds there holds on the left ideal Cl^+(2,4)P.

(i)   S[D chi]^mu = -1/2 (G + Lambda)(g^mu) chi, Lambda = 6 rho, for rho > 0, rho < 0 and rho = 0;
(ii)  the divergence identity;
(iii) the family of first-order operators and its two exceptional ratios;
(iv)  a null stress leaves half of the spinors;
(v)   the tractor connection: the Cotton term alone, and a Friedmann field that is not Einstein;
(vi)  the compensated system on an arbitrary field.
"""
from fractions import Fraction as F

import GA
import gtg
from gtg import Jet, comm, m_add, m_d, m_mul, m_neg, m_scal, m_sub, m_val, vdot, wedge

D = 4
SQ = (1, -1, -1, -1, 1, -1)
ETA = gtg.S13
HALF = F(1, 2)
NO = {(4,): HALF, (5,): HALF}
NI = {(4,): F(1), (5,): F(-1)}
# sums of all components on the sample fields, so that a slip common to the two sides of an identity is seen
PIN_GAUGE = [F(118, 9), F(11), F(1, 12)]
PIN_DIVERGENCE = [F(1100, 9), F(-500, 9)]
PIN_FAMILY = [
    F(23, 2), F(2), F(-25, 2), F(-35), F(109, 2), F(64), F(157, 2), F(101), F(41), F(98), F(185), F(320),
    F(88), F(-69, 4), F(79, 4), F(159, 4), F(-33, 4), F(141, 4), F(-7, 4), F(-87, 4), F(105, 4), F(267, 2),
    F(-177, 2), F(-417, 2), F(159, 2), F(24)]
PIN_COMPENSATOR = [F(-21, 2), F(-2117, 108)]
BLADES = [(), (0, 1), (2, 4), (1, 2, 3, 5), (0, 4), (3, 5)]


class Numbers(object):
    """integers from a fixed linear recurrence, so that every run sees the same fields."""

    def __init__(self, seed):
        self.s = seed

    def __call__(self, n=3):
        self.s = (self.s * 1103515245 + 12345) % 2147483648
        return F((self.s // 256) % (2 * n + 1) - n)


def total(*Ms):
    return sum((c for M in Ms for c in m_val(M).values()), F(0))


def poly(num, v0, order):
    X = [Jet.var(i, 0, D, order) for i in range(D)]
    j = Jet.const(v0, D)
    for i in range(D):
        j = j + X[i] * num() * F(1, 3)
        for k in range(i, D):
            j = j + X[i] * X[k] * num() * HALF
            if order >= 3:
                for m in range(k, D):
                    j = j + X[i] * X[k] * X[m] * num() * HALF
    return j


def sample_field(seed, order=2):
    num = Numbers(seed)
    return gtg.Field([[poly(num, 1 if a == m else 0, order) for m in range(D)] for a in range(D)]), num


def spinor(num):
    return {b: poly(num, num(), 2) for b in BLADES}


def u_of(rho):
    return m_add(NI, m_scal(-rho, NO))


def frozen_connection(f, rho):
    u = u_of(rho)
    return [m_sub(f.Om[m], wedge(u, f.g[m], SQ)) for m in range(D)]


def cov(A, mu, M):
    """D_mu M = d_mu M + (1/2) A_mu M on spinors."""
    return m_add(m_d(M, mu), m_scal(HALF, m_mul(A[mu], M, SQ)))


def reciprocal(f):
    HJ = f.hb_matrix_jet()
    return [m_add(*[m_scal(HJ[m][a] * ETA[a], GA.gen(a)) for a in range(D)]) for m in range(D)]


def trivector(G, i, j, k):
    return gtg.outer(wedge(G[i], G[j], SQ), G[k], SQ)


def S_op(f, A, Psi):
    """S[Psi]^mu = g^mu ^ g^nu ^ g^lam D_nu Psi_lam."""
    G = reciprocal(f)
    out = []
    for m in range(D):
        acc = {}
        for n in range(D):
            for k in range(D):
                if len({m, n, k}) == 3:
                    acc = m_add(acc, m_mul(trivector(G, m, n, k), cov(A, n, Psi[k]), SQ))
        out.append(acc)
    return out, G


def jdet(M):
    if len(M) == 1:
        return M[0][0]
    s = Jet.const(0, D)
    for j in range(len(M)):
        s = s + M[0][j] * jdet([row[:j] + row[j + 1:] for row in M[1:]]) * (-1) ** j
    return s


def hat_divergence(f, rho, S):
    """det^{-1} d_mu (det S^mu) + (1/2) Omega_mu S^mu + (1/2) u g_mu S^mu, at the origin."""
    u = u_of(rho)
    dt = jdet([[f.TH[a][m] for m in range(D)] for a in range(D)])
    acc = {}
    for m in range(D):
        t = m_add(m_d(S[m], m), m_scal(HALF, m_mul(f.Om[m], S[m], SQ)),
                  m_scal(HALF, m_mul(m_mul(u, f.g[m], SQ), S[m], SQ)))
        acc = m_add(acc, m_val(t), m_scal(dt.g[m] / dt.v, m_val(S[m])))
    return acc


def even_left_kernel_dimension(vectors):
    """dimension of {x in the even subalgebra of Cl(1,3): v x = 0 for every v in vectors}."""
    blades = [b for b in GA.all_blades(4) if len(b) % 2 == 0]
    rows = []
    odd = [b for b in GA.all_blades(4) if len(b) % 2 == 1]
    for v in vectors:
        cols = [m_mul(v, {b: F(1)}, ETA) for b in blades]
        for o in odd:
            rows.append([c.get(o, F(0)) for c in cols])
    return len(blades) - GA.mat_rank(rows)


def check_pure_gauge_field_solves_exactly_when_the_vacuum_equation_holds():
    ok, seen = True, []
    for seed, rho in ((7, F(2, 3)), (19, F(-1, 2)), (31, F(0))):
        f, num = sample_field(seed)
        A, lam, Rc = frozen_connection(f, rho), 6 * rho, f.curvature()
        chi = spinor(num)
        S, G = S_op(f, A, [cov(A, m, chi) for m in range(D)])
        ok = ok and f.torsion_free()
        some = False
        for m in range(D):
            v = gtg.einstein_residual(Rc, m_val(G[m]), lam)
            rhs = m_scal(-HALF, m_mul(v, m_val(chi), SQ))
            ok = ok and m_val(S[m]) == rhs
            some = some or bool(rhs)
        ok = ok and some
        seen.append(total(*S))
    ok = ok and seen == PIN_GAUGE
    GA.check("on three torsion-free fields and rho = 2/3, -1/2, 0: g^mu^g^nu^g^lam D_nu D_lam chi = "
             "-1/2 (G + 6 rho)(g^mu) chi, not zero there", ok)
    return ok


def check_divergence_identity_gives_an_algebraic_constraint():
    ok, seen = True, []
    for seed, rho in ((43, F(3, 4)), (59, F(-2))):
        f, num = sample_field(seed)
        A, lam, Rc = frozen_connection(f, rho), 6 * rho, f.curvature()
        Psi = [spinor(num) for _ in range(D)]
        S, G = S_op(f, A, Psi)
        rhs = m_add(*[m_mul(gtg.einstein_residual(Rc, m_val(G[k]), lam), m_val(Psi[k]), SQ) for k in range(D)])
        ok = ok and rhs != {} and hat_divergence(f, rho, S) == m_scal(-HALF, rhs)
        seen.append(total(rhs))
    ok = ok and seen == PIN_DIVERGENCE
    GA.check("for arbitrary Psi on two fields the conjugate divergence of S[Psi] is "
             "-1/2 sum (G + 6 rho)(g^lam) Psi_lam", ok)
    return ok


def obstruction(L, x, z, a):
    """(1/4) [x g^mu^g^nu^g^lam + z g^mu.(g^nu^g^lam)] L(g_nu^g_lam) for g^mu = a, orthonormal frame, x, z numbers."""
    acc = {}
    for n in range(D):
        for k in range(D):
            if n == k:
                continue
            en, ek = GA.scal(ETA[n], GA.gen(n)), GA.scal(ETA[k], GA.gen(k))
            B = wedge(en, ek, ETA)
            low = L(wedge(GA.gen(n), GA.gen(k), ETA))
            acc = m_add(acc, m_scal(x * F(1, 4), m_mul(gtg.outer(a, B, ETA), low, ETA)),
                        m_scal(z * F(1, 4), m_mul(gtg.inner_vb(a, B, ETA), low, ETA)))
    return acc


def sample_operator(num):
    """an algebraic curvature operator: Kulkarni-Nomizu products of two symmetric maps, polarised, plus a Weyl part."""
    def symmetric():
        t = [[F(0)] * D for _ in range(D)]
        for i in range(D):
            for j in range(i, D):
                t[i][j] = t[j][i] = num()
        return lambda v: m_add(*[m_scal(v.get((i,), F(0)) * t[i][j] * ETA[j], GA.gen(j)) for i in range(D) for j in range(D)])
    P, T, U = symmetric(), symmetric(), symmetric()

    def R(B):
        out = {}
        for (m, n), c in B.items():
            a, b = GA.gen(m), GA.gen(n)
            out = m_add(out, m_scal(c, m_add(wedge(P(a), b, ETA), wedge(a, P(b), ETA),
                                             wedge(T(a), U(b), ETA), wedge(U(a), T(b), ETA))))
        return out
    return R


def check_two_parameter_family_of_first_order_operators_has_two_exceptional_ratios():
    num = Numbers(83)
    ok, seen = True, []
    for lam in (F(3), F(-3, 2)):
        R = sample_operator(num)

        def L(B, R=R, lam=lam):
            return m_sub(m_scal(lam / 3, B), R(B))
        tr = gtg.ricci_scalar(R) - 4 * lam
        for x, z in ((F(1), F(0)), (F(2), F(3)), (F(-1), F(5))):
            for m in range(D):
                a = GA.gen(m)
                E = m_sub(gtg.ricci(R, a), m_scal(lam, a))
                want = m_add(m_scal((z - x) * HALF, E), m_scal(x * F(1, 4) * tr, a))
                ok = ok and E != {} and obstruction(L, x, z, a) == want
                seen.append(total(want))
        # the trace of the obstruction is (1/2)(z + x) times the trace of E: two exceptional ratios
        for x, z, c in ((F(1), F(1), F(1)), (F(1), F(-1), F(0)), (F(2), F(3), F(5, 2))):
            t = sum(vdot(GA.scal(ETA[m], GA.gen(m)), obstruction(L, x, z, GA.gen(m)), ETA) for m in range(D))
            ok = ok and t == c * tr and tr != 0
        seen.append(tr)
    ok = ok and seen == PIN_FAMILY
    GA.check("the obstruction of x g^g^g + z g.(g^g) is (1/2)(z - x)(R(a) - Lambda a) + (x/4)(R - 4 Lambda) a, of "
             "trace (1/2)(z + x)(R - 4 Lambda): it vanishes only for R(a) = Lambda a unless z = x or z = -x", ok)
    return ok


def check_a_null_stress_leaves_half_of_the_spinors_and_no_other_stress_does():
    e = [GA.gen(i) for i in range(D)]
    k = m_add(e[0], e[3])
    ok = even_left_kernel_dimension([k]) == 4 and even_left_kernel_dimension([m_scal(3, k)]) == 4
    # images of other stresses: dust, a radiation fluid, two crossed null dusts, a null vector with a spacelike one
    ok = ok and even_left_kernel_dimension([e[0]]) == 0
    ok = ok and even_left_kernel_dimension([m_scal(3, e[0]), e[1], e[2], e[3]]) == 0
    ok = ok and even_left_kernel_dimension([k, m_sub(e[0], e[3])]) == 0
    ok = ok and even_left_kernel_dimension([k, e[1]]) == 0
    GA.check("the even elements killed by left multiplication with every value of the stress: dimension 4 of 8 for "
             "null dust, 0 for dust, a radiation fluid, two null dusts, and a null direction with a spacelike one", ok)
    return ok


def schouten_of_frame(f):
    Rj = f.curvature_jet()
    s = gtg.ricci_scalar(Rj)
    P = [m_scal(HALF, m_sub(gtg.ricci(Rj, GA.gen(a)), m_scal(s * F(1, 6), GA.gen(a)))) for a in range(D)]
    return [m_add(*[m_scal(f.TH[a][m], P[a]) for a in range(D)]) for m in range(D)]


def tractor_connection(f, Pm):
    return [m_add(f.Om[m], m_neg(wedge(NI, f.g[m], SQ)), wedge(NO, Pm[m], SQ)) for m in range(D)]


def cotton(f, Pm):
    def dp(n, k):
        return m_add(m_d(Pm[k], n), comm(f.Om[n], Pm[k], SQ))
    return [[m_val(m_sub(dp(n, k), dp(k, n))) for k in range(D)] for n in range(D)]


def friedmann(a1, a2, a3):
    """a(t) = 1 + a1 t + a2 t^2 + a3 t^3, flat slices."""
    t = Jet.var(0, 0, D, 3)
    a = Jet.const(1, D) + t * a1 + t * t * a2 + t * t * t * a3
    one, zero = Jet.const(1, D), Jet.const(0, D)
    return gtg.Field([[one if i == j == 0 else (a if i == j else zero) for j in range(D)] for i in range(D)])


def check_the_tractor_connection_sees_the_cotton_term_only():
    f, num = sample_field(101, 3)
    Pm = schouten_of_frame(f)
    A, C = tractor_connection(f, Pm), cotton(f, Pm)
    chi = spinor(num)
    S, G = S_op(f, A, [cov(A, m, chi) for m in range(D)])
    Gv = [m_val(x) for x in G]
    ok, some = True, False
    for m in range(D):
        B = m_add(*[m_scal(vdot(Gv[m], C[n][k]), wedge(Gv[n], Gv[k], SQ))
                    for n in range(D) for k in range(D) if n != k])
        rhs = m_scal(F(-1, 4), m_mul(m_mul(NO, B, SQ), m_val(chi), SQ))
        ok = ok and m_val(S[m]) == rhs
        some = some or bool(rhs)
    ok = ok and some
    # a Friedmann field with matter: gauge freedom for the tractor connection, none for any frozen point
    f = friedmann(F(1), F(1, 3), F(-1, 5))
    Pm = schouten_of_frame(f)
    A = tractor_connection(f, Pm)
    S, G = S_op(f, A, [cov(A, m, chi) for m in range(D)])
    ok = ok and all(m_val(S[m]) == {} for m in range(D))
    Rc = f.curvature()
    ric = [gtg.ricci(Rc, GA.gen(m)) for m in range(D)]
    ok = ok and ric[0].get((0,), 0) == 2 and ric[1].get((1,), 0) == F(8, 3)
    GA.check("with the tractor connection the obstruction is -1/4 n_0 B^mu chi, B^mu the Cotton term; it vanishes on a "
             "Friedmann field whose Ricci map has the unequal values 2 and 8/3", ok)
    return ok


def check_with_a_compensator_every_field_is_admitted():
    rho = F(-1, 2)
    lam = 6 * rho
    f, num = sample_field(127, 3)
    A, Rj = frozen_connection(f, rho), f.curvature_jet()
    s = gtg.ricci_scalar(Rj)
    Gs = [m_add(gtg.ricci(Rj, GA.gen(a)), m_scal(lam - s * HALF, GA.gen(a))) for a in range(D)]
    HJ = f.hb_matrix_jet()
    tau = [m_add(*[m_scal(HJ[m][a] * ETA[a], Gs[a]) for a in range(D)]) for m in range(D)]
    chi, eta = spinor(num), spinor(num)
    # S[Psi] + (1/2) tau(g^mu) eta is unchanged by Psi -> Psi + D chi, eta -> eta + chi: the shift is zero
    S, G = S_op(f, A, [cov(A, m, chi) for m in range(D)])
    ok = True
    for m in range(D):
        ok = ok and m_val(tau[m]) != {}
        ok = ok and m_add(m_val(S[m]), m_scal(HALF, m_mul(m_val(tau[m]), m_val(chi), SQ))) == {}
    # the conjugate divergence of tau(g^mu) eta is tau(g^mu) D_mu eta
    lhs = hat_divergence(f, rho, [m_mul(tau[m], eta, SQ) for m in range(D)])
    rhs = m_add(*[m_mul(m_val(tau[m]), m_val(cov(A, m, eta)), SQ) for m in range(D)])
    ok = ok and rhs != {} and lhs == rhs
    ok = ok and [total(*S), total(rhs)] == PIN_COMPENSATOR
    GA.check("on a sample field that solves nothing, S[Psi] = -1/2 (G + Lambda)(g^mu) eta is invariant under "
             "Psi -> Psi + D chi, eta -> eta + chi, and the conjugate divergence of tau(g^mu) eta is "
             "tau(g^mu) D_mu eta", ok)
    return ok
