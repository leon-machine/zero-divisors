"""Curvature couplings of the linear rung field and the normal pair mixed with the first-order field. Exact checks.

Rung side: c = sum_a (alpha_a v_a + beta_a w_a), alpha, beta in C^2 as Gaussian rationals (the unit is the field
theory's I_4, which commutes with the rung vectors); Q(c) = alpha^T beta, N = (|alpha|^2 + |beta|^2)/2,
m = (|alpha|^2 - |beta|^2)/2; U(2): alpha -> X alpha, beta -> conj(X) beta; real coordinates x_1..x_8 in the basis
a1r a1i a2r a2i b1r b1i b2r b2i, each with kinetic coefficient 1 in (1/2) sum (dx_k)^2; the family point
alpha = 0, beta = (-lam, 0) on the cone Q = 0; the stored D-term potential.

Gravity side: Cl(1,3), signature (+,-,-,-); a symmetric map is a matrix H with h(a) = sum H[m][n] (a.e_m) e_n; the
stored first-order curvature at momentum p is R_p[h](B) = -1/2 p ^ h(B.p), with scalar R_p[h] and Einstein map
G_p[h]. Units 8 pi G = 1. The system with scalars chi_i of masses mu_i (squared) and mixings c_i:
    f0 G_p[h] + 2 (sum_i c_i chi_i) (Q(p) id - P_p) = T,      (Q(p) - mu_i) chi_i + c_i R_p[h] = j_i.

(i)    the real quadratic forms on the rung summand invariant under U(2) form a space of dimension 4, spanned by
       N, m, Re Q, Im Q;
(ii)   at the family point the gradient of F = 2 (xN N + xm m + x8 Re Q + x9 Im Q) lies in three directions:
       the neutral rung unit and the two directions of the normal pair; it vanishes on gauge and charged ones;
(iii)  the stored pure D-term has, at the family point, a Hessian of rank 3 with the normal pair in its kernel
       and outside the gauge orbit; on the cone Q = 0 the normal pair is not a tangent direction;
(iv)   the system is symmetric, vanishes on displacements, has conserved values; its kernel at null momentum has
       dimension 6 plus the number of scalars without a mass;
(v)    the exchange between conserved sources is (B + beta_p tr T1 tr T)/(f0 Q(p)), beta_p = Q S/(f0 + 6 Q S),
       S = sum c_i^2/(Q - mu_i);
(vi)   at null momentum beta_p tends to sigma0^2/(f0 + 6 sigma0^2), sigma0^2 the sum over the scalars without a mass: for the
       pure D-term lam^2 (x8^2 + x9^2); with every mass nonzero it tends to 0;
(vii)  the conformal point (xN, xm, x8, x9) = (1/6, 0, 0, 0): the coupling form is one sixth of the kinetic form on
       each of the eight coordinates, the sum of 1 - 6 xi over the coordinates is 8 (1 - 6 xN) for every coupling
       and 0 there, the only mixing is -lam/6 on the neutral unit, an eigenvector of the pure D-term's Hessian at
       M_Z^2, f0 = 1 - lam^2/6 and beta0 = 0.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

QI = GA.QI
I = GA.QI_I
D = 4
S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(D)]
REC = [scal(ETA[i], E[i]) for i in range(D)]
FIRST_ORDER_ID = ("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-"
                  "and-four-constraints")
WEYL_FLAT_ID = ("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-"
                "is-the-trace-free-channel")
TWO_FRAMES_ID = "synthesis.first-order-field-with-one-scalar-mixing-in-two-frames"
LINEAR_ID = "synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum"
DTERM_ID = "synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus"


# ---------------------------------------------------------------- the rung side
def q(re, im=0):
    return QI(F(re), F(im))


def absq(v):
    return sum((z.re * z.re + z.im * z.im for z in v), F(0))


def Nf(c):
    return (absq(c[0]) + absq(c[1])) / 2


def mf(c):
    return (absq(c[0]) - absq(c[1])) / 2


def Qf(c):
    return c[0][0] * c[1][0] + c[0][1] * c[1][1]


def Gf(c, d):
    return sum((x.conj() * y for x, y in zip(c[0] + c[1], d[0] + d[1])), QI(0)).re / 2


def cadd(c, d, s=F(1)):
    return ([a + b * QI(s) for a, b in zip(c[0], d[0])], [a + b * QI(s) for a, b in zip(c[1], d[1])])


def mv(M, v):
    return [M[i][0] * v[0] + M[i][1] * v[1] for i in range(2)]


def mconj(M):
    return [[M[i][j].conj() for j in range(2)] for i in range(2)]


S1 = [[q(0), q(1)], [q(1), q(0)]]
S2 = [[q(0), q(0, -1)], [q(0, 1), q(0)]]
S3 = [[q(1), q(0)], [q(0), q(-1)]]
ONE2 = [[q(1), q(0)], [q(0), q(1)]]


def rung_gen(sig):
    A = [[I * F(1, 2) * sig[i][j] for j in range(2)] for i in range(2)]
    return lambda c: (mv(A, c[0]), mv(mconj(A), c[1]))


TGEN = [rung_gen(S1), rung_gen(S2), rung_gen(S3)]
YGEN = rung_gen(ONE2)


def moment(c, g):
    h = g(c)
    return Gf(c, ([z * (-I) for z in h[0]], [z * (-I) for z in h[1]]))


def V_D(gg, gp, zeta):
    def V(c):
        mus = [moment(c, t) for t in TGEN]
        my = moment(c, YGEN)
        return (gg * gg * sum(x * x for x in mus) + gp * gp * (my - zeta) ** 2) / 2
    return V


def basis_vec(k):
    al = [q(0), q(0)]
    be = [q(0), q(0)]
    comp = k // 2
    val = q(1) if k % 2 == 0 else q(0, 1)
    if comp < 2:
        al[comp] = val
    else:
        be[comp - 2] = val
    return (al, be)


E8 = [basis_vec(k) for k in range(8)]   # a1r a1i a2r a2i b1r b1i b2r b2i
A1R, A1I, B1R = 0, 1, 4


def vec_of(c):
    return [x for z in c[0] + c[1] for x in (z.re, z.im)]


def line_coeffs(V, c, d):
    """Exact coefficients of the polynomial s -> V(c + s d) (degree <= 4) by interpolation at s = -2..2."""
    pts = [F(k) for k in range(-2, 3)]
    vals = [V(cadd(c, d, p)) for p in pts]
    n = 5
    A = [[p ** j for j in range(n)] + [vals[i]] for i, p in enumerate(pts)]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [v / pv for v in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [a - f * b for a, b in zip(A[r], A[col])]
    return [A[j][n] for j in range(n)]


def grad(V, c):
    return [line_coeffs(V, c, e)[1] for e in E8]


def hessian(V, c):
    d2 = [2 * line_coeffs(V, c, e)[2] for e in E8]
    M = [[F(0)] * 8 for _ in range(8)]
    for i in range(8):
        M[i][i] = d2[i]
        for j in range(i + 1, 8):
            s = 2 * line_coeffs(V, c, cadd(E8[i], E8[j]))[2]
            M[i][j] = M[j][i] = (s - d2[i] - d2[j]) / 2
    return M


def coupling(xN, xm, x8, x9):
    """F(c) = 2 (xN N + xm m + x8 Re Q + x9 Im Q): the curvature coupling function, -1/2 F(c) R in the action."""
    return lambda c: 2 * (xN * Nf(c) + xm * mf(c) + x8 * Qf(c).re + x9 * Qf(c).im)


def family_point(lam):
    return ([q(0), q(0)], [q(-lam), q(0)])


def real_matrix(g):
    """the 8 x 8 real matrix of a generator in the basis E8, columns the images of the basis vectors."""
    cols = [vec_of(g(e)) for e in E8]
    return [[cols[j][i] for j in range(8)] for i in range(8)]


def sym8():
    out = []
    for i in range(8):
        for j in range(i, 8):
            M = [[F(0)] * 8 for _ in range(8)]
            M[i][j] = F(1)
            M[j][i] = F(1)
            out.append(M)
    return out


def form_matrix(Vq):
    """the symmetric matrix of a quadratic form on the eight real coordinates."""
    zero = ([q(0), q(0)], [q(0), q(0)])
    return hessian(Vq, zero)


# (g, g', lam) for the pure D-term; (xN, xm, x8, x9) for the coupling
DSAMPLES = [(F(2, 3), F(1, 2), F(2)), (F(13, 20), F(7, 20), F(3)), (F(1, 2), F(1, 3), F(1))]
XSAMPLES = [(F(1, 6), F(0), F(1, 5), F(-2, 7)), (F(1, 10), F(1, 30), F(0), F(1, 4)), (F(0), F(0), F(3, 8), F(0)),
            (F(1, 7), F(-1, 9), F(0), F(0))]


def level_of_the_vacuum(g, gp, lam):
    """the stored vacuum condition of the pure D-term at the family point: (g^2 + g'^2) lam^2 + 4 g'^2 zeta = 0."""
    return -((g * g + gp * gp) * lam * lam) / (4 * gp * gp)


def check_invariant_quadratic_forms_of_the_rung_summand_are_four():
    premise(DTERM_ID)
    gens = [real_matrix(g) for g in TGEN + [YGEN]]
    basis = sym8()
    rows = []
    for G in gens:
        for i in range(8):
            for j in range(i, 8):
                # (S G + G^T S)_{ij} for each basis form S
                rows.append([sum(Sb[i][k] * G[k][j] + G[k][i] * Sb[k][j] for k in range(8)) for Sb in basis])
    dim = len(basis) - GA.mat_rank(rows)
    ok = len(basis) == 36 and len(rows) == 144 and dim == 4
    # N, m, Re Q, Im Q are invariant and independent
    forms = [form_matrix(Nf), form_matrix(mf), form_matrix(lambda c: Qf(c).re), form_matrix(lambda c: Qf(c).im)]
    for Sm in forms:
        for G in gens:
            ok = ok and all(sum(Sm[i][k] * G[k][j] + G[k][i] * Sm[k][j] for k in range(8)) == 0
                            for i in range(8) for j in range(8))
    ok = ok and GA.mat_rank([[x for row in Sm for x in row] for Sm in forms]) == 4
    # Re Q and Im Q are not invariant under the phase of alpha alone (which the D-term's invariants allow)
    ph = real_matrix(lambda c: ([I * z for z in c[0]], [q(0) * z for z in c[1]]))
    moved = [any(sum(Sm[i][k] * ph[k][j] + ph[k][i] * Sm[k][j] for k in range(8)) != 0
                 for i in range(8) for j in range(8)) for Sm in forms]
    ok = ok and moved == [False, False, True, True]
    GA.check("(i) the real quadratic forms on the eight real coordinates of the rung summand invariant under the "
             "four generators of U(2) form a space of dimension 4 (36 unknowns, 144 conditions), spanned by N, m, "
             "Re Q, Im Q; a phase of alpha alone keeps N and m and moves Re Q and Im Q", ok)
    return ok


def check_gradient_of_the_coupling_at_the_family_point_has_three_directions():
    premise(LINEAR_ID)
    premise(DTERM_ID)
    ok = True
    for _, _, lam in DSAMPLES:
        c0 = family_point(lam)
        orbit = [vec_of(g(c0)) for g in TGEN + [YGEN]]
        ok = ok and GA.mat_rank(orbit) == 3
        for xs in XSAMPLES:
            xN, xm, x8, x9 = xs
            Fc = coupling(*xs)
            gr = grad(Fc, c0)
            want = [F(0)] * 8
            want[A1R] = -2 * lam * x8
            want[A1I] = -2 * lam * x9
            want[B1R] = -2 * lam * (xN - xm)
            ok = ok and gr == want and Fc(c0) == (xN - xm) * lam * lam
            # no component along the gauge orbit
            ok = ok and all(sum(a * b for a, b in zip(gr, o)) == 0 for o in orbit)
            # invariance of F at a generic point, to first order along the generators
            gen_pt = ([q(F(1, 2), -3), q(2, F(1, 3))], [q(-1, F(5, 4)), q(F(3, 7), 2)])
            ok = ok and all(sum(a * b for a, b in zip(grad(Fc, gen_pt), vec_of(g(gen_pt)))) == 0
                            for g in TGEN + [YGEN])
    GA.check("(ii) at the family point alpha = 0, beta = (-lam, 0) the gradient of F = 2 (xN N + xm m + x8 Re Q + "
             "x9 Im Q) is -2 lam (x8, x9, 0, 0, xN - xm, 0, 0, 0): the two directions of the normal pair and the "
             "neutral rung unit, orthogonal to the gauge orbit (rank 3); F = (xN - xm) lam^2 there", ok)
    return ok


def check_pure_d_term_leaves_the_normal_pair_without_a_mass_and_the_cone_removes_it():
    premise(LINEAR_ID)
    premise(DTERM_ID)
    ok = True
    for g, gp, lam in DSAMPLES:
        c0 = family_point(lam)
        V = V_D(g, gp, level_of_the_vacuum(g, gp, lam))
        ok = ok and grad(V, c0) == [F(0)] * 8
        H = hessian(V, c0)
        ok = ok and GA.mat_rank(H) == 3
        ok = ok and H[A1R] == [F(0)] * 8 and H[A1I] == [F(0)] * 8
        NS = lam * lam / 2
        ok = ok and H[B1R][B1R] == (g * g + gp * gp) * NS / 2 and H[2][2] == g * g * NS / 2 == H[3][3]
        orbit = [vec_of(t(c0)) for t in TGEN + [YGEN]]
        ok = ok and all(o[A1R] == 0 and o[A1I] == 0 for o in orbit)
        ok = ok and GA.mat_rank(orbit + [[F(1 if k == A1R else 0) for k in range(8)],
                                         [F(1 if k == A1I else 0) for k in range(8)]]) == 5
        # the cone Q = 0: its tangent at the family point is dQ = -lam (da1r + I da1i) = 0
        dQ = [line_coeffs(lambda c: Qf(c).re, c0, e)[1] for e in E8], [line_coeffs(lambda c: Qf(c).im, c0, e)[1]
                                                                    for e in E8]
        ok = ok and dQ[0] == [-lam, 0, 0, 0, 0, 0, 0, 0] and dQ[1] == [0, -lam, 0, 0, 0, 0, 0, 0]
    GA.check("(iii) for the stored pure D-term at its vacuum level the family point is critical, the Hessian has "
             "rank 3 (the neutral unit at M_Z^2 and the charged pair at M_W^2), its kernel holds the two "
             "directions of the normal pair, which are not on the gauge orbit; the cone Q = 0 has tangent "
             "da1 = 0 there, so the constrained field has no normal pair", ok)
    return ok


# ---------------------------------------------------------------- the gravity side
def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x}


def comps(v):
    return [v.get((i,), F(0)) for i in range(D)]


def dot(a, b):
    return GA.dot(a, b, S)


def mdot(x, y):
    return sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(D))


def Q(k):
    return mdot(k, k)


def g1(x):
    return {b: c for b, c in x.items() if len(b) == 1}


def wedge(a, b):
    return scal(F(1, 2), sub(mul(a, b, S), mul(b, a, S)))


def vdotB(a, B):
    return g1(scal(F(1, 2), sub(mul(a, B, S), mul(B, a, S))))


def apply(H, a):
    out = {}
    for m in range(D):
        am = dot(a, E[m])
        if am == 0:
            continue
        for n in range(D):
            if H[m][n]:
                out = add(out, scal(am * H[m][n], E[n]))
    return out


def outer(x, y):
    return [[F(x[m]) * F(y[n]) + F(y[m]) * F(x[n]) for n in range(D)] for m in range(D)]


def dyad(x):
    return [[F(x[m]) * F(x[n]) for n in range(D)] for m in range(D)]


def idmat():
    return [[F(ETA[m]) if m == n else F(0) for n in range(D)] for m in range(D)]


def zero():
    return [[F(0)] * D for _ in range(D)]


def madd(A, B, c=1):
    return [[A[m][n] + c * B[m][n] for n in range(D)] for m in range(D)]


def mscal(c, A):
    return [[c * x for x in row] for row in A]


def trace(M):
    return sum(ETA[a] * M[a][a] for a in range(D))


def pair(A, B):
    return sum(ETA[a] * ETA[n] * A[a][n] * B[a][n] for a in range(D) for n in range(D))


def mapvec(M, x):
    return comps(apply(M, vec(x)))


def flat(M):
    return [M[m][n] for m in range(D) for n in range(D)]


def sym_basis():
    out = []
    for m in range(D):
        for n in range(m, D):
            H = zero()
            H[m][n] = F(1)
            H[n][m] = F(1)
            out.append(H)
    return out


def unit(j):
    return [1 if i == j else 0 for i in range(D)]


def riem(H, k, B):
    kv = vec(k)
    return scal(F(-1, 2), wedge(kv, apply(H, GA.neg(vdotB(kv, B)))))


def ricci_from_curvature(H, k):
    R = zero()
    for m in range(D):
        img = {}
        for b in range(D):
            img = add(img, vdotB(REC[b], riem(H, k, wedge(E[b], REC[m]))))
        for n in range(D):
            R[m][n] = dot(img, REC[n])
    return R


_RICCI = {}


def ricci_mat(H, k):
    key = tuple(F(x) for x in k)
    if key not in _RICCI:
        _RICCI[key] = [ricci_from_curvature(Hb, k) for Hb in sym_basis()]
    R = zero()
    i = 0
    for m in range(D):
        for n in range(m, D):
            if H[m][n]:
                R = madd(R, _RICCI[key][i], H[m][n])
            i += 1
    return R


def einstein(H, k):
    R = ricci_mat(H, k)
    t = trace(R)
    return [[R[m][n] - (F(1, 2) * t * ETA[m] if m == n else 0) for n in range(D)] for m in range(D)]


def scalar_curv(H, k):
    return trace(ricci_mat(H, k))


def cone(p):
    return madd(mscal(Q(p), idmat()), dyad(p), -1)


def conserved_part(T, p):
    P = madd(idmat(), dyad(p), -1 / Q(p))
    out = zero()
    for m in range(D):
        img = apply(P, apply(T, apply(P, REC[m])))
        for n in range(D):
            out[m][n] = img.get((n,), F(0))
    return out


def field_of(Ssrc, p):
    return mscal(2 / Q(p), madd(Ssrc, idmat(), -F(1, 2) * trace(Ssrc)))


def bilinear(T1, T2):
    return pair(T1, T2) - F(1, 2) * trace(T1) * trace(T2)


def system(H, chis, p, f0, cs, mus):
    u = sum(c * x for c, x in zip(cs, chis))
    Rs = scalar_curv(H, p)
    return (madd(mscal(f0, einstein(H, p)), cone(p), 2 * u),
            [(Q(p) - mu) * x + c * Rs for c, mu, x in zip(cs, mus, chis)])


def pairing(a, b):
    return pair(a[0], b[0]) + 2 * sum(x * y for x, y in zip(a[1], b[1]))


def variables(n):
    out = [(H, [F(0)] * n) for H in sym_basis()]
    for i in range(n):
        out.append((zero(), [F(1 if j == i else 0) for j in range(n)]))
    return out


NULLS = [((1, 0, 0, 1), ((0, 1, 0, 0), (0, 0, 1, 0))),
         ((5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))),
         ((13, 5, 12, 0), ((0, 0, 0, 1), (0, F(12, 13), F(-5, 13), 0)))]
MOMENTA = [(3, 1, 0, 2), (0, 1, 2, 2), (1, 0, 0, 0), (2, 1, 1, 0)]          # Q = 4, -9, 1, 2
GENERIC = [[2, 1, 0, 3], [1, 4, -1, 0], [0, -1, 5, 2], [3, 0, 2, 1]]
GENERIC2 = [[1, 0, 2, 0], [0, 2, 0, 1], [2, 0, 3, 0], [0, 1, 0, 5]]


def rung_constants(lam, xs, mh2, mH2, mA2):
    """f0, the mixings and the masses of the three neutral scalars (a1r, a1i, b1r) for the coupling xs at the
    family point: c_i = (1/2) dF/dx_i, f0 = 1 - F(c0), computed from the coupling function itself."""
    Fc = coupling(*xs)
    c0 = family_point(lam)
    gr = grad(Fc, c0)
    return 1 - Fc(c0), [gr[A1R] / 2, gr[A1I] / 2, gr[B1R] / 2], [mH2, mA2, mh2]


# (lam, coupling, m_h^2, m_H^2, m_A^2): the pure D-term (normal pair without a mass), one mass zero, all massive
MODELS = [(F(1, 2), XSAMPLES[0], F(3), F(0), F(0)),
          (F(1, 3), XSAMPLES[1], F(5), F(7), F(0)),
          (F(1, 2), XSAMPLES[0], F(3), F(6), F(11)),
          (F(1), XSAMPLES[3], F(3), F(0), F(0))]


def check_system_with_the_rung_scalars_is_symmetric_and_its_null_kernel_counts_the_massless_ones():
    premise(FIRST_ORDER_ID)
    premise(TWO_FRAMES_ID)
    ok = True
    counts = []
    for lam, xs, mh2, mH2, mA2 in MODELS:
        f0, cs, mus = rung_constants(lam, xs, mh2, mH2, mA2)
        ok = ok and f0 > 0
        var = variables(3)
        for p in MOMENTA[:2] + [k for k, _ in NULLS]:
            imgs = [system(H, x, p, f0, cs, mus) for H, x in var]
            ok = ok and all(pairing(var[i], imgs[j]) == pairing(var[j], imgs[i]) for i in range(13) for j in range(i))
            ok = ok and all(mapvec(X[0], p) == [0] * 4 for X in imgs)
            for j in range(D):
                X = system(outer(p, unit(j)), [F(0)] * 3, p, f0, cs, mus)
                ok = ok and flat(X[0]) == [0] * 16 and X[1] == [0] * 3
            kernel = 13 - GA.mat_rank([flat(X[0]) + X[1] for X in imgs])
            if Q(p) == 0:
                ok = ok and kernel == 6 + mus.count(0)
                counts.append(kernel)
            else:
                ok = ok and kernel == 4
        for k, (m1, m2v) in NULLS:
            for e in (madd(dyad(m1), dyad(m2v), -1), outer(m1, m2v)):
                X = system(e, [F(0)] * 3, k, f0, cs, mus)
                ok = ok and flat(X[0]) == [0] * 16 and X[1] == [0] * 3
            # a scalar without a mass and with a mixing is in the null kernel only together with a trace part
            # of h: alone it is not
            for i in range(3):
                if mus[i] == 0 and cs[i] != 0:
                    chis = [F(1 if j == i else 0) for j in range(3)]
                    X = system(zero(), chis, k, f0, cs, mus)
                    ok = ok and flat(X[0]) != [0] * 16
                    X = system(mscal(2 * cs[i] / f0, idmat()), chis, k, f0, cs, mus)
                    ok = ok and flat(X[0]) == [0] * 16 and X[1] == [0] * 3
    ok = ok and counts == [8, 8, 8, 7, 7, 7, 6, 6, 6, 8, 8, 8]
    GA.check("(iv) with the three neutral rung scalars and the constants of four models, the system is symmetric "
             "for <h1, h2> + 2 sum chi chi, vanishes on displacements, has conserved values; its kernel has "
             "dimension 4 off the cone and 6 plus the number of scalars without a mass at null momentum (8, 7, "
             "6, 8); such a scalar lies in the kernel with the part (2 c_i/f0) id of h", ok)
    return ok


def exchange_data(lam, xs, mh2, mH2, mA2, p, T, T1):
    f0, cs, mus = rung_constants(lam, xs, mh2, mH2, mA2)
    Ssum = sum(c * c / (Q(p) - mu) for c, mu in zip(cs, mus))
    u = Ssum * trace(T) / (f0 + 6 * Q(p) * Ssum)
    chis = [c * (trace(T) - 6 * Q(p) * u) / (f0 * (Q(p) - mu)) for c, mu in zip(cs, mus)]
    hprime = mscal(1 / f0, field_of(T, p))
    H = madd(hprime, idmat(), 2 * u / f0)
    return f0, cs, mus, Ssum, chis, H


def check_exchange_between_conserved_sources_gains_a_trace_term():
    premise(FIRST_ORDER_ID)
    premise(WEYL_FLAT_ID)
    premise(TWO_FRAMES_ID)
    ok = True
    for lam, xs, mh2, mH2, mA2 in MODELS:
        for p in MOMENTA:
            T = conserved_part([[F(x) for x in row] for row in GENERIC], p)
            T1 = conserved_part([[F(x) for x in row] for row in GENERIC2], p)
            f0, cs, mus, Ssum, chis, H = exchange_data(lam, xs, mh2, mH2, mA2, p, T, T1)
            if any(Q(p) == mu for mu in mus) or f0 + 6 * Q(p) * Ssum == 0:
                ok = False
                continue
            X = system(H, chis, p, f0, cs, mus)
            ok = ok and X[0] == T and X[1] == [0] * 3 and trace(T) != 0 and trace(T1) != 0
            beta = Q(p) * Ssum / (f0 + 6 * Q(p) * Ssum)
            ok = ok and F(1, 2) * pair(T1, H) == (bilinear(T1, T) + beta * trace(T1) * trace(T)) / (f0 * Q(p))
            # one scalar: the stored two-frame value c^2/(f0 + 6 c^2) Q/(Q - m2 f0/(f0 + 6 c^2))
            if cs[0] == 0 and cs[1] == 0:
                c, m2 = cs[2], mus[2]
                zz = 1 + 6 * c * c / f0
                ok = ok and beta == c * c / (f0 * zz) * Q(p) / (Q(p) - m2 / zz)
    GA.check("(v) for four models at four momenta the displayed fields solve the system with conserved sources of "
             "nonzero trace and scalar sources zero, and the exchange is (B(T1, T) + beta_p tr T1 tr T)/(f0 Q(p)) "
             "with beta_p = Q S/(f0 + 6 Q S), S = sum c_i^2/(Q - mu_i); with one mixing scalar it is the stored "
             "two-frame value", ok)
    return ok


def check_null_momentum_residue_holds_the_massless_mixings_of_the_pure_d_term():
    premise(LINEAR_ID)
    premise(TWO_FRAMES_ID)
    premise(FIRST_ORDER_ID)
    ok = True
    limits = []
    for lam, xs, mh2, mH2, mA2 in MODELS:
        f0, cs, mus = rung_constants(lam, xs, mh2, mH2, mA2)
        sig0sq = sum(c * c for c, mu in zip(cs, mus) if mu == 0)
        beta0 = sig0sq / (f0 + 6 * sig0sq)
        limits.append(beta0)
        # beta_p - beta0 = Q(p) f0 S'/((f0 + 6 sig0sq)(f0 + 6 Q S)) with S' the sum over the massive scalars, which
        # is regular at Q = 0: the residue of the exchange at null momentum is (B + beta0 tr tr)/f0
        for qq in (F(1, 7), F(-1, 3), F(1, 1000), F(4), F(-9)):
            if any(qq == mu for mu in mus):
                continue
            Ssum = sum(c * c / (qq - mu) for c, mu in zip(cs, mus))
            Sreg = sum(c * c / (qq - mu) for c, mu in zip(cs, mus) if mu != 0)
            beta = qq * Ssum / (f0 + 6 * qq * Ssum)
            ok = ok and beta - beta0 == qq * f0 * Sreg / ((f0 + 6 * sig0sq) * (f0 + 6 * qq * Ssum))
        ok = ok and 0 <= beta0 < F(1, 6)
        # the pure D-term: sigma0^2 = lam^2 (x8^2 + x9^2)
        if mH2 == 0 and mA2 == 0:
            ok = ok and sig0sq == lam * lam * (xs[2] ** 2 + xs[3] ** 2)
    # model 1: lam = 1/2, x = (1/6, 0, 1/5, -2/7): f0 = 23/24, sigma0^2 = 149/4900
    f0, cs, mus = rung_constants(*MODELS[0][:2], *MODELS[0][2:])
    ok = ok and f0 == F(23, 24) and cs == [F(-1, 10), F(1, 7), F(-1, 12)]
    ok = ok and limits == [F(894, 33539), F(15, 2234), F(0), F(0)]
    # two sources at null momentum with nonzero traces: the trace term is not zero there
    k = (1, 0, 0, 1)
    T = dyad((0, 1, 0, 0))
    T1 = madd(dyad((0, 0, 1, 0)), dyad((0, 1, 0, 0)), 2)
    ok = ok and mapvec(T, k) == [0] * 4 and mapvec(T1, k) == [0] * 4 and trace(T) == -1 and trace(T1) == -3
    ok = ok and bilinear(T1, T) == F(1, 2) and bilinear(T1, T) + limits[0] * 3 == F(38903, 67078)
    GA.check("(vi) beta_p - beta0 is Q(p) times a function regular at Q(p) = 0, with beta0 = sigma0^2/(f0 + 6 sigma0^2) and "
             "sigma0^2 the sum of c_i^2 over the scalars without a mass: 894/33539 and 15/2234 for the two models with "
             "a massless mixing scalar (for the pure D-term sigma0^2 = lam^2 (x8^2 + x9^2)), 0 when every mixing "
             "scalar has a mass or x8 = x9 = 0; 0 <= beta0 < 1/6; on two conserved sources at a null momentum "
             "with traces -1 and -3 the residue is 38903/67078 against the stored 1/2", ok)
    return ok


CONFORMAL = (F(1, 6), F(0), F(0), F(0))
# (g, g', lam) for the conformal point: every lam^2 < 6, so that f0 = 1 - lam^2/6 > 0 as hypothesis (V) asks
CSAMPLES = [(F(2, 3), F(1, 2), F(2)), (F(13, 20), F(7, 20), F(3, 2)), (F(1, 2), F(1, 3), F(1))]


def coupling_form(xs):
    """the symmetric matrix xihat with F(c) = x.xihat.x on the eight real coordinates (half the Hessian of F)."""
    Hm = form_matrix(coupling(*xs))
    return [[Hm[a][b] / 2 for b in range(8)] for a in range(8)]


def check_conformal_point_has_no_mixing_on_the_normal_pair_and_zero_weight_trace():
    premise(LINEAR_ID)
    premise(DTERM_ID)
    ok = True
    # the trace of the coupling form: the forms m, Re Q, Im Q are traceless, so the sum over the eight coordinates
    # of 1 - 6 xi is 8 (1 - 6 xN) whatever xm, x8, x9
    for xs in XSAMPLES + [CONFORMAL, (F(0), F(0), F(0), F(0))]:
        xh = coupling_form(xs)
        ok = ok and sum(1 - 6 * xh[a][a] for a in range(8)) == 8 * (1 - 6 * xs[0])
    xh = coupling_form(CONFORMAL)
    ok = ok and xh == [[F(1, 6) if a == b else F(0) for b in range(8)] for a in range(8)]
    ok = ok and sum(1 - 6 * xh[a][a] for a in range(8)) == 0
    ok = ok and sum(1 - 6 * coupling_form((F(0), F(0), F(0), F(0)))[a][a] for a in range(8)) == 8
    betas = []
    for g, gp, lam in CSAMPLES:
        c0 = family_point(lam)
        Fc = coupling(*CONFORMAL)
        gr = grad(Fc, c0)
        want = [F(0)] * 8
        want[B1R] = -lam / 3
        ok = ok and gr == want and Fc(c0) == lam * lam / 6
        cs = [x / 2 for x in gr]
        ok = ok and cs[A1R] == 0 and cs[A1I] == 0 and cs[B1R] == -lam / 6
        # the mixing vector is an eigenvector of the pure D-term's Hessian with eigenvalue M_Z^2 = (g^2 + g'^2) lam^2/4,
        # so it lies in the range of the mass matrix
        H = hessian(V_D(g, gp, level_of_the_vacuum(g, gp, lam)), c0)
        mz2 = (g * g + gp * gp) * lam * lam / 4
        ok = ok and mz2 != 0 and [sum(H[a][b] * cs[b] for b in range(8)) for a in range(8)] == [mz2 * x for x in cs]
        ok = ok and GA.mat_rank(H + [cs]) == GA.mat_rank(H) == 3
        f0, mix, mus = rung_constants(lam, CONFORMAL, mz2, F(0), F(0))
        ok = ok and f0 == 1 - lam * lam / 6 and mix == [F(0), F(0), -lam / 6]
        sig0sq = sum(c * c for c, mu in zip(mix, mus) if mu == 0)
        betas.append(sig0sq / (f0 + 6 * sig0sq))
        # one step off the point along Re Q or Im Q brings the third state back
        for off in ((F(1, 6), F(0), F(1, 5), F(0)), (F(1, 6), F(0), F(0), F(-2, 7))):
            f1, mix1, mus1 = rung_constants(lam, off, mz2, F(0), F(0))
            s1 = sum(c * c for c, mu in zip(mix1, mus1) if mu == 0)
            ok = ok and f1 == f0 and s1 == lam * lam * (off[2] ** 2 + off[3] ** 2) != 0
    ok = ok and betas == [F(0), F(0), F(0)]
    # sample values of f0 = 1 - lam^2/6 at lam = 2, 3/2, 1, all positive: the samples lie inside hypothesis (V)
    ok = ok and [1 - lam * lam / 6 for _, _, lam in CSAMPLES] == [F(1, 3), F(5, 8), F(5, 6)]
    ok = ok and all(lam * lam < 6 for _, _, lam in CSAMPLES)
    GA.check("(vii) at the conformal point (1/6, 0, 0, 0) the coupling form is (1/6) x identity on the eight real "
             "coordinates; the sum of 1 - 6 xi over them is 8 (1 - 6 xN) for every coupling, 0 there and 8 at the "
             "tree point; the gradient of F at the family point is -lam/3 on the neutral unit alone, the mixing "
             "-lam/6 is an eigenvector of the pure D-term's Hessian at M_Z^2, f0 = 1 - lam^2/6, sigma0^2 = 0 and "
             "beta0 = 0; with x8 or x9 switched on sigma0^2 = lam^2 (x8^2 + x9^2) again", ok)
    return ok
