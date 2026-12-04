"""Order of the central wall in the Killing profile: exact checks in Gauge Theory Gravity.

Cl(1,3), signature (+,-,-,-), flat background frame e_t, e_r (unit radial), e_2, e_3 at a point of radius r.
The gauge field is hb(a) = a + H (a . k) k with the null vector k = e_t - e_r and
2 H = F / r^2, F = 2 M r - Q2 + (L/3) r^4 (Q2 the square of the charge, L the cosmological constant), so
f := 1 - 2 H = N / r^2 with N = Q2 - 2 M r + r^2 - (L/3) r^4. hb is symmetric, and the derived cometric is
G(a, b) = hb^T(a) . hb^T(b). Covectors are background vectors through the reciprocal frame
(dt -> e_t, dr -> -e_r, the unit angular covectors mu_i -> -e_i). Half-integer weights are carried by
s = sqrt r at rational s. Computed, all exactly at rational points:
(1) hb is symmetric, G = a . b + 2 H (a . k)(b . k), the (dt, dr) block is [[1 + 2H, -2H], [-2H, -1 + 2H]] of
    determinant -1; at Q2 = L = 0 the Painleve-Gullstrand field of the stored Fact has the same static Gram;
(2) the Killing-time covector dt_S = dt - (2H/f) dr diagonalises G: diag(-f, 1/f, -1, -1) on (dr, dt_S, mu);
(3) the weighted Grams of the three cases n = ord N = 0, 1, 2 and their determinants -r^2, -r, -1;
(4) charged centre, Killing covector unweighted: corank one at r = 0 with radical dt_S, Killing entry r^2 / N
    of order exactly two, signature (1,3) on both sides;
(5) first order at a charged centre needs the weight -1/2 on dt_S; then the complement carries (0,3) and the
    far side (0,4), against (1,2) and (2,2) at a neutral centre of positive mass; uniqueness on a weight grid;
(6) N is a function of r^2 exactly when M = 0 (the instance behind the reparametrisation clause), and with
    x = r^2 the massless charged centre is first order in x;
(6') counted in x = r^2 / N, the Gram on (r dr / sqrt N, dt_S, mu) is diag(-1, x, -1, -1), det -x, with
     complement (0,3) and far side (0,4); x is increasing: 2N - r N' = 2 Q2 - 2 M r + (2 L / 3) r^4;
(7) Q(dT) = 1/f - f psi^2 for T = t_S + Psi(r), psi = Psi', so unit lapse needs psi^2 = 2H/f^2, and 2H < 0
    near a charged centre;
(8) the exceptional weights (1, -1, 1) are the exponents (-1/2, 1/2, 1/2) in s = r^2 / 2|Q|, with sums 1/2
    and 3/4, against 1 and 1 for (-1/3, 2/3, 2/3).
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

S13 = GA.sig(1, 3)
E = [GA.gen(i) for i in range(4)]
K = GA.sub(E[0], E[1])                                   # the null vector k = e_t - e_r
DT, DR, MU1, MU2 = E[0], GA.neg(E[1]), GA.neg(E[2]), GA.neg(E[3])

COMETRIC = "sheaf.gauge-field-cometric"
T3 = "sheaf.invariant-form-t3"
SPLIT = "synthesis.tameness-splits-regularity-and-order"
INERTIA = "synthesis.completion-recovers-the-real-clifford-algebras"

# (M, Q2, L): charged, neutral and empty centres
CHARGED = [(F(1), F(1, 4), F(0)), (F(5, 4), F(2), F(3, 7)), (F(3, 7), F(9, 4), F(-1, 2)), (F(0), F(1), F(0)),
           (F(0), F(4, 9), F(3))]
NEUTRAL = [(F(1), F(0), F(0)), (F(5, 4), F(0), F(3, 7)), (F(3, 7), F(0), F(-1, 2))]
NEGATIVE_MASS = [(F(-1), F(0), F(0)), (F(-2, 3), F(0), F(3, 7))]
EMPTY = [(F(0), F(0), F(0)), (F(0), F(0), F(3, 7)), (F(0), F(0), F(-1, 2))]
SROOTS = [F(1, 5), F(1, 3), F(2, 3), F(3, 2), F(5, 2)]


def Npol(M, Q2, L, r):
    return Q2 - 2 * M * r + r * r - L * r ** 4 / 3


def twoH(M, Q2, L, r):
    return (2 * M * r - Q2 + L * r ** 4 / 3) / (r * r)


def hb(H, a):
    return GA.add(a, GA.scal(H * GA.dot(a, K, S13), K))


def G(H, a, b):
    return GA.dot(hb(H, a), hb(H, b), S13)


def gram(H, vs):
    return [[G(H, a, b) for b in vs] for a in vs]


def det(Mx):
    n = len(Mx)
    if n == 1:
        return Mx[0][0]
    return sum((-1) ** j * Mx[0][j] * det([row[:j] + row[j + 1:] for row in Mx[1:]]) for j in range(n) if Mx[0][j])


def dtS(M, Q2, L, r):
    """The Killing-time covector dt_S = dt - (2H / f) dr."""
    h2 = twoH(M, Q2, L, r)
    return GA.add(DT, GA.scal(-h2 / (1 - h2), DR))


def weighted_gram(M, Q2, L, s, two_ar, two_at):
    """Gram on (r^{a_r} dr, r^{a_t} dt_S, mu_1, mu_2), computed from the gauge field, with r = s^2 and the
    weights given as twice their value (so that r^a = s^{2a} is rational)."""
    r = s * s
    H = twoH(M, Q2, L, r) / 2
    frame = [GA.scal(s ** two_ar, DR), GA.scal(s ** two_at, dtS(M, Q2, L, r)), MU1, MU2]
    return gram(H, frame)


def diag(*xs):
    return [[xs[i] if i == j else 0 for j in range(len(xs))] for i in range(len(xs))]


def usable(M, Q2, L, s):
    return Npol(M, Q2, L, s * s) != 0


def check_cometric_of_the_null_gauge_field():
    premise(COMETRIC)
    ok = GA.dot(K, K, S13) == 0
    for (M, Q2, L) in CHARGED + NEUTRAL + NEGATIVE_MASS + EMPTY:
        for s in SROOTS:
            r = s * s
            h2 = twoH(M, Q2, L, r)
            H = h2 / 2
            ok = ok and all(GA.dot(E[i], hb(H, E[j]), S13) == GA.dot(hb(H, E[i]), E[j], S13)
                            for i in range(4) for j in range(4))
            ok = ok and all(G(H, E[i], E[j]) == GA.dot(E[i], E[j], S13) + h2 * GA.dot(E[i], K, S13) * GA.dot(E[j], K, S13)
                            for i in range(4) for j in range(4))
            B = gram(H, [DT, DR])
            ok = ok and B == [[1 + h2, -h2], [-h2, -1 + h2]] and det(B) == -1
            ok = ok and det(gram(H, [DT, DR, MU1, MU2])) == -1
    # the stored Painleve-Gullstrand field hb = 1 - beta P, P(a) = (a . e_t) e_r, beta = m / s, m^2 = 2 M:
    # same static Gram diag(-f, 1/f) on (dr, dt - (beta / f) dr) as the null field at Q2 = L = 0
    for m in [F(1), F(5, 4), F(3, 7)]:
        for s in SROOTS:
            r, beta = s * s, m / s
            if r == m * m:
                continue
            f = 1 - m * m / r
            hbT = lambda b: GA.sub(b, GA.scal(beta * GA.dot(b, E[1], S13), E[0]))
            fr = [DR, GA.add(DT, GA.scal(-beta / f, DR))]
            Gpg = [[GA.dot(hbT(a), hbT(b), S13) for b in fr] for a in fr]
            Gks = gram(m * m / (2 * r), [DR, dtS(m * m / 2, F(0), F(0), r)])
            ok = ok and Gpg == Gks == [[-f, 0], [0, 1 / f]]
    GA.check("null gauge field: symmetric, cometric a.b + 2H (a.k)(b.k), block of determinant -1, agrees with the stored field", ok)
    return ok


def check_killing_time_covector_diagonalises():
    premise(COMETRIC)
    ok = True
    for (M, Q2, L) in CHARGED + NEUTRAL + NEGATIVE_MASS + EMPTY:
        for s in SROOTS:
            if not usable(M, Q2, L, s):
                continue
            r = s * s
            h2 = twoH(M, Q2, L, r)
            f = 1 - h2
            ok = ok and f == Npol(M, Q2, L, r) / (r * r)
            Gs = gram(h2 / 2, [DR, dtS(M, Q2, L, r), MU1, MU2])
            ok = ok and Gs == diag(-f, 1 / f, -1, -1)
            # the change of frame (dr, dt, mu) -> (dr, dt_S, mu) is unitriangular: dt_S . e_t = 1
            ok = ok and GA.dot(dtS(M, Q2, L, r), E[0], S13) == 1 and GA.dot(dtS(M, Q2, L, r), E[1], S13) == -h2 / f
    GA.check("Killing-time covector: Gram diag(-f, 1/f, -1, -1), f = N / r^2", ok)
    return ok


def check_three_cases_of_the_order_table():
    premise(COMETRIC)
    ok = True
    for s in SROOTS:
        r = s * s
        for (M, Q2, L) in CHARGED:                              # n = 0: a_r = 1, a_t = 0
            if not usable(M, Q2, L, s):
                continue
            N = Npol(M, Q2, L, r)
            Gw = weighted_gram(M, Q2, L, s, 2, 0)
            ok = ok and Gw == diag(-N, r * r / N, -1, -1) and det(Gw) == -r ** 2
        for (M, Q2, L) in NEUTRAL + NEGATIVE_MASS:              # n = 1: a_r = 1/2, a_t = 0
            if not usable(M, Q2, L, s):
                continue
            N1 = -2 * M + r - L * r ** 3 / 3
            Gw = weighted_gram(M, Q2, L, s, 1, 0)
            ok = ok and Gw == diag(-N1, r / N1, -1, -1) and det(Gw) == -r
        for (M, Q2, L) in EMPTY:                                # n = 2: a_r = 0, a_t = 0
            if not usable(M, Q2, L, s):
                continue
            N2 = 1 - L * r * r / 3
            Gw = weighted_gram(M, Q2, L, s, 0, 0)
            ok = ok and Gw == diag(-N2, 1 / N2, -1, -1) and det(Gw) == -1
    # orders 2 - n = 2, 1, 0 of the Killing entry, and radial weights 1 - n/2 = 1, 1/2, 0
    ok = ok and [2 - n for n in (0, 1, 2)] == [2, 1, 0] and [F(2 - n, 2) for n in (0, 1, 2)] == [1, F(1, 2), 0]
    GA.check("order table: Grams and determinants -r^2, -r, -1 for charged, neutral, empty centres", ok)
    return ok


def check_charged_centre_is_second_order_in_the_killing_profile():
    premise(COMETRIC)
    premise(T3)
    premise(SPLIT)
    premise(INERTIA)
    ok = True
    for (M, Q2, L) in CHARGED:
        # the Killing entry g(r) = G(dt_S, dt_S) computed from the field obeys g N = r^2 with N(0) = Q2 != 0:
        # g is the rational function r^2 / N, of order exactly two, and dg vanishes on the wall (delta = 0)
        ok = ok and Npol(M, Q2, L, F(0)) == Q2 and Q2 != 0
        for s in SROOTS:
            if not usable(M, Q2, L, s):
                continue
            r = s * s
            g = G(twoH(M, Q2, L, r) / 2, dtS(M, Q2, L, r), dtS(M, Q2, L, r))
            ok = ok and g * Npol(M, Q2, L, r) == r ** 2
        # the wall Gram, the value at r = 0 of diag(-N, r^2 / N, -1, -1): rank three, radical the Killing slot
        G0 = [[F(x) for x in row] for row in diag(-Q2, 0, -1, -1)]
        ker = GA.field_kernel(G0)
        ok = ok and GA.field_rank(G0) == 3 and len(ker) == 1 and ker[0][0] == ker[0][2] == ker[0][3] == 0 and ker[0][1] != 0
        # signature (1,3) on both sides of r = 0, from the rational extension of the Gram
        for r in [F(1, 50), F(-1, 50), F(1, 9), F(-1, 9)]:
            N = Npol(M, Q2, L, r)
            if N <= 0:
                continue
            Gr = diag(-N, r * r / N, -1, -1)
            ok = ok and GA.congruence_signature(Gr)[:2] == (1, 3) and det(Gr) == -r ** 2
    GA.check("charged centre, Killing covector unweighted: corank one, order exactly two, (1,3) on both sides", ok)
    return ok


def check_first_order_at_a_charged_centre_changes_the_type_of_the_wall():
    premise(COMETRIC)
    premise(SPLIT)
    premise(INERTIA)
    ok = True
    for (M, Q2, L) in CHARGED:
        for s in SROOTS:
            if not usable(M, Q2, L, s):
                continue
            r = s * s
            N = Npol(M, Q2, L, r)
            ok = ok and weighted_gram(M, Q2, L, s, 2, -1) == diag(-N, r / N, -1, -1)       # a_t = -1/2
            ok = ok and det(weighted_gram(M, Q2, L, s, 2, -1)) == -r
            ok = ok and weighted_gram(M, Q2, L, s, 2, -2) == diag(-N, 1 / N, -1, -1)       # a_t = -1
            ok = ok and det(weighted_gram(M, Q2, L, s, 2, -2)) == -1
        ok = ok and GA.congruence_signature(diag(-Q2, -1, -1))[:2] == (0, 3)
        for r in [F(1, 50), F(1, 9)]:
            N, Nm = Npol(M, Q2, L, r), Npol(M, Q2, L, -r)
            if N > 0 and Nm > 0:
                ok = ok and GA.congruence_signature(diag(-N, r / N, -1, -1))[:2] == (1, 3)
                ok = ok and GA.congruence_signature(diag(-Nm, -r / Nm, -1, -1))[:2] == (0, 4)
    for (M, Q2, L) in NEUTRAL:                                   # positive mass: (1,2) and (2,2)
        ok = ok and GA.congruence_signature(diag(2 * M, -1, -1))[:2] == (1, 2)
        for r in [F(1, 50), F(1, 9)]:
            for rr, want in ((r, (1, 3)), (-r, (2, 2))):
                N1 = -2 * M + rr - L * rr ** 3 / 3
                ok = ok and GA.congruence_signature(diag(-N1, rr / N1, -1, -1))[:2] == want
    for (M, Q2, L) in NEGATIVE_MASS:                             # negative mass: (0,3) and (0,4)
        ok = ok and GA.congruence_signature(diag(2 * M, -1, -1))[:2] == (0, 3)
        for r in [F(1, 50), F(1, 9)]:
            for rr, want in ((r, (1, 3)), (-r, (0, 4))):
                N1 = -2 * M + rr - L * rr ** 3 / 3
                ok = ok and GA.congruence_signature(diag(-N1, rr / N1, -1, -1))[:2] == want
    # uniqueness on a grid of weights: with n = 0 the radial entry has order 2 a_r - 2 and the Killing entry
    # order 2 a_t + 2; finite nonzero radial limit and first-order Killing entry only at (1, -1/2), finite
    # nonzero limits of both only at (1, -1), and at a_t = 0 the order is 2
    grid = [F(k, 2) for k in range(-4, 5)]
    first = [(ar, at) for ar in grid for at in grid if 2 * ar - 2 == 0 and 2 * at + 2 == 1]
    nondeg = [(ar, at) for ar in grid for at in grid if 2 * ar - 2 == 0 and 2 * at + 2 == 0]
    ok = ok and first == [(F(1), F(-1, 2))] and nondeg == [(F(1), F(-1))] and 2 * F(0) + 2 == 2
    # the orders used in the grid are the orders of the computed entries: entry / s^(2 * order) is the unit
    M, Q2, L = CHARGED[1]
    for s in SROOTS:
        if not usable(M, Q2, L, s):
            continue
        r = s * s
        N = Npol(M, Q2, L, r)
        for two_ar in (0, 1, 2, 3):
            for two_at in (-2, -1, 0, 1):
                Gw = weighted_gram(M, Q2, L, s, two_ar, two_at)
                ok = ok and Gw[0][0] == -N * s ** (2 * (two_ar - 2)) and Gw[1][1] == s ** (2 * (two_at + 2)) / N
    GA.check("charged centre: first order in r only with weight -1/2 on dt_S; then complement (0,3), far side (0,4)", ok)
    return ok


def check_reparametrisation_instance():
    premise(SPLIT)
    ok = True
    rs = [F(1, 7), F(2, 5), F(3, 4)]
    for (M, Q2, L) in CHARGED:
        even = all(Npol(M, Q2, L, r) == Npol(M, Q2, L, -r) for r in rs)
        ok = ok and even == (M == 0)
        ok = ok and all(Npol(M, Q2, L, r) - Npol(M, Q2, L, -r) == -4 * M * r for r in rs)
        if M == 0:
            # x = r^2: the Gram diag(-N, r^2 / N, -1, -1) is diag(-P, x / P, -1, -1), P = Q2 + x - (L/3) x^2,
            # polynomial in x, of determinant -x: first order in x
            for r in rs:
                x = r * r
                P = Q2 + x - L * x * x / 3
                ok = ok and P == Npol(M, Q2, L, r) and det(diag(-P, x / P, -1, -1)) == -x
    GA.check("N is a function of r^2 exactly when M = 0; then the centre is first order in x = r^2", ok)
    return ok


def check_no_unit_lapse_time_near_a_charged_centre():
    premise(COMETRIC)
    ok = True
    for (M, Q2, L) in CHARGED + NEUTRAL:
        for s in SROOTS:
            if not usable(M, Q2, L, s):
                continue
            r = s * s
            h2 = twoH(M, Q2, L, r)
            f = 1 - h2
            for psi in [F(0), F(1, 3), F(-5, 2)]:
                dT = GA.add(dtS(M, Q2, L, r), GA.scal(psi, DR))
                q = G(h2 / 2, dT, dT)
                ok = ok and q == 1 / f - f * psi * psi
                ok = ok and (q - 1) * f == h2 - (f * psi) ** 2
    for (M, Q2, L) in CHARGED:                                   # 2H < 0 near the centre: r^2 * 2H -> -Q2
        for r in [F(1, 50), F(1, 200)]:
            if M > 0:
                ok = ok and r < Q2 / (2 * M)
            ok = ok and twoH(M, Q2, L, r) < 0 and twoH(M, Q2, L, F(1, 1000)) * F(1, 1000) ** 2 - (-Q2) == 2 * M * F(1, 1000) + L * F(1, 1000) ** 4 / 3
    for m in [F(1), F(5, 4)]:                                    # the stored field: psi = beta / f gives Q(dT) = 1
        for s in SROOTS:
            r, beta = s * s, m / s
            if r == m * m:
                continue
            f = 1 - m * m / r
            dT = GA.add(dtS(m * m / 2, F(0), F(0), r), GA.scal(-beta / f, DR))
            ok = ok and G(m * m / (2 * r), dT, dT) == 1
    GA.check("Q(dT) = 1/f - f psi^2; unit lapse needs psi^2 = 2H / f^2, and 2H < 0 near a charged centre", ok)
    return ok


def check_exceptional_weights_are_off_the_kasner_variety():
    premise(COMETRIC)
    ok = True
    # s = r^2 / (2 |Q|) at leading order: a weight a in r is the exponent a / 2 in s; the frame r dr is ds
    charged = [F(1) - 1, F(-1) / 2, F(1) / 2, F(1) / 2]          # (ds, then (1, -1, 1) halved on dt, angles)
    ok = ok and charged == [0, F(-1, 2), F(1, 2), F(1, 2)]
    p = charged[1:]
    ok = ok and sum(p) == F(1, 2) and sum(x * x for x in p) == F(3, 4)
    # neutral: tau = (2/3) r^(3/2) / m, a weight a in r is the exponent 2a/3; exceptional (1/2, -1/2, 1)
    neutral = [F(2, 3) * F(1, 2) - F(1, 3), F(2, 3) * F(-1, 2), F(2, 3), F(2, 3)]
    ok = ok and neutral == [0, F(-1, 3), F(2, 3), F(2, 3)]
    pn = neutral[1:]
    ok = ok and sum(pn) == 1 and sum(x * x for x in pn) == 1
    # the unit radial covector at a charged centre is r dr / sqrt N, whose square is -1 exactly
    for (M, Q2, L) in CHARGED:
        for s in SROOTS:
            if not usable(M, Q2, L, s):
                continue
            r = s * s
            N = Npol(M, Q2, L, r)
            ok = ok and G(twoH(M, Q2, L, r) / 2, GA.scal(r, DR), GA.scal(r, DR)) == -N
    GA.check("charged exceptional exponents (-1/2, 1/2, 1/2): sums 1/2 and 3/4, not 1 and 1", ok)
    return ok


def check_counted_in_the_dying_entry_the_same_module_is_first_order():
    premise(COMETRIC)
    premise(SPLIT)
    premise(INERTIA)
    ok = True
    # points where N is a rational square nn^2: choose r, M, L, nn and put Q2 = nn^2 + 2 M r - r^2 + (L/3) r^4
    for (M, L) in [(F(1), F(0)), (F(5, 4), F(3, 7)), (F(0), F(3)), (F(-2, 3), F(-1, 2))]:
        for s in [F(1, 5), F(1, 3), F(2, 3)]:
            for nn in [F(3, 2), F(2), F(7, 3)]:
                r = s * s
                Q2 = nn * nn + 2 * M * r - r * r + L * r ** 4 / 3
                if Q2 <= 0:
                    ok = False
                    continue
                N = Npol(M, Q2, L, r)
                ok = ok and N == nn * nn
                H = twoH(M, Q2, L, r) / 2
                unit_radial = GA.scal(r / nn, DR)                        # r dr / sqrt N
                Gx = gram(H, [unit_radial, dtS(M, Q2, L, r), MU1, MU2])
                x = r * r / N
                ok = ok and Gx == diag(-1, x, -1, -1) and det(Gx) == -x
                # x is increasing near the centre: N^2 dx/dr = r (2N - r N'), 2N - r N' = 2 Q2 - 2 M r + (2L/3) r^4
                Nprime = -2 * M + 2 * r - 4 * L * r ** 3 / 3
                ok = ok and 2 * N - r * Nprime == 2 * Q2 - 2 * M * r + 2 * L * r ** 4 / 3
    ok = ok and GA.congruence_signature(diag(-1, -1, -1))[:2] == (0, 3)
    for x in [F(1, 40), F(1, 9)]:
        ok = ok and GA.congruence_signature(diag(-1, x, -1, -1))[:2] == (1, 3)
        ok = ok and GA.congruence_signature(diag(-1, -x, -1, -1))[:2] == (0, 4)
    GA.check("counted in x = r^2 / N: Gram diag(-1, x, -1, -1) on the unweighted module, complement (0,3), far side (0,4)", ok)
    return ok
