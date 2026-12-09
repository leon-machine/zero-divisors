"""Rotation-gauge residue at a charged centre and its relations with the Maxwell stress: exact checks.

Cl(1,3), signature (+,-,-,-), physical frame gamma_0 (the unit Killing direction), gamma_1 (the unit radial
direction, the normal n of the wall), gamma_2, gamma_3. The static gauge of the field of the stored result:
labels (t_S, r, theta, phi), hb^{-1}(e_t) = sqrt(f) gamma_0, hb^{-1}(e_r) = gamma_1 / sqrt(f),
hb^{-1}(e_theta) = r gamma_2, hb^{-1}(e_phi) = r sin(theta) gamma_3, f = N / r^2,
N = Q2 - 2 M r + r^2 - (L/3) r^4 (Q2 the stored parameter q, L the cosmological constant); the rotation-gauge
field is the torsion-free one (lib/gtg.py, exact jets at rational points where sqrt(f) is rational).
Computed, all exactly:
(1) the static field has the cometric diag(-f, 1/f, -1, -1) on (dr, dt_S, mu_1, mu_2) of the stored null-gauge
    field hb(a) = a + H (a . k) k, and is torsion free;
(2) Einstein's equation with the Maxwell stress as source: calG(a) + L a = (Q2 / r^4) sigma a sigma with
    sigma = gamma_1 gamma_0, which is -8 pi T(a) for T(a) = -(1/2) F a F, F = E sigma, 4 pi E^2 = Q2 / r^4;
    and F = sigma / r^2 has vanishing covariant divergence and curl;
(3) Omega(hb(gamma_0)) = H_t gamma_1 gamma_0, Omega(hb(gamma_1)) = 0, Omega(hb(gamma_2)) = H_th gamma_1 gamma_2,
    Omega(hb(gamma_3)) = H_th gamma_1 gamma_3 + (cot(theta) / r) gamma_2 gamma_3, with
    H_t = (-Q2 + M r - (L/3) r^4) / (r^2 sqrt N) and H_th = sqrt(N) / r^2;
(4) with s the radial proper distance (s = int r dr / sqrt N), as power series in r:
    s H_t = -1/2 - (M / 3 Q2) r + O(r^2), s H_th = 1/2 - (M / 6 Q2) r + O(r^2), s / r = r / (2 sqrt Q2) + O(r^2);
    the residue B_w = n^{-1} (p_t gamma_0 + p_2 gamma_2 + p_3 gamma_3) at (-1/2, 1/2, 1/2) has square -1/4;
(5) power-law fields with a spacelike normal, hb^{-1}(e_s) = gamma_1, hb^{-1}(e_i) = s^{p_i} gamma_i:
    Omega(hb(gamma_i)) = (p_i / s) gamma_1 gamma_i, calR(gamma_1 gamma_i) = -p_i (p_i - 1) / s^2 gamma_1 gamma_i,
    calR(gamma_i gamma_j) = -(p_i p_j / s^2) gamma_i gamma_j, calR(gamma_1) = -(S2 - S1) / s^2 gamma_1,
    calR(gamma_i) = -p_i (S1 - 1) / s^2 gamma_i, scalar -(S2 + S1^2 - 2 S1) / s^2;
(6) the Maxwell relations pin the exponents: on a grid of 4913 exponent triples the Einstein equation with a
    normal-aligned Maxwell stress of positive energy density holds at exactly one, (-1/2, 1/2, 1/2), with
    8 pi rho s^2 = 1/4; there the field with F = sigma / (2 s) (4 pi E^2 = 1 / (4 s^2) in the units of (2))
    solves Einstein's and Maxwell's equations exactly; vacuum solutions on the grid satisfy S1 = S2 = 1;
(7) no residue from the other alignments: a tangentially aligned Maxwell stress at a spacelike normal, and an
    aligned one at a timelike normal (the Kasner fields of the stored bounce result), solve the equalities
    only with 8 pi rho s^2 = -1/4, so with positive energy density there is no solution on the grid.
"""
from fractions import Fraction as F

