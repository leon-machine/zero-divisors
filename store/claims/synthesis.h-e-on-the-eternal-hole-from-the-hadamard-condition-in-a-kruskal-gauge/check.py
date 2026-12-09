"""(H_E) on the eternal hole from the Hadamard condition, in a Kruskal gauge on one flat chart: exact checks.

Cl(1,3), e_t = gamma_0 with Q(e_t) = 1.  Labels t, rho, and the angles; e_rho the radial unit vector at fixed angles
(sampled as (3 e_1 + 4 e_2)/5), e_th, e_ph the angular unit vectors.  Kruskal coordinates T = t, X = rho_0 ln(rho/rho_0),
U = T - X, V = T + X, and r > 0 with G(r) = (r/2M - 1) e^{r/2M} = X^2 - T^2, F = (32 M^3 / r) e^{-r/2M}, kappa = 1/(4M).
The field: hb^{-1}(a) = sqrt F (a.e_t) e_t - sqrt F (rho_0/rho) (a.e_rho) e_rho + (r/rho) a_perp.

(i)   the exterior metric identity F kappa^2 G(r) = 1 - 2M/r and G'(r) = r e^{r/2M}/(4M^2), with e^{r/2M} carried as a
      formal positive number E (dE/dr = E/2M): it cancels;
(ii)  the derived metric of hb is F (dT^2 - dX^2) - r^2 dOmega^2, hb is invertible, at sample points;
(iii) the Killing flow (T, X) -> boost of rapidity kappa t, angles fixed, preserves X^2 - T^2, and the displaced field is
      the rotation gauge change of hb by the radial boost U_t of rapidity kappa t: hb^{-1}(f_t a; f_t x) =
      U_t hb^{-1}(a; x) U_t~, whatever the label radius rho' at the image point; U_t U_s = U_{t+s};
(iv)  on U = 0 the physical tangent of V is k = (1/2) sqrt F_H (e_t + e_rho), F_H = 16 M^2 / e; U_t~ k U_t = e^{-kappa t} k;
      U_t~ acts on the range of Lambda_k as e^{kappa t/2}: the class generator field goes to e^{kappa t/2} psi(e^{kappa t} V);
(v)   the dilations F -> e^{-kappa t/2} F(e^{-kappa t} .) are unitary on step profiles and move every compactly supported
      profile into a neighbourhood of the edge; the null vacuum kernel is invariant under them.
Exact arithmetic only (Fractions); e^{kappa t/2} = s rational.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SQ = GA.sig(1, 3)
GCOV_ID = "synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit"
ETERNAL_ID = "synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge"
HS_ID = "synthesis.hadamard-scaling-limit-premise"
GTG_ID = "synthesis.imported-gtg-dictionary"
NULLVAC_ID = "synthesis.null-vacuum-on-a-horizon-generator"
DIMOCK_ID = "synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field"
COLLAPSE_ID = "synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets"
QF_ID = "hawking.imported-quasi-free-states-car-algebra"
MICRO_ID = "synthesis.imported-microlocal-hadamard-condition"
RESTRICT_ID = ("synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-"
               "thin-layer-limits-under-the-generator-car")

G = [GA.gen(i) for i in range(4)]
# pinned exact fingerprints of the sampled computations (sums of computed values), so that a changed sample is noticed
FP_METRIC = F(-21588501931, 3528000)
FP_FLOW = F(610984, 945)
FP_HORIZON = F(-4289087, 14400)
FP_DIL = F(2580245, 5096)
ONE = GA.sc(1)


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def scalar(x):
    return x.get((), F(0))


def vec(c):
    return GA.add(*[GA.scal(F(ci), G[i]) for i, ci in enumerate(c)])


def vdot(a, b):
    return scalar(GA.scal(F(1, 2), GA.add(m(a, b), m(b, a))))


def sandwich(R, a):
    return m(R, a, GA.reverse(R))


ET = G[0]
ER = vec((0, F(3, 5), F(4, 5), 0))
ETH = vec((0, F(-4, 5), F(3, 5), 0))
EPH = G[3]


def hinv(a, rootF, r, rho, rho0):
    """The Kruskal field's physical vector over the label displacement a."""
    at, ar = vdot(a, ET), -vdot(a, ER)
    perp = GA.sub(GA.sub(a, GA.scal(at, ET)), GA.scal(ar, ER))
    return GA.add(GA.add(GA.scal(rootF * at, ET), GA.scal(rootF * rho0 / rho * ar, ER)), GA.scal(r / rho, perp))


