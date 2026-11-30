"""The de Sitter rate of the coupled vacuum and the frozen point's norm: exact checks.

Units hbar = c = 1 and 8 pi G = 1/Mb^2 (Mb the reduced Planck mass), so that every number below is rational;
Nb := Mb/H is the reduced form of N = M_P/H (N^2 = 8 pi Nb^2). The matter data are those of the two stored models
A and B of the freedom result (g = 2/3, g' = 1/2, kappa = 1/5, level xi = 171808/9, frames (H, lambda) = (48, 32)
and (63, 49), m* = 2080), here with Mb = 1008 and with the added invariant W = w0 + w1 N + kappa N^2.

(i)   the lift of the frozen point: in Cl(3,5) (spacetime, the plane of n_inf and n_0, one rung plane) I + c is null
      on the family, and the invariants Q(c), N(c), m(c) of the family are computed from the product;
(ii)  the stored vacuum is a minimum along the family, and the potential there is not zero: V_D(m*) is positive,
      equals the closed form in the tree masses, and V* = V_D(m*) + W(N*);
(iii) the de Sitter field of rate H_dS^2 = H_I^2 + V*/(3 Mb^2), built with lib/gtg.py as a field on flat spacetime,
      solves the frame equation with the source T(a) = V* a, and the field of rate H_I^2 does not;
(iv)  the two numbers in the stored models, the supremum of Nb_dS over the norm at one action, the record bound;
(v)   with a free constant in W the two numbers are independent; at one action with kappa not zero equal rates
      hold at one norm only, and at kappa = 0 at every norm or none;
(vi)  the instanton action 8 pi^2 (Nb_I^2 - Nb_dS^2) and the clock density V* (H_dS^2 + H_I^2).
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise
import gtg

LOCUS_ID = "synthesis.rung-field-on-the-lift-locus"
DTERM_ID = "synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus"
LEVEL_ID = "synthesis.d-term-level-free-at-fixed-n"
FREE_ID = "synthesis.number-n-free-at-fixed-d-term-level-on-the-stored-relations"
FRAME_ID = "synthesis.imported-einstein-cartan-matter-coupling"
ENTROPY_ID = "synthesis.de-sitter-entropy-pi-n-squared"
CLOCK_ID = "synthesis.promoted-norm-weyl-clock-flat-weight"
PAIR_ID = "synthesis.promoted-norm-one-global-pair"
SIGN_ID = "dark-energy.vacuum-region-registration-condition"
MIN_ID = "synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point"

GC, GP, KAPPA = F(2, 3), F(1, 2), F(1, 5)
XI = F(171808, 9)
MB2 = F(1008 * 1008)                                   # reduced Planck mass squared: 8 pi G = 1/MB2
MODELS = {"A": (F(48), F(32)), "B": (F(63), F(49))}     # (H_I, lambda)

# Cl(3,5): generators 0..3 spacetime, 4 = e_+, 5 = e_-, 6 and 7 one rung plane
SQ8 = (1, -1, -1, -1, 1, -1, 1, -1)
NINF = add(gen(4), gen(5))
N0 = scal(F(1, 2), sub(gen(4), gen(5)))
VV = scal(F(1, 2), add(gen(6), gen(7)))                 # v: creates on the rung plane
WW = scal(F(1, 2), sub(gen(6), gen(7)))                 # w


def _sym(x, y):
    """the scalar x.y of two vectors of Cl(3,5)."""
    return GA.dot(x, y, SQ8)


def _family(H2, lam):
    """c_lambda = (H^2/lambda) v - lambda w, its conjugate (v <-> w) and K c (K v = v, K w = -w)."""
    al, be = H2 / lam, -lam
    c = add(scal(al, VV), scal(be, WW))
    cstar = add(scal(al, WW), scal(be, VV))
    kc = sub(scal(al, VV), scal(be, WW))
    return c, cstar, kc


def _frame(H, lam):
    H2 = H * H
    nstar = (H2 * H2 / (lam * lam) + lam * lam) / 2
    m = (H2 * H2 / (lam * lam) - lam * lam) / 2
    return H2, nstar, m


def _level(m, nstar, w1, kappa=KAPPA):
    """the level at which the frame is the stored vacuum, from the stored vacuum condition of clause (4):
    g^2 m/4 + g'^2 (m - xi)/4 + W'(N) m/N = 0 with W' = w1 + 2 kappa N."""
    return (m * (GC * GC + GP * GP + 8 * kappa) + 4 * w1 * m / nstar) / (GP * GP)


