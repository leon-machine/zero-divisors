"""(R) on the eternal hole from boost stationarity and a local condition at the edge: exact checks.

The theorem is an assembly of stored results; the checks pin the exact facts each step turns on.

(i)   the boost: in Cl(1,3) the rotor with e^{lambda/2} = 3/2 dilates the null vector l = e_0 + e_1 by
      9/4 and fixes the transverse vectors; among the weights lambda^p only p = 1/2 keeps the
      anticommutator delta(u - v), and then invariant kernels are homogeneous of degree -1;
(ii)  a kernel homogeneous of degree -1 that is bounded near the edge vanishes: along the dyadic
      scaling its values grow like 2^k; the stored half remainders of the half-thermal products have
      the coefficient -(1/24)(c^{-2} - 1), zero only at c = 1, and the cross-edge block of the null
      vacuum is nonzero, so the product at c = 1 obeys (R) on both halves and fails at the edge;
(iii) the surface gravity of the Schwarzschild field from f = 1 - 2M/r: f'(2M)/2 = 1/(4M), so the
      rapidity period 2 pi is the Killing-time period 8 pi M;
(iv)  the half restriction: the Fermi relation of the symbol at rapidity period 2 pi, and a window
      ladder of the exterior half carrying the ladder wording at that period (through the stored
      window theorem), against the half-thermal product at three times the period;
(iv)' the dyadic shells of clause (iv)(a): for a kernel homogeneous of degree -1 on a quadrant the
      integral of its square over the shell (0, 2s)^2 minus (0, s)^2 does not depend on s.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sc, sub
from tp_premise import premise

EDGE_ID = "synthesis.stationary-generator-states-and-the-edge-scaling"
LOCAL_ID = "synthesis.local-normality-at-the-edge-gives-the-null-ground-state"
MICRO_ID = "synthesis.microlocal-condition-on-a-generator-gives-the-local-null-ground-state"
HS_ID = "synthesis.hadamard-scaling-limit-premise"
VAC_ID = "synthesis.null-vacuum-on-a-horizon-generator"
WINDOW_ID = "synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state"
PERIOD_ID = "singularity.euclidean-section-period"


def check_boost_dilates_the_generators_and_weight_one_half_keeps_the_anticommutator():
    premise(EDGE_ID)
    S = GA.sig(1, 3)
    e0, e1, e2, e3 = [gen(i) for i in range(4)]
    # e^{lambda/2} = 3/2: cosh = 13/12, sinh = 5/12
    ch, sh = F(13, 12), F(5, 12)
    ok = ch * ch - sh * sh == 1 and ch + sh == F(3, 2)
    G = add(sc(ch), scal(sh, mul(e1, e0, S)))
    Grev = GA.reverse(G)
    ok = ok and GA.eq(mul(G, Grev, S), sc(1))
    ell = add(e0, e1)
    n = sub(e0, e1)
    ok = ok and GA.eq(mul(mul(G, ell, S), Grev, S), scal(F(9, 4), ell))
    ok = ok and GA.eq(mul(mul(G, n, S), Grev, S), scal(F(4, 9), n))
    ok = ok and GA.eq(mul(mul(G, e2, S), Grev, S), e2) and GA.eq(mul(mul(G, e3, S), Grev, S), e3)
    ok = ok and GA.is_zero(mul(ell, ell, S))
    # psi(u) -> lambda^p psi(lambda u): the anticommutator delta(u - v) picks up lambda^{2p} / lambda
    lam = F(4)
    kept = [twice_p for twice_p in range(0, 5) if lam ** twice_p / lam == 1]
    ok = ok and kept == [1]
    # an invariant kernel then obeys lambda W(lambda u, lambda v) = W(u, v): degree -1. The null vacuum:
    w0 = lambda u, v: 1 / (F(u) - F(v))
    for (u, v) in ((3, 1), (5, -2), (-1, -7)):
        ok = ok and lam * w0(lam * u, lam * v) == w0(u, v)
    return GA.check("boost: rotor dilation 9/4 of the generator direction, weight 1/2 alone keeps the CAR, kernels of degree -1", ok)


def check_homogeneous_remainder_bounded_at_the_edge_vanishes():
    premise(EDGE_ID)
    premise(LOCAL_ID)
    premise(MICRO_ID)
    premise(HS_ID)
    # degree -1 kernels sampled along the dyadic scaling towards the edge point (0, 0)
    kernels = {
        "cross": lambda u, v: 1 / (F(u) - F(v)),                       # cross-edge block shape, u > 0 > v
        "half": lambda u, v: (F(u) - F(v)) / (F(u) * F(u) + F(v) * F(v)),
    }
    points = {"cross": (1, -2), "half": (3, 1)}
    values = {"cross": F(1, 3), "half": F(1, 5)}
    ok = True
    for name, R in kernels.items():
        u, v = points[name]
        ok = ok and R(u, v) == values[name]
        for k in range(1, 11):
            s = F(1, 2 ** k)
            ok = ok and R(s * u, s * v) == 2 ** k * R(u, v)
        # a bound B near the edge is exceeded: 2^10 |R| > 100
        ok = ok and 2 ** 10 * abs(R(u, v)) > 100
    # the stored half remainder of the half-thermal product at rapidity period 2 pi c:
    # g_c(y) = -(1/24)(c^{-2} - 1) y + O(y^3); zero exactly at c = 1
    coeff = lambda c: -F(1, 24) * (1 / (F(c) * F(c)) - 1)
    ok = ok and coeff(1) == 0 and coeff(2) == F(1, 32) and coeff(F(1, 2)) == F(-1, 8) and coeff(3) == F(1, 27)
    ok = ok and [c for c in (F(1, 3), F(1, 2), 1, 2, 3) if coeff(c) == 0] == [1]
    # at c = 1 the halves agree with the null vacuum, but the cross-edge block of the null vacuum,
    # (u - v)^{-1} up to the factor I_4 / (2 pi), does not vanish: the product state differs at the edge
    ok = ok and kernels["cross"](2, -1) == F(1, 3) and kernels["cross"](1, -1) == F(1, 2)
    return GA.check("edge: a degree -1 remainder grows like 2^k towards the edge; half coefficient zero only at c = 1; cross block 1/3 at (1,-2)", ok)


def check_carrier_unit_of_a_massive_field_is_the_right_unit():
    """On the classes modulo the kernel of the null tangent, right multiplication by I sigma_3 acts, commutes with
    left multiplications, and left I_4 is minus it on one chirality half and plus it on the other."""
    sq = GA.sig(1, 3)
    g = [gen(i) for i in range(4)]

    def prod(*xs):
        r = xs[0]
        for x in xs[1:]:
            r = mul(r, x, sq)
        return r

    one = sc(1)
    I4 = prod(g[0], g[1], g[2], g[3])
    unit = prod(g[2], g[1])                                  # I sigma_3
    even = [one, I4] + [prod(g[a], g[b]) for a in range(4) for b in range(a + 1, 4)]
    lam = scal(F(1, 2), sub(one, prod(g[3], g[0])))          # projector along the generator k = g0 + g3
    kvec = add(g[0], g[3])
    ok = GA.eq(prod(unit, unit), sc(-1)) and GA.eq(prod(lam, lam), lam)
    # the kernel of the null tangent is the range of 1 - lam: k (1 - lam) = 0, and k lam x = k x
    ok = ok and GA.is_zero(prod(kvec, sub(one, lam)))

    def gam(x):
        return prod(I4, x, unit)

    rng = [prod(lam, e) for e in even]
    keys = sorted(set().union(*[set(x.keys()) for x in rng + [gam(x) for x in rng]]))

    def rank(vs):
        return GA.mat_rank([[F(v.get(k, 0)) for k in keys] for v in vs])

    plus = [scal(F(1, 2), add(x, gam(x))) for x in rng]
    minus = [scal(F(1, 2), sub(x, gam(x))) for x in rng]
    ok = ok and rank(rng) == 4 and rank(plus) == 2 and rank(minus) == 2
    for x in rng:
        # the right unit stays in the range of lam (acts on classes) and commutes with left multiplications
        ok = ok and GA.eq(prod(lam, prod(x, unit)), prod(x, unit))
        ok = ok and GA.eq(prod(prod(g[1], g[0]), prod(x, unit)), prod(prod(g[1], g[0], x), unit))
    for x in plus:
        ok = ok and GA.eq(prod(I4, x), GA.neg(prod(x, unit)))
    for x in minus:
        ok = ok and GA.eq(prod(I4, x), prod(x, unit))
    # a solution at rest with spin transverse to the generator: psi0 = 1 + I sigma_2 commutes with g0
    psi0 = add(one, prod(I4, g[3], g[0]))
    ok = ok and GA.commutes(psi0, g[0], sq)
    cl = prod(lam, psi0)
    line = [cl, prod(cl, unit)]
    ok = ok and rank(line) == 2 and rank(line + [prod(I4, cl), prod(I4, cl, unit)]) == 4
    # spin along the generator: one chirality, and there the two units give the same line
    cl1 = prod(lam, one)
    ok = ok and rank([cl1, prod(cl1, unit), prod(I4, cl1)]) == 2
    GA.check("carrier unit of a massive field: right I sigma_3 on classes; left I_4 is -+ it on the two halves", ok)
    return ok


def check_surface_gravity_and_killing_period():
    premise(PERIOD_ID)
    r = GA.RF.var()
    ok = True
    for M, kappa in ((1, F(1, 4)), (2, F(1, 8)), (3, F(1, 12)), (F(1, 2), F(1, 2))):
        f = GA.RF.const(1) - GA.RF.const(2 * F(M)) / r
        ok = ok and f.eval(2 * F(M)) == 0
        ok = ok and f.deriv().eval(2 * F(M)) / 2 == kappa == 1 / (4 * F(M))
        # rapidity period 2 pi is Killing time 2 pi / kappa = 8 pi M: the factor multiplying pi
        ok = ok and 2 / kappa == 8 * F(M)
    return GA.check("surface gravity f'(2M)/2 = 1/(4M) at M = 1, 2, 3, 1/2; period 2 pi / kappa = 8 pi M", ok)


def modes(n):
    squares = GA.sig(n, n)
    a = [scal(F(1, 2), add(gen(j), gen(n + j))) for j in range(n)]
    ad = [scal(F(1, 2), sub(gen(j), gen(n + j))) for j in range(n)]
    return squares, a, ad


def expect(squares, rho, x):
    return mul(rho, x, squares).get((), F(0)) / rho.get((), F(0))


def check_exterior_half_carries_the_ladder_wording_at_rapidity_period_two_pi():
    premise(VAC_ID)
    premise(WINDOW_ID)
    # Mellin symbol on the half beyond the edge at rapidity period 2 pi: m = 1/(1 + Q), Q = e^{-2 pi w}
    # = e^{beta h} with h = -kappa w and beta = 2 pi / kappa. The Fermi relation m Q = 1 - m:
    ok = True
    for Q in (F(3), F(4), F(1, 5), F(1)):
        m = 1 / (1 + Q)
        ok = ok and m * Q == 1 - m
    # beta h = (2 pi / kappa)(-kappa w) = -2 pi w for every kappa: the product of the rational factors
    for kappa in (F(1, 4), F(1, 8), F(2)):
        ok = ok and (2 / kappa) * (-kappa) == -2
    # a window mode over the spectral points Q = 3, 4 with coefficients (5/13, 12/13), in Cl(2,2)
    S, a, ad = modes(2)
    occ = [F(1, 4), F(1, 5)]
    rho = sc(1)
    for j in range(2):
        rho = mul(rho, add(sc(1 - occ[j]), scal(2 * occ[j] - 1, mul(ad[j], a[j], S))), S)
    c, s = F(5, 13), F(12, 13)
    b = add(scal(c, a[0]), scal(s, a[1]))
    bs = add(scal(c, ad[0]), scal(s, ad[1]))
    ok = ok and GA.eq(add(mul(b, bs, S), mul(bs, b, S)), sc(1)) and GA.is_zero(mul(b, b, S))
    n = expect(S, rho, mul(bs, b, S))
    weight = (1 - n) / n
    ok = ok and n == F(701, 3380) and weight == F(2679, 701) and 3 < weight < 4
    ok = ok and expect(S, rho, b) == 0 and n * weight == expect(S, rho, mul(b, bs, S))
    # the half-thermal product at three times the period (c = 3): occupations 1/(1 + Q^3); the weight at
    # which the same mode obeys the gluing relation at rapidity period 2 pi leaves the window [3, 4]
    occ3 = [1 / (1 + F(3) ** 3), 1 / (1 + F(4) ** 3)]
    rho3 = sc(1)
    for j in range(2):
        rho3 = mul(rho3, add(sc(1 - occ3[j]), scal(2 * occ3[j] - 1, mul(ad[j], a[j], S))), S)
    n3 = expect(S, rho3, mul(bs, b, S))
    ok = ok and occ3 == [F(1, 28), F(1, 65)] and n3 == F(5657, 307580)
    ok = ok and not (3 <= (1 - n3) / n3 <= 4) and 3 ** 3 < (1 - n3) / n3 < 4 ** 3
    return GA.check("exterior half: Fermi relation at rapidity period 2 pi; window mode weight 2679/701 in (3,4); the c = 3 product fails", ok)


def check_homogeneous_kernels_on_a_quadrant_have_equal_dyadic_shells():
    premise(EDGE_ID)
    premise(VAC_ID)
    premise(LOCAL_ID)
    # for D homogeneous of degree -1 the integral of D^2 over the shell (0, 2s)^2 minus (0, s)^2 does not
    # depend on s; exact form: midpoint sums on scaled grids agree, since the summand scales by lambda^-2
    # and the cell area by lambda^2
    def shell_sum(s, n, kern):
        h = F(s) / n
        tot = F(0)
        for a in range(0, 2 * n):
            for b in range(0, 2 * n):
                if a < n and b < n:
                    continue
                u, v = (a + F(1, 2)) * h, (b + F(1, 2)) * h
                tot += kern(u, v) ** 2 * h * h
        return tot

    def raw_sum(s, n, kern):
        h = F(s) / n
        return shell_sum(s, n, kern) / (h * h)

    k1 = lambda u, v: 1 / (u + v)
    k2 = lambda u, v: (u - 2 * v) / (u * u + v * v)
    c1 = F(43639201, 64033200)
    c2 = shell_sum(F(1), 3, k2)
    ok = shell_sum(F(1), 3, k1) == c1
    ok = ok and c2 > 0 and c2 != c1
    # the sums of squares without the cell area scale as s^-2: 9 c / s^2 with three cells a side
    scales = {F(1): 9, F(1, 2): 36, F(1, 8): 576, F(3): 1}
    for s, factor in scales.items():
        ok = ok and raw_sum(s, 3, k1) == factor * c1 and raw_sum(s, 3, k2) == factor * c2
        ok = ok and shell_sum(s, 3, k1) == c1 and shell_sum(s, 3, k2) == c2
    # a kernel of degree -2 does not have the property: its shell sum at half the scale is four times larger
    k3 = lambda u, v: 1 / (u + v) ** 2
    ok = ok and shell_sum(F(1, 2), 3, k3) == 4 * shell_sum(F(1), 3, k3) and shell_sum(F(1), 3, k3) > 0
    return GA.check("quadrant: degree -1 kernels have equal dyadic shell sums (43639201/64033200 for 1/(u+v)); degree -2 does not", ok)