def hfwd(a, rootF, r, rho, rho0):
    """hb itself: the inverse map."""
    at, ar = vdot(a, ET), -vdot(a, ER)
    perp = GA.sub(GA.sub(a, GA.scal(at, ET)), GA.scal(ar, ER))
    return GA.add(GA.add(GA.scal(at / rootF, ET), GA.scal(ar * rho / (rootF * rho0), ER)), GA.scal(rho / r, perp))


def boost_rotor(s):
    """Radial boost with half-rapidity e^{eta/2} = s, taking e_t + e_rho to s^2 (e_t + e_rho)."""
    ch, sh = (s + 1 / s) / 2, (s - 1 / s) / 2
    for sg in (1, -1):
        R = GA.add(GA.sc(ch), GA.scal(sg * sh, m(ER, ET)))
        if GA.eq(sandwich(R, GA.add(ET, ER)), GA.scal(s * s, GA.add(ET, ER))):
            return R
    return None


def check_kruskal_metric_identity_and_monotone_radius():
    premise(GTG_ID)
    ok = True
    for M in (F(1), F(3, 2)):
        kappa = 1 / (4 * M)
        for r in (F(1, 3), M, 2 * M + F(1, 7), 3 * M, 10 * M):
            for E in (F(2), F(19, 7), F(1000)):          # E stands for e^{r/2M}; the identity must not depend on it
                Fk = 32 * M ** 3 / (r * E)
                Gr = (r / (2 * M) - 1) * E
                ok = ok and Fk * kappa ** 2 * Gr == 1 - 2 * M / r
                # dG/dr with dE/dr = E/2M
                dG = E / (2 * M) + (r / (2 * M) - 1) * E / (2 * M)
                ok = ok and dG == r * E / (4 * M * M) and dG > 0
        # on the horizon r = 2M: G = 0 (so U V = 0), F = 16 M^2 / e with E = e
        for E in (F(271, 100), F(2718, 1000)):
            ok = ok and (2 * M / (2 * M) - 1) * E == 0 and 32 * M ** 3 / (2 * M * E) == 16 * M * M / E
    GA.check("Kruskal: F kappa^2 G(r) = 1 - 2M/r, G increasing, horizon at r = 2M", ok)
    return ok


def check_kruskal_field_has_the_kruskal_metric_and_is_invertible():
    premise(GTG_ID)
    premise(DIMOCK_ID)
    ok = True
    fp = F(0)
    samples = ((F(3), F(5, 2), F(7, 3), F(2)), (F(1, 2), F(2), F(1, 5), F(4)), (F(9, 4), F(1), F(30), F(4)))
    for (rootF, r, rho, rho0) in samples:
        for c in ((1, 0, 0, 0), (2, -1, 3, 5), (F(1, 2), 4, -2, 1), (0, 0, 0, 1)):
            a = vec(c)
            at, ar = vdot(a, ET), -vdot(a, ER)
            ath, aph = -vdot(a, ETH), -vdot(a, EPH)
            dX = rho0 / rho * ar                         # dX = (rho_0/rho) drho
            pa = hinv(a, rootF, r, rho, rho0)
            fp += vdot(pa, pa) + vdot(pa, vec((1, 2, 3, 4)))
            # Q(hb^{-1}(dx)) = F (dT^2 - dX^2) - r^2 (|dx_perp| / rho)^2
            ok = ok and vdot(pa, pa) == rootF ** 2 * (at * at - dX * dX) - (r / rho) ** 2 * (ath * ath + aph * aph)
            ok = ok and GA.eq(hfwd(pa, rootF, r, rho, rho0), a) and GA.eq(hinv(hfwd(a, rootF, r, rho, rho0), rootF, r, rho, rho0), a)
    ok = ok and fp == FP_METRIC
    GA.check("Kruskal field: derived metric F (dT^2 - dX^2) - r^2 dOmega^2, hb invertible", ok)
    return ok


