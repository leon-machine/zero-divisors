"""Dirac modes near the horizon of a collapse hole, carried between ingoing sheets: exact checks.

Cl(1,3), gamma_0^2 = +1, gamma_k^2 = -1; reciprocal frame gamma^0 = gamma_0, gamma^1 = -gamma_1;
s = gamma^0 gamma^1, I sigma_3 = gamma_2 gamma_1; X^dagger = gamma_0 X~ gamma_0, |X|^2 = <X^dagger X>_0.
Null labels u = t - r_*, v = t + r_* of the static gauge, d_t + d_r* = 2 d_v, d_t - d_r* = 2 d_u.

(i)    the stored channel pair in null labels: d_v Phi_+ = (1/2) g_0 Phi_- g_0 (lw - mf Is3),
       d_u Phi_- = -(1/2) g_0 Phi_+ g_0 (lw + mf Is3); it is the stored channel equation, each coupling
       multiplies the norm by w = (1/2) sqrt(lw^2 + mf^2), and d_v <A_+^dagger Phi_+> + d_u <A_-^dagger Phi_-> = 0;
       the sphere and mass terms of the uncoupled (four-dimensional) equation drop out of the same law;
(ii)   the canonical projector e_0 k / (2 k.e_0) of an ingoing radial null direction is (1 + s)/2, the flux of the
       Dirac current through an ingoing sheet is the norm of the outgoing mover, and the radial boost between
       the static and a freely falling frame acts on the mover by a positive number;
(iii)  the leak integrals are rational: w_1' = (lam^2/r^2 + m^2)/4, w_2' = w_1/f, both zero at r = 2M, and
       L_0 = 4 w_2 = lam^2 (rho_0 - 1) + 2 M^2 m^2 (rho_0^2 - 1);
(iv)   the constants of the estimate, the Cauchy-Schwarz step, and the composition of the dilations;
(v)    an exactly unitary lattice instance of the mechanism (not the field): the leak through the outgoing side is
       at most the sum of the squared couplings, is not zero, and does not grow without bound in the number of rows.
Exact arithmetic only (Fractions).
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SQ = GA.sig(1, 3)
SCOPE_ID = "synthesis.scope-of-the-collapse-route-to-r-orientation-rigid-transport-and-coupled-channels"
CHANNEL_ID = "synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional"
RESTRICT_ID = ("synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-"
               "thin-layer-limits-under-the-generator-car")
COLLAPSE_ID = "synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole"
QF_ID = "hawking.imported-quasi-free-states-car-algebra"


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def scalar(x):
    return x.get((), F(0))


G0, G1, G2, G3 = GA.gen(0), GA.gen(1), GA.gen(2), GA.gen(3)
GU0, GU1, GU2, GU3 = G0, GA.neg(G1), GA.neg(G2), GA.neg(G3)             # reciprocal frame
S01 = m(GU0, GU1)                                       # s = gamma^0 gamma^1
IS3 = m(G2, G1)                                         # I sigma_3
EVEN = [b for b in GA.all_blades(4) if len(b) % 2 == 0]


def dag(x):
    return m(G0, GA.reverse(x), G0)


def pair(x, y):
    """<x^dagger y>_0."""
    return scalar(m(dag(x), y))


def nsq(x):
    return pair(x, x)


def proj(sign, x):
    return GA.scal(F(1, 2), GA.add(x, GA.scal(F(sign), m(S01, x))))


def even(seed):
    """A sample even multivector with eight nonzero rational coefficients."""
    return {b: F(((seed + 3) * (k + 2) * (k + 5)) % 11 - 5 or 2, (seed + k) % 3 + 1) for k, b in enumerate(EVEN)}


def num(x, y):
    """x + y I sigma_3."""
    return GA.add(GA.sc(F(x)), GA.scal(F(y), IS3))


def d_v_plus(phm, lw, mf):
    """d_v Phi_+ of the pair."""
    return GA.scal(F(1, 2), m(G0, phm, G0, num(lw, -mf)))


def d_u_minus(php, lw, mf):
    """d_u Phi_- of the pair."""
    return GA.scal(F(-1, 2), m(G0, php, G0, num(lw, mf)))


COUPLINGS = ((F(2, 3), F(5)), (F(-1), F(1, 2)), (F(3), F(0)), (F(0), F(-2, 7)), (F(-5, 2), F(-1, 3)))


def check_channel_pair_in_null_labels_preserves_norms_and_conserves_the_two_fluxes():
    premise(SCOPE_ID)
    premise(CHANNEL_ID)
    ok = GA.eq(m(S01, S01), GA.sc(1)) and GA.eq(dag(S01), S01) and GA.eq(m(IS3, IS3), GA.sc(-1))
    ok = ok and GA.commutes(IS3, G0, SQ) and GA.eq(m(G0, S01, G0), GA.neg(S01))
    GA.check("s^2 = 1, s^dagger = s, (I sigma_3)^2 = -1, gamma_0 commutes with I sigma_3 and reverses s", ok)
    # the norm is the sum of the squares of the eight coefficients, and the two eigenspaces are orthogonal
    pos = True
    for seed in range(1, 6):
        x, y = even(seed), even(seed + 7)
        pos = pos and nsq(x) == sum(c * c for c in x.values()) and len(x) == 8
        pos = pos and pair(proj(1, x), proj(-1, y)) == 0
        pos = pos and nsq(x) == nsq(proj(1, x)) + nsq(proj(-1, x))
        pos = pos and nsq(m(G0, x, G0)) == nsq(x) and nsq(m(x, num(3, -4))) == 25 * nsq(x)
    GA.check("|X|^2 is the sum of the eight squared coefficients; the s-eigenspaces are orthogonal; "
             "X -> gamma_0 X gamma_0 is isometric and right multiplication by 3 - 4 I sigma_3 multiplies |X|^2 by 25",
             pos)
    eqn, norms, cons, ctrl = True, True, True, True
    for seed, (lw, mf) in enumerate(COUPLINGS, start=1):
        phi, alt = even(seed), even(seed + 4)
        php, phm = proj(1, phi), proj(-1, phi)
        ap, am = proj(1, alt), proj(-1, alt)
        X, Y = d_v_plus(phm, lw, mf), d_u_minus(php, lw, mf)
        XA, YA = d_v_plus(am, lw, mf), d_u_minus(ap, lw, mf)
        # the displayed pair of the stored scope result, with d_t + d_r* = 2 d_v and d_t - d_r* = 2 d_u
        eqn = eqn and GA.eq(m(GU0, GA.scal(F(2), X), IS3), m(phm, G0, num(mf, lw)))
        eqn = eqn and GA.eq(m(GU0, GA.scal(F(2), Y), IS3), GA.neg(m(php, G0, num(-mf, lw))))
        # the stored channel equation (A Phi + lw s Phi gamma_0) I sigma_3 = mf Phi gamma_0, A Phi = gamma^0 (2X + 2Y)
        lhs = m(GA.add(m(GU0, GA.scal(F(2), GA.add(X, Y))), GA.scal(lw, m(S01, phi, G0))), IS3)
        eqn = eqn and GA.eq(lhs, GA.scal(mf, m(phi, G0)))
        eqn = eqn and GA.eq(proj(1, X), X) and GA.eq(proj(-1, Y), Y)
        qsq = (lw * lw + mf * mf) / 4
        norms = norms and nsq(X) == qsq * nsq(phm) and nsq(Y) == qsq * nsq(php) and nsq(phm) != 0
        # conservation, quadratic and polarised
        cons = cons and pair(php, X) + pair(phm, Y) == 0
        cons = cons and pair(XA, php) + pair(ap, X) + pair(YA, phm) + pair(am, Y) == 0
        # control: the opposite sign in the second equation does not conserve (when the pairing is not zero)
        bad = pair(php, X) - pair(phm, Y)
        ctrl = ctrl and (bad != 0 or pair(php, X) == 0)
    GA.check("the pair in null labels is the stored pair and the stored channel equation; "
             "d_v Phi_+ stays in the + space and d_u Phi_- in the - space", eqn)
    GA.check("|d_v Phi_+|^2 = w^2 |Phi_-|^2 and |d_u Phi_-|^2 = w^2 |Phi_+|^2 with w^2 = (lw^2 + mf^2)/4", norms)
    GA.check("d_v <A_+^dagger Phi_+> + d_u <A_-^dagger Phi_-> = 0 on the pair, for one and for two solutions", cons)
    GA.check("control: with the sign of the second equation reversed the two fluxes are not conserved", ctrl)
    # the uncoupled equation: <A^dagger gamma_0 gamma^2 B> is symmetric (sphere term is a divergence),
    # and the mass term <A^dagger gamma_0 B gamma_0 I sigma_3> is antisymmetric
    sph = True
    for seed in range(1, 5):
        a, b = even(seed), even(seed + 9)
        sph = sph and scalar(m(dag(a), G0, GU2, b)) == scalar(m(dag(b), G0, GU2, a))
        sph = sph and scalar(m(dag(a), G0, b, G0, IS3)) == -scalar(m(dag(b), G0, a, G0, IS3))
        sph = sph and scalar(m(dag(a), G0, GU3, b)) == scalar(m(dag(b), G0, GU3, a))
        sph = sph and scalar(m(dag(a), G0, GU2, b)) != 0 and scalar(m(dag(a), G0, GU3, b)) != 0
        # <A^dagger gamma_0 gamma^0 (X_+ + Y_-)> = <A_+^dagger X_+> + <A_-^dagger Y_->
        xp, ym = proj(1, b), proj(-1, even(seed + 2))
        sph = sph and scalar(m(dag(a), G0, GU0, GA.add(xp, ym))) == pair(proj(1, a), xp) + pair(proj(-1, a), ym)
    GA.check("<A^dagger g_0 g^2 B> and <A^dagger g_0 g^3 B> are symmetric in A, B and <A^dagger g_0 B g_0 Is3> antisymmetric: in the "
             "uncoupled equation the sphere term is a divergence on the sphere and the mass term cancels", sph)
    return ok and pos and eqn and norms and cons and ctrl and sph


def check_flux_through_an_ingoing_sheet_is_the_norm_of_the_outgoing_mover():
    premise(RESTRICT_ID)
    premise("synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit")  # the gauge step: the radial boost acts as the identity on flux-normalised profiles
    premise(CHANNEL_ID)
    ok = True
    for c in (F(1), F(2, 3), F(7)):
        k_in = GA.scal(c, GA.sub(G0, G1))               # ingoing radial null direction, future directed
        k_out = GA.scal(c, GA.add(G0, G1))
        lam_in = GA.scal(1 / (2 * c), m(G0, k_in))      # e_0 k / (2 k.e_0), k.e_0 = c
        lam_out = GA.scal(1 / (2 * c), m(G0, k_out))
        ok = ok and GA.eq(lam_in, GA.scal(F(1, 2), GA.add(GA.sc(1), S01)))
        ok = ok and GA.eq(lam_out, GA.scal(F(1, 2), GA.sub(GA.sc(1), S01)))
        ok = ok and GA.is_zero(m(k_in, k_in)) and scalar(m(k_in, G0)) == c
        for seed in range(1, 4):
            phi = even(seed)
            J = m(phi, G0, GA.reverse(phi))
            ok = ok and scalar(m(J, k_in)) == 2 * c * nsq(proj(1, phi))
            ok = ok and scalar(m(J, k_out)) == 2 * c * nsq(proj(-1, phi))
            ok = ok and nsq(proj(1, phi)) > 0
    GA.check("e_0 k/(2 k.e_0) = (1 + s)/2 for ingoing radial null k and (1 - s)/2 for outgoing; "
             "J.k = 2 (k.e_0) |Phi_+|^2 through an ingoing sheet and 2 (k.e_0) |Phi_-|^2 through an outgoing one", ok)
    # (gamma^0 + gamma^1) Phi = 2 gamma^0 Phi_+
    half = all(GA.eq(m(GA.add(GU0, GU1), even(sd)), GA.scal(F(2), m(GU0, proj(1, even(sd))))) for sd in (1, 2, 3))
    GA.check("(gamma^0 + gamma^1) Phi = 2 gamma^0 Phi_+", half)
    # the radial boost exp(eta sigma_r / 2), sigma_r = gamma_1 gamma_0 = s, at cosh = 5/4, sinh = 3/4
    boost = GA.add(GA.sc(F(5, 4)), GA.scal(F(3, 4), S01))
    inv = GA.add(GA.sc(F(5, 4)), GA.scal(F(-3, 4), S01))
    bo = GA.eq(m(boost, GA.reverse(boost)), GA.sc(1)) and GA.eq(m(boost, inv), GA.sc(1))
    bo = bo and GA.eq(m(boost, GA.sub(G0, G1), GA.reverse(boost)), GA.scal(F(1, 4), GA.sub(G0, G1)))
    for seed in (1, 2, 3):
        php, phm = proj(1, even(seed)), proj(-1, even(seed))
        bo = bo and GA.eq(m(boost, php), GA.scal(F(2), php)) and GA.eq(m(boost, phm), GA.scal(F(1, 2), phm))
    GA.check("the radial boost with cosh = 5/4, sinh = 3/4 is a rotor, rescales the ingoing null direction by 1/4, "
             "and multiplies the outgoing mover by 2 and the ingoing one by 1/2: positive numbers", bo)
    return ok and half and bo


def check_leak_integrals_are_rational_in_the_radius():
    premise(CHANNEL_ID)
    r = GA.RF.var()
    c = GA.RF.const
    ok = True
    for lam, mass, M in ((F(1), F(0), F(1)), (F(-2), F(1, 3), F(3, 2)), (F(3), F(2), F(1, 2))):
        f = (r - c(2 * M)) / r
        g1 = c(lam * lam / 4) * (c(1 / (2 * M)) - c(1) / r) + c(mass * mass / 4) * (r - c(2 * M))
        g2 = c(lam * lam / (8 * M)) * (r - c(2 * M)) + c(mass * mass / 8) * (r * r - c(4 * M * M))
        qsq_over_f = c(F(1, 4)) * (c(lam * lam) / (r * r) + c(mass * mass))      # q^2 dr_*/dr
        ok = ok and g1.deriv().eqrf(qsq_over_f) and g2.deriv().eqrf(g1 / f)
        ok = ok and g1.eval(2 * M) == 0 and g2.eval(2 * M) == 0
        for rho0 in (F(5, 4), F(2), F(101, 100)):
            Q = 4 * g2.eval(2 * M * rho0)
            ok = ok and Q == lam * lam * (rho0 - 1) + 2 * M * M * mass * mass * (rho0 * rho0 - 1)
        if mass == 0:
            ok = ok and (c(2) * g1).eqrf(c(lam * lam / (4 * M)) * f)
    GA.check("w_1' = (lam^2/r^2 + m^2)/4 = w^2/f, w_2' = w_1/f, w_1(2M) = w_2(2M) = 0, "
             "4 w_2(r_0) = lam^2 (rho_0 - 1) + 2 M^2 m^2 (rho_0^2 - 1); massless: 2 w_1 = lam^2 f/(4M)", ok)
    M, lam, mass, rho0 = F(3, 2), F(-2), F(1, 3), F(5, 4)
    Q = lam * lam * (rho0 - 1) + 2 * M * M * mass * mass * (rho0 * rho0 - 1)
    pin = Q == F(41, 32) and Q + Q * Q / 2 == F(4305, 2048)
    # massless channel lam = 1 at rho_0 = 101/100: Q = 1/100, C^2 = 201/20000
    pin = pin and F(1) * (F(101, 100) - 1) == F(1, 100) and F(1, 100) + F(1, 100) ** 2 / 2 == F(201, 20000)
    GA.check("pinned: M = 3/2, lam = -2, m = 1/3, rho_0 = 5/4 gives L_0 = 41/32 and L_0 + L_0^2/2 = 4305/2048; "
             "lam = 1, m = 0, rho_0 = 101/100 gives L_0 = 1/100 and L_0 + L_0^2/2 = 201/20000", pin)
    # control at lam = 1, m = 0, M = 1: q^2 = f/(4 r^2) is not the derivative of G1 in r
    ctrl = not (c(F(1, 4)) * (r - c(2)) / (r * r * r)).eqrf((c(F(1, 4)) * (c(F(1, 2)) - c(1) / r)).deriv())
    GA.check("control: w_1' is not w^2 itself (the measure dr_* = dr/f is used)", ctrl)
    return ok and pin and ctrl


def check_constants_of_the_estimate_and_the_dilations():
    premise(COLLAPSE_ID)
    premise(QF_ID)
    # Cauchy-Schwarz in the form used: (al A + be B)^2 + (al B - be A)^2 = (al^2 + be^2)(A^2 + B^2),
    # pinned at al = 3/7, be = 2, A = 5, B = 1/3
    al, be, A, B = F(3, 7), F(2), F(5), F(1, 3)
    lhs, gap, rhs = (al * A + be * B) ** 2, (al * B - be * A) ** 2, (al * al + be * be) * (A * A + B * B)
    cs = lhs == F(3481, 441) and gap == F(4761, 49) and rhs == F(46330, 441) and lhs + gap == rhs
    # with al^2 = L_0^2/2 and be^2 = L_0 the constant is C^2 = L_0 + L_0^2/2; at L_0 = 1/8: 17/128
    L0 = F(1, 8)
    cs = cs and L0 * L0 / 2 + L0 == F(17, 128)
    GA.check("(al A + be B)^2 = 3481/441, (al B - be A)^2 = 4761/49, (al^2 + be^2)(A^2 + B^2) = 46330/441 at "
             "al = 3/7, be = 2, A = 5, B = 1/3; with al^2 = L_0^2/2, be^2 = L_0: C^2 = L_0 + L_0^2/2 "
             "(17/128 at L_0 = 1/8)", cs)
    # the support of a profile scaled by eps: rho_0 - 1 <= eps U_0, so
    # L_0 <= lam^2 eps U_0 + 2 M^2 m^2 eps U_0 (2 + eps U_0): the value at rho_0 - 1 = eps U_0, pinned
    def leak(lam, mass, M, x):
        return lam * lam * x + 2 * M * M * mass * mass * ((1 + x) ** 2 - 1)

    sup = leak(F(2), F(1, 3), F(3, 2), F(1, 16) * F(1, 2)) == F(321, 2048)
    sup = sup and leak(F(-1), F(0), F(1), F(1, 100)) == F(1, 100)
    sup = sup and F(4) * F(1, 32) + 2 * F(9, 4) * F(1, 9) * F(1, 32) * (2 + F(1, 32)) == F(321, 2048)
    # monotone in the support: halving eps U_0 lowers the bound
    sup = sup and leak(F(2), F(1, 3), F(3, 2), F(1, 64)) == F(641, 8192) < F(321, 2048)
    GA.check("L_0 at rho_0 - 1 = eps U_0 is lam^2 eps U_0 + 2 M^2 m^2 eps U_0 (2 + eps U_0): 321/2048 at "
             "lam = 2, m = 1/3, M = 3/2, eps U_0 = 1/32; 641/8192 at eps U_0 = 1/64; 1/100 at lam = -1, m = 0, "
             "eps U_0 = 1/100", sup)
    # weight-1/2 dilations compose: D_{1/4} D_{1/9} = D_{1/36} on a polynomial profile, at rational points
    def prof(U):
        return 3 * U * U - 2 * U + F(1, 5)

    def dil(root_inv, g):
        """D_eps g with eps = 1/root_inv^2: (D_eps g)(U) = eps^(-1/2) g(U/eps)."""
        return lambda U: root_inv * g(U * root_inv * root_inv)

    pts = (F(-1, 7), F(-2, 3), F(-5))
    comp = [dil(2, dil(3, prof))(U) for U in pts] == [dil(6, prof)(U) for U in pts]
    comp = comp and [dil(6, prof)(U) for U in pts] == [F(132054, 245), F(53286, 5), F(2926806, 5)]
    # U-profile on N_{c+tau} against the outgoing label: U = -e^{kappa c - 1} e^{-kappa u}; with
    # a = e^{-kappa tau}, the outgoing worldline through U on N_c meets N_{c+tau} at U' = U/a: transport along
    # outgoing worldlines to N_c is D_a (the substitution U = a U' with weight a^(-1/2), at a = 1/4)
    tr = [dil(2, prof)(F(1, 4) * Up) for Up in (F(-1, 3), F(-4, 5))] == [F(12, 5), F(186, 25)]
    tr = tr and [2 * prof(Up) for Up in (F(-1, 3), F(-4, 5))] == [F(12, 5), F(186, 25)]
    GA.check("D_{1/4} D_{1/9} = D_{1/36} (values 132054/245, 53286/5, 2926806/5 at U = -1/7, -2/3, -5); transport "
             "from N_{c+tau} to N_c along outgoing worldlines is the weight-1/2 dilation by e^{-kappa tau} "
             "(values 12/5, 186/25 at a = 1/4)", comp and tr)
    return cs and sup and comp and tr


def lattice(ncol, nrow, shift):
    """An exactly unitary characteristic lattice. Columns i = 0..ncol-1 (the outgoing label, i = 0 the side
    u = u_F), rows k = 0..nrow-1 counted downwards from the top sheet. At the vertex (i, k) the two movers
    are rotated by the rational rotation with t = tan(theta/2) = 2^-(shift + i + k): couplings decay
    geometrically towards the horizon side (large i) and towards earlier sheets (large k).
    Returns (bottom values of a, leaked values of b, sum of squared sines)."""
    a = [F(1), F(-2, 3), F(1, 2), F(3, 4), F(-1, 5), F(2, 7)][:ncol]
    leaks, ssum = [], F(0)
    for k in range(nrow):
        b = F(0)                                    # nothing enters from the horizon side
        for i in range(ncol - 1, -1, -1):
            t = F(1, 2 ** (shift + i + k))
            c, s = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
            a[i], b = c * a[i] + s * b, -s * a[i] + c * b
            ssum += s * s
        leaks.append(b)
    return a, leaks, ssum


def check_exact_unitary_lattice_instance_of_the_leak_bound():
    premise(SCOPE_ID)
    top = [F(1), F(-2, 3), F(1, 2), F(3, 4), F(-1, 5), F(2, 7)]
    ok, prev = True, F(0)
    values = {}
    for nrow in (1, 2, 4, 8):
        a, leaks, ssum = lattice(4, nrow, 3)
        norm = sum(x * x for x in top[:4])
        leak = sum(x * x for x in leaks)
        ok = ok and sum(x * x for x in a) + leak == norm            # exact unitarity
        ok = ok and 0 < leak <= ssum * norm                         # the leak bound
        ok = ok and leak > prev and ssum < F(1, 9)                  # grows with the rows, bounded sum
        prev = leak
        values[nrow] = (leak, ssum)
        dev = sum((x - y) ** 2 for x, y in zip(a, top))
        ok = ok and 0 < dev < leak                                  # the carried part deviates by less
    GA.check("lattice with couplings 2^-(3+i+k): norm conserved exactly; 0 < leak <= (sum of sin^2) |F|^2 with the "
             "sum below 1/9 for every number of rows; the leak increases with the rows and stays bounded; "
             "the carried mover deviates from the rigidly transported one by less than the leak", ok)
    pin = values[1][0] == F(32433491530488064, 681137462675775625) and values[1][1] == F(15938856129527651584, 196848726713299155625)
    GA.check("pinned (one row, four columns): leak = 32433491530488064/681137462675775625, "
             "sum of sin^2 = 15938856129527651584/196848726713299155625", pin)
    # the leak of 8 rows is within the geometric tail of the leak of 4 rows: saturation, not growth
    sat = values[8][0] - values[4][0] < (values[4][0] - values[2][0]) / 4
    GA.check("saturation: the leak added by rows 5 to 8 is less than a quarter of that added by rows 3 and 4", sat)
    return ok and pin and sat
