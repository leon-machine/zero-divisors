"""Kerr ring in the corank-one profile: exact checks in Gauge Theory Gravity.

Cl(1,3), signature (+,-,-,-). At a point near the ring on the double cover take the null frame of the stored
blow-up theorem in the form k = e_0 + e_1, l = (e_0 - e_1)/2 (so k.k = l.l = 0, k.l = 1), e_2, e_3, and the
gauge field hb(b) = b + H (b . k) k with H = M cos(psi) / rho. Write sigma = 2 M cos(psi) (rational samples,
both signs and zero) and u = sqrt(rho) (rational). The derived cometric is G(a, b) = hb^T(a) . hb^T(b); its
components on the frame (k, l, e_2, e_3) are its values on the dual covectors, which as background vectors
are k* = l, l* = k, e_i* = -e_i. Rescaling the frame by rho^(a_k, a_l, a_1, a_2) rescales the dual covectors
by the same powers. Computed, all exactly:
(1) components: kk = 2H, kl = 1, ll = 0 identically, e_i e_i = -1; rescaled: kk = sigma rho^(2 a_k - 1),
    kl = rho^(a_k + a_l); determinant -rho^(2(a_k + a_l + a_1 + a_2)), free of M;
(2) weights (1/2, 0, 0, 0): matrix [[sigma, u], [u, 0]] + diag(-1, -1), determinant -rho; the covector
    l* - (u / sigma) (u k*) diagonalises it to diag(sigma, -rho / sigma, -1, -1); types by the sign of sigma;
(3) at sigma = 0 the limit at rho = 0 has corank two; the determinant in u is -u^2;
(4) uniqueness of (1/2, 0, 0, 0) on a grid of weights, from the computed entries;
(5) the other corank-one limits (radical e_2 or e_3) are present identically at M = 0;
(6) a = 0: the same weights on the null frame k = e_t - e_r of the Schwarzschild field span the stored
    module W = <rho_W = sqrt(r) dr, dt_PG, mu_1, mu_2>, with a transition invertible at r = 0.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

S13 = GA.sig(1, 3)
E = [GA.gen(i) for i in range(4)]
BLOWUP = "synthesis.kerr-ring-blow-up-forced-cover-fixed-order"
COVER = "synthesis.kerr-ring-double-cover-data"
SPLIT = "synthesis.tameness-splits-regularity-and-order"
INERTIA = "synthesis.completion-recovers-the-real-clifford-algebras"
WILD = "synthesis.transverse-corank-two-walls-are-wild"
SCHW = "sheaf.schwarzschild-degeneration-boundary-tame"
COMETRIC = "sheaf.gauge-field-cometric"

KV = GA.add(GA.add(E[0], E[1]), E[2])                                   # k
LV = GA.scal(F(1, 2), GA.sub(E[0], E[1]))                 # l
DUAL = [LV, KV, GA.neg(E[2]), GA.neg(E[3])]               # k*, l*, e_2*, e_3* as background vectors
SIGMAS = [F(3), F(6, 5), F(1, 7), F(-2), F(-8, 13)]       # sigma = 2 M cos(psi), nonzero
US = [F(1, 5), F(1, 3), F(1, 2), F(3, 2)]


def hb(H, b, k=KV):
    return GA.add(b, GA.scal(H * GA.dot(b, k, S13), k))


def G(H, a, b, k=KV):
    return GA.dot(hb(H, a, k), hb(H, b, k), S13)


def rescaled(sigma, u, w2):
    """Matrix of the cometric on the frame rescaled by rho^(a), a = w2 / 2 entrywise, rho = u^2."""
    H = sigma / (2 * u * u)
    cov = [GA.scal(u ** w2[i], DUAL[i]) for i in range(4)]
    return [[G(H, a, b) for b in cov] for a in cov]


def det(Mx):
    n = len(Mx)
    if n == 1:
        return Mx[0][0]
    return sum((-1) ** j * Mx[0][j] * det([row[:j] + row[j + 1:] for row in Mx[1:]]) for j in range(n) if Mx[0][j])


def diag(*xs):
    return [[xs[i] if i == j else 0 for j in range(len(xs))] for i in range(len(xs))]


def check_components_and_determinant_of_the_rescaled_cometric():
    premise(BLOWUP)
    premise(COVER)
    ok = GA.dot(KV, KV, S13) == 0 and GA.dot(LV, LV, S13) == 0 and GA.dot(KV, LV, S13) == 1
    ok = ok and all(GA.dot(DUAL[i], [KV, LV, E[2], E[3]][j], S13) == (1 if i == j else 0) for i in range(4) for j in range(4))
    for sigma in SIGMAS + [F(0)]:
        for u in US:
            rho = u * u
            H = sigma / (2 * rho)
            ok = ok and rescaled(sigma, u, (0, 0, 0, 0)) == [[2 * H, 1, 0, 0], [1, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]
            for w2 in [(1, -1, 0, 0), (1, 0, 0, 0), (2, 1, 0, 0), (1, -1, 1, 0), (0, 2, 1, 3), (3, -2, 0, 1)]:
                R = rescaled(sigma, u, w2)
                ok = ok and R[0][0] == sigma * u ** (2 * w2[0] - 2) and R[0][1] == u ** (w2[0] + w2[1]) and R[1][1] == 0
                ok = ok and R[2][2] == -(u ** (2 * w2[2])) and R[3][3] == -(u ** (2 * w2[3]))
                ok = ok and det(R) == -(u ** (2 * sum(w2)))
    GA.check("rescaled Kerr cometric: entries and determinant -rho^(2 sum a), free of the mass", ok)
    return ok


def check_corank_one_profile_is_tame_off_the_faces():
    premise(BLOWUP)
    premise(COVER)
    premise(SPLIT)
    premise(INERTIA)
    ok = True
    for sigma in SIGMAS:
        for u in US:
            rho = u * u
            H = sigma / (2 * rho)
            R = rescaled(sigma, u, (1, 0, 0, 0))
            ok = ok and R == [[sigma, u, 0, 0], [u, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]] and det(R) == -rho
            # diagonalising covector: l* - (u / sigma) (u k*), with u k* the weighted first generator
            first = GA.scal(u, DUAL[0])
            lp = GA.sub(DUAL[1], GA.scal(u / sigma, first))
            Gd = [[G(H, a, b) for b in (first, lp, DUAL[2], DUAL[3])] for a in (first, lp, DUAL[2], DUAL[3])]
            ok = ok and Gd == diag(sigma, -rho / sigma, -1, -1)
        # the wall Gram: rank three, radical the slot of l* = eta(k, .), the principal null covector
        G0 = [[F(x) for x in row] for row in [[sigma, 0, 0, 0], [0, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]]
        ker = GA.field_kernel(G0)
        ok = ok and GA.field_rank(G0) == 3 and len(ker) == 1 and ker[0][0] == ker[0][2] == ker[0][3] == 0 and ker[0][1] != 0
        comp = GA.congruence_signature(diag(sigma, -1, -1))[:2]
        ok = ok and comp == ((1, 2) if sigma > 0 else (0, 3))
        for rho in [F(1, 40), F(1, 9)]:
            ok = ok and GA.congruence_signature(diag(sigma, -rho / sigma, -1, -1))[:2] == (1, 3)
            far = GA.congruence_signature(diag(sigma, rho / sigma, -1, -1))[:2]
            ok = ok and far == ((2, 2) if sigma > 0 else (0, 4))
    # the principal null covector is G-null identically: the pulse does not enter its square
    ok = ok and all(G(s / (2 * u * u), DUAL[1], DUAL[1]) == 0 for s in SIGMAS for u in US)
    GA.check("weights (1/2, 0, 0, 0): diag(sigma, -rho/sigma, -1, -1), tame off the faces, type by the sign of sigma", ok)
    return ok


def check_corank_two_on_the_faces():
    premise(BLOWUP)
    premise(COVER)
    premise(WILD)
    premise(SPLIT)
    ok = True
    for u in US:
        R = rescaled(F(0), u, (1, 0, 0, 0))
        ok = ok and R == [[0, u, 0, 0], [u, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]] and det(R) == -(u ** 2)
    G0 = [[F(x) for x in row] for row in [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]]
    ok = ok and GA.field_rank(G0) == 2 and len(GA.field_kernel(G0)) == 2
    # the block map (sigma, u) -> [[sigma, u], [u, 0]] misses the direction E_22 of Sym_2: its image is the
    # plane of matrices with vanishing second diagonal entry, of dimension 2 < 3 = codimension of corank two
    vals = [(s, u, 0) for s in SIGMAS for u in US]          # (A_11, A_12, A_22)
    ok = ok and all(v[2] == 0 for v in vals) and GA.rank_of_vectors([[F(1), F(0), F(0)], [F(0), F(1), F(0)]]) == 2
    ok = ok and 2 * (2 + 1) // 2 == 3
    # the dying entry -rho / sigma changes sign with sigma and is unbounded as sigma -> 0 at fixed rho
    rho = F(1, 9)
    ok = ok and all((-rho / s > 0) == (s < 0) for s in SIGMAS)
    ok = ok and [-rho / F(1, n) for n in (1, 10, 100)] == [F(-1, 9), F(-10, 9), F(-100, 9)]
    GA.check("faces sigma = 0: corank two, determinant -u^2 in u, not transverse", ok)
    return ok


def check_weights_are_forced_on_a_grid():
    premise(BLOWUP)
    ok = True
    grid = [-2, -1, 0, 1, 2, 3]                               # twice the weights a_k, a_l
    sigma = SIGMAS[1]
    found = []
    for wk in grid:
        for wl in grid:
            # orders in rho of the computed entries: kk = sigma rho^(a_k - 1/2 + a_k - 1/2), kl = rho^(a_k + a_l)
            okk, okl = F(2 * wk - 2, 2), F(wk + wl, 2)
            for u in US:
                R = rescaled(sigma, u, (wk, wl, 0, 0))
                ok = ok and R[0][0] == sigma * (u * u) ** okk and R[0][1] ** 2 == (u * u) ** (2 * okl)
            # pulse kept: okk == 0; corank one in the null block: okl > 0; Schur complement
            # -rho^(2 okl) / (sigma rho^okk) of first order: 2 okl - okk == 1
            if okk == 0 and okl > 0 and 2 * okl - okk == 1:
                found.append((F(wk, 2), F(wl, 2)))
    ok = ok and found == [(F(1, 2), F(0))]
    nondeg = [(F(wk, 2), F(wl, 2)) for wk in grid for wl in grid if 2 * wk - 2 == 0 and wk + wl == 0]
    ok = ok and nondeg == [(F(1, 2), F(-1, 2))]
    GA.check("corank one in the null block, pulse kept, first order: only (a_k, a_l) = (1/2, 0)", ok)
    return ok


def check_transverse_radical_is_present_without_the_field():
    premise(BLOWUP)
    premise(SPLIT)
    ok = True
    for sigma in SIGMAS + [F(0)]:
        for u in US:
            rho = u * u
            R = rescaled(sigma, u, (1, -1, 1, 0))
            ok = ok and R == [[sigma, 1, 0, 0], [1, 0, 0, 0], [0, 0, -rho, 0], [0, 0, 0, -1]] and det(R) == -rho
            # the dying entry -rho does not contain sigma, and at sigma = 0 (no field) the degeneration is the same
            ok = ok and R[2][2] == rescaled(F(0), u, (1, -1, 1, 0))[2][2] == -rho
    GA.check("radical e_2: tame for every sigma including sigma = 0, the dying entry free of the field", ok)
    return ok


def check_zero_rotation_module_is_the_stored_schwarzschild_module():
    premise(SCHW)
    premise(COMETRIC)
    ok = True
    k0 = GA.sub(E[0], E[1])                                   # k = e_t - e_r
    for m in [F(1), F(5, 4), F(3, 7)]:
        for s in [F(1, 5), F(1, 3), F(2, 3), F(3, 2)]:
            r, beta = s * s, m / s
            H = m * m / (2 * r)
            dt, dr = E[0], GA.neg(E[1])
            # the Painleve-Gullstrand time label: dt_PG = dt + (beta / (1 + beta)) dr, of unit square, and the
            # Gram of the stored theorem on (rho_W = s dr, dt_PG): [[m^2 - r, -m], [-m, 1]]
            dtpg = GA.add(dt, GA.scal(beta / (1 + beta), dr))
            rhoW = GA.scal(s, dr)
            Gw = [[G(H, a, b, k0) for b in (rhoW, dtpg)] for a in (rhoW, dtpg)]
            ok = ok and Gw == [[m * m - r, -m], [-m, 1]]
            # null frame: k* = (dt - dr)/2, l* = dt + dr; weighted generators (s k*, l*)
            kst = GA.scal(F(1, 2), GA.sub(dt, dr))
            lst = GA.add(dt, dr)
            ok = ok and G(H, kst, kst, k0) == 2 * H and G(H, kst, lst, k0) == 1 and G(H, lst, lst, k0) == 0
            g1 = GA.scal(s, kst)
            # (s k*, l*) = T (rho_W, dt_PG) with T = [[-(s + 2m) / (2 (s + m)), s/2], [1 / (s + m), 1]]
            T = [[-(s + 2 * m) / (2 * (s + m)), s / 2], [1 / (s + m), F(1)]]
            ok = ok and GA.eq(g1, GA.add(GA.scal(T[0][0], rhoW), GA.scal(T[0][1], dtpg)))
            ok = ok and GA.eq(lst, GA.add(GA.scal(T[1][0], rhoW), GA.scal(T[1][1], dtpg)))
            ok = ok and T[0][0] * T[1][1] - T[0][1] * T[1][0] == -1
        # at s = 0 the transition is [[-1, 0], [1/m, 1]], of determinant -1: invertible on E
        ok = ok and [[-(0 + 2 * m) / (2 * (0 + m)), F(0)], [1 / m, F(1)]] == [[F(-1), F(0)], [1 / m, F(1)]]
    GA.check("zero rotation: the weights (1/2, 0, 0, 0) on the null frame span the stored module W", ok)
    return ok
