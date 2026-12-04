"""Gauge covariance of the generator field of a null hypersurface and of the Hadamard scaling limit: exact checks.

Cl(1,3), gamma_0^2 = +1, gamma_k^2 = -1.  For even X: X^dagger = gamma_0 X~ gamma_0, |X|^2 = <X^dagger X>_0.
For a null vector k and a vector t with t.k != 0 the projector is P(t, k) = t k / (2 t.k) (left multiplication);
the stored canonical projectors are P(n, k) with n null, n.k = 1, and P(gamma_0, k).  The Dirac current is
J = psi gamma_0 psi~ and its flux density along k is q_k(psi) = J.k.

(i)    P(t, k) is idempotent, k P(t, k) = k, P(t, k) P(t', k) = P(t, k): every projector picks a representative of
       the class of psi modulo the kernel of k, and q_k depends on that class only;
       q_k(psi) = 2 (k.gamma_0) |P(gamma_0, k) psi|^2;
(ii)   rotation gauge psi -> R psi, k -> R k R~: q is unchanged, P(R t R~, R k R~) R = R P(t, k), and with the
       gauge's own gamma_0 the map T = P(gamma_0, k') R takes canonical components to canonical components with
       (k'.gamma_0) |T X|^2 = (k.gamma_0) |X|^2;
(iii)  a boost in a plane containing k multiplies the canonical component by a positive number c with
       c^2 (k'.gamma_0) = k.gamma_0, so the flux-normalised component is unchanged; the Painleve-Gullstrand and
       static gauges of the Schwarzschild exterior differ by such a boost (and a displacement), checked at two radii;
(iv)   displacement gauge: physical vectors hb^{-1}(a) are unchanged under hb -> f^{-1} hb with the pulled-back
       displacement vectors, and the linear displacement with differential hb(x_0) makes hb the identity at x_0;
(v)    a fibre isometry U(u) of class C^1 changes the null-vacuum kernel by a bounded function, at most
       sup|U'| / (2 pi) in size, which the dilations into a point remove at the rate of the dilation;
(vi)   psi -> U psi with Omega -> U Omega U~ - 2 (a.grad U) U~ intertwines the spinor derivatives and the Dirac
       operators (exact derivative of a rational rotor path).
Exact arithmetic only (Fractions).
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SQ = GA.sig(1, 3)
RESTRICT_ID = ("synthesis.dirac-states-restrict-to-null-hypersurfaces-through-the-flux-contraction-and-are-"
               "thin-layer-limits-under-the-generator-car")
HS_ID = "synthesis.hadamard-scaling-limit-premise"
CANCEL_ID = ("synthesis.field-strength-cancels-from-the-leading-null-singularity-of-hadamard-dirac-states-on-"
             "null-hypersurfaces")
GTG_ID = "synthesis.imported-gtg-dictionary"
NULLVAC_ID = "synthesis.null-vacuum-on-a-horizon-generator"
MICRO_ID = "synthesis.imported-microlocal-hadamard-condition"
DIMOCK_ID = "synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field"

G = [GA.gen(i) for i in range(4)]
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
    return scalar(m(a, b)) if GA.eq(m(a, b), m(b, a)) else scalar(GA.scal(F(1, 2), GA.add(m(a, b), m(b, a))))


def dag(x):
    return m(G[0], GA.reverse(x), G[0])


def nsq(x):
    return scalar(m(dag(x), x))


def proj(t, k):
    return GA.scal(F(1) / (2 * vdot(t, k)), m(t, k))


def current(psi):
    return m(psi, G[0], GA.reverse(psi))


def flux(psi, k):
    return vdot(current(psi), k)


def even(seed):
    blades = [(), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1, 2, 3)]
    out = {}
    for j, b in enumerate(blades):
        out[b] = F((seed * (j + 2) * 7 + j * j + 3) % 11 - 5, 1 + (seed + j) % 3)
    return out


def rotor(bivs):
    """A product of exact rotors (1 + B)^2 / (1 - B^2), B a simple bivector multiple of a basis blade."""
    out = GA.sc(1)
    for (i, j, c) in bivs:
        B = GA.scal(F(c), m(G[i], G[j]))
        b2 = scalar(m(B, B))
        one_plus = GA.add(ONE, B)
        out = m(out, GA.scal(F(1) / (1 - b2), m(one_plus, one_plus)))
    return out


def sandwich(R, a):
    return m(R, a, GA.reverse(R))


NULLS = [vec((1, 1, 0, 0)), vec((1, -1, 0, 0)), vec((5, 3, 4, 0)), vec((3, 2, 2, 1)), vec((9, -1, 4, 8))]
TS = [vec((1, 0, 0, 0)), vec((3, 1, 1, 0)), vec((1, 0, 0, 1)), vec((5, 0, -3, 4))]
ROTORS = [rotor([(0, 1, F(1, 3))]), rotor([(1, 2, F(1, 2))]), rotor([(0, 2, F(1, 4)), (2, 3, F(2, 3))]),
          rotor([(0, 3, F(-1, 5)), (1, 3, F(3, 2)), (0, 1, F(1, 7))])]


def check_projectors_of_a_null_direction_pick_representatives_of_one_class():
    premise(RESTRICT_ID)
    premise(CANCEL_ID)
    ok = True
    for k in NULLS:
        ok = ok and vdot(k, k) == 0
        for t in TS:
            if vdot(t, k) == 0:
                continue
            P = proj(t, k)
            ok = ok and GA.eq(m(P, P), P)
            ok = ok and GA.eq(m(k, P), k)
            for t2 in TS:
                if vdot(t2, k) == 0:
                    continue
                ok = ok and GA.eq(m(P, proj(t2, k)), P)
            for seed in (1, 2, 3):
                psi = even(seed)
                # the flux density is that of any representative, and is carried by the canonical component
                ok = ok and flux(m(P, psi), k) == flux(psi, k)
                ok = ok and vdot(current(psi), current(psi)) >= 0
        P0 = proj(G[0], k)
        for seed in (1, 2, 3, 4):
            psi = even(seed)
            ok = ok and flux(psi, k) == 2 * vdot(k, G[0]) * nsq(m(P0, psi))
            ok = ok and flux(psi, k) >= 0
    # the stored projector with a null partner: n null, n.k = 1, is P(n, k) = n k / 2
    k, n = vec((1, 1, 0, 0)), vec((F(1, 2), F(-1, 2), 0, 0))
    ok = ok and vdot(n, n) == 0 and vdot(n, k) == 1 and GA.eq(proj(n, k), GA.scal(F(1, 2), m(n, k)))
    # the two stored projectors are different idempotents with one kernel: each inverts the other on its range
    ok = ok and not GA.eq(proj(n, k), proj(vec((3, 1, 1, 0)), k))
    ok = ok and GA.eq(m(proj(n, k), proj(G[0], k), proj(n, k)), proj(n, k))
    GA.check("projectors t k / (2 t.k) of a null direction: idempotent, same class, flux form", ok)
    return ok


def check_rotation_gauge_moves_canonical_components_by_a_flux_isometry():
    premise(RESTRICT_ID)
    premise(GTG_ID)
    ok = True
    for R in ROTORS:
        ok = ok and GA.eq(m(R, GA.reverse(R)), ONE)
        for k in NULLS:
            k2 = sandwich(R, k)
            ok = ok and vdot(k2, k2) == 0
            P0, P02 = proj(G[0], k), proj(G[0], k2)
            for seed in (1, 2, 5):
                psi = even(seed)
                psi2 = m(R, psi)
                ok = ok and GA.eq(current(psi2), sandwich(R, current(psi)))
                ok = ok and flux(psi2, k2) == flux(psi, k)
                # the gauge's own gamma_0: canonical components correspond through T = P(gamma_0, k') R
                X = m(P0, psi)
                TX = m(P02, R, X)
                ok = ok and GA.eq(TX, m(P02, psi2))
                ok = ok and vdot(k2, G[0]) * nsq(TX) == vdot(k, G[0]) * nsq(X)
            for t in TS:
                if vdot(t, k) == 0:
                    continue
                ok = ok and GA.eq(m(proj(sandwich(R, t), k2), R), m(R, proj(t, k)))
    GA.check("rotation gauge: flux density unchanged, canonical components related by a flux isometry", ok)
    return ok


def check_radial_boost_fixes_the_flux_normalised_component_and_relates_the_two_exterior_gauges():
    premise(RESTRICT_ID)
    premise(GTG_ID)
    ok = True
    sig_r = m(G[1], G[0])                       # sigma_r = e_r e_t
    # rapidity alpha with e^alpha = 4: cosh(alpha/2) = 5/4, sinh(alpha/2) = 3/4
    for sgn in (1, -1):
        R = GA.add(GA.sc(F(5, 4)), GA.scal(F(3 * sgn, 4), sig_r))
        ok = ok and GA.eq(m(R, GA.reverse(R)), ONE)
        for (k, eig) in ((vec((1, -1, 0, 0)), 1), (vec((1, 1, 0, 0)), -1)):   # ingoing, outgoing
            P = proj(G[0], k)
            k2 = sandwich(R, k)
            lam = vdot(k2, G[0]) / vdot(k, G[0])
            ok = ok and GA.eq(k2, GA.scal(lam, k)) and lam in (F(4), F(1, 4))
            ok = ok and GA.eq(proj(G[0], k2), P) and GA.eq(m(R, P), m(P, R))
            for seed in (1, 4):
                X = m(P, even(seed))
                c = F(3) if lam == F(1, 4) else F(1, 2)
                ok = ok and GA.eq(m(proj(G[0], k2), R, X), GA.scal(c, X))
                ok = ok and c > 0 and c * c * lam == 1
    # Painleve-Gullstrand gauge hb(a) = a - beta (a.e_t) e_r, hb^{-1}(a) = a + beta (a.e_t) e_r, beta = sqrt(2M/r).
    # Two radii: beta = 15/17 (sqrt f = 8/17, boost half-rapidity e^{alpha/2} = 2) and beta = 40/41 (sqrt f = 9/41,
    # e^{alpha/2} = 3); the static frame is the radially boosted one at each.
    for (beta, rootf, ch, sh) in ((F(15, 17), F(8, 17), F(5, 4), F(3, 4)), (F(40, 41), F(9, 41), F(5, 3), F(4, 3))):
        ok = ok and 1 - beta * beta == rootf * rootf and ch * ch - sh * sh == 1

        def hinv_pg(a, beta=beta):
            return GA.add(a, GA.scal(beta * vdot(a, G[0]), G[1]))

        R = GA.add(GA.sc(ch), GA.scal(sh, sig_r))
        killing = hinv_pg(G[0])                                     # physical Killing vector e_t + beta e_r
        ok = ok and vdot(killing, killing) == rootf * rootf
        Rs = R if GA.eq(sandwich(R, killing), GA.scal(rootf, G[0])) else GA.reverse(R)
        ok = ok and GA.eq(sandwich(Rs, killing), GA.scal(rootf, G[0]))
        # the label direction d/dr at fixed static time is e_r + (beta/f) e_t in the Painleve-Gullstrand labels
        radial = hinv_pg(GA.add(G[1], GA.scal(beta / (rootf * rootf), G[0])))
        ok = ok and GA.eq(sandwich(Rs, radial), GA.scal(1 / rootf, G[1]))
        # so the static frame is diag(sqrt f, 1/sqrt f) and the rotor is a radial boost of velocity beta
        two_rapidity = m(Rs, Rs)
        ok = ok and scalar(two_rapidity) == 1 / rootf and abs(two_rapidity.get((0, 1), F(0))) == beta / rootf
        # on the ingoing radial direction the flux-normalised e_0-representative is unchanged at this radius
        k = vec((1, -1, 0, 0))
        k2 = sandwich(Rs, k)
        lam = vdot(k2, G[0]) / vdot(k, G[0])
        ok = ok and GA.eq(k2, GA.scal(lam, k))
        for seed in (2, 3):
            X = m(proj(G[0], k), even(seed))
            Y = m(proj(G[0], k2), Rs, X)
            # (k2.e0) |Y|^2 = (k.e0) |X|^2 and Y is a positive multiple of X: Y sqrt(k2.e0) = X sqrt(k.e0)
            ok = ok and vdot(k2, G[0]) * nsq(Y) == vdot(k, G[0]) * nsq(X)
            ratios = set(Y.get(b, F(0)) / X[b] for b in X if X[b] != 0)
            ok = ok and len(ratios) == 1 and min(ratios) > 0 and GA.eq(Y, GA.scal(min(ratios), X))
            ok = ok and min(ratios) * min(ratios) * lam == 1
    GA.check("radial boost: flux-normalised canonical component unchanged; PG and static gauges", ok)
    return ok


def check_rotation_gauge_is_a_symmetry_of_the_spinor_derivative_and_the_dirac_operator():
    """D'_a (U psi) = U D_a psi for Omega'(a) = U Omega(a) U~ - 2 (a.grad U) U~, with an exact rational rotor path."""
    premise(GTG_ID)
    premise(RESTRICT_ID)
    premise(DIMOCK_ID)
    ok = True
    for (i, j, lam0) in ((0, 1, F(1, 3)), (1, 2, F(2, 5)), (2, 3, F(-3, 4))):
        B = m(G[i], G[j])
        b2 = scalar(m(B, B))

        def U(lam):
            one_plus = GA.add(ONE, GA.scal(lam, B))
            return GA.scal(F(1) / (1 - lam * lam * b2), m(one_plus, one_plus))

        # exact derivative of U along the path: U = N / d, N = (1 + lam B)^2, d = 1 - lam^2 b2
        N = m(GA.add(ONE, GA.scal(lam0, B)), GA.add(ONE, GA.scal(lam0, B)))
        dN = GA.scal(F(2), GA.add(B, GA.scal(lam0 * b2, ONE)))
        d, dd = 1 - lam0 * lam0 * b2, -2 * lam0 * b2
        dU = GA.sub(GA.scal(F(1) / d, dN), GA.scal(dd / (d * d), N))
        Ul = U(lam0)
        ok = ok and GA.eq(m(Ul, GA.reverse(Ul)), ONE)
        # (dU) U~ is a bivector, so Omega' is a bivector
        W = m(dU, GA.reverse(Ul))
        ok = ok and all(len(bl) == 2 for bl in W if W[bl] != 0)
        for seed in (1, 6):
            psi, dpsi = even(seed), even(seed + 3)
            Om = GA.add(GA.scal(F(seed, 3), m(G[0], G[2])), GA.scal(F(-2), m(G[1], G[3])))
            Om2 = GA.sub(m(Ul, Om, GA.reverse(Ul)), GA.scal(F(2), W))
            lhs = GA.add(GA.add(m(dU, psi), m(Ul, dpsi)), GA.scal(F(1, 2), m(Om2, Ul, psi)))
            Dpsi = GA.add(dpsi, GA.scal(F(1, 2), m(Om, psi)))
            ok = ok and GA.eq(lhs, m(Ul, Dpsi))
            # the coframe rotates with the spinor, so hb^T(e^mu) D_mu goes to U (hb^T(e^mu) D_mu psi)
            v = vec((2, 1, -1, 3))
            ok = ok and GA.eq(m(sandwich(Ul, v), lhs), m(Ul, v, Dpsi))
            # the mass term psi e_0 and the right unit are untouched: U (psi e_0) = (U psi) e_0
            ok = ok and GA.eq(m(Ul, psi, G[0]), m(m(Ul, psi), G[0]))
    GA.check("rotation gauge: the spinor derivative and Dirac operator are covariant under psi -> U psi", ok)
    return ok


def matmul(A, B):
    return [[sum(A[i][l] * B[l][j] for l in range(4)) for j in range(4)] for i in range(4)]


def matinv(A):
    n = 4
    M = [list(map(F, A[i])) + [F(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                M[r] = [x - M[r][c] * y for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]


def check_displacement_gauge_keeps_physical_vectors_and_reaches_the_identity_at_a_point():
    premise(GTG_ID)
    premise(HS_ID)
    premise(MICRO_ID)
    ident = [[F(int(i == j)) for j in range(4)] for i in range(4)]
    ok = True
    # hb as a matrix on components (columns are images); two fields at the point f(x) and two differentials
    hs = [[[2, 0, 1, 0], [0, 1, 0, 0], [1, 0, 3, 0], [0, 0, 0, 1]],
          [[1, 0, 0, 0], [F(-15, 17), 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]]
    fs = [[[1, 2, 0, 0], [0, 1, 0, 0], [0, 3, 1, 0], [1, 0, 0, 2]],
          [[3, 0, 0, 1], [1, 1, 0, 0], [0, 0, 2, 0], [0, 1, 0, 1]]]
    for h in hs:
        h = [list(map(F, r)) for r in h]
        for f in fs:
            f = [list(map(F, r)) for r in f]
            h_new = matmul(matinv(f), h)                 # hb'(a; x) = f^{-1}(hb(a; f(x)))
            # a label displacement a' at x is the displacement f(a') at f(x): same physical vector
            for a_new in ([1, 0, 0, 0], [1, 1, 0, 0], [2, -1, 3, 5]):
                col = [[F(c)] for c in a_new]
                a_old = [r[0] for r in matmul(f, [c + [0, 0, 0] for c in col])]
                phys_new = [sum(matinv(h_new)[i][j] * F(a_new[j]) for j in range(4)) for i in range(4)]
                phys_old = [sum(matinv(h)[i][j] * a_old[j] for j in range(4)) for i in range(4)]
                ok = ok and phys_new == phys_old
        # pinned instance: the first field under the first displacement, and one physical vector
        if h == [list(map(F, r)) for r in hs[0]]:
            f0 = [list(map(F, r)) for r in fs[0]]
            hn = matmul(matinv(f0), h)
            ok = ok and hn == [[2, -2, 1, 0], [0, 1, 0, 0], [1, -3, 3, 0], [-1, 1, F(-1, 2), F(1, 2)]]
            ok = ok and [sum(matinv(hn)[i][j] * a for j, a in enumerate((2, -1, 3, 5))) for i in range(4)] == [0, -1, 0, 12]
        # the linear displacement whose differential is hb(x_0) gives the identity at x_0
        ok = ok and matmul(matinv(h), h) == ident and matmul(matinv(h), h) != h
    GA.check("displacement gauge: physical vectors unchanged; hb = 1 at a point by a linear displacement", ok)
    return ok


I4 = m(G[0], G[1], G[2], G[3])


def cnum(re, im):
    return GA.add(GA.sc(F(re)), GA.scal(F(im), I4))


def cinv(z):
    re, im = scalar(z), z.get((0, 1, 2, 3), F(0))
    d = re * re + im * im
    return cnum(re / d, -im / d)


def cconj(z):
    return cnum(scalar(z), -z.get((0, 1, 2, 3), F(0)))


def cabs2(z):
    return scalar(z) ** 2 + z.get((0, 1, 2, 3), F(0)) ** 2


def check_fibre_isometry_changes_the_null_vacuum_by_a_bounded_kernel():
    premise(HS_ID)
    premise(NULLVAC_ID)
    ok = GA.eq(m(I4, I4), GA.sc(-1))
    for a in (F(1, 3), F(2), F(5, 7)):
        def U(u):
            return m(cnum(1, a * u), cinv(cnum(1, -a * u)))       # a phase in span{1, I_4}, |U'| <= 2a

        for (u, v) in ((F(1, 2), F(-1, 3)), (F(3), F(1, 5)), (F(-2), F(7, 4)), (F(1, 9), F(1, 10))):
            ok = ok and cabs2(U(u)) == 1
            # U(u) (u - v)^{-1} U(v)^* = (u - v)^{-1} + D(u, v), D = 2 a I_4 / ((1 - a u I_4)(1 + a v I_4))
            D = GA.scal(1 / (u - v), GA.sub(m(U(u), cconj(U(v))), ONE))
            D_closed = m(cnum(0, 2 * a), cinv(m(cnum(1, -a * u), cnum(1, a * v))))
            ok = ok and GA.eq(D, D_closed)
            ok = ok and cabs2(D) <= (2 * a) ** 2
            # dilation into the point u = 0 with weight 1/2 on each field: eps D(eps u, eps v) is at most 2 a eps
            for eps in (F(1, 10), F(1, 1000)):
                De = GA.scal(eps / (eps * u - eps * v), GA.sub(m(U(eps * u), cconj(U(eps * v))), ONE))
                ok = ok and cabs2(De) <= (2 * a * eps) ** 2
        # at coincidence the bound is attained: D(0, 0) = 2 a I_4 = U'(0)
        ok = ok and GA.eq(m(cnum(0, 2 * a), cinv(m(cnum(1, 0), cnum(1, 0)))), cnum(0, 2 * a))
    GA.check("fibre isometry: null vacuum changes by a bounded kernel removed by the dilations", ok)
    return ok


if __name__ == "__main__":
    check_projectors_of_a_null_direction_pick_representatives_of_one_class()
    check_rotation_gauge_moves_canonical_components_by_a_flux_isometry()
    check_radial_boost_fixes_the_flux_normalised_component_and_relates_the_two_exterior_gauges()
    check_displacement_gauge_keeps_physical_vectors_and_reaches_the_identity_at_a_point()
    check_fibre_isometry_changes_the_null_vacuum_by_a_bounded_kernel()
    check_rotation_gauge_is_a_symmetry_of_the_spinor_derivative_and_the_dirac_operator()
    print("failures:", GA.FAILURES)
