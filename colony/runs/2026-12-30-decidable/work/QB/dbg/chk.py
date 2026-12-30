"""Edge condition on the outgoing sector: past horizon, late ingoing sheets, two horizons: exact checks.

Cl(1,3), gamma_0^2 = +1, gamma_k^2 = -1; e_t = gamma_0, e_rho = gamma_1, sigma = e_rho e_t.

(i)   the Killing flow on the two horizons of the Kruskal field: for the rotation-gauge factor
      U_t = c + s sigma (c + s = q = e^{kappa t/2}, c - s = 1/q) the tangent k = e_t + e_rho of N scales by q^2
      and the tangent k' = e_t - e_rho of N' by q^-2; on the classes modulo the kernel of the null tangent the
      factor U_t~ acts as q for k and as 1/q for k': the boost on N, the inverse boost on N';
(ii)  the Painleve-Gullstrand form and the advanced form of the Schwarzschild field agree for
      dv = dt + dr x/(1 + x), x = (r/2M)^(1/2), on every r > 0; the Kruskal functions V = e^{kappa v},
      U = (1 - rho) e^{rho - kappa v} have dU proportional to f dv - 2 dr with a positive factor, so both are
      null labels that do not decrease along future causal directions; the surface V (V + U) = 1/2 lies in
      U V < 1, is spacelike, and separates V -> 0 from the locus U V = 1;
(iii) the occupancies of two modes mixed by a unitary with scalars in span{1, unit}, for the unit
      I sigma_3 = gamma_2 gamma_1 and for I_4: Gamma n_h + (1 - Gamma) n_i and (1 - Gamma) n_h + Gamma n_i; of the
      three conditions (infalling occupancy n_F, no ingoing quanta, flux Gamma n_F) each two exclude the third;
(iv)  two horizons: n_b + Gamma (n_c - n_b) and n_c - Gamma (n_c - n_b), equal to (n_b, n_c) exactly when
      Gamma (n_c - n_b) = 0;
(v)   a symbol whose compression to one summand is a projection has no cross block: with a cross entry eps
      the symbol or its complement has a negative principal minor.
Exact arithmetic only (Fractions).
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SQ = GA.sig(1, 3)
DW_ID = "synthesis.double-wedge-state-of-the-dirac-field-on-the-kruskal-field-is-the-null-vacuum-on-both-horizons"
HEK_ID = "synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge"
ALL_ID = "synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states"
RE_ID = "synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge"
UNI_ID = "synthesis.univalence-of-killing-stationary-states-of-the-generator-modes"
CH_ID = "synthesis.collapse-hole-transport-bound-over-all-channels-and-a-smooth-collapse-field"
CARRIED_ID = "synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets"
COLLAPSE_ID = "synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole"
SCOPE_ID = "synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels"
GS_ID = "synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields"
DICT_ID = "synthesis.imported-gtg-dictionary"
QF_ID = "hawking.imported-quasi-free-states-car-algebra"

PIN_FLOW = F(179, 9)
PIN_PG = F(19771, 450)
PIN_SURF = F(-41090282081, 81000000)
PIN_MIX = F(105607, 21000)
PIN_TWO = F(25927, 7500)
PIN_BLOCK = F(-9, 5)


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def scalar(x):
    return x.get((), F(0))


G0, G1, G2, G3 = GA.gen(0), GA.gen(1), GA.gen(2), GA.gen(3)
SIGMA = m(G1, G0)
K_N = GA.add(G0, G1)
K_NP = GA.sub(G0, G1)
UNIT_R = m(G2, G1)
UNIT_4 = m(G0, G1, G2, G3)


def check_killing_flow_is_the_boost_on_n_and_the_inverse_boost_on_the_past_horizon():
    premise(HEK_ID)
    premise(DW_ID)
    premise(UNI_ID)
    ok = GA.eq(m(SIGMA, SIGMA), GA.sc(1)) and GA.eq(GA.reverse(SIGMA), GA.neg(SIGMA))
    ok = ok and GA.eq(m(K_N, K_N), GA.sc(0)) and GA.eq(m(K_NP, K_NP), GA.sc(0))
    ok = ok and GA.eq(m(K_N, SIGMA), GA.neg(K_N)) and GA.eq(m(K_NP, SIGMA), K_NP)
    tally = F(0)
    for q in (F(2), F(3, 2), F(1, 3)):
        c, s = (q + 1 / q) / 2, (q - 1 / q) / 2
        rot = GA.add(GA.sc(c), GA.scal(s, SIGMA))
        rev = GA.reverse(rot)
        ok = ok and GA.eq(m(rot, rev), GA.sc(1))
        ok = ok and GA.eq(m(rot, K_N, rev), GA.scal(q * q, K_N))
        ok = ok and GA.eq(m(rot, K_NP, rev), GA.scal(1 / (q * q), K_NP))
        # the gauge factor of the flow on the field is the reverse; on the class of psi modulo ker(k) it is a number
        ok = ok and GA.eq(m(K_N, rev), GA.scal(q, K_N))
        ok = ok and GA.eq(m(K_NP, rev), GA.scal(1 / q, K_NP))
        # control: the two tangents do not scale alike
        ok = ok and not GA.eq(m(rot, K_NP, rev), GA.scal(q * q, K_NP))
        tally += q * q + 1 / (q * q) + q
    print("PIN_FLOW", tally, "ok-before-pin", ok)
    GA.check("U_t k U_t~ = q^2 k and U_t k' U_t~ = q^-2 k'; k U_t~ = q k, k' U_t~ = k'/q: the Killing flow is the "
             "boost on N and the inverse boost on N'", ok)
    return ok


def check_painleve_gullstrand_field_on_all_radii_has_kruskal_null_labels():
    premise(COLLAPSE_ID)
    premise(CH_ID)
    premise(DICT_ID)
    premise(CARRIED_ID)
    ok = True
    tally = F(0)
    M = F(3, 2)
    kap = 1 / (4 * M)
    for x in (F(1, 2), F(1), F(3, 2), F(2), F(5)):
        r = 2 * M * x * x
        beta = 1 / x
        f = 1 - 2 * M / r
        rho = r / (2 * M)
        for dt, dr in ((F(1), F(1, 5)), (F(2), F(-3)), (F(1), F(0)), (F(1, 3), F(-1, 3) * (1 + beta))):
            dv = dt + dr * x / (1 + x)
            pg = dt * dt - (dr + beta * dt) ** 2
            adv = f * dv * dv - 2 * dv * dr
            ok = ok and pg == adv
            # (1 - rho) dU/U = -(rho drho + kappa (1 - rho) dv) = (rho/4M) (f dv - 2 dr)
            w = -(rho * dr / (2 * M) + kap * (1 - rho) * dv)
            ok = ok and w == rho / (4 * M) * (f * dv - 2 * dr)
            # Q_g = F dU dV with dV/V = kappa dv, dU/U = w/(1 - rho), F U V = 16 M^2 (1 - rho)/rho:
            # F dU dV = 16 M^2 kappa w dv/rho = 4 M w dv/rho
            ok = ok and adv == 4 * M * w * dv / rho
            tally += w + adv
        # the ingoing null direction dr = -(1 + beta) dt has dv = 0
        ok = ok and F(1) + (-(1 + beta)) * x / (1 + x) == 0
    print("PIN_PG", tally, "ok-before-pin", ok)
    GA.check("dt^2 - (dr + beta dt)^2 = f dv^2 - 2 dv dr = F dU dV on every r > 0, with dU a positive multiple of "
             "f dv - 2 dr", ok)
    return ok


def check_the_surface_v_times_v_plus_u_equal_one_half_is_a_spacelike_section():
    premise(CH_ID)
    premise(GS_ID)
    ok = True
    tally = F(0)
    for p in (F(1, 10), F(1, 2), F(1), F(3), F(1, 1000)):
        u = 1 / (2 * p) - p
        ok = ok and p * (p + u) == F(1, 2) and u * p == F(1, 2) - p * p and u * p < F(1, 2)
        slope = -(1 + 1 / (2 * p * p))
        ok = ok and slope < 0
        tally += u * p + slope / 1000
    # towards the locus U V = 1 (U > 0, V = 1/U) the function V (V + U) exceeds 1/2; towards V -> 0 it is below
    for u in (F(1, 7), F(1), F(9)):
        vs = 1 / u
        ok = ok and vs * (vs + u) == 1 + 1 / (u * u) and vs * (vs + u) > F(1, 2)
        ok = ok and vs * (vs + u) - F(1, 2) == F(1, 2) + 1 / (u * u)
        ok = ok and 2 * vs + u > 0
        tally += vs * (vs + u) / 100
    for u in (F(-5), F(0), F(4)):
        v_small = F(1, 100)
        ok = ok and v_small * (v_small + u) < F(1, 2)
        ok = ok and F(1, 2) - v_small * (v_small + u) == F(4999, 10000) - u / 100
        tally += v_small * (v_small + u) * (u + 7)
    print("PIN_SURF", tally, "ok-before-pin", ok)
    GA.check("the surface V (V + U) = 1/2 lies in U V < 1/2, has dU/dV < 0, and separates V -> 0 from U V = 1", ok)
    return ok


def zz(a, b, unit):
    return GA.add(GA.sc(F(a)), GA.scal(F(b), unit))


def conj(x):
    a = scalar(x)
    return GA.sub(GA.sc(2 * a), x)


def mixed(tau, rho, n1, n2):
    """b_1 = tau a_1 + rho a_2, b_2 = -conj(rho) a_1 + conj(tau) a_2; returns omega(b_k^* b_l)."""
    rows = [[tau, rho], [GA.neg(conj(rho)), conj(tau)]]
    occ = [n1, n2]
    return [[GA.add(*[GA.scal(occ[j], m(conj(rows[k][j]), rows[l][j])) for j in range(2)]) for l in range(2)]
            for k in range(2)]


def check_two_channel_occupancies_and_the_three_conditions_that_exclude_each_other():
    premise(SCOPE_ID)
    premise(QF_ID)
    ok = True
    tally = F(0)
    for unit in (UNIT_R, UNIT_4):
        ok = ok and GA.eq(m(unit, unit), GA.sc(-1))
        tau = GA.scal(F(3, 5), zz(F(3, 5), F(4, 5), unit))
        rho = GA.scal(F(4, 5), zz(F(5, 13), F(-12, 13), unit))
        gam = scalar(m(conj(tau), tau))
        ok = ok and gam == F(9, 25) and scalar(m(conj(rho), rho)) == 1 - gam
        ok = ok and GA.eq(m(conj(tau), tau), GA.sc(gam))
        nf = F(1, 5)
        for n_h, n_i in ((nf, F(0)), (nf, nf), (nf / (1 - gam), F(0)), (F(1, 3), F(2, 7))):
            out = mixed(tau, rho, n_h, n_i)
            ok = ok and GA.eq(out[0][0], GA.sc(gam * n_h + (1 - gam) * n_i))
            ok = ok and GA.eq(out[1][1], GA.sc((1 - gam) * n_h + gam * n_i))
            # the cross term is tau conj... times (n_i - n_h): zero exactly in equilibrium
            ok = ok and (GA.is_zero(out[0][1]) == (n_h == n_i))
            tally += scalar(out[0][0]) + 2 * scalar(out[1][1])
        # outgoing condition with no ingoing quanta: flux Gamma n_F, infalling occupancy (1 - Gamma) n_F
        out = mixed(tau, rho, nf, F(0))
        ok = ok and scalar(out[0][0]) == gam * nf == F(9, 125) and scalar(out[1][1]) == F(16, 125) != nf
        # infalling condition with no ingoing quanta: flux Gamma n_F/(1 - Gamma)
        out = mixed(tau, rho, nf / (1 - gam), F(0))
        ok = ok and scalar(out[1][1]) == nf and scalar(out[0][0]) == F(9, 80)
        ok = ok and scalar(out[0][0]) - gam * nf == gam * gam * nf / (1 - gam) == F(81, 2000)
    # each two of (F) n_+ = n_F, (B) n_i = 0, (Phi) n_inf = Gamma n_F exclude the third, for Gamma n_F != 0
    for gam, nf in ((F(9, 25), F(1, 5)), (F(3, 4), F(1, 3)), (F(1, 2), F(1, 4)), (F(1, 10), F(2, 5))):
        # (F) and (B)
        n_h = nf / (1 - gam)
        ok = ok and gam * n_h != gam * nf
        # (B) and (Phi)
        ok = ok and (1 - gam) * nf != nf
        # (F) and (Phi): solve (1-g) n_h + g n_i = nf, g n_h + (1-g) n_i = g nf
        det = (1 - gam) ** 2 - gam ** 2
        if det != 0:
            n_i = ((1 - gam) * gam * nf - gam * nf) / det
            ok = ok and n_i == -gam * gam * nf / (1 - 2 * gam) and n_i != 0
            tally += n_i
        else:
            # Gamma = 1/2: the two equations read (n_h + n_i)/2 = nf and = nf/2
            ok = ok and nf != nf / 2
        # where n_F > 1 - Gamma the infalling condition with no ingoing quanta needs an occupancy above one
        ok = ok and ((n_h > 1) == (nf > 1 - gam))
    ok = ok and F(1, 3) / (1 - F(3, 4)) == F(4, 3)
    print("PIN_MIX", tally, "ok-before-pin", ok)
    GA.check("occupancies Gamma n_h + (1 - Gamma) n_i and (1 - Gamma) n_h + Gamma n_i for both units; infalling "
             "condition, no ingoing quanta and the flux Gamma n_F exclude each other in pairs", ok)
    return ok


def check_two_horizons_future_occupancies_from_null_vacua_on_both_past_horizons():
    premise(SCOPE_ID)
    premise(RE_ID)
    premise(ALL_ID)
    ok = True
    tally = F(0)
    tau = GA.scal(F(3, 5), zz(F(3, 5), F(4, 5), UNIT_R))
    rho = GA.scal(F(4, 5), zz(F(5, 13), F(-12, 13), UNIT_R))
    gam = F(9, 25)
    for nb, nc in ((F(1, 4), F(2, 5)), (F(1, 100), F(49, 100)), (F(1, 3), F(1, 3))):
        out = mixed(tau, rho, nb, nc)
        to_c, to_b = scalar(out[0][0]), scalar(out[1][1])
        ok = ok and to_c == nc - gam * (nc - nb) and to_b == nb + gam * (nc - nb)
        ok = ok and to_c + to_b == nb + nc
        ok = ok and ((to_b == nb and to_c == nc) == (gam * (nc - nb) == 0))
        tally += to_c + 3 * to_b
    ok = ok and scalar(mixed(tau, rho, F(1, 4), F(2, 5))[1][1]) == F(38, 125)
    ok = ok and scalar(mixed(tau, rho, F(1, 4), F(2, 5))[0][0]) == F(173, 500)
    # read backwards: the future pair (n_b, n_c) uncorrelated gives the past pair mixed with the same Gamma
    back = mixed(conj(tau), GA.neg(rho), F(1, 4), F(2, 5))
    ok = ok and scalar(back[0][0]) == gam * F(1, 4) + (1 - gam) * F(2, 5)
    print("PIN_TWO", tally, "ok-before-pin", ok)
    GA.check("two horizons: n_b + Gamma (n_c - n_b) and n_c - Gamma (n_c - n_b); all four conditions hold only "
             "when Gamma (n_c - n_b) = 0", ok)
    return ok


def check_projection_compression_forces_a_zero_cross_block():
    premise(QF_ID)
    premise(ALL_ID)
    ok = True
    tally = F(0)
    for p in (F(0), F(1)):
        for d in (F(1, 2), F(1, 5), F(0), F(1)):
            for eps in (F(1, 10), F(-1, 3), F(0)):
                det_s = p * d - eps * eps
                det_c = (1 - p) * (1 - d) - eps * eps
                is_state = det_s >= 0 and det_c >= 0 and 0 <= d <= 1
                ok = ok and (is_state == (eps == 0))
                tally += det_s + 2 * det_c + eps * d
    # control: a compression that is not a projection admits a cross entry
    p, d, eps = F(1, 2), F(1, 2), F(1, 10)
    ok = ok and p * d - eps * eps > 0 and (1 - p) * (1 - d) - eps * eps > 0
    ok = ok and p * d - eps * eps == F(6, 25) == (1 - p) * (1 - d) - eps * eps
    print("PIN_BLOCK", tally, "ok-before-pin", ok)
    GA.check("a symbol between 0 and 1 whose compression to one summand is a projection has zero cross block", ok)
    return ok
