"""Collapse hole: the transport bound over all channels and a smooth collapse field: exact checks.

Cl(1,3), gamma_0^2 = +1, gamma_k^2 = -1; reciprocal frame gamma^0 = gamma_0, gamma^k = -gamma_k;
s = gamma^0 gamma^1, X^dagger = gamma_0 X~ gamma_0, <X, Y> = <X^dagger Y>_0 (the stored pairing).
The sphere operator is T~ Phi = s (K Phi) gamma_0 with K = gamma^2 (d_theta + cot/2) + gamma^3 (sin)^-1 d_phi.

(i)   symmetry of the sphere operator: with b_a(X, Y) = <X~ gamma_0 s gamma^a Y>_0 (a = 2, 3), pointwise
      <X, s gamma^a DY gamma_0> - <s gamma^a DX gamma_0, Y> = b_a(X, DY) + b_a(DX, Y) and the cot term gives
      2 b_2(X, Y), so <X, T~Y> - <T~X, Y> is a divergence on the sphere; gamma^a commutes with s and
      gamma^a s gamma_0 = gamma_0 s gamma^a; controls with gamma_0 replaced by gamma_1 and with the sum in place
      of the difference;
(ii)  the constants of the channel sum: min(C^2, 4) <= 2 L_0 with equality exactly at L_0 = 2, where C^2 = 4;
      (x + y)^2 <= 2 (x^2 + y^2); the graph-norm identity sum_j 2 L_0(lam_j) ||F_j||^2 =
      2 (rho_0 - 1) ||T~F||^2 + 4 M^2 m^2 (rho_0^2 - 1) ||F||^2 on an instance, and the scaled bound
      L_0(1 + e U_0) <= e U_0 (lam^2 + 2 M^2 m^2 (2 + e U_0));
(iii) an orthogonal-sum instance of the combined estimate: carried deviations and leaks of distinct channels in
      orthogonal blocks; the pairing of the sum is bounded by (sum_j C_j^2 ||X_j||^2)^(1/2) (a^2 + b^2)^(1/2),
      and the triangle-inequality bound sum_j C_j ||X_j|| is strictly larger on the instance;
(iv)  the smooth null-dust (Vaidya) field hb(a) = a + phi (a.l) l, l = gamma_0 - e_r, phi = m(v)/r: hb is
      invertible with inverse a - phi (a.l) l, l is null, the derived square is Q(a) - 2 phi (a.l)^2, the
      physical gradient of t has square 1 + 2 phi, radial vectors give (1 - 2 phi) dv^2 - 2 dv dr, and
      in the trapped region future causal radial vectors have dr < 0;
(v)   on the Schwarzschild part: f dv du = Q_g for radial vectors (u increases on future timelike curves in the
      exterior), dr <= 0 at r = 2M, and the Kerr-Schild and Painleve-Gullstrand forms are one field under
      t_PG = t + h(r), h' = beta/(1 + beta) = 1/(1 + x), x = (r/2M)^(1/2);
(vi)  the standard Dirac theorem (Haefner 2009, prior art, not a premise) at a = Q = 0: the chemical potential's exponent eta vanishes and the
      Kerr-Newman surface gravity (r_+ - r_-)/(2 (r_+^2 + a^2)) is the stored kappa = 1/(4M).
Exact arithmetic only (Fractions).
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SQ = GA.sig(1, 3)
CARRIED_ID = "synthesis.collapse-hole-dirac-modes-near-the-horizon-are-carried-between-ingoing-sheets"
CHANNEL_ID = "synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional"
COLLAPSE_ID = "synthesis.hadamard-state-gives-the-late-time-hawking-state-of-a-collapse-hole"
RESTRICT_ID = ("synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-"
               "thin-layer-limits-under-the-generator-car")
QF_ID = "hawking.imported-quasi-free-states-car-algebra"
PROP_ID = "synthesis.imported-dirac-hadamard-form-propagates-and-adiabatic-states-are-hadamard"
DICT_ID = "synthesis.imported-gtg-dictionary"
GS_ID = "synthesis.imported-gerard-stoskopf-dirac-hadamard-states-exist-on-globally-hyperbolic-fields"
GC_ID = "synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit"
# exact tallies of the sampled values, pinned (they change if any sample changes)
PIN_SPHERE = F(2377, 36)
PIN_DUST = F(-41494597, 33075)
PIN_RADIAL = F(-12407, 9)
PIN_U = F(288622, 1575)
PIN_H = F(-3666053, 103680)
PIN_HAEF = F(1249, 2730)


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def scalar(x):
    return x.get((), F(0))


G0, G1, G2, G3 = GA.gen(0), GA.gen(1), GA.gen(2), GA.gen(3)
GU0, GU1, GU2, GU3 = G0, GA.neg(G1), GA.neg(G2), GA.neg(G3)
S01 = m(GU0, GU1)
EVEN = [b for b in GA.all_blades(4) if len(b) % 2 == 0]


def dag(x):
    return m(G0, GA.reverse(x), G0)


def pair(x, y):
    return scalar(m(dag(x), y))


def even(seed):
    return {b: F(((seed + 3) * (k + 2) * (k + 5)) % 11 - 5 or 2, (seed + k) % 3 + 1) for k, b in enumerate(EVEN)}


def bform(a_vec, x, y):
    """b_a(X, Y) = <X~ gamma_0 s gamma^a Y>_0."""
    return scalar(m(GA.reverse(x), G0, S01, a_vec, y))


def check_sphere_operator_is_symmetric_up_to_a_divergence_on_the_sphere():
    premise(CHANNEL_ID)
    premise(CARRIED_ID)
    alg = True
    for ga in (GU2, GU3):
        alg = alg and GA.eq(m(ga, S01), m(S01, ga))
        alg = alg and GA.eq(m(ga, S01, G0), m(G0, S01, ga))
        alg = alg and GA.eq(m(G0, S01), GU1) and GA.eq(m(S01, G0), GA.neg(GU1))
    GA.check("gamma^2, gamma^3 commute with s; gamma^a s gamma_0 = gamma_0 s gamma^a; gamma_0 s = gamma^1 = -s gamma_0",
             alg)
    ident, cot, ctrl1, ctrl2 = True, True, True, True
    tally = F(0)
    for seed in range(1, 7):
        x, y = even(seed), even(seed + 5)
        dx, dy = even(seed + 11), even(seed + 17)
        for ga in (GU2, GU3):
            lhs = pair(x, m(S01, ga, dy, G0)) - pair(m(S01, ga, dx, G0), y)
            ident = ident and lhs == bform(ga, x, dy) + bform(ga, dx, y)
            tally += lhs
            # control 1: gamma_0 on the right replaced by gamma_1 (not a symmetric operator)
            bad = pair(x, m(S01, ga, dy, G1)) - pair(m(S01, ga, dx, G1), y)
            ctrl1 = ctrl1 and (bad != bform(ga, x, dy) + bform(ga, dx, y))
        # the cot term of K: (1/2) cot [<X, s g^2 Y g_0> - <s g^2 X g_0, Y>] = cot b_2(X, Y)
        lhs2 = pair(x, m(S01, GU2, y, G0)) - pair(m(S01, GU2, x, G0), y)
        cot = cot and lhs2 == 2 * bform(GU2, x, y) and bform(GU2, x, y) != 0
        # control 2: the sum (not the difference) of the two pairings is not the Leibniz form
        lhs3 = pair(x, m(S01, GU2, dy, G0)) + pair(m(S01, GU2, dx, G0), y)
        ctrl2 = ctrl2 and lhs3 != bform(GU2, x, dy) + bform(GU2, dx, y)
    ident = ident and tally == PIN_SPHERE
    GA.check("<X, s g^a DY g_0> - <s g^a DX g_0, Y> = b_a(X, DY) + b_a(DX, Y) for a = 2, 3 (Leibniz form); "
             "sum over the samples pinned", ident)
    GA.check("the cot term contributes 2 b_2(X, Y), the measure term of the divergence (sin)^-1 d_theta(sin b_2)", cot)
    GA.check("control: with gamma_1 in place of gamma_0 on the right the difference is not of that form", ctrl1)
    GA.check("control: the sum of the two pairings is not the Leibniz form", ctrl2)
    return alg and ident and cot and ctrl1 and ctrl2


def csq(L):
    return L + L * L / 2


def check_constants_of_the_channel_sum():
    premise(CARRIED_ID)
    premise(RESTRICT_ID)
    grid = [F(k, 8) for k in range(0, 65)]
    ok = all(min(csq(L), F(4)) <= 2 * L for L in grid)
    eq_pts = [L for L in grid if min(csq(L), F(4)) == 2 * L]
    ok = ok and eq_pts == [F(0), F(2)] and csq(F(2)) == 4
    GA.check("min(C^2, 4) <= 2 L_0 on L_0 = k/8, k <= 64, with equality only at 0 and 2, where C^2 = 4", ok)
    xy = all((x + y) ** 2 <= 2 * (x * x + y * y) for x in grid[:9] for y in grid[:9])
    xy = xy and (F(3) + F(3)) ** 2 == 2 * (9 + 9)
    GA.check("(x + y)^2 <= 2 (x^2 + y^2), with equality at x = y", xy)
    # graph-norm identity on an instance: channels lam = 1, -1, 2, -3 with weights ||F_j||^2
    M, mm, rho0 = F(3, 2), F(2, 5), F(11, 10)
    lams = [F(1), F(-1), F(2), F(-3)]
    wts = [F(1, 3), F(2), F(5, 7), F(1, 4)]

    def L0(lam):
        return lam * lam * (rho0 - 1) + 2 * M * M * mm * mm * (rho0 * rho0 - 1)

    lhs = sum(2 * L0(l) * w for l, w in zip(lams, wts))
    tf = sum(l * l * w for l, w in zip(lams, wts))
    fn = sum(wts)
    rhs = 2 * (rho0 - 1) * tf + 4 * M * M * mm * mm * (rho0 * rho0 - 1) * fn
    gn = lhs == rhs and tf == F(1, 3) + 2 + F(20, 7) + F(9, 4)
    GA.check("sum_j 2 L_0(lam_j) ||F_j||^2 = 2 (rho_0 - 1) ||T~F||^2 + 4 M^2 m^2 (rho_0^2 - 1) ||F||^2", gn)
    # the scaled bound: with rho_0 - 1 <= e U_0, L_0 <= e U_0 (lam^2 + 2 M^2 m^2 (2 + e U_0))
    sc = True
    for eU in (F(1, 2), F(1, 10), F(1, 1000)):
        for lam in (F(1), F(4), F(-7)):
            for d in (eU, eU / 2, eU / 7):
                r0 = 1 + d
                L = lam * lam * (r0 - 1) + 2 * M * M * mm * mm * (r0 * r0 - 1)
                sc = sc and L <= eU * (lam * lam + 2 * M * M * mm * mm * (2 + eU))
                sc = sc and (d != eU or L == eU * (lam * lam + 2 * M * M * mm * mm * (2 + eU)))
    GA.check("L_0(rho_0) <= e U_0 (lam^2 + 2 M^2 m^2 (2 + e U_0)) when rho_0 - 1 <= e U_0, equality at rho_0 - 1 = e U_0",
             sc)
    return ok and xy and gn and sc


def check_orthogonal_sum_instance_of_the_combined_estimate():
    """Three channels in orthogonal coordinate blocks of Q^6 (two coordinates each).

    For channel j: data norm n_j = ||X_j||, deviation vector d_j with |d_j|^2 <= (L_j^2/2) n_j^2, leak vector e_j
    with |e_j|^2 <= L_j n_j^2. The pairing is <sum d_j, A> + <sum e_j, B>.
    """
    premise(CARRIED_ID)
    premise(CHANNEL_ID)
    L = [F(1, 4), F(1, 2), F(3, 2)]
    n2 = [F(4), F(1), F(9, 4)]

    def block(j, a, b):
        v = [F(0)] * 6
        v[2 * j], v[2 * j + 1] = a, b
        return v

    # deviations and leaks chosen to saturate their per-channel bounds in squared norm (Pythagorean triples)
    dev = []
    leak = []
    within = True
    for j in range(3):
        nj = [F(2), F(1), F(3, 2)][j]
        dn2 = L[j] * L[j] / 2 * nj * nj
        en2 = L[j] * nj * nj
        # rational vectors inside the bounds: |dvec|^2 = L_j^2 n_j^2 / 4, half the deviation bound
        dvec = block(j, L[j] * nj * F(3, 5) / 2, L[j] * nj * F(4, 5) / 2)
        evec = block(j, nj * F(1, 2) * L[j], nj * F(1, 3) * L[j])
        dev.append(dvec)
        leak.append(evec)
        within = within and sum(c * c for c in dvec) <= dn2 and sum(c * c for c in evec) <= en2
        within = within and sum(c * c for c in dvec) == dn2 / 2
    A = [F(1), F(-2), F(1, 2), F(3), F(-1), F(2, 3)]
    B = [F(2), F(1), F(-1), F(1, 4), F(5, 2), F(-3)]
    D = [sum(dev[j][k] for j in range(3)) for k in range(6)]
    Ev = [sum(leak[j][k] for j in range(3)) for k in range(6)]
    pairing = sum(D[k] * A[k] for k in range(6)) + sum(Ev[k] * B[k] for k in range(6))
    a2, b2 = sum(c * c for c in A), sum(c * c for c in B)
    C2n2 = sum((L[j] + L[j] * L[j] / 2) * n2[j] for j in range(3))
    # orthogonality: squared norms add over the blocks
    orth = sum(c * c for c in D) == sum(sum(c * c for c in dev[j]) for j in range(3))
    orth = orth and sum(c * c for c in Ev) == sum(sum(c * c for c in leak[j]) for j in range(3))
    comb = pairing * pairing <= C2n2 * (a2 + b2)
    # the triangle-inequality bound (sum_j C_j n_j)^2 is larger here: compare squares without roots,
    # (sum C_j n_j)^2 >= sum C_j^2 n_j^2 with the cross terms positive
    cross = sum((L[i] + L[i] ** 2 / 2) * n2[i] * (L[k] + L[k] ** 2 / 2) * n2[k]
                for i in range(3) for k in range(3) if i != k)
    tri = cross > 0
    GA.check("per channel: deviation within (L_j^2/2) n_j^2 (at half of it) and leak within L_j n_j^2", within)
    GA.check("orthogonal channels: squared deviations and leaks add over channels", orth)
    GA.check("the pairing of the sum is at most (sum_j C_j^2 ||X_j||^2)^(1/2) (a^2 + b^2)^(1/2) on the instance", comb)
    GA.check("the summed-square constant is strictly below the triangle-inequality constant (positive cross terms)",
             tri and C2n2 == F(1, 4) * 4 + F(1, 32) * 4 + F(1, 2) + F(1, 8) + F(3, 2) * F(9, 4) + F(9, 8) * F(9, 4))
    return within and orth and comb and tri


def lvec(er):
    return GA.sub(G0, er)


def dot(a, b):
    return scalar(GA.scal(F(1, 2), GA.add(m(a, b), m(b, a))))


def hb(phi, er, a):
    l = lvec(er)
    return GA.add(a, GA.scal(phi * dot(a, l), l))


def hbinv(phi, er, a):
    l = lvec(er)
    return GA.sub(a, GA.scal(phi * dot(a, l), l))


def vec(c0, c1, c2, c3):
    return GA.add(GA.add(GA.scal(F(c0), G0), GA.scal(F(c1), G1)), GA.add(GA.scal(F(c2), G2), GA.scal(F(c3), G3)))


ER_LIST = (G1, GA.add(GA.scal(F(3, 5), G1), GA.scal(F(4, 5), G2)),
           GA.add(GA.scal(F(2, 7), G1), GA.add(GA.scal(F(3, 7), G2), GA.scal(F(6, 7), G3))))
PHIS = (F(1, 3), F(1, 2), F(5, 4), F(3))


def check_smooth_null_dust_field_is_kerr_schild_with_a_time_function_and_flat_causal_cones():
    premise(DICT_ID)
    premise(COLLAPSE_ID)
    premise(GS_ID)
    premise(PROP_ID)
    samples = [vec(1, 2, -1, 3), vec(F(5, 2), 1, 1, 0), vec(2, F(-1, 3), F(1, 2), 1), vec(3, 1, -2, 2)]
    inv, met, grad, cone = True, True, True, True
    tally = F(0)
    for er in ER_LIST:
        l = lvec(er)
        inv = inv and dot(er, er) == -1 and dot(l, l) == 0
        for phi in PHIS:
            for a in samples:
                inv = inv and GA.eq(hb(phi, er, hbinv(phi, er, a)), a) and GA.eq(hbinv(phi, er, hb(phi, er, a)), a)
                ha = hbinv(phi, er, a)
                met = met and dot(ha, ha) == dot(a, a) - 2 * phi * dot(a, l) ** 2
                tally += dot(ha, ha)
                # g-causal implies flat-causal: Q(a) = Q_g(a) + 2 phi (a.l)^2 >= Q_g(a)
                cone = cone and dot(a, a) >= dot(ha, ha)
            gt = hb(phi, er, GU0)
            grad = grad and dot(gt, gt) == 1 + 2 * phi and dot(GU0, l) == 1
    GA.check("hb(a) = a + phi (a.l) l is inverted by a - phi (a.l) l; e_r^2 = -1 and l = gamma_0 - e_r is null", inv)
    met = met and tally == PIN_DUST
    GA.check("the derived square is Q(hb^-1 a) = Q(a) - 2 phi (a.l)^2; sum over the samples pinned", met)
    GA.check("the physical gradient of t has square 1 + 2 phi > 0: t is a time function", grad)
    GA.check("every vector causal for the derived metric is causal for the flat one", cone)
    # radial vectors a = alpha gamma_0 + rho e_r: dv(a) = a.l = alpha + rho, dr(a) = rho, and
    # Q_g = (1 - 2 phi) dv^2 - 2 dv dr; in the trapped region (2 phi > 1) a future causal radial vector has dr < 0
    rad, trap = True, True
    rtally = F(0)
    for er in ER_LIST:
        l = lvec(er)
        for phi in PHIS:
            for al, rh in ((F(1), F(1, 3)), (F(2), F(-1)), (F(3, 2), F(1, 2)), (F(1), F(-1)), (F(5), F(2))):
                a = GA.add(GA.scal(al, G0), GA.scal(rh, er))
                ha = hbinv(phi, er, a)
                dv, dr = dot(a, l), -dot(a, er)
                rad = rad and dv == al + rh and dr == rh
                rad = rad and dot(ha, ha) == (1 - 2 * phi) * dv * dv - 2 * dv * dr
                rtally += dot(ha, ha)
                if 2 * phi > 1 and dot(ha, ha) >= 0 and al > 0:
                    trap = trap and dr < 0
            # the ingoing null direction (dv = 0) is causal for every phi
            a = GA.sub(G0, er)
            trap = trap and dot(hbinv(phi, er, a), hbinv(phi, er, a)) == 0 and dot(a, l) == 0
    rad = rad and rtally == PIN_RADIAL
    GA.check("radial vectors: dv = alpha + rho, dr = rho, Q_g = (1 - 2 phi) dv^2 - 2 dv dr; sum pinned", rad)
    GA.check("trapped region: future causal radial vectors have dr < 0; the ingoing null direction has dv = 0", trap)
    return inv and met and grad and cone and rad and trap


def check_schwarzschild_part_gauges_and_monotone_labels():
    premise(CARRIED_ID)
    premise(GC_ID)
    premise(COLLAPSE_ID)
    premise(DICT_ID)
    ok_u, ok_h = True, True
    utally, htally = F(0), F(0)
    M = F(3, 2)
    for r in (F(4), F(7, 2), F(10), F(31, 10)):
        phi = M / r
        f = 1 - 2 * phi
        for dv, dr in ((F(1), F(1, 5)), (F(2), F(-3)), (F(1, 2), F(1, 100)), (F(3), F(1))):
            qg = f * dv * dv - 2 * dv * dr
            du = dv - 2 * dr / f
            ok_u = ok_u and f * dv * du == qg
            utally += du
            if qg > 0 and dv > 0:
                ok_u = ok_u and du > 0
    # at the horizon f = 0: Q_g = -2 dv dr >= 0 with dv > 0 forces dr <= 0
    for dv, dr in ((F(1), F(-1)), (F(2), F(0)), (F(1), F(1, 9))):
        qg = 0 * dv * dv - 2 * dv * dr
        ok_u = ok_u and ((qg >= 0) == (dr <= 0))
        utally += qg
    ok_u = ok_u and utally == PIN_U
    GA.check("exterior: f dv du = Q_g for radial vectors, so u increases on future timelike curves; at r = 2M causal "
             "future vectors have dr <= 0", ok_u)
    # Kerr-Schild: dt^2 - dr^2 - beta^2 (dt + dr)^2; Painleve-Gullstrand: dT^2 - (dr + beta dT)^2, T = t + h(r),
    # h' = beta/(1 + beta); compare the coefficients of the quadratic forms in (dT, dr)
    for beta in (F(1, 2), F(2, 3), F(3), F(5, 4), F(1)):
        hp = beta / (1 + beta)
        # dt = dT - hp dr
        # KS(dT - hp dr, dr) = (dT - hp dr)^2 - dr^2 - beta^2 (dT + (1 - hp) dr)^2
        ks = (1 - beta * beta, -2 * hp - 2 * beta * beta * (1 - hp), hp * hp - 1 - beta * beta * (1 - hp) ** 2)
        pg = (1 - beta * beta, -2 * beta, -1)
        ok_h = ok_h and ks == pg
        htally += hp + sum(ks)
        # h(r) = 4M (x - ln(1 + x)), x = (r/2M)^(1/2) = 1/beta: dh/dx = 4M x/(1 + x), dx/dr = 1/(4M x)
        x = 1 / beta
        ok_h = ok_h and 4 * M * x / (1 + x) * (1 / (4 * M * x)) == hp and hp == 1 / (1 + x)
        # control: h' = beta (the plain shift) does not match
        hb_bad = beta
        ks_bad = (1 - beta * beta, -2 * hb_bad - 2 * beta * beta * (1 - hb_bad),
                  hb_bad * hb_bad - 1 - beta * beta * (1 - hb_bad) ** 2)
        ok_h = ok_h and ks_bad != pg
        htally += sum(ks_bad)
    ok_h = ok_h and htally == PIN_H
    GA.check("Kerr-Schild and Painleve-Gullstrand Schwarzschild fields are one field under T = t + h(r), "
             "h' = beta/(1 + beta) = 1/(1 + x); control h' = beta fails", ok_h)
    return ok_u and ok_h


def check_standard_dirac_theorem_at_zero_charge_and_rotation_has_the_stored_temperature():
    premise(COLLAPSE_ID)
    ok = True
    tally = F(0)
    for q, D in ((F(1), F(1, 2)), (F(-3), F(5, 2)), (F(2, 7), F(-7, 2))):
        for M in (F(1), F(3, 2), F(7)):
            rp = 2 * M
            Q, a = F(0), F(0)
            eta = q * Q * rp / (rp * rp + a * a) + a * D / (rp * rp + a * a)
            ok = ok and eta == 0
            # with Q, a nonzero the exponent is not zero (control)
            Q1, a1 = F(1, 3) * M, F(1, 4) * M
            eta1 = q * Q1 * rp / (rp * rp + a1 * a1) + a1 * D / (rp * rp + a1 * a1)
            ok = ok and eta1 != 0
            tally += eta1
            rm = 0 * M
            kap = (rp - rm) / (2 * (rp * rp + a * a))
            ok = ok and kap == 1 / (4 * M)
            tally += kap
    ok = ok and tally == PIN_HAEF
    GA.check("at Q = a = 0 the exponent eta of the chemical potential vanishes and kappa_+ = 1/(4M): the standard "
             "theorem's temperature is the stored kappa/(2 pi), with no chemical potential", ok)
    premise(QF_ID)
    return ok