def _v_family(H2, xi, w0, w1, kappa=KAPPA):
    """V = V_D + W(N), W = w0 + w1 N + kappa N^2, along the lift family as a rational function of the frame
    lambda (N and m are rational functions of lambda)."""
    lam = GA.RF.var()
    c = GA.RF.const
    u2 = c(H2 * H2) / (lam * lam)
    nstar = (u2 + lam * lam) * c(F(1, 2))
    m = (u2 - lam * lam) * c(F(1, 2))
    vd = (c(GC * GC) * m * m + c(GP * GP) * (m - c(xi)) * (m - c(xi))) * c(F(1, 8))
    return vd + c(w0) + c(w1) * nstar + c(kappa) * nstar * nstar


def _vstar(H, lam, xi, w0, w1, kappa=KAPPA):
    H2, nstar, m = _frame(H, lam)
    vd = (GC * GC * m * m + GP * GP * (m - xi) * (m - xi)) / 8
    return vd, vd + w0 + w1 * nstar + kappa * nstar * nstar


def _rate(H, lam, xi, w0, w1):
    """H_dS^2 = H_I^2 + V*/(3 Mb^2)."""
    return H * H + _vstar(H, lam, xi, w0, w1)[1] / (3 * MB2)


# sample inputs and record brackets, kept at module level: they are inputs, not asserted values
ZERO, ONE = F(0), F(1)
M_STAR = F(2080)                                        # the stored vacuum moment map of both models
X0 = (F(1, 3), F(-1, 4), F(1, 5), F(1, 7))              # a point of flat spacetime with no symmetry
XI_SAMPLES = (F(7), F(171808, 9))
W0_SAMPLE = F(11)
NORM_SAMPLES = (F(1, 100 ** 2), F(1, 10 ** 60))         # norms Q(I) below one
OTHER_NORMS = (F(1), F(2303), F(2305), F(10 ** 6))      # norms other than 48^2
SQ4 = (1, 1, 1, 1)
IDX = range(4)
VOL4 = (0, 1, 2, 3)
# the record, GeV: v = 246.22 +- 0.01, M_W = 80.3692, M_Z = 91.1880, M_P in [1.220876, 1.220904] x 10^19
V_LO = F(24621, 100)
MW, MZ = F(803692, 10000), F(911880, 10000)
MP_LO, MP_HI = F(1220876, 10 ** 6) * 10 ** 19, F(1220904, 10 ** 6) * 10 ** 19
PI_LO, PI_HI = F(223, 71), F(22, 7)


def _vstar_norm(q, w0):
    """V* at the norm q = Q(I) for W = w0 + kappa N^2 at the stored level: m* = 2080 does not move."""
    vd = (GC * GC * M_STAR * M_STAR + GP * GP * (M_STAR - XI) * (M_STAR - XI)) / 8
    return vd + w0 + KAPPA * (M_STAR * M_STAR + q * q)