import GA
import gtg
from gtg import Jet, Field
from tp_premise import premise

S13 = gtg.S13
GAM = [GA.gen(i) for i in range(4)]
SIGMA = GA.mul(GAM[1], GAM[0], S13)                     # gamma_1 gamma_0, the radial plane
N_INV = GA.neg(GAM[1])                                  # n^{-1} for the normal n = gamma_1 (n^2 = -1)

ORDER = "synthesis.order-of-the-central-wall-in-the-killing-profile-charge-makes-it-second-order"
MAXWELL = "synthesis.imported-maxwell-stress-spacetime-algebra"
EINSTEIN = "singularity.imported-equivalence-einstein-equations"

# (r0, w, L, Q): radius, w = sqrt(f(r0)), cosmological constant, Q with Q2 = Q^2; M is then fixed
SAMPLES = [(F(1, 2), F(3), F(0), F(1)), (F(1, 3), F(5, 2), F(3, 7), F(2, 3)),
           (F(1, 5), F(7), F(-1, 2), F(3, 2)), (F(2), F(1, 3), F(1, 5), F(1, 2)),
           (F(1, 4), F(4), F(0), F(1))]
S0, C0 = F(3, 5), F(4, 5)                                # sin(theta), cos(theta)


def Npol(M, Q2, L, r):
    return Q2 - 2 * M * r + r * r - L * r ** 4 / 3


def charged_field(r0, w, L, Q, order=1):
    M = gtg.mass_for_root(r0, w, L, Q)
    return M, gtg.static_field(r0, S0, C0, gtg.f_static(M, L, Q), order)


def sandwich(a):
    return GA.mul(GA.mul(SIGMA, a, S13), SIGMA, S13)


def maxwell_stress(Fb, a):
    """T(a) = -(1/2) F a F."""
    return GA.scal(F(-1, 2), GA.mul(GA.mul(Fb, a, S13), Fb, S13))


def div_and_curl(fld, Fj):
    div, curl = {}, {}
    for a in range(4):
        A = [F(0)] * 4
        A[a] = F(1)
        DaF = fld.cov_phys(A, Fj)
        div = GA.add(div, gtg.inner_vb(gtg.er(a), DaF))
        curl = GA.add(curl, gtg.outer(gtg.er(a), DaF))
    return div, curl


def check_static_gauge_has_the_stored_cometric():
    premise(ORDER)
    ok = True
    K = GA.sub(GAM[0], GAM[1])
    for (r0, w, L, Q) in SAMPLES:
        M, fld = charged_field(r0, w, L, Q)
        Q2 = Q * Q
        f = Npol(M, Q2, L, r0) / (r0 * r0)
        ok = ok and f == w * w and fld.torsion_free()
        g = fld.metric()
        want = [f, -1 / f, -r0 * r0, -r0 * r0 * S0 * S0]
        ok = ok and all(g[m][n] == (want[m] if m == n else 0) for m in range(4) for n in range(4))
        # the stored null-gauge field: G(dt_S, dt_S) = 1/f, G(dr, dr) = -f, G(dt_S, dr) = 0
        H = (1 - f) / 2

        def hb(a):
            return GA.add(a, GA.scal(H * GA.dot(a, K, S13), K))
        dr = GA.neg(GAM[1])
        dts = GA.add(GAM[0], GA.scal(-(2 * H) / f, dr))
        ok = ok and GA.dot(hb(dts), hb(dts), S13) == 1 / f == 1 / g[0][0]
        ok = ok and GA.dot(hb(dr), hb(dr), S13) == -f == 1 / g[1][1]
        ok = ok and GA.dot(hb(dts), hb(dr), S13) == 0
    return GA.check("static gauge: torsion free, cometric diag(-f, 1/f, -1, -1) of the stored field", ok)