def check_killing_flow_is_a_displacement_and_a_radial_boost_gauge_change():
    premise(GTG_ID)
    premise(GCOV_ID)
    ok = True
    fp = F(0)
    rho0 = F(4)
    for s in (F(2), F(3, 2)):
        e2 = s * s                                        # e^{kappa t}
        ch2, sh2 = (e2 + 1 / e2) / 2, (e2 - 1 / e2) / 2
        Ut = boost_rotor(s)
        ok = ok and Ut is not None and GA.eq(m(Ut, GA.reverse(Ut)), ONE)
        for (T, X) in ((F(1, 3), F(1, 2)), (F(-2, 5), F(1, 7)), (F(0), F(0))):
            T2, X2 = T * ch2 + X * sh2, X * ch2 + T * sh2
            ok = ok and X2 * X2 - T2 * T2 == X * X - T * T  # r and F are unchanged
            for (rootF, r) in ((F(3), F(5, 2)), (F(7, 5), F(2))):
                for rho in (F(3), F(9, 2)):
                    for rho2 in (F(5), F(11, 3)):         # the label radius at the image point: it cancels
                        for c in ((1, 0, 0, 0), (2, -1, 3, 5), (0, 1, 0, 0), (0, 0, 1, -2)):
                            a = vec(c)
                            at, ar = vdot(a, ET), -vdot(a, ER)
                            perp = GA.sub(GA.sub(a, GA.scal(at, ET)), GA.scal(ar, ER))
                            # the differential of f_t: (dt, drho) -> Kruskal components -> boost -> back at the image
                            dT, dX = at, rho0 / rho * ar
                            dT2, dX2 = dT * ch2 + dX * sh2, dX * ch2 + dT * sh2
                            fa = GA.add(GA.add(GA.scal(dT2, ET), GA.scal(rho2 / rho0 * dX2, ER)), GA.scal(rho2 / rho, perp))
                            lhs = hinv(fa, rootF, r, rho2, rho0)
                            rhs = sandwich(Ut, hinv(a, rootF, r, rho, rho0))
                            ok = ok and GA.eq(lhs, rhs)
                            fp += vdot(lhs, vec((1, 3, -2, 5))) + T2 - X2
    ok = ok and fp == FP_FLOW
    # group law of the rotors
    ok = ok and GA.eq(m(boost_rotor(F(2)), boost_rotor(F(3))), boost_rotor(F(6)))
    GA.check("Killing flow: displacement f_t equals the radial-boost rotation gauge change; U_t U_s = U_{t+s}", ok)
    return ok


def proj(t, k):
    return GA.scal(F(1) / (2 * vdot(t, k)), m(t, k))


def even(seed):
    blades = [(), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1, 2, 3)]
    return {b: F((seed * (j + 2) * 7 + j * j + 3) % 11 - 5, 1 + (seed + j) % 3) for j, b in enumerate(blades)}


def check_killing_flow_acts_on_the_horizon_generator_field_as_the_boost():
    premise(GCOV_ID)
    premise(ETERNAL_ID)
    premise(GTG_ID)
    ok = True
    fp = F(0)
    for rootFH in (F(5, 2), F(3)):                       # sqrt(16 M^2 / e), any positive value
        k = GA.scal(rootFH / 2, GA.add(ET, ER))
        ok = ok and vdot(k, k) == 0 and vdot(k, ET) > 0
        # the generator T = X = V/2: its label tangent is (1/2)(e_t + (rho/rho_0) e_rho), physical tangent k at every V
        for (rho, rho0) in ((F(4), F(4)), (F(13, 2), F(4))):
            lab = GA.add(GA.scal(F(1, 2), ET), GA.scal(rho / (2 * rho0), ER))
            ok = ok and GA.eq(hinv(lab, rootFH, F(2), rho, rho0), k)
        Lk = proj(ET, k)
        for s in (F(2), F(3), F(5, 4)):
            Ut = boost_rotor(s)
            kt = sandwich(GA.reverse(Ut), k)
            ok = ok and GA.eq(kt, GA.scal(1 / (s * s), k))           # U_t~ k U_t = e^{-kappa t} k
            ok = ok and GA.eq(m(GA.reverse(Ut), Lk), m(Lk, GA.reverse(Ut)))
            for seed in (1, 2, 5):
                X = m(Lk, even(seed))
                ok = ok and GA.eq(m(GA.reverse(Ut), X), GA.scal(s, X))  # acts as e^{kappa t/2} on the fibre
                # the flux norm (k.e_0)|Lambda X|^2 at the same k is multiplied by s^2 = e^{kappa t}: with V -> e^{kappa t} V
                # the map psi(V) -> s psi(s^2 V) is the weight-1/2 dilation
                Y = m(GA.reverse(Ut), X)
                fp += scalar(m(Y, Y)) + Y.get((0, 1), F(0)) + scalar(m(kt, ET))
                ok = ok and scalar(m(m(ET, GA.reverse(Y), ET), Y)) == s * s * scalar(m(m(ET, GA.reverse(X), ET), X))
            # a rotation about k (in the screen plane) acts on the fibre as a phase in span{1, I_4}, not as the identity
            th = GA.add(GA.sc(F(3, 5)), GA.scal(F(4, 5), m(ETH, EPH)))
            X = m(Lk, even(3))
            I4 = m(G[0], G[1], G[2], G[3])
            ok = ok and GA.eq(m(ET, ER, ETH, EPH), I4)
            ok = ok and GA.eq(m(th, X), GA.add(GA.scal(F(3, 5), X), GA.scal(F(4, 5), m(I4, X))))
    ok = ok and fp == FP_HORIZON
    GA.check("on U = 0: U_t~ k U_t = e^{-kappa t} k and U_t~ = e^{kappa t/2} on the fibre: the Killing flow is beta_t", ok)
    return ok


