"""Boundary-tame degenerations double to tame walls; the Painleve-Gullstrand class: exact checks.

Cl(1,3), signature (+,-,-,-), GA.py. The gauge field of the premise Fact sheaf.gauge-field-cometric with a
general coefficient: hb(a) = a - beta (a . e_t) e_r, adjoint hb^T(b) = b - beta (b . e_r) e_t, covectors as
background vectors through the reciprocal frame (dt -> e_t, dr -> -e_r, unit angular covectors -e_2, -e_3),
derived cometric G(a, b) = hb^T(a) . hb^T(b), frame of the weighted module rho = sqrt(r) dr, dt, mu_1, mu_2.
Samples are rational pairs (s, beta), s = sqrt(r), with beta NOT tied to s: n = s beta is then any rational
number, so the identities are checked for the whole class and not for one mass function.

(3a) Gram = [[n^2 - r, -n], [-n, 1]] + diag(-1, -1), det G = -r, signature (1,3) at every sample,
     the samples with beta = 1 (a horizon locus) included; the inverse block is the Painleve-Gullstrand
     line element, with coefficient 1 - beta^2 of dt^2;
(3b) wall data: rank 3 at r = 0, radical spanned by rho + n_0 dt, quotient signature (1,2),
     G(rho + n dt, rho + n dt) = -r at every sample; Jacobi's formula on the frame (k, rho, mu_1, mu_2);
(3c) with a cosmological constant: n^2 = m^2 + lam r^3 (lam = Lambda/3 of either sign) as an exact power
     series in r, det = -r to the order kept, first departure from Schwarzschild at order r^3; exact samples
     with rational beta, at which 2M = r (beta^2 - lam r^2) is positive;
(2)  the double: the same Gram at r < 0 has signature (2,2), det -r > 0; -G has (3,1) on the physical
     side and (2,2) on the far side; the Schur complement of the surviving block is det G / det G_1 on the
     frame (k, rho, mu);
(3b') one-sided limits: r G^{-1} = -[[1, n], [n, n^2 - r]] on both sides, equal to -k (x) k at r = 0; on the
     rescaled frame (rho, k_r / sqrt r = dr + beta dt, mu) the Gram is [[n^2 - r, -s], [-s, -1]] + diag(-1,-1);
(3d) regular centre: n_0 = 0 gives the same determinant, with radical the frame covector rho itself and the
     rescaled Gram degenerate on (rho, k_r / sqrt r) but Lorentzian on (dt, dr, mu);
(4)  the one-sided completion on the Schwarzschild double: det h = r + 2 mu nu (r - m^2) / m^2, computed
     from the 6 x 6 ambient Gram, signature (2,4) on 0 <= r <= m^2 for mu nu < 0, and a simple zero
     of det h at one negative r (a shadow wall on the far side of the double) when 2 |mu nu| < m^2.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

S13 = GA.sig(1, 3)
E = [GA.gen(i) for i in range(4)]
UP = [E[0], GA.neg(E[1]), GA.neg(E[2]), GA.neg(E[3])]            # reciprocal frame e^mu: dt, dr, angular

GAUGE = "sheaf.gauge-field-cometric"
T3 = "sheaf.invariant-form-t3"
SPLIT = "synthesis.tameness-splits-regularity-and-order"
INERTIA = "synthesis.completion-recovers-the-real-clifford-algebras"
SCHW = "sheaf.schwarzschild-degeneration-boundary-tame"

# (s, beta): beta < 1, = 1 (horizon locus), > 1; n = s beta takes the values 1, 2/3, 1/3, 3/2, 5/2, 3/4, 5/4
SAMPLES = [(F(2, 3), F(3, 2)), (F(2, 3), F(1)), (F(1, 3), F(1)), (F(3, 2), F(1)), (F(5, 2), F(1)),
           (F(3, 2), F(1, 2)), (F(1, 2), F(5, 2)), (F(5, 4), F(3, 5)), (F(1, 5), F(7))]


def hbT(beta, b):
    return GA.sub(b, GA.scal(beta * GA.dot(b, E[1], S13), E[0]))


def hb(beta, a):
    return GA.sub(a, GA.scal(beta * GA.dot(a, E[0], S13), E[1]))


def gram_of(beta, covs):
    return [[GA.dot(hbT(beta, a), hbT(beta, b), S13) for b in covs] for a in covs]


def wframe(s):
    return [GA.scal(s, UP[1]), UP[0], UP[2], UP[3]]                 # rho, dt, mu_1, mu_2


def model(n, r):
    """The Gram of clause (3) as a matrix in (n, r): defined for every rational r, negative included."""
    return [[n * n - r, -n, F(0), F(0)], [-n, F(1), F(0), F(0)], [F(0), F(0), F(-1), F(0)],
            [F(0), F(0), F(0), F(-1)]]


def det(Mx):
    n = len(Mx)
    if n == 1:
        return Mx[0][0]
    return sum((-1) ** j * Mx[0][j] * det([row[:j] + row[j + 1:] for row in Mx[1:]])
               for j in range(n) if Mx[0][j])


def sig(Mx):
    return GA.congruence_signature([[F(x) for x in row] for row in Mx])


def congr(T, Mx):
    """T M T^t: the Gram on the frame whose rows are T."""
    n = len(Mx)
    TM = [[sum(T[i][k] * Mx[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    return [[sum(TM[i][k] * T[j][k] for k in range(n)) for j in range(n)] for i in range(n)]


def check_gram_and_determinant_for_every_coefficient():
    premise(GAUGE)
    ok = True
    for s, beta in SAMPLES:
        r, n = s * s, s * beta
        ok = ok and all(GA.dot(GA.gen(i), hbT(beta, GA.gen(j)), S13) == GA.dot(hb(beta, GA.gen(i)), GA.gen(j), S13)
                        for i in range(4) for j in range(4))
        G = gram_of(beta, wframe(s))
        ok = ok and G == model(n, r) and det(G) == -r and sig(G) == (1, 3, 0)
        # unweighted block on (dt, dr) and its inverse, the line element dt^2 - (dr + beta dt)^2
        B = [row[:2] for row in gram_of(beta, [UP[0], UP[1]])]
        ok = ok and B == [[1, -beta], [-beta, beta * beta - 1]]
        ok = ok and GA.mat_mul(B, [[1 - beta * beta, -beta], [-beta, F(-1)]]) == [[1, 0], [0, 1]]
    # pinned instance: s = 2/3, beta = 3/2 gives n = 1, r = 4/9
    G = gram_of(F(3, 2), wframe(F(2, 3)))
    ok = ok and G[0][:2] == [F(5, 9), F(-1)] and G[1][:2] == [F(-1), F(1)] and det(G) == F(-4, 9)
    horizon = [x for x in SAMPLES if x[1] == 1]
    ok = ok and len(horizon) == 4 and all(det(gram_of(b, wframe(s))) == -s * s != 0 for s, b in horizon)
    GA.check("(3a) for hb = 1 - beta P with any beta: Gram on (rho, dt, mu_1, mu_2) is [[n^2 - r, -n], [-n, 1]] "
             "+ diag(-1, -1) with n = sqrt(r) beta, det G = -r, signature (1,3) at every r > 0, horizon loci "
             "beta = 1 included; the inverse of the (dt, dr) block is [[1 - beta^2, -beta], [-beta, -1]]", ok)
    return ok


def check_wall_data_and_jacobi_formula():
    premise(GAUGE)
    premise(T3)
    premise(SPLIT)
    ok = True
    for n0 in [F(1), F(5, 4), F(3, 7), F(2)]:
        G0 = model(n0, F(0))
        ker = GA.field_kernel(G0)
        ok = ok and GA.field_rank(G0) == 3 and len(ker) == 1
        ok = ok and ker[0][1] == n0 * ker[0][0] and ker[0][0] != 0 and ker[0][2] == ker[0][3] == 0
        V1 = [[G0[i][j] for j in (0, 2, 3)] for i in (0, 2, 3)]
        ok = ok and V1 == [[n0 * n0, 0, 0], [0, -1, 0], [0, 0, -1]] and sig(V1) == (1, 2, 0)
        # frame (k, rho, mu_1, mu_2), k = rho + n0 dt, at constant n = n0 and r of either sign
        T = [[F(1), n0, F(0), F(0)], [F(1), F(0), F(0), F(0)], [F(0), F(0), F(1), F(0)], [F(0), F(0), F(0), F(1)]]
        for r in [F(-3), F(-1, 2), F(0), F(1, 4), F(2)]:
            Gk = congr(T, model(n0, r))
            ok = ok and Gk[0][0] == -r and Gk[0][1] == -r and Gk[1][1] == n0 * n0 - r
            G1 = [row[1:] for row in Gk[1:]]
            # Jacobi: d/dr det = det(G_1 at the wall) * d/dr G(k, k), both sides exact (det is linear in r)
            G1wall = [row[1:] for row in congr(T, model(n0, F(0)))[1:]]
            ok = ok and det(G1wall) == n0 * n0 and det(Gk) == det(G1wall) * Gk[0][0] == -r * n0 * n0
            # Schur complement of the surviving block: det G / det G_1, of the sign of -r near the wall
            if det(G1) != 0:
                schur = Gk[0][0] - Gk[0][1] * Gk[0][1] / G1[0][0]
                ok = ok and schur == det(Gk) / det(G1) == -r * n0 * n0 / (n0 * n0 - r)
    # smoothness in s is needed: [[0, u], [u, 0]] with s = u^2 has det -s and corank two at s = 0
    for u in [F(0), F(1, 3), F(-2), F(5, 2)]:
        Z = [[F(0), u], [u, F(0)]]
        ok = ok and det(Z) == -u * u and GA.field_rank(Z) == (2 if u else 0)
    for s, beta in SAMPLES:
        n = s * beta
        k = GA.add(wframe(s)[0], GA.scal(n, wframe(s)[1]))
        ok = ok and GA.dot(hbT(beta, k), hbT(beta, k), S13) == -s * s
    GA.check("(3b) at r = 0: rank 3, radical k = rho + n_0 dt, quotient form diag(n_0^2, -1, -1) of signature "
             "(1,2); G(rho + n dt, rho + n dt) = -r at every sample; on the frame (k, rho, mu) det = -r n_0^2 "
             "= det(G_1 at the wall) * (-r) (Jacobi), and the Schur complement is det G / det G_1; [[0, u], [u, 0]] has det -u^2 and rank 0 at u = 0", ok)
    return ok


def sqrt_series(m, lam, N):
    """n(r) = sqrt(m^2 + lam r^3) = m (1 + (lam / m^2) r^3)^(1/2), exact, to order N in r."""
    a = [F(0)] * (N + 1)
    a[0] = F(1)
    a[3] = lam / (m * m)
    return [m * c for c in GA.ps_pow_rat(a, F(1, 2), N)]


def check_cosmological_constant_of_either_sign():
    premise(GAUGE)
    premise(SCHW)
    ok = True
    N = 9
    for m, lam in [(F(1), F(1, 3)), (F(5, 4), F(-2)), (F(3, 7), F(1, 5)), (F(2), F(-1, 7))]:
        n = sqrt_series(m, lam, N)
        n2 = GA.ps_mul(n, n, N)
        want = [F(0)] * (N + 1)
        want[0], want[3] = m * m, lam
        ok = ok and n2 == want
        # the 2 x 2 block [[n^2 - r, -n], [-n, 1]] as series: determinant -r to the order kept
        a = n2[:]
        a[1] -= 1
        d = [x - y for x, y in zip(a, n2)]
        ok = ok and d == [F(0), F(-1)] + [F(0)] * (N - 1)
        # Schwarzschild's Gram (n = m, the stored theorem) through order r^2; first departure at r^3
        ok = ok and n[:3] == [m, 0, 0] and n[3] == lam / (2 * m) and n[6] == -lam * lam / (8 * m ** 3)
    # exact samples with rational beta: 2M = r (beta^2 - lam r^2) > 0 and n^2 = 2M + lam r^3
    count = 0
    for s, beta in SAMPLES:
        for lam in [F(1, 3), F(-2), F(1, 50)]:
            r = s * s
            twoM = r * (beta * beta - lam * r * r)
            if twoM <= 0:
                continue
            count += 1
            n = s * beta
            G = gram_of(beta, wframe(s))
            ok = ok and n * n == twoM + lam * r ** 3 and G == model(n, r) and det(G) == -r
            ok = ok and 1 - beta * beta == 1 - twoM / r - lam * r * r
    ok = ok and count == 23
    # the stored Schwarzschild Gram is the member n = m
    for m in [F(1), F(5, 4), F(3, 7)]:
        for s in [F(1, 3), F(2, 3), F(3, 2), F(5, 2)]:
            ok = ok and gram_of(m / s, wframe(s)) == [[m * m - s * s, -m, 0, 0], [-m, 1, 0, 0], [0, 0, -1, 0],
                                                      [0, 0, 0, -1]]
    GA.check("(3c) n = sqrt(m^2 + lam r^3) as an exact series: n^2 = m^2 + lam r^3, det of the block = -r, "
             "n = m + (lam / 2m) r^3 - (lam^2 / 8m^3) r^6 + ...; 23 exact samples with rational beta and "
             "2M = r (beta^2 - lam r^2) > 0, lam of both signs; n = m is the stored Schwarzschild Gram", ok)
    return ok


def check_the_double_is_a_tame_wall_with_signature_jump():
    premise(SPLIT)
    premise(INERTIA)
    premise(T3)
    ok = True
    for n in [F(1), F(5, 4), F(3, 7), F(0), F(-2)]:
        for r in [F(-5), F(-1), F(-1, 9)]:
            G = model(n, r)
            ok = ok and det(G) == -r and sig(G) == (2, 2, 0)
            ok = ok and sig([[-x for x in row] for row in G]) == (2, 2, 0)
        for r in [F(1, 9), F(1), F(5)]:
            G = model(n, r)
            ok = ok and det(G) == -r and sig(G) == (1, 3, 0)
            ok = ok and sig([[-x for x in row] for row in G]) == (3, 1, 0)
        ok = ok and sig(model(n, F(0))) == (1, 2, 1)
    # det is the regular defining function: det(r) - det(0) = -r, slope -1, for a varying n as well
    ok = ok and all(det(model(F(1) + r * r * r, r)) == -r for r in [F(-2), F(-1, 3), F(1, 2), F(3)])
    GA.check("(2) the Gram [[n^2 - r, -n], [-n, 1]] + diag(-1, -1) continued to r < 0: det = -r, a simple "
             "zero; signature (1,3) for r > 0, (1,2) with a line of radical at r = 0, (2,2) for r < 0; "
             "-G has (3,1) and (2,2), the two sides of the stored convention", ok)
    return ok


def check_one_sided_limits_agree_with_the_tame_wall_data():
    premise(GAUGE)
    premise(SCHW)
    ok = True
    for n in [F(1), F(5, 4), F(3, 7)]:
        for r in [F(-2), F(-1, 5), F(1, 7), F(3)]:
            B = [[n * n - r, -n], [-n, F(1)]]
            R = [[F(-1), -n], [-n, r - n * n]]                       # claimed r * B^{-1}
            ok = ok and GA.mat_mul(B, R) == [[r, 0], [0, r]]
        R0 = [[F(-1), -n], [-n, -n * n]]
        ok = ok and R0 == [[-a * b for b in (F(1), n)] for a in (F(1), n)] and GA.field_rank(R0) == 1
    for s, beta in SAMPLES:
        r, n = s * s, s * beta
        kr_over_s = GA.add(UP[1], GA.scal(beta, UP[0]))              # dr + beta dt = (rho + n dt) / sqrt r
        fr = [wframe(s)[0], kr_over_s, UP[2], UP[3]]
        G = gram_of(beta, fr)
        ok = ok and G == [[n * n - r, -s, 0, 0], [-s, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]
    ok = ok and sig([[F(9, 16), 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]) == (1, 3, 0)
    GA.check("(3b) one-sided limits: r G^{-1} = -[[1, n], [n, n^2 - r]] on both sides of the double, the rank-one -k (x) k at "
             "r = 0; on (rho, dr + beta dt, mu) the Gram is [[n^2 - r, -sqrt r], [-sqrt r, -1]] + diag(-1, -1), "
             "with limit diag(n_0^2, -1, -1, -1)", ok)
    return ok


def check_regular_centre_gives_the_same_determinant():
    premise(GAUGE)
    ok = True
    # (s, beta, expected (rho, rho) entry n^2 - r, expected (rho, dt) entry -n): the flat field beta = 0 and
    # beta = H r with H = 1/2 (r = 4/9: beta = 2/9, n = 4/27; r = 1: beta = 1/2, n = 1/2)
    rows = [(F(1, 3), F(0), F(-1, 9), F(0)), (F(2, 3), F(0), F(-4, 9), F(0)),
            (F(2, 3), F(2, 9), F(-308, 729), F(-4, 27)), (F(1), F(1, 2), F(-3, 4), F(-1, 2))]
    for s, beta, g00, g01 in rows:
        r = s * s
        G = gram_of(beta, wframe(s))
        ok = ok and G[0][0] == g00 and G[0][1] == g01 and G == model(s * beta, r) and det(G) == -r
        ok = ok and gram_of(beta, [UP[0], UP[1], UP[2], UP[3]])[1][1] == beta * beta - 1
    ok = ok and [x[1] for x in rows[2:]] == [F(1, 2) * x[0] * x[0] for x in rows[2:]]
    G0 = model(F(0), F(0))
    ker = GA.field_kernel(G0)
    ok = ok and GA.field_rank(G0) == 3 and len(ker) == 1 and ker[0][0] != 0 and ker[0][1] == ker[0][2] == ker[0][3] == 0
    ok = ok and sig(G0) == (1, 2, 1)
    ok = ok and sig([[F(0), 0, 0, 0], [0, -1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]) == (0, 3, 1)
    ok = ok and sig(gram_of(F(0), [UP[0], UP[1], UP[2], UP[3]])) == (1, 3, 0)
    GA.check("(3d) n_0 = 0 (the flat field, and beta = H r): the same Gram and det G = -r, radical the frame "
             "covector rho alone, unweighted G(dr, dr) = beta^2 - 1 bounded and the unweighted frame Lorentzian; "
             "the rescaled limit diag(n_0^2, -1, -1, -1) is degenerate at n_0 = 0", ok)
    return ok


def ambient(m, r, munu_pair, bump=F(1)):
    """Ambient Gram of the one-sided completion on (rho, dt, mu_1, mu_2, n_0, n_inf): G + H + coupling,
    transversal u = d_t / m (so rho(u) = 0, dt(u) = 1/m, k(u) = 1), H(n_0, n_inf) = -1."""
    mu, nu = munu_pair
    h = [row[:] + [F(0), F(0)] for row in model(m, r)] + [[F(0)] * 6, [F(0)] * 6]
    h[4][5] = h[5][4] = F(-1)
    for a, au in enumerate([F(0), 1 / m, F(0), F(0)]):
        h[a][4] = h[4][a] = nu * bump * au
        h[a][5] = h[5][a] = mu * bump * au
    return h


def check_completion_on_the_schwarzschild_double():
    premise(SCHW)
    premise(INERTIA)
    ok = True
    for m, pair in [(F(2), (F(1, 2), F(-1))), (F(3, 2), (F(-1, 4), F(2))), (F(2), (F(1), F(-1)))]:
        mu, nu = pair
        c = mu * nu
        for r in [F(0), F(1, 4), F(1), m * m, 2 * m * m, F(10)]:              # beyond r = m^2 as well
            h = ambient(m, r, pair)
            ok = ok and det(h) == r + 2 * c * (r - m * m) / (m * m) and det(h) > 0 and sig(h) == (2, 4, 0)
        # far side of the double: det h is affine in r with a simple zero at r_* < 0 when 2|c| < m^2
        slope = 1 + 2 * c / (m * m)
        rstar = 2 * c / slope
        ok = ok and slope > 0 and rstar < 0 and det(ambient(m, rstar, pair)) == 0
        ok = ok and sig(ambient(m, rstar, pair))[2] == 1
        ok = ok and sig(ambient(m, rstar / 2, pair)) == (2, 4, 0) and sig(ambient(m, 2 * rstar, pair)) == (3, 3, 0)
    ok = ok and 2 * F(-1, 2) / (1 + 2 * F(-1, 2) / 4) == F(-4, 3)     # m = 2, mu nu = -1/2: r_* = -4/3
    GA.check("(4) the ambient form of the one-sided completion on the Schwarzschild double, u = d_t / m, bump 1: "
             "det h = r + 2 mu nu (r - m^2) / m^2; signature (2,4) on 0 <= r <= m^2 for mu nu < 0; on the far "
             "side one simple zero at r_* = 2 mu nu / (1 + 2 mu nu / m^2) < 0, corank one there, signature "
             "(3,3) beyond it", ok)
    return ok