def check_frozen_point_lift_is_null_and_the_family_invariants_come_from_the_product():
    premise(LOCUS_ID)
    ok = True
    want = {"A": (F(3104), F(2080)), "B": (F(4481), F(2080))}
    for name, (H, lam) in MODELS.items():
        H2 = H * H
        frozen = add(NINF, scal(H2 / 2, N0))             # I = n_inf + (Lambda/6) n_0, Lambda = 3 H^2
        c, cstar, kc = _family(H2, lam)
        ok = ok and _sym(frozen, frozen) == H2           # Q(I) = Lambda/3 = H_I^2
        ok = ok and _sym(c, c) == -H2                    # the locus Q(c) = -H_I^2
        lift = add(frozen, c)
        ok = ok and GA.is_zero(mul(lift, lift, SQ8))     # I + c is null: the lift
        ok = ok and _sym(frozen, c) == 0
        nstar, m = _sym(cstar, c), _sym(cstar, kc)
        ok = ok and (nstar, m) == want[name]
        ok = ok and nstar * nstar - m * m == H2 * H2     # the boundary N^2 - m^2 = H^4
    ok = ok and _sym(VV, VV) == 0 and _sym(WW, WW) == 0 and 2 * _sym(VV, WW) == 1
    GA.check("(i) in Cl(3,5) the frozen point I = n_inf + (H^2/2) n_0 has Q(I) = H^2, the family point c has "
             "Q(c) = -H^2 and I + c is null; N(c) = 3104, 4481 and m(c) = 2080 in the two stored frames", ok)
    return ok


def check_vacuum_value_of_the_stored_potential_is_positive_and_is_a_closed_form_in_the_tree_masses():
    premise(DTERM_ID)
    premise(LEVEL_ID)
    premise(FREE_ID)
    ok = True
    # the stored branch W = kappa N^2 (w0 = w1 = 0): the two stored models
    want = {"A": F(4539629056, 405), "B": F(5385637201, 405)}
    for name, (H, lam) in MODELS.items():
        H2, nstar, m = _frame(H, lam)
        ok = ok and _level(m, nstar, ZERO) == XI
        V = _v_family(H2, XI, ZERO, ZERO)
        d1 = V.deriv()
        ok = ok and d1.eval(lam) == ZERO and d1.deriv().eval(lam) > ZERO and d1.eval(lam + ONE) != ZERO
        vd, vs = _vstar(H, lam, XI, ZERO, ZERO)
        ok = ok and vd == F(751841792, 81) and vs == want[name] and V.eval(lam) == vs
        ok = ok and _vstar_norm(H2, ZERO) == vs
    # pure D-term (kappa = 0): the closed form g^2 g'^2 xi^2 / (8 (g^2 + g'^2))
    for xi0 in XI_SAMPLES:
        m0 = GP * GP * xi0 / (GC * GC + GP * GP)
        vd0 = (GC * GC * m0 * m0 + GP * GP * (m0 - xi0) * (m0 - xi0)) / 8
        ok = ok and vd0 == GC * GC * GP * GP * xi0 * xi0 / (8 * (GC * GC + GP * GP)) and vd0 > ZERO
    # a general added invariant W = w0 + w1 N + kappa N^2 on the frame of A: the closed form in the tree masses
    H, lam = MODELS["A"]
    H2, nstar, m = _frame(H, lam)
    want_gen = {F(7, 3): (F(16687216, 873), F(7094363943368, 762129)),
                F(-5, 2): (F(16641976, 873), F(7052379085778, 762129)),
                F(0): (F(171808, 9), F(751841792, 81))}
    for w1, (xi_want, vd_want) in want_gen.items():
        xi1 = _level(m, nstar, w1)
        V = _v_family(H2, xi1, W0_SAMPLE, w1)
        ok = ok and xi1 == xi_want and V.deriv().eval(lam) == ZERO
        wprime = w1 + 2 * KAPPA * nstar
        mw2, mz2 = GC * GC * nstar / 2, (GC * GC + GP * GP) * nstar / 2
        mpm2 = mw2 + 2 * wprime                          # the stored charged mass, clause (4)
        vd = _vstar(H, lam, xi1, W0_SAMPLE, w1)[0]
        closed = m * m / (4 * nstar) * (mpm2 * mpm2 + mw2 * (mz2 - mw2)) / (mz2 - mw2)
        ok = ok and vd == closed == vd_want and vd - GC * GC * m * m / 8 == GP * GP * (m - xi1) * (m - xi1) / 8
    GA.check("(ii) the stored frames are minima along the family at the level 171808/9; V_D(m*) = 751841792/81 "
             "and V* = 4539629056/405, 5385637201/405; V_D(m*) = (m*^2/4N*)(m_pm^4 + M_W^2 (M_Z^2 - M_W^2))/"
             "(M_Z^2 - M_W^2) for three added invariants (7094363943368/762129, 7052379085778/762129, "
             "751841792/81), each above g^2 m*^2/8", ok)
    return ok