def check_maxwell_stress_is_the_source_of_the_charged_field():
    premise(MAXWELL)
    premise(EINSTEIN)
    ok = True
    # the stored pattern of the aligned stress, for the unit field sigma: T = (1/2) diag(1, -1, 1, 1)
    pat = [F(1, 2), F(-1, 2), F(1, 2), F(1, 2)]
    for a in range(4):
        Ta = maxwell_stress(SIGMA, GAM[a])
        ok = ok and GA.eq(Ta, GA.scal(pat[a] * S13[a], GAM[a]))
        ok = ok and GA.eq(sandwich(GAM[a]), GA.scal(-2, Ta))
    # a dyonic field (E + I B) sigma has the stress (E^2 + B^2) times that of sigma
    I4 = GA.mul(GA.mul(GAM[0], GAM[1], S13), GA.mul(GAM[2], GAM[3], S13), S13)
    dyon = GA.add(GA.scal(F(3, 5), SIGMA), GA.scal(F(4, 5), GA.mul(I4, SIGMA, S13)))
    for a in range(4):
        ok = ok and GA.eq(maxwell_stress(dyon, GAM[a]), maxwell_stress(SIGMA, GAM[a]))
        ok = ok and not GA.eq(maxwell_stress(GA.scal(2, SIGMA), GAM[a]), maxwell_stress(SIGMA, GAM[a]))
    trace = sum((GA.dot(gtg.er(a), maxwell_stress(SIGMA, GAM[a]), S13) for a in range(4)), F(0))
    ok = ok and trace == 0
    for (r0, w, L, Q) in SAMPLES:
        M, fld = charged_field(r0, w, L, Q)
        Q2 = Q * Q
        Rc = fld.curvature()
        for a in range(4):
            lhs = gtg.einstein_residual(Rc, GAM[a], L)
            ok = ok and GA.eq(lhs, GA.scal(Q2 / r0 ** 4, sandwich(GAM[a])))
        ok = ok and gtg.ricci_scalar(Rc) == 4 * L
        r = Jet.var(1, r0, 4, 2)
        div, curl = div_and_curl(fld, {(0, 1): -(1 / (r * r))})
        ok = ok and GA.is_zero(div) and GA.is_zero(curl)
        # a field falling as 1/r^3 is not a solution: the check is not vacuous
        div3, _ = div_and_curl(fld, {(0, 1): -(1 / (r * r * r))})
        ok = ok and not GA.is_zero(div3)
    return GA.check("calG(a) + L a = (Q2/r^4) sigma a sigma = -8 pi T(a); Maxwell's equations for sigma/r^2", ok)


def check_rotation_gauge_field_in_the_killing_frame():
    premise(ORDER)
    ok = True
    for (r0, w, L, Q) in SAMPLES:
        M, fld = charged_field(r0, w, L, Q)
        Q2 = Q * Q
        sqN = w * r0                                     # sqrt N = r sqrt f
        ok = ok and sqN * sqN == Npol(M, Q2, L, r0)
        Ht = (-Q2 + M * r0 - L * r0 ** 4 / 3) / (r0 * r0 * sqN)
        Hth = sqN / (r0 * r0)
        ok = ok and GA.eq(fld.omega(0), GA.scal(Ht, SIGMA))
        ok = ok and GA.is_zero(fld.omega(1))
        ok = ok and GA.eq(fld.omega(2), GA.scal(Hth, GA.mul(GAM[1], GAM[2], S13)))
        ok = ok and GA.eq(fld.omega(3), GA.add(GA.scal(Hth, GA.mul(GAM[1], GAM[3], S13)),
                                               GA.scal((C0 / S0) / r0, GA.mul(GAM[2], GAM[3], S13))))
        # the common form Omega(hb(gamma_i)) = -H_i n^{-1} gamma_i
        ok = ok and GA.eq(fld.omega(0), GA.scal(-Ht, GA.mul(N_INV, GAM[0], S13)))
        ok = ok and GA.eq(fld.omega(2), GA.scal(-Hth, GA.mul(N_INV, GAM[2], S13)))
    return GA.check("Omega on the Killing-adapted frame: H_t, H_theta and the sphere term", ok)


ORD = 5