def check_dilations_are_unitary_move_profiles_into_the_edge_and_fix_the_null_vacuum():
    premise("synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share")  # the unit of the generator field values and the one null vacuum
    premise(NULLVAC_ID)
    premise(HS_ID)
    premise(ETERNAL_ID)
    premise(RESTRICT_ID)
    premise(MICRO_ID)
    premise(QF_ID)
    premise(COLLAPSE_ID)      # the same weight-1/2 dilations carry the collapse theorem's scaled modes
    ok = True
    # step profiles: list of (a, b, value) on disjoint intervals; dilation D_s F(V) = s^{-1} F(V / s^2)
    fp = F(0)
    profs = [[(F(-3), F(-1), F(2)), (F(1, 2), F(4), F(-1, 3))], [(F(-1), F(5), F(1, 7))], [(F(2), F(9), F(3))]]

    def ip(P1, P2):
        tot = F(0)
        for (a1, b1, c1) in P1:
            for (a2, b2, c2) in P2:
                lo, hi = max(a1, a2), min(b1, b2)
                if hi > lo:
                    tot += c1 * c2 * (hi - lo)
        return tot

    def dil(P, s):
        return [(a * s * s, b * s * s, c / s) for (a, b, c) in P]

    for s in (F(1, 2), F(1, 3), F(2)):
        for P1 in profs:
            for P2 in profs:
                ok = ok and ip(dil(P1, s), dil(P2, s)) == ip(P1, P2)
                fp += ip(P1, P2) + sum(a + b + c for (a, b, c) in dil(P1, s))
    ok = ok and ip(profs[0], profs[1]) == F(2) * 0 + F(-1, 3) * F(1, 7) * F(7, 2) + F(2) * F(1, 7) * 0
    # every compactly supported profile is moved into (-delta, delta) by finitely many steps of s = 1/2
    delta = F(1, 100)
    for P in profs:
        Q, n = P, 0
        while max(max(abs(a), abs(b)) for (a, b, _) in Q) >= delta:
            Q, n = dil(Q, F(1, 2)), n + 1
        ok = ok and n <= 6 and ip(Q, Q) == ip(P, P)
        fp += n
    # the null vacuum kernel (I_4/2pi)(u - v)^{-1}, off the diagonal, is invariant: s^2 W0(s^2 u, s^2 v) = W0(u, v)
    for s in (F(2), F(3, 5)):
        for (u, v) in ((F(1), F(-2)), (F(1, 3), F(5)), (F(-7), F(-1, 2))):
            ok = ok and s * s / (s * s * u - s * s * v) == 1 / (u - v)
            fp += 1 / (u - v)
    ok = ok and fp == FP_DIL
    GA.check("dilations: unitary on profiles, move compact supports into the edge, fix the null vacuum", ok)
    return ok


if __name__ == "__main__":
    check_kruskal_metric_identity_and_monotone_radius()
    check_kruskal_field_has_the_kruskal_metric_and_is_invertible()
    check_killing_flow_is_a_displacement_and_a_radial_boost_gauge_change()
    check_killing_flow_acts_on_the_horizon_generator_field_as_the_boost()
    check_dilations_are_unitary_move_profiles_into_the_edge_and_fix_the_null_vacuum()
    print("failures:", GA.FAILURES)