def _de_sitter(h2, x0):
    """the de Sitter field hb(a) = sigma a, sigma = 1 - h2 Q(x)/4, of rate squared h2, as a field on flat
    spacetime (the stored chart of the Clausius-route result, Lambda = 3 h2)."""
    def rows(X):
        qx = X[0] * X[0] - X[1] * X[1] - X[2] * X[2] - X[3] * X[3]
        inv = (1 - (h2 / 4) * qx).inv()
        return [[inv if a == mu else F(0) for a in range(4)] for mu in range(4)]
    return gtg.field_from_hbinv(rows, x0)


def _frame_equation_residual(fld, lam_b, source):
    """calG(a) + Lambda a + 8 pi G T(a) on the four frame vectors, with 8 pi G T(a) = source * a."""
    R = fld.curvature()
    out = []
    for a in range(4):
        out.append(gtg.m_add(gtg.einstein(R, gen(a)), scal(lam_b + source, gen(a))))
    return out


def check_de_sitter_field_of_the_shifted_rate_solves_the_frame_equation_with_the_vacuum_stress():
    premise(FRAME_ID)                                    # (F): the frame equation with matter
    premise(SIGN_ID)                                     # (F): the sign in which a stress rho_0 a adds to Lambda
    premise(MIN_ID)                                      # (Min): no curvature coupling at tree level
    premise(DTERM_ID)
    ok = True
    want = {"A": F(11128392766, 4822335), "B": F(700740946663, 176359680)}
    for name, (H, lam) in MODELS.items():
        vs = _vstar(H, lam, XI, ZERO, ZERO)[1]
        hd2 = _rate(H, lam, XI, ZERO, ZERO)
        ok = ok and hd2 == want[name]
        lam_b, source = 3 * H * H, vs / MB2              # Lambda = 3 Q(I); 8 pi G T(a) = (V*/Mb^2) a
        fld = _de_sitter(hd2, X0)
        ok = ok and fld.torsion_free()
        R = fld.curvature()
        ok = ok and all(R[p] == {p: hd2} for p in gtg.bivector_blades(len(IDX)))
        ok = ok and all(not any(r.values()) for r in _frame_equation_residual(fld, lam_b, source))
        # the field whose rate is the frozen point's norm solves it only without the vacuum stress
        bare = _de_sitter(H * H, X0)
        ok = ok and all(not any(r.values()) for r in _frame_equation_residual(bare, lam_b, ZERO))
        res = _frame_equation_residual(bare, lam_b, source)
        ok = ok and all(res[a] == {(a,): source} for a in IDX)
        ok = ok and 3 * hd2 - lam_b == source            # the display of clause (i)
    GA.check("(iii) the de Sitter field of rate^2 11128392766/4822335 (A), 700740946663/176359680 (B), built on "
             "flat spacetime, has curvature H_dS^2 B on all six planes and solves calG(a) + 3 H_I^2 a + "
             "(V*/Mb^2) a = 0; the field of rate H_I solves it only without the vacuum stress", ok)
    return ok