def normalised_rates(M, c, L):
    """Power series in r of s H_t, s H_theta and s / r^2 at Q2 = c^2 (s the radial proper distance)."""
    Q2 = c * c
    Ns = ([Q2, -2 * M, F(1), F(0), -L / 3] + [F(0)] * ORD)[:ORD + 1]
    unit = [x / Q2 for x in Ns]
    inv_sqrt = [x / c for x in GA.ps_pow_rat(unit, F(-1, 2), ORD)]
    sqrt = [x * c for x in GA.ps_pow_rat(unit, F(1, 2), ORD)]
    ok = GA.ps_mul(GA.ps_mul(inv_sqrt, inv_sqrt, ORD), Ns, ORD) == [F(1)] + [F(0)] * ORD
    s_r2 = [inv_sqrt[k] / (k + 2) for k in range(ORD + 1)]          # s = int_0^r r' N^{-1/2} dr'
    num = ([-Q2, 2 * M, F(0), F(0), -L / 3] + [F(0)] * ORD)[:ORD + 1]
    sHt = GA.ps_mul(GA.ps_mul(s_r2, num, ORD), inv_sqrt, ORD)
    sHth = GA.ps_mul(s_r2, sqrt, ORD)
    return ok, sHt, sHth, s_r2


def check_weighted_limit_and_the_square_of_the_residue():
    premise(ORDER)
    ok = True
    for (M, c, L) in [(F(1), F(1, 2), F(0)), (F(5, 4), F(3, 2), F(3, 7)), (F(-2, 3), F(1), F(-1, 2)),
                      (F(0), F(1), F(0)), (F(0), F(2, 3), F(3))]:
        good, sHt, sHth, s_r2 = normalised_rates(M, c, L)
        Q2 = c * c
        ok = ok and good
        ok = ok and sHt[0] == F(-1, 2) and sHth[0] == F(1, 2)
        ok = ok and sHt[1] == -M / (3 * Q2) and sHth[1] == -M / (6 * Q2)
        ok = ok and s_r2[0] == 1 / (2 * c) and s_r2[1] == M / (3 * c * Q2)
        if M == 0:
            ok = ok and sHt[1] == 0 and sHt[2] != 0
    p = [F(-1, 2), F(1, 2), F(1, 2)]
    ok = ok and sum(p) == F(1, 2) and sum(x * x for x in p) == F(3, 4)
    v = GA.add(GA.scal(p[0], GAM[0]), GA.scal(p[1], GAM[2]), GA.scal(p[2], GAM[3]))
    Bw = GA.mul(N_INV, v, S13)
    ok = ok and GA.eq(GA.mul(Bw, Bw, S13), GA.sc(F(-1, 4)))
    # the neutral centre's residue, with the timelike normal gamma_0, is a unit boost
    pk = [F(-1, 3), F(2, 3), F(2, 3)]
    vk = GA.add(*[GA.scal(pk[i], GAM[i + 1]) for i in range(3)])
    Bk = GA.mul(GAM[0], vk, S13)
    ok = ok and GA.eq(GA.mul(Bk, Bk, S13), GA.sc(F(1)))
    return GA.check("s Omega -> -p_i n^{-1} gamma_i with p = (-1/2, 1/2, 1/2); corrections; B_w^2 = -1/4", ok)


def power_law_spacelike(p, base=2):
    """Labels (t, s, x2, x3), hb^{-1}(e_s) = gamma_1, hb^{-1}(e_i) = s^{p_i} gamma_i at s0 = base^D."""
    D = 1
    for x in p:
        den = F(x).denominator
        a, b = D, den
        while b:
            a, b = b, a % b
        D = D * den // a
    s0 = F(base) ** D
    s = Jet.var(1, s0, 4, 3)
    TH = [[F(0)] * 4 for _ in range(4)]
    TH[0][0], TH[1][1], TH[2][2], TH[3][3] = s.pw(p[0]), Jet.const(1, 4), s.pw(p[1]), s.pw(p[2])
    return s0, s, Field(TH)


