"""Late-time Hawking state of a collapse hole from a Hadamard state: exact checks.

(1) The scaling limit under a reparametrisation that is only C^1. The map eta with
    eta'(x) = (1 + |x|^(1/2))^2, eta(x) = x + (4/3) x |x|^(1/2) + x |x| / 2, is C^1 with eta'(0) = 1 and its
    derivative is not Lipschitz at 0. At the points x = +-q^2 everything is rational. Tabulated: the
    difference quotient of eta' (unbounded); the remainder of the pulled-back null-vacuum kernel at (q^2, 0),
    R = -(1/3 + q/2) / (q (1 + 4q/3 + q^2/2)) (unbounded: the state is outside the bounded-remainder class);
    the dilated remainder eps R(eps x, eps x') with eps = delta^2, which is delta times a bounded function
    and so tends to zero; the isometry of the weight-1/2 pull-back (exact polynomial integrals after
    x = s^2) with weights 0 and 1 as controls. Controls on the hypothesis: a slope jump at the point
    (slopes 1 and 4) leaves a remainder homogeneous of degree -1 that the dilation does not remove; an
    orientation-reversing map turns the kernel into minus itself (the other ordering).
(2) An in-state at any temperature is in the class: z/sinh z - 1 = -z^2/6 + 7 z^4/360 - 31 z^6/15120, so
    the kernel KMS at inverse temperature b for the affine parameter, (pi/b)/sinh(pi t/b), is 1/t plus a
    remainder -(pi/b)^2 t/6 + ... that is bounded near the diagonal and vanishes on it, for every b.
(3) The bounded remainder scales away at the rate e^{-kappa tau}: for polynomial test functions on
    intervals of the exterior half and a polynomial remainder, eps iint f g R(eps x, eps x') is computed
    exactly; its eps^1 coefficient is R(0,0) int f int g, and the bound eps sup|R| |f|_1 |g|_1 holds at
    the samples. A remainder vanishing on the diagonal to first order (the Schwarzian remainder) gives
    eps^2.
(4) The Kruskal parameter on the ingoing sheet: on v = const, U = -e^{-kappa v}(rho - 1)e^{rho}, rho = r/2M,
    has derivative prefactor rho (1 at the horizon, never zero for r > 0); the exponent of the background
    time in U is -kappa; the ingoing radial null tangent is parallel for the stored rotation-gauge field,
    so r is affine; a future causal direction k has n.k >= 0 for the sheet's null normal n, with equality
    only for k along n, so distinct generators are not causally related.
(5) The limit state on the exterior half: the null-vacuum kernel pulled back by U = -e^{-kappa u} is
    (kappa/2)/sinh(kappa (u1 - u2)/2); with x = e^{kappa u/2} it is kappa x1 x2/(x1^2 - x2^2). Continuation
    of u1 by -I_4 theta/kappa multiplies x1 by the unit number c = e^{-I_4 theta/2} of span{1, I_4}; the
    kernel returns to minus itself (the KMS relation of the CAR algebra) at c = -1, theta = 2 pi, and not at
    c = I_4 or at the rational unit numbers tested. The Fermi-Dirac symbol 1/(1 + q^2), q = e^{pi w},
    satisfies (1 - m)/m = e^{beta kappa w} exactly when beta kappa = 2 pi.
    The sign of beta (which half, which direction of the flow) is not tested here: c = -1 is the same for
    theta = +2 pi and -2 pi and the Fermi symbol is written down; the sign rests on the cited theorem on
    the null vacuum, clause (iii), past half.
(6) The Schwarzian of U in the affine parameter at the crossing, from the series of -z e^z: finite.

Exact arithmetic only (Fractions, GA.py); pi and e are never evaluated. I_4 = e0 e1 e2 e3 of Cl(1,3).
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

S13 = GA.sig(1, 3)
G0, G1, G2, G3 = GA.gen(0), GA.gen(1), GA.gen(2), GA.gen(3)
SIG_R = GA.mul(G1, G0, S13)
I4 = GA.mul(GA.mul(G0, G1, S13), GA.mul(G2, G3, S13), S13)

HS_ID = "synthesis.hadamard-scaling-limit-premise"
REP_ID = "synthesis.null-vacuum-singularity-under-reparametrisation-and-dilation"
VAC_ID = "synthesis.null-vacuum-on-a-horizon-generator"


# ------------------------------------------------------------------------------------------------
# (1) the C^1 map eta, at the points x = sign * q^2
# ------------------------------------------------------------------------------------------------

def _eta(sgn, q):
    """eta(sgn q^2) and eta'(sgn q^2)^(1/2) for eta'(x) = (1 + |x|^(1/2))^2, q >= 0."""
    val = sgn * (q ** 2 + F(4, 3) * q ** 3 + q ** 4 / 2)
    return val, 1 + q


def _ratio(p1, p2, delta=F(1)):
    """m = eta'(x)^(1/2) eta'(x')^(1/2) (x - x')/(eta(x) - eta(x')) at the points eps x, eps x', eps =
    delta^2, with x = s1 q1^2, x' = s2 q2^2."""
    (s1, q1), (s2, q2) = p1, p2
    e1, r1 = _eta(s1, delta * q1)
    e2, r2 = _eta(s2, delta * q2)
    x1, x2 = s1 * (delta * q1) ** 2, s2 * (delta * q2) ** 2
    return r1 * r2 * (x1 - x2) / (e1 - e2)


def _pint(p, a, b):
    """integral of the polynomial p (coefficient list) over [a, b]."""
    P = GA.ps_int(p)
    return GA.peval(P, b) - GA.peval(P, a)


def check_scaling_limit_survives_a_reparametrisation_that_is_only_c1():
    premise(REP_ID)
    premise(VAC_ID)
    # eta' is not Lipschitz at 0: (eta'(q^2) - 1)/q^2 = (2q + q^2)/q^2
    quot = [((1 + q) ** 2 - 1) / q ** 2 for q in (F(1, 10), F(1, 100), F(1, 1000))]
    GA.check("difference quotient of eta' at 0 is unbounded (21, 201, 2001)",
             quot == [F(21), F(201), F(2001)])
    # the remainder at (q^2, 0): R = (m - 1)/q^2, with m = (1 + q)/(1 + 4q/3 + q^2/2)
    rem = []
    for q in (F(1, 10), F(1, 100)):
        m = _ratio((1, q), (1, F(0)))
        GA.check("closed form of the ratio at (q^2, 0)", m == (1 + q) / (1 + F(4, 3) * q + q ** 2 / 2))
        rem.append((m - 1) / q ** 2)
    GA.check("remainder at (q^2, 0), q = 1/10, 1/100: -2300/683, -2030000/60803",
             rem == [F(-2300, 683), F(-2030000, 60803)])
    GA.check("the remainder is unbounded near the point: q R -> -1/3",
             rem[0] * F(1, 10) == F(-230, 683) and rem[1] * F(1, 100) == F(-20300, 60803)
             and abs(rem[1]) > 9 * abs(rem[0]))
    # the dilated remainder eps R(eps x, eps x') = (m_eps - 1)/(x - x'), eps = delta^2, on a grid
    pts = [(1, F(1)), (1, F(1, 2)), (-1, F(1)), (-1, F(3, 2)), (1, F(2)), (-1, F(1, 3)), (1, F(0))]
    worst = {}
    for delta in (F(1, 10), F(1, 100)):
        w = F(0)
        for i, p1 in enumerate(pts):
            for p2 in pts[i + 1:]:
                x1, x2 = p1[0] * p1[1] ** 2, p2[0] * p2[1] ** 2
                w = max(w, abs((_ratio(p1, p2, delta) - 1) / (x1 - x2)))
        worst[delta] = w
    GA.check("largest dilated remainder on the grid, delta = 1/10: 21/209, below 2 delta",
             worst[F(1, 10)] == F(21, 209) and worst[F(1, 10)] < 2 * F(1, 10))
    GA.check("largest dilated remainder on the grid, delta = 1/100: 201/20089, below 2 delta",
             worst[F(1, 100)] == F(201, 20089) and worst[F(1, 100)] < 2 * F(1, 100))
    GA.check("it falls by a factor between 9 and 11 from delta = 1/10 to 1/100",
             9 * worst[F(1, 100)] < worst[F(1, 10)] < 11 * worst[F(1, 100)])
    GA.check("tabulated dilated remainder at ((1,1), (-1,1)), delta = 1/10",
             (_ratio((1, F(1)), (-1, F(1)), F(1, 10)) - 1) / 2 == F(43, 1366))
    # isometry of the weight-1/2 pull-back T f(x) = eta_eps'(x)^(1/2) f(eta_eps(x)) on [0, c^2]:
    # int_0^{c^2} eta_eps'(x) f(eta_eps(x))^2 dx = int_0^{eta_eps(c^2)} f^2, with x = s^2, eps = delta^2;
    # eta_eps(s^2) = s^2 + (4/3) delta s^3 + delta^2 s^4 / 2, eta_eps'(s^2)^(1/2) = 1 + delta s
    f = [F(2), F(-1), F(3)]
    ff = GA.pmul(f, f)
    tab = []
    for delta, c in ((F(1, 10), F(1)), (F(1, 3), F(2)), (F(1, 100), F(3, 2))):
        inner = [F(0), F(0), F(1), F(4, 3) * delta, delta ** 2 / 2]          # eta_eps(s^2) in s
        comp = [F(0)]
        for k, coef in enumerate(ff):                                       # f^2(eta_eps(s^2))
            term = [coef]
            for _ in range(k):
                term = GA.pmul(term, inner)
            comp = GA.padd(comp, term)
        root = [F(1), delta]                                                # eta_eps'^(1/2) in s
        jac = [F(0), F(2)]                                                  # dx = 2 s ds
        top = GA.peval(inner, c)
        rhs = _pint(ff, F(0), top)
        for wt, name in ((2, "1/2"), (0, "0"), (4, "1")):
            w = [F(1)]
            for _ in range(wt):
                w = GA.pmul(w, root)
            lhs = _pint(GA.pmul(GA.pmul(w, comp), jac), F(0), c)
            if wt == 2:
                GA.check("weight 1/2 pull-back is isometric (delta=%s)" % delta, lhs == rhs)
                tab.append(lhs)
            else:
                GA.check("control: weight %s is not isometric (delta=%s)" % (name, delta), lhs != rhs)
    GA.check("tabulated norms squared of the pulled-back test function",
             tab[0] == _pint(ff, F(0), F(683, 600)) and tab[0] == F(1202100067129429, 129600000000000)
             and tab[1] == _pint(ff, F(0), F(76, 9)) and tab[1] == F(2367338896, 32805))
    # slope jump at the point: xi = U (U < 0), 4U (U > 0); kernel 2/(U - 4U') against 1/(U - U')
    for U, Up in ((F(-1), F(1)), (F(-2, 3), F(5, 7)), (F(-3), F(1, 2))):
        diff = 2 / (U - 4 * Up) - 1 / (U - Up)
        GA.check("slope jump: remainder is not zero", diff != 0)
        for eps in (F(1, 10), F(1, 1000)):
            GA.check("slope jump: remainder is homogeneous of degree -1 (survives the dilation)",
                     eps * (2 / (eps * U - 4 * eps * Up) - 1 / (eps * U - eps * Up)) == diff)
    GA.check("tabulated slope-jump remainder at (-1, 1)", 2 / (F(-1) - 4) - 1 / F(-2) == F(1, 10))
    # equal slopes on the two sides (slope 4 on both): a dilation, no remainder
    GA.check("equal slopes: no remainder", 4 / (4 * F(-1) - 4 * F(1)) == 1 / (F(-1) - F(1)))
    # orientation reversal xi = -U: (xi' xi')^(1/2) = 1 and the kernel is minus the kernel
    GA.check("orientation reversal turns the kernel into minus itself",
             1 / (-F(2, 3) - (-F(-5, 7))) == -1 / (F(2, 3) - F(-5, 7)))
    return True


# ------------------------------------------------------------------------------------------------
# (2) an in-state at any temperature has a bounded remainder
# ------------------------------------------------------------------------------------------------

def check_in_state_at_any_temperature_is_in_the_class():
    premise(REP_ID)
    N = 7
    fact = F(1)
    sinh_over_z = []                       # sinh z / z = sum z^(2k)/(2k+1)!
    for n in range(N + 1):
        if n % 2 == 0:
            sinh_over_z.append(1 / (fact * (n + 1)))
        else:
            sinh_over_z.append(F(0))
        fact *= (n + 1)
    series = GA.ps_inv(sinh_over_z, N)     # z / sinh z
    GA.check("z/sinh z = 1 - z^2/6 + 7 z^4/360 - 31 z^6/15120",
             series[:7] == [F(1), F(0), F(-1, 6), F(0), F(7, 360), F(0), F(-31, 15120)])
    # remainder of (c/sinh(c t)) - 1/t with c = pi/b: (1/t)(z/sinh z - 1), z = c t: -c^2 t/6 + 7 c^4 t^3/360
    rem = [series[k + 1] for k in range(6)]          # coefficients of c^(k+1) t^k
    GA.check("the remainder has no t^(-1) and no t^0 term, and its t^1 coefficient is -c^2/6",
             series[0] == 1 and rem[0] == 0 and rem[1] == F(-1, 6))
    # in the Schwarzian form of the reparametrisation theorem: remainder = (S/12) t with S = -2 c^2 for
    # xi = e^{2 c v} (S of e^{a v} is -a^2/2)
    a = F(2)
    schw_of_exp = a ** 3 / a - F(3, 2) * (a ** 2 / a) ** 2
    GA.check("Schwarzian of e^{2 c v} is -2 c^2, and S/12 = -c^2/6", schw_of_exp == -2 and schw_of_exp / 12 == rem[1])
    return True


# ------------------------------------------------------------------------------------------------
# (3) the rate at which a bounded remainder scales away
# ------------------------------------------------------------------------------------------------

def _moment(p, a, b, k):
    return _pint(GA.pmul(p, [F(0)] * k + [F(1)]), a, b)


def check_bounded_remainder_scales_away_at_the_rate_of_the_dilation():
    premise(REP_ID)
    f, (fa, fb) = [F(1), F(2)], (F(-3), F(-1))            # f = 1 + 2x on [-3, -1] (exterior half)
    g, (ga, gb) = [F(0), F(0), F(1)], (F(-2), F(-1, 2))   # g = x^2 on [-2, -1/2]
    R = {(0, 0): F(3), (1, 0): F(-2), (0, 1): F(5, 2), (1, 1): F(7), (2, 0): F(-1, 3)}

    def scaled(Rm, eps):
        tot = F(0)
        for (j, k), c in Rm.items():
            tot += c * eps ** (j + k) * _moment(g, ga, gb, j) * _moment(f, fa, fb, k)
        return eps * tot

    i_f, i_g = _moment(f, fa, fb, 0), _moment(g, ga, gb, 0)
    GA.check("int f = -6, int g = 21/8", i_f == -6 and i_g == F(21, 8))
    v1, v2 = scaled(R, F(1, 10)), scaled(R, F(1, 100))
    GA.check("tabulated eps iint f g R(eps x, eps x') at eps = 1/10, 1/100",
             v1 == F(-374977, 80000) and v2 == F(-37511227, 80000000))
    lead = R[(0, 0)] * i_f * i_g
    GA.check("leading coefficient R(0,0) int f int g = -189/4", lead == F(-189, 4))
    c2 = R[(1, 0)] * _moment(g, ga, gb, 1) * i_f + R[(0, 1)] * i_g * _moment(f, fa, fb, 1)
    c3 = R[(1, 1)] * _moment(g, ga, gb, 1) * _moment(f, fa, fb, 1) + R[(2, 0)] * _moment(g, ga, gb, 2) * i_f
    GA.check("the value is eps lead + eps^2 c2 + eps^3 c3 with c2 = 635/16, c3 = -28727/80",
             c2 == F(635, 16) and c3 == F(-28727, 80)
             and v1 == lead / 10 + c2 / 100 + c3 / 1000 and v2 == lead / 100 + c2 / 10 ** 4 + c3 / 10 ** 6)
    # the bound eps sup|R| |f|_1 |g|_1 with sup|R| over |x|, |x'| <= 3 eps taken termwise
    l1f = -_pint(f, fa, fb)                               # f < 0 on [-3, -1]
    l1g = _pint(g, ga, gb)
    for eps in (F(1, 10), F(1, 100)):
        sup = sum(abs(c) * (3 * eps) ** (j + k) for (j, k), c in R.items())
        GA.check("bound eps sup|R| |f|_1 |g|_1 (eps=%s)" % eps, abs(scaled(R, eps)) <= eps * sup * l1f * l1g)
    # a remainder vanishing on the diagonal, R = (S/12)(x - x') with S = -3/4: no eps^1 term
    Rs = {(1, 0): F(-1, 16), (0, 1): F(1, 16)}
    w1, w2 = scaled(Rs, F(1, 10)), scaled(Rs, F(1, 100))
    GA.check("Schwarzian remainder: value is exactly eps^2 times a constant", w1 == 100 * w2 and w1 != 0)
    GA.check("tabulated constant", w1 * 100 == F(355, 512))
    return True


# ------------------------------------------------------------------------------------------------
# (4) the ingoing sheet in the Painleve-Gullstrand gauge
# ------------------------------------------------------------------------------------------------

def _comm(A, B):
    return GA.scal(F(1, 2), GA.sub(GA.mul(A, B, S13), GA.mul(B, A, S13)))


def check_kruskal_parameter_is_regular_and_dilated_on_the_ingoing_sheet():
    premise("singularity.connection-bivector-computed")
    premise("singularity.euclidean-section-period")
    premise("synthesis.imported-gtg-dictionary")
    # U = -e^{-kappa v} P(rho) e^{E(rho)}, P = rho - 1, E = rho: d/d rho [P e^E] = (P' + P E') e^E
    P, E = [F(-1), F(1)], [F(0), F(1)]
    pref = GA.padd(GA.pderiv(P), GA.pmul(P, GA.pderiv(E)))
    GA.check("dU/d rho prefactor is rho", GA.ptrim(pref) == [F(0), F(1)])
    GA.check("it is 1 at the horizon and 3/2 at rho = 3/2", GA.peval(pref, F(1)) == 1 and GA.peval(pref, F(3, 2)) == F(3, 2))
    GA.check("U vanishes on the horizon only", GA.peval(P, F(1)) == 0 and GA.peval(P, F(1, 2)) != 0)
    tab = []
    for M, beta in ((F(1), F(1, 2)), (F(3, 2), F(2, 3)), (F(1, 3), F(1)), (F(5), F(7, 5))):
        kappa = 1 / (4 * M)
        r = 2 * M / beta ** 2
        s = 1 / beta                                             # s = sqrt(r/2M)
        # kappa int dr/(1 - beta) = s^2/2 + s + ln|s - 1|: derivative in s is s + 1 + 1/(s - 1) = s^2/(s - 1),
        # and kappa dr/ds /(1 - beta) = kappa 4M s /(1 - 1/s) = s^2/(s - 1)
        if s != 1:
            GA.check("kappa dr/(1 - beta) = d(s^2/2 + s + ln|s - 1|) (M=%s)" % M,
                     kappa * 4 * M * s / (1 - beta) == s + 1 + 1 / (s - 1))
            GA.check("control: kappa = 1/(2M) fails", (1 / (2 * M)) * 4 * M * s / (1 - beta) != s + 1 + 1 / (s - 1))
        # kappa int dr/(1 + beta) = s^2/2 - s + ln(s + 1), so kappa (v - u) = rho + ln|rho - 1|
        GA.check("kappa dr/(1 + beta) = d(s^2/2 - s + ln(s + 1)) (M=%s)" % M,
                 kappa * 4 * M * s / (1 + beta) == s - 1 + 1 / (s + 1))
        if s != 1:
            rho = s * s
            GA.check("d/ds of rho + ln|rho - 1| is the sum of the two (M=%s)" % M,
                     2 * s + 2 * s / (rho - 1) == (s + 1 + 1 / (s - 1)) + (s - 1 + 1 / (s + 1)))
        # ingoing radial null tangent k = (g0 - g1)/(1 + beta), background a = e_t/(1 + beta) - e_r
        bp = -beta / (2 * r)
        tab.append((r, bp, kappa))
        kc = 1 / (1 + beta)
        k = GA.scal(kc, GA.sub(G0, G1))
        GA.check("k is null", GA.dot(k, k, S13) == 0)
        a_grad_k = GA.scal(bp / (1 + beta) ** 2, GA.sub(G0, G1))
        Om_a = GA.sub(GA.scal(kc * (-beta * bp), SIG_R), GA.scal(-bp, SIG_R))
        GA.check("the ingoing tangent is parallel: r is affine (M=%s)" % M,
                 GA.is_zero(GA.add(a_grad_k, _comm(Om_a, k))))
        GA.check("control: the reversed rotation-gauge field fails",
                 not GA.is_zero(GA.add(a_grad_k, _comm(GA.scal(-1, Om_a), k))))
    GA.check("tabulated (r, beta', kappa)", tab == [
        (F(8), F(-1, 32), F(1, 4)), (F(27, 4), F(-4, 81), F(1, 6)),
        (F(2, 3), F(-3, 4), F(3, 4)), (F(250, 49), F(-343, 2500), F(1, 20))])
    # distinct generators are not causally related: n = g0 - g1 (the sheet's null normal, future);
    # a future causal k has n.k >= 0, zero only for k along n
    n = GA.sub(G0, G1)
    vals = []
    for (a1, a2, a3) in ((F(3, 5), F(4, 5), F(0)), (F(-3, 5), F(0), F(4, 5)), (F(0), F(5, 13), F(12, 13)),
                         (F(-1), F(0), F(0)), (F(1, 2), F(1, 2), F(1, 2)), (F(-9, 10), F(1, 5), F(1, 5))):
        kk = GA.add(G0, GA.scal(a1, G1), GA.scal(a2, G2), GA.scal(a3, G3))
        q = GA.dot(kk, kk, S13)
        GA.check("the sample direction is future causal", q >= 0)
        nk = GA.dot(n, kk, S13)
        vals.append(nk)
        GA.check("n.k >= 0, zero only along n", nk >= 0 and ((nk == 0) == GA.eq(kk, n)))
    GA.check("tabulated n.k", vals == [F(8, 5), F(2, 5), F(1), F(0), F(3, 2), F(1, 10)])
    return True


# ------------------------------------------------------------------------------------------------
# (5) the limit state on the exterior half is KMS at 2 pi / kappa
# ------------------------------------------------------------------------------------------------

def _num(a, b=0):
    """a + b I_4 in span{1, I_4}."""
    return GA.add(GA.sc(F(a)), GA.scal(F(b), I4))


def _inv(z):
    """inverse in span{1, I_4}: (a + b I)^(-1) = (a - b I)/(a^2 + b^2)."""
    zc = GA.add(GA.scal(2, GA.sc(_re(z))), GA.neg(z))
    nrm = GA.mul(z, zc, S13)
    return GA.scal(1 / _re(nrm), zc)


def _re(z):
    return F(z.get((), 0))


def _kernel(kappa, x1, x2):
    """kappa x1 x2/(x1^2 - x2^2) for x1, x2 in span{1, I_4}."""
    num = GA.scal(kappa, GA.mul(x1, x2, S13))
    den = GA.sub(GA.mul(x1, x1, S13), GA.mul(x2, x2, S13))
    return GA.mul(num, _inv(den), S13)


def check_limit_state_on_the_exterior_half_is_kms_at_two_pi_over_kappa():
    premise(VAC_ID)
    premise("hawking.i-state-continuum")
    premise("singularity.euclidean-section-period")
    GA.check("I_4 squares to -1 and is not a scalar", GA.eq(GA.mul(I4, I4, S13), GA.sc(F(-1))))
    tab = []
    for kappa in (F(1, 4), F(2), F(3, 7)):
        for x1, x2 in ((F(2), F(1, 3)), (F(5, 4), F(7, 2)), (F(9), F(8))):
            # U = -e^{-kappa u} = -1/x^2, dU/du = kappa/x^2: (U1' U2')^(1/2)/(U1 - U2)
            U1, U2 = -1 / x1 ** 2, -1 / x2 ** 2
            pulled = (kappa / (x1 * x2)) / (U1 - U2)
            rr = x1 / x2
            thermal = kappa / (rr - 1 / rr)                  # (kappa/2)/sinh(kappa (u1 - u2)/2)
            GA.check("pull-back by U = -e^{-kappa u} is the thermal kernel (kappa=%s)" % kappa, pulled == thermal)
            K = _kernel(kappa, _num(x1), _num(x2))
            GA.check("the same value in span{1, I_4}", GA.eq(K, GA.sc(thermal)))
            tab.append(thermal)
            # continuation of u1 by -I_4 theta/kappa: x1 -> c x1, c = e^{-I_4 theta/2}
            minusK = GA.neg(K)
            c_full = _num(-1)                                 # theta = 2 pi
            GA.check("theta = 2 pi: the kernel returns to minus itself",
                     GA.eq(_kernel(kappa, GA.mul(c_full, _num(x1), S13), _num(x2)), minusK))
            for c in (_num(0, -1), _num(F(3, 5), F(-4, 5)), _num(F(-5, 13), F(-12, 13)), _num(F(-7, 25), F(24, 25))):
                GA.check("c is a unit number", GA.eq(GA.mul(c, GA.add(GA.scal(2, GA.sc(_re(c))), GA.neg(c)), S13), GA.sc(F(1))))
                Kc = _kernel(kappa, GA.mul(c, _num(x1), S13), _num(x2))
                GA.check("no return at an intermediate angle", not GA.eq(Kc, minusK) and not GA.eq(Kc, K))
            half = _kernel(kappa, GA.mul(_num(0, -1), _num(x1), S13), _num(x2))
            GA.check("theta = pi: the value is I_4 kappa x1 x2/(x1^2 + x2^2), no pole",
                     GA.eq(half, GA.scal(kappa * x1 * x2 / (x1 ** 2 + x2 ** 2), I4)))
    GA.check("tabulated thermal kernel values (sum)", sum(tab) == F(508390, 47481))
    # the Fermi-Dirac symbol in Killing frequency varpi = kappa w, q = e^{pi w}: m = 1/(1 + q^2)
    for M in (F(1), F(3, 2)):
        kappa = 1 / (4 * M)
        beta_over_pi = 8 * M
        GA.check("beta kappa = 2 pi at beta = 8 pi M, kappa = 1/(4M)", beta_over_pi * kappa == 2)
        for q in (F(2), F(3), F(1, 2)):
            m = 1 / (1 + q ** 2)
            for twoN in (1, 2, 3, 4):                         # e^{beta varpi} = q^(beta kappa/pi) = q^twoN
                ok = (1 - m) / m == q ** twoN
                GA.check("KMS identity of the symbol holds exactly at beta kappa = 2 pi (exponent %d)" % twoN,
                         ok == (twoN == 2))
            GA.check("m(w) + m(-w) = 1", m + 1 / (1 + (1 / q) ** 2) == 1)
    return True


def check_schwarzian_of_the_kruskal_parameter_at_the_crossing_is_finite():
    """The change of parameter from the affine r to U = -z e^z, z = rho - 1 = r/m - 1, m = 2M, has nonzero
    derivative and finite Schwarzian at the crossing, so a kernel that is the null vacuum plus a bounded
    term in r is one in U (form of the conclusion of the cited theorems used in clause (ii)). The
    derivatives are read off the series of -z e^z."""
    premise(HS_ID)
    premise("synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit")  # the conclusion of (HS)(b) in the Painleve-Gullstrand gauge
    premise(REP_ID)
    premise("hawking.imported-quasi-free-states-car-algebra")
    premise("synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard")
    premise("synthesis.imported-microlocal-hadamard-condition")
    expz, fact = [], F(1)
    for n in range(4):
        expz.append(1 / fact)
        fact *= n + 1
    ser = GA.ps_mul([F(0), F(-1)], expz, 3)                    # -z e^z = -z - z^2 - z^3/2
    GA.check("series of -z e^z to third order", ser[:4] == [F(0), F(-1), F(-1), F(-1, 2)])
    d1, d2, d3 = ser[1], 2 * ser[2], 6 * ser[3]
    GA.check("derivatives at the crossing are -1, -2, -3", (d1, d2, d3) == (F(-1), F(-2), F(-3)))
    S = d3 / d1 - F(3, 2) * (d2 / d1) ** 2
    GA.check("Schwarzian of U in rho at the horizon is -3", S == -3)
    m = F(2)                                                   # m = 2M with M = 1; rho = r/m
    GA.check("in r it is -3/m^2 = -3/4 at m = 2: finite, so the remainder (S/12)(r - r') is bounded",
             S / m ** 2 == F(-3, 4) and S / m ** 2 / 12 == F(-1, 16))
    GA.check("U'(horizon) is not zero", d1 != 0)
    return True