def check_two_numbers_in_the_stored_models_and_the_supremum_at_one_action():
    premise(FREE_ID)
    premise(ENTROPY_ID)
    ok = True
    want_i = {"A": F(441), "B": F(256)}
    want_d = {"A": F(2449900494720, 5564196383), "B": F(179192721899520, 700740946663)}
    for name, (H, lam) in MODELS.items():
        vs = _vstar(H, lam, XI, ZERO, ZERO)[1]
        hd2 = _rate(H, lam, XI, ZERO, ZERO)
        nbi2, nbd2 = MB2 / (H * H), MB2 / hd2
        ok = ok and nbi2 == want_i[name] and nbd2 == want_d[name] and nbd2 < nbi2
        ok = ok and ONE / nbd2 == ONE / nbi2 + vs / (3 * MB2 * MB2)  # the relation of clause (ii)
        # horizon of the solution: area 4 pi / H_dS^2, entropy A/4G = 8 pi^2 Mb^2/H_dS^2 = 8 pi^2 Nb_dS^2
        area_over_4pi = ONE / hd2
        ok = ok and area_over_4pi * MB2 == nbd2 and area_over_4pi * MB2 != nbi2
    # at this action (w0 = 0) the vacuum value tends to V_D(m*) + kappa m*^2 as the norm tends to zero
    v0 = _vstar_norm(ZERO, ZERO)
    sup = 3 * MB2 * MB2 / v0
    ok = ok and v0 == F(4109647360, 405) and sup == F(69997156992, 229333) and sup // ONE == 305220
    # the norm one: Nb_I^2 = 1016064 against Nb_dS^2 below the supremum
    nbd2_one = MB2 / (ONE + _vstar_norm(ONE, ZERO) / (3 * MB2))
    ok = ok and nbd2_one == F(1254349053296640, 5344165201) and MB2 == 1016064
    for q in NORM_SAMPLES:                               # smaller and smaller norms on the stored vacuum
        nbd2 = MB2 / (q + _vstar_norm(q, ZERO) / (3 * MB2))
        ok = ok and nbd2_one < nbd2 < sup < MB2 / q
    GA.check("(iv) Nb_I^2 = 441, 256 and Nb_dS^2 = 2449900494720/5564196383, 179192721899520/700740946663 in "
             "the stored models; the horizon area gives Nb_dS; at this action Nb_dS^2 < 69997156992/229333 "
             "for every norm (1254349053296640/5344165201 at the norm one), while Nb_I is unbounded", ok)
    return ok