def ricci_coefficients(p, eps):
    """(normal, tangential...) coefficients of s^2 calR on the frame; eps = n^2 (-1 spacelike, +1 timelike)."""
    S1, S2 = sum(p), sum(x * x for x in p)
    return eps * (S2 - S1), [eps * x * (S1 - 1) for x in p]


def check_curvature_of_power_law_fields_with_a_spacelike_normal():
    premise(EINSTEIN)
    ok = True
    idx = [0, 2, 3]
    for p in [(F(-1, 2), F(1, 2), F(1, 2)), (F(-1, 3), F(2, 3), F(2, 3)), (F(1, 2), F(1, 3), F(-1, 2)),
              (F(1), F(0), F(0)), (F(2), F(1), F(-1)), (F(3, 2), F(-1, 2), F(1))]:
        s0, _, fld = power_law_spacelike(p)
        ok = ok and fld.torsion_free() and GA.is_zero(fld.omega(1))
        Rc = fld.curvature()
        for j, i in enumerate(idx):
            plane = GA.mul(GAM[1], GAM[i], S13)
            ok = ok and GA.eq(fld.omega(i), GA.scal(p[j] / s0, plane))
            key = (min(1, i), max(1, i))
            sign = 1 if i > 1 else -1
            ok = ok and GA.eq(GA.scal(sign, Rc[key]), GA.scal(-p[j] * (p[j] - 1) / s0 ** 2, plane))
        for (ja, a), (jb, b) in [((0, 0), (1, 2)), ((0, 0), (2, 3)), ((1, 2), (2, 3))]:
            ok = ok and GA.eq(Rc[(a, b)], GA.scal(-p[ja] * p[jb] / s0 ** 2, GA.mul(GAM[a], GAM[b], S13)))
        rn, rt = ricci_coefficients(p, -1)
        S1, S2 = sum(p), sum(x * x for x in p)
        ok = ok and GA.eq(gtg.ricci(Rc, GAM[1]), GA.scal(rn / s0 ** 2, GAM[1]))
        for j, i in enumerate(idx):
            ok = ok and GA.eq(gtg.ricci(Rc, GAM[i]), GA.scal(rt[j] / s0 ** 2, GAM[i]))
        ok = ok and gtg.ricci_scalar(Rc) == -(S2 + S1 * S1 - 2 * S1) / s0 ** 2
    return GA.check("power-law fields, spacelike normal: Omega, curvature planes, Ricci map and scalar", ok)


GRID = [F(k, 8) for k in range(-8, 9)]


def grid_solutions(eps, plane):
    """Exponent triples on the grid at which s^2 calR(a) = kappa sigma a sigma with kappa > 0, the Maxwell plane
    being spanned by the normal and tangential axis 0 (plane = 'normal') or by tangential axes 0 and 1 for a
    spacelike normal, that is the normal and axis 2 for its dual (plane = 'tangential'). Returns (solutions with
    kappa > 0, solutions of the equalities with kappa < 0)."""
    pos, neg = [], []
    for a in GRID:
        for b in GRID:
            for c in GRID:
                p = (a, b, c)
                rn, rt = ricci_coefficients(p, eps)
                if plane == "normal":            # sigma a sigma = -a on (n, axis 0), +a on axes 1, 2
                    kappa = -rn
                    good = rt[0] == -kappa and rt[1] == kappa and rt[2] == kappa
                else:                            # sigma a sigma = -a on axes 0, 1 and +a on (n, axis 2)
                    kappa = rn
                    good = rt[0] == -kappa and rt[1] == -kappa and rt[2] == kappa
                if good and kappa > 0:
                    pos.append((p, kappa))
                if good and kappa < 0:
                    neg.append((p, kappa))
    return pos, neg


def check_maxwell_relations_pin_the_exponents():
    premise(MAXWELL)
    premise(EINSTEIN)
    ok = len(GRID) ** 3 == 4913
    pos, neg = grid_solutions(-1, "normal")
    half = F(1, 2)
    ok = ok and pos == [((-half, half, half), F(1, 4))] and neg == []
    # the solution as a gravitational field with its Maxwell field
    p = (-half, half, half)
    s0, s, fld = power_law_spacelike(p)
    ok = ok and s0 == 4
    Rc = fld.curvature()
    for a in range(4):
        ok = ok and GA.eq(gtg.einstein(Rc, GAM[a]), GA.scal(F(1, 4) / s0 ** 2, sandwich(GAM[a])))
    ok = ok and gtg.ricci_scalar(Rc) == 0
    div, curl = div_and_curl(fld, {(0, 1): -(1 / (2 * s))})
    ok = ok and GA.is_zero(div) and GA.is_zero(curl)
    div2, _ = div_and_curl(fld, {(0, 1): -(1 / (s * s))})
    ok = ok and not GA.is_zero(div2)
    # vacuum on the grid: the Kasner relations or the trivial field; the trace-free relation
    vac = 0
    for a in GRID:
        for b in GRID:
            for c in GRID:
                q = (a, b, c)
                rn, rt = ricci_coefficients(q, -1)
                S1, S2 = sum(q), sum(x * x for x in q)
                if rn == 0 and all(x == 0 for x in rt):
                    vac += 1
                    ok = ok and ((S1 == 1 and S2 == 1) or q == (0, 0, 0))
    ok = ok and vac == 4          # (0,0,0) and the three permutations of (1,0,0)
    S1, S2 = sum(p), sum(x * x for x in p)
    ok = ok and S2 + S1 * S1 == 2 * S1 and S1 == F(1, 2) and S2 == F(3, 4)
    return GA.check("normal-aligned Maxwell stress: exactly (-1/2, 1/2, 1/2) with 8 pi rho s^2 = 1/4", ok)


def check_other_alignments_and_the_timelike_normal_give_no_residue():
    premise(MAXWELL)
    ok = True
    half = F(1, 2)
    pos, neg = grid_solutions(-1, "tangential")
    ok = ok and pos == [] and neg == [((half, half, -half), F(-1, 4))]
    pos, neg = grid_solutions(1, "normal")
    ok = ok and pos == [] and neg == [((-half, half, half), F(-1, 4))]
    # the timelike-normal Ricci coefficients against Kasner fields computed from the gauge field
    for p in [(F(-1, 2), F(1, 2), F(1, 2)), (F(-1, 3), F(2, 3), F(2, 3)), (F(1), F(1, 2), F(-1, 2))]:
        tau, fld = gtg.kasner_field(p, 2)
        Rc = fld.curvature()
        rn, rt = ricci_coefficients(p, 1)
        ok = ok and GA.eq(gtg.ricci(Rc, GAM[0]), GA.scal(rn / tau ** 2, GAM[0]))
        for i in range(3):
            ok = ok and GA.eq(gtg.ricci(Rc, GAM[i + 1]), GA.scal(rt[i] / tau ** 2, GAM[i + 1]))
    # at the timelike normal the candidate has the wrong sign of the source: calR(gamma_0) = +1/(4 tau^2) gamma_0
    tau, fld = gtg.kasner_field((-half, half, half), 2)
    Rc = fld.curvature()
    ok = ok and tau == 4 and GA.eq(gtg.ricci(Rc, GAM[0]), GA.scal(F(1, 4) / tau ** 2, GAM[0]))
    return GA.check("tangential alignment and timelike normal: equalities only at 8 pi rho s^2 = -1/4", ok)


if __name__ == "__main__":
    for fn in (check_static_gauge_has_the_stored_cometric,
               check_maxwell_stress_is_the_source_of_the_charged_field,
               check_rotation_gauge_field_in_the_killing_frame,
               check_weighted_limit_and_the_square_of_the_residue,
               check_curvature_of_power_law_fields_with_a_spacelike_normal,
               check_maxwell_relations_pin_the_exponents,
               check_other_alignments_and_the_timelike_normal_give_no_residue):
        print(fn.__name__, fn())