def check_record_bound_for_a_nonnegative_added_invariant_and_a_positive_norm():
    premise(DTERM_ID)
    ok = True
    # the pure D-term value at vanishing norm, v^2 M_W^2 M_Z^2 / (8 (M_Z^2 - M_W^2)), with N* = v^2/2
    vd_lo = V_LO * V_LO * MW * MW * MZ * MZ / (8 * (MZ * MZ - MW * MW))
    ok = ok and vd_lo // ONE == 219274444 and vd_lo // 121 ** 4 == 1
    # the unconditional floor g^2 m*^2/8 at vanishing norm, v^2 M_W^2/8: 4.89 x 10^7 GeV^4, above (83 GeV)^4
    floor0 = V_LO * V_LO * MW * MW / 8
    ok = ok and floor0 // ONE == 48944137 and floor0 * 1000 // 83 ** 4 == 1031   # 1.031 x 83^4, below 84^4
    # the side condition of clause (iii): (4 pi G/3) M_W^2 M_Z^2 < M_Z^2 - M_W^2, with G = M_P^-2
    margin = (3 * MP_LO * MP_LO * (MZ * MZ - MW * MW)) / (4 * PI_HI * MW * MW * MZ * MZ)
    ok = ok and margin // 10 ** 29 == 12291
    # N_dS^2 < 3 (M_Z^2 - M_W^2) M_P^4 / (pi v^2 M_W^2 M_Z^2) = 3 M_P^4 / (8 pi vd_lo)
    n2_max = 3 * MP_HI ** 4 / (8 * PI_LO * vd_lo)
    ok = ok and n2_max == 3 * (MZ * MZ - MW * MW) * MP_HI ** 4 / (PI_LO * V_LO * V_LO * MW * MW * MZ * MZ)
    ok = ok and n2_max // 10 ** 62 == 120982
    ok = ok and n2_max // (347825 * 10 ** 28) ** 2 == 1      # N_dS < 3.48 x 10^33 with the line above
    ok = ok and ((10 ** 61) ** 2 // n2_max) // 10 ** 50 == 82656    # the record's N^2 exceeds the bound 8 x 10^54 times
    GA.check("(iii) record bound: v^2 M_W^2 M_Z^2/(8 (M_Z^2 - M_W^2)) is 2.19 x 10^8 GeV^4, above (121 GeV)^4 "
             "(the floor when m_pm >= M_W; without that condition the floor is v^2 M_W^2/8, 4.89 x 10^7 GeV^4, "
             "between (83 GeV)^4 and (84 GeV)^4), so with m_pm >= M_W, a nonnegative added invariant at the "
             "vacuum and a positive norm N_dS < 3.48 x 10^33", ok)
    return ok


def check_free_constant_makes_the_two_numbers_independent_and_equal_rates_hold_at_one_norm():
    premise(FREE_ID)
    premise(PAIR_ID)
    ok = True
    # (a) one de Sitter rate, two norms: the constant w0 chosen in each frame so that H_dS^2 = 4096
    target = F(4096)
    want_w0 = {"A": F(2207716196864, 405), "B": F(151398118319, 405)}
    want_i = {"A": F(441), "B": F(256)}
    for name, (H, lam) in MODELS.items():
        vs = _vstar(H, lam, XI, ZERO, ZERO)[1]
        w0 = 3 * MB2 * (target - H * H) - vs
        ok = ok and w0 == want_w0[name]
        ok = ok and _rate(H, lam, XI, w0, ZERO) == target and MB2 / target == F(3969, 16)
        ok = ok and MB2 / (H * H) == want_i[name]
        V = _v_family(H * H, XI, w0, ZERO)
        ok = ok and V.deriv().eval(lam) == ZERO          # the constant does not move the vacuum
    # (b) one norm, two de Sitter rates: frame A with w0 = 0 has the rate of clause (iv), not 4096
    ha, la = MODELS["A"]
    hb, lb = MODELS["B"]
    ok = ok and target - _rate(ha, la, XI, ZERO, ZERO) == F(8623891394, 4822335)
    # (c) one action, tuned so that the rates agree in A: they do not agree in B
    w0a = -_vstar(ha, la, XI, ZERO, ZERO)[1]
    ok = ok and w0a == F(-4539629056, 405)
    ok = ok and _rate(ha, la, XI, w0a, ZERO) == ha * ha == 2304
    vs_b = _vstar(hb, lb, XI, w0a, ZERO)[1]
    ok = ok and vs_b == KAPPA * (hb ** 4 - ha ** 4) == 2088909
    rate_b = _rate(hb, lb, XI, w0a, ZERO)
    ok = ok and rate_b == F(149387197, 37632) and rate_b - 3969 == F(2088909, 3048192)
    # at fixed constants V*(Q) = kappa (Q^2 - 48^4): zero for positive Q only at Q = 48^2
    ok = ok and _vstar_norm(ha * ha, w0a) == ZERO
    for q in OTHER_NORMS:
        vq = _vstar_norm(q, w0a)
        ok = ok and vq == KAPPA * (q * q - ha ** 4) and vq != ZERO
    # kappa = 0 (pure D-term and a constant): the two stored frames are vacua at one level, 52000/9, with one
    # vacuum value, 54080000/81, so one constant makes the rates agree at both norms, and any other at neither
    w0d = F(-54080000, 81)
    for name, (H, lam) in MODELS.items():
        H2, nstar, m = _frame(H, lam)
        ok = ok and _level(m, nstar, ZERO, ZERO) == F(52000, 9)
        V = _v_family(H2, F(52000, 9), w0d, ZERO, ZERO)
        ok = ok and V.deriv().eval(lam) == ZERO and V.eval(lam) == ZERO
        vd, vs = _vstar(H, lam, F(52000, 9), w0d, ZERO, ZERO)
        ok = ok and vd == -w0d and vs == ZERO
        ok = ok and _vstar(H, lam, F(52000, 9), w0d + ONE, ZERO, ZERO)[1] == ONE
    GA.check("(v) with w0 = 2207716196864/405 (A) and 151398118319/405 (B) both frames have H_dS^2 = 4096, "
             "Nb_dS^2 = 3969/16, with Nb_I^2 = 441 and 256; with w0 = -4539629056/405 the rates agree in A "
             "and differ in B by V* = kappa (63^4 - 48^4) = 2088909; at that action V*(Q) = kappa (Q^2 - 48^4); "
             "at kappa = 0 both frames are vacua at the level 52000/9 with V_D = 54080000/81 and one constant "
             "makes V* vanish at both norms", ok)
    return ok


def _euler(h):
    """Euler density K - 4 Ric^2 + R^2 of the de Sitter field calR(B) = h B, from the curvature operator;
    K is four times the trace over the six planes of B -> calR(calR(B))."""
    R = gtg.op_const(h)
    planes = gtg.bivector_blades(4)
    K = 4 * sum((R(R({p: F(1)})).get(p, F(0)) for p in planes), F(0))
    ric2 = sum((gtg.vdot(gtg.ricci(R, gtg.er(a)), gtg.ricci(R, gen(a))) for a in range(4)), F(0))
    s = gtg.ricci_scalar(R)
    return K - 4 * ric2 + s * s


def check_instanton_action_and_clock_density_with_a_vacuum_value():
    premise(CLOCK_ID)
    premise(FRAME_ID)
    premise(SIGN_ID)
    premise(MIN_ID)
    ok = True
    # epsilon_abcd (e^a ^ e^b) ^ (e^c ^ e^d) = 24 vol, from the product in Cl(4,0)
    count = ZERO
    for a in IDX:
        for b in IDX:
            for c in IDX:
                for d in IDX:
                    if len({a, b, c, d}) < len(IDX):
                        continue
                    x = mul(mul(mul(gen(a), gen(b), SQ4), gen(c), SQ4), gen(d), SQ4)
                    eps = x.get(VOL4, ZERO)               # the sign of the permutation
                    count += eps * eps
    ok = ok and count == 24
    # Euler density of the de Sitter field of rate^2 h: 24 h^2
    ok = ok and _euler(F(5)) == 600 and _euler(F(2, 3)) == F(32, 3)
    want_i = {"A": F(3910110183, 5564196383), "B": F(196960446208, 700740946663)}
    want_dens = {"A": F(100957049388110119936, 1953045675), "B": F(1077675633887962029169, 10203667200)}
    for name, (H, lam) in MODELS.items():
        hb2 = H * H
        vs = _vstar(H, lam, XI, ZERO, ZERO)[1]
        hd2 = _rate(H, lam, XI, ZERO, ZERO)
        k = MB2 / 8                                       # k = 1/(64 pi G)
        # Euclidean action on the four-sphere of radius 1/H_dS, in units of 8 pi^2 (volume (8 pi^2/3) H_dS^-4):
        grav = k * (ONE / hb2) * count * (hd2 - hb2) ** 2 / (3 * hd2 * hd2)   # k l^2 eps(F, F), F = (H_dS^2 - H_I^2) e^e
        eh = -(MB2 / 2) * (12 * hd2 - 6 * hb2) / (3 * hd2 * hd2)              # -(1/16 pi G) int (R - 2 Lambda)
        gb = MB2 / hb2                                                        # the Euler term at chi = 2
        ok = ok and grav == eh + gb
        matter = vs / (3 * hd2 * hd2)
        total = grav + matter
        ok = ok and total == MB2 / hb2 - MB2 / hd2 == want_i[name]
        # the stored clock density k (E - 24 u^-2), u = 1/H_I^2, on the vacuum field: V* (H_dS^2 + H_I^2)
        dens = k * (_euler(hd2) - 24 * hb2 * hb2)
        ok = ok and dens == vs * (hd2 + hb2) == want_dens[name]
        ok = ok and k * (_euler(hb2) - 24 * hb2 * hb2) == ZERO                # it stands still when V* = 0
    GA.check("(vi) on the four-sphere of radius 1/H_dS the frozen-point action with the vacuum value is "
             "8 pi^2 (Nb_I^2 - Nb_dS^2): 3910110183/5564196383 (A), 196960446208/700740946663 (B) in that unit; "
             "the stored clock density on the vacuum field is V* (H_dS^2 + H_I^2), zero only if V* = 0", ok)
    return ok
