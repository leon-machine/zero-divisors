"""One-loop running of the four curvature couplings of the linear rung field: exact checks.

The rung field c = sum_a (alpha_a v_a + beta_a w_a) in Cl(3,5) (spacetime and the two rung planes), coefficients in
span{1, I4}; eight real components phi = (Re a4, Im a4, Re a5, Im a5, Re b4, Im b4, Re b5, Im b5), kinetic
coefficient one. The slot generators T1, T2, T3, Y are commutators with rung bivectors, built in the GA engine;
Q(c) = c^2 is read off the GA product. Invariant quadratic forms: N, m, Re Q, Im Q. Curvature coupling
F(phi) = phi.xihat.phi = 2(xi_N N + xi_m m + xi_8 Re Q + xi_9 Im Q); U = V + (1/2) Rs F with Rs the curvature
scalar (Rs = 6 on the Einstein static field of unit radius); Xhat = xihat - 1/6.

(1) A family of modes with squared frequency k^2 + mu and multiplicity k^2 - s^2 has
    (k^2 - s^2) sqrt(k^2 + mu) = k^3 + (mu/2 - s^2) k - (mu^2 + 4 s^2 mu)/(8 k) + ...; the 1/k coefficient is the
    logarithm of the regulated zero-point sum, the L^2 coefficient -(mu/2 + s^2) int x f gives the stored weights.
(2) Gauge parameter one, a constant value phi: time component, exact part and the eight scalars of one harmonic
    form a 16 x 16 block whose determinant is det(p^2 + M_V^2) det(p^4 + p^2 S + G S) / p^8, p^2 = omega^2 + kappa^2,
    S = V'' + Rs xihat, G = sum g_A^2 (t_A phi)(t_A phi)^T. Power sums: tr M_V^2 + tr S, tr M_V^4 + tr S^2 - 2 tr(G S).
(3) Static logarithm B = tr(V'' + Rs Xhat)^2 + 3 tr M_V^4 + Rs tr M_V^2 - 2 tr(G (V'' + Rs xihat))
    - 2 tr[(M_F M_F^dag)^2 + (Rs/6) M_F M_F^dag]; with the kinetic logarithm at gauge parameter one,
    gamma_1 = Y2 + 2 sum g_A^2 t_A t_A:
       (1/2) B + phi.gamma_1.grad U = beta_V(stored, Landau) + (Rs/2)[2 tr(V'' Xhat) + 2 phi.gamma_0.Xhat.phi]
                                      + (Rs^2/2) tr Xhat^2,   gamma_0 = Y2 + 3 sum g_A^2 t_A t_A.
(3'') The same gauge and scalar part of B from the stored heat-kernel coefficient a_4 applied to the block of
    vectors and scalars with the mixing read as a connection, on the flat and on the Einstein static field.
(3') The kinetic logarithm on the flat field by the stored extension rule: coefficient 2 for the gauge loop.
(4) The linear system 16 pi^2 dX/dt = L X on X = (xi_N - 1/6, xi_m, xi_8, xi_9), its closed form, the D-term
    point, the slope of xi_8 + I4 xi_9 at the tree reading.
(5) The sign of the departure: the identity behind the cone criterion, the frozen-coupling instance at the stored
    weak-scale inputs, the tilt window.
Exact arithmetic throughout (Fractions, Gaussian rationals).
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations

import GA
from tp_premise import premise

QI = GA.QI

CURV_ID = "synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field"
CLOSURE_ID = "synthesis.one-loop-closure-of-the-rung-field-d-term-action-and-the-two-family-couplings"
DTERM_ID = "synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus"
LINEAR_ID = "synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum"
ATTACH_ID = "synthesis.attachment-modules-give-sakharov-weights-cancelling-at-three-separate-generations"
KREIN_ID = "synthesis.krein-quartet-drops-from-the-induced-einstein-hilbert-coefficient-only-under-a-regulator-that-treats-it-alike"
HEAT_ID = "synthesis.imported-heat-kernel-coefficients-and-background-field-gauge"
POLAR_ID = "synthesis.one-loop-vacuum-polarisation-extends-without-a-regulator-and-ward-preserving-extensions-differ-only-by-the-renormalisation-constants"
FORMULA_ID = "synthesis.imported-general-quartic-running-and-two-doublet-renormalisation-group-equations"
RUNNING_ID = "synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch"
TILT_ID = "synthesis.kasner-approach-coupled-modes-reach-measured-tilt-only-by-a-fitted-curvature-coupling"
TREE_ID = "synthesis.tree-level-curvature-couplings-stay-blue-at-the-isotropic-kasner-point"

# ---------------------------------------------------------------- Clifford setting (as in the stored closure check)
SQ = GA.sig(1, 3) + (F(1), F(-1), F(1), F(-1))


def mul(x, y):
    return GA.mul(x, y, SQ)


I4 = mul(mul(GA.gen(0), GA.gen(1)), mul(GA.gen(2), GA.gen(3)))
VV = {4: GA.scal(F(1, 2), GA.add(GA.gen(4), GA.gen(5))), 5: GA.scal(F(1, 2), GA.add(GA.gen(6), GA.gen(7)))}
WW = {4: GA.scal(F(1, 2), GA.sub(GA.gen(4), GA.gen(5))), 5: GA.scal(F(1, 2), GA.sub(GA.gen(6), GA.gen(7)))}


def cnum(re, im):
    return GA.add(GA.sc(re), GA.scal(im, I4))


def field_of(phi):
    parts = []
    for j, a in enumerate((4, 5)):
        parts.append(mul(cnum(phi[2 * j], phi[2 * j + 1]), VV[a]))
        parts.append(mul(cnum(phi[4 + 2 * j], phi[5 + 2 * j]), WW[a]))
    return GA.add(*parts)


def split(x):
    ib = tuple(range(4))
    if any(b not in ((), ib) for b, v in x.items() if v != 0):
        raise ValueError("not in span{1, I4}")
    return x.get((), F(0)), x.get(ib, F(0)) / I4[ib]


def coeffs_of(c):
    out = []
    for a in (4, 5):
        out.extend(split(GA.add(mul(WW[a], c), mul(c, WW[a]))))
    for a in (4, 5):
        out.extend(split(GA.add(mul(VV[a], c), mul(c, VV[a]))))
    return [F(x) for x in out]


E8 = [[F(1) if i == j else F(0) for i in range(8)] for j in range(8)]
B4 = GA.sub(mul(VV[4], WW[4]), GA.sc(F(1, 2)))
B5 = GA.sub(mul(VV[5], WW[5]), GA.sc(F(1, 2)))
BIV = {
    "T1": GA.scal(F(1, 2), mul(I4, GA.add(mul(VV[4], WW[5]), mul(VV[5], WW[4])))),
    "T2": GA.scal(F(1, 2), GA.sub(mul(VV[4], WW[5]), mul(VV[5], WW[4]))),
    "T3": GA.scal(F(1, 2), mul(I4, GA.sub(B4, B5))),
    "Y": GA.scal(F(1, 2), mul(I4, GA.add(B4, B5))),
}
NAMES = ("T1", "T2", "T3", "Y")


def gen_matrix(name):
    cols = [coeffs_of(GA.sub(mul(BIV[name], field_of(E8[j])), mul(field_of(E8[j]), BIV[name]))) for j in range(8)]
    return [[cols[j][i] for j in range(8)] for i in range(8)]


def qform():
    QR = [[F(0)] * 8 for _ in range(8)]
    QIm = [[F(0)] * 8 for _ in range(8)]
    fs = [field_of(E8[j]) for j in range(8)]
    for i in range(8):
        for j in range(8):
            s, t = split(GA.scal(F(1, 2), GA.add(mul(fs[i], fs[j]), mul(fs[j], fs[i]))))
            QR[i][j], QIm[i][j] = s, t
    return QR, QIm


_SETTING = []


def setting():
    """(the four form matrices Nhat, mhat, ReQ, ImQ with phi.Bhat.phi = B(phi); the four generators)."""
    if not _SETTING:
        QR, QIm = qform()
        Nh = [[F(1, 2) if i == j else F(0) for j in range(8)] for i in range(8)]
        mh = [[(F(1, 2) if i < 4 else F(-1, 2)) if i == j else F(0) for j in range(8)] for i in range(8)]
        _SETTING.append(([Nh, mh, QR, QIm], [gen_matrix(n) for n in NAMES]))
    return _SETTING[0]


# ---------------------------------------------------------------- linear algebra
def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def trp(a, b):
    return sum(a[i][j] * b[j][i] for i in range(len(a)) for j in range(len(b)))


def quad(M, phi):
    return sum(M[i][j] * phi[i] * phi[j] for i in range(8) for j in range(8) if M[i][j] != 0)


def det(M):
    M = [r[:] for r in M]
    n, d = len(M), F(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return F(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            if M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return d


def solve4(rows, rhs):
    """Coefficients of rhs in four independent columns (exact elimination); None if rhs is outside their span."""
    aug = [r + [x] for r, x in zip(rows, rhs)]
    if GA.rank_of_vectors(rows) != len(rows[0]) or GA.rank_of_vectors(aug) != len(rows[0]):
        return None
    m, n = [r[:] for r in aug], len(rows[0])
    for col in range(n):
        piv = next(r for r in range(col, len(m)) if m[r][col] != 0)
        m[col], m[piv] = m[piv], m[col]
        m[col] = [x / m[col][col] for x in m[col]]
        for r in range(len(m)):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [x - f * y for x, y in zip(m[r], m[col])]
    return [m[i][n] for i in range(n)]


# ---------------------------------------------------------------- the potential
def invariants(phi, QR, QIm):
    A = sum(x * x for x in phi[:4])
    Bn = sum(x * x for x in phi[4:])
    rq, iq = quad(QR, phi), quad(QIm, phi)
    return [A * A, Bn * Bn, A * Bn, A * rq, A * iq, Bn * rq, Bn * iq, rq * rq - iq * iq, 2 * rq * iq, rq * rq + iq * iq]


_TENSORS = {}


def tensor_of(k):
    """lam_abcd = d^4 V by polarisation, for the ten-invariant quartic with coefficients k."""
    key = tuple(k)
    if key not in _TENSORS:
        forms, _ = setting()

        def V(phi):
            return sum(c * p for c, p in zip(k, invariants(phi, forms[2], forms[3])) if c != 0)
        lam = {}
        for idx in combinations_with_replacement(range(8), 4):
            tot = F(0)
            for mask in range(16):
                vec = [F(0)] * 8
                for b in range(4):
                    if mask >> b & 1:
                        vec[idx[b]] += 1
                sgn = -1 if (4 - bin(mask).count("1")) % 2 else 1
                tot += sgn * V(vec)
            for p in set(permutations(idx)):
                lam[p] = tot
        _TENSORS[key] = lam
    return _TENSORS[key]


_DERIVS = {}


def derivs(lam, phi):
    """V'' (matrix) and grad V at phi for a homogeneous quartic with fourth derivative lam."""
    key = (id(lam), tuple(phi))
    if key not in _DERIVS:
        V2 = [[sum(lam[(e, f, a, b)] * phi[a] * phi[b] for a in range(8) for b in range(8) if phi[a] != 0 and phi[b] != 0) / 2
               for f in range(8)] for e in range(8)]
        grad = [sum(V2[e][a] * phi[a] for a in range(8)) / 3 for e in range(8)]
        _DERIVS[key] = (V2, grad)
    return _DERIVS[key]


def d_point(g, gp):
    s, t = g * g, gp * gp
    return [(s + t) / 32, (s + t) / 32, (s - t) / 16, F(0), F(0), F(0), F(0), F(0), F(0), -s / 8]


# ---------------------------------------------------------------- the family coupling (covariant: y on c, yt on c*)
FERM = [("q", 0, c) for c in range(3)] + [("q", 1, c) for c in range(3)] + [("u", c) for c in range(3)] + [("d", c) for c in range(3)]
FI = {f: i for i, f in enumerate(FERM)}
Z = QI(0)


def yukawa(phi, y, yt):
    """Complex symmetric Weyl mass matrix of eps(q, alpha y + conj(beta) yt) u^c - (q.(beta y + conj(alpha) yt)) d^c."""
    al = [QI(phi[0], phi[1]), QI(phi[2], phi[3])]
    be = [QI(phi[4], phi[5]), QI(phi[6], phi[7])]
    p = [al[i] * y + be[i].conj() * yt for i in range(2)]
    r = [be[i] * y + al[i].conj() * yt for i in range(2)]
    M = [[Z] * 12 for _ in range(12)]
    for c in range(3):
        terms = [(("q", 0, c), ("u", c), p[1]), (("q", 1, c), ("u", c), -p[0]),
                 (("q", 0, c), ("d", c), -r[0]), (("q", 1, c), ("d", c), -r[1])]
        for f1, f2, co in terms:
            M[FI[f1]][FI[f2]] = M[FI[f1]][FI[f2]] + co
            M[FI[f2]][FI[f1]] = M[FI[f2]][FI[f1]] + co
    return M


_FTR = {}


def fermion_traces(phi, y, yt):
    """tr M_F M_F^dag and tr (M_F M_F^dag)^2 at phi."""
    key = (tuple(phi), y.re, y.im, yt.re, yt.im)
    if key not in _FTR:
        _FTR[key] = _fermion_traces(phi, y, yt)
    return _FTR[key]


def _fermion_traces(phi, y, yt):
    M = yukawa(phi, y, yt)
    MM = [[sum((M[i][k] * M[j][k].conj() for k in range(12) if M[i][k] != Z and M[j][k] != Z), Z) for j in range(12)] for i in range(12)]
    t1 = sum((MM[i][i] for i in range(12)), Z)
    t2 = sum((MM[i][j] * MM[j][i] for i in range(12) for j in range(12)), Z)
    if t1.im != 0 or t2.im != 0:
        raise ValueError("trace not real")
    return t1.re, t2.re


_Y2 = {}


def y2_matrix(y, yt):
    """Y2_ab = (1/2) Tr(Y^a^dag Y^b + Y^b^dag Y^a), Y^a = M_F(e_a): the stored form, phi.Y2.phi = tr M_F M_F^dag."""
    key = (y.re, y.im, yt.re, yt.im)
    if key not in _Y2:
        Ys = [yukawa(E8[a], y, yt) for a in range(8)]
        nz = [[(i, j) for i in range(12) for j in range(12) if Ys[a][i][j] != Z] for a in range(8)]
        out = [[F(0)] * 8 for _ in range(8)]
        for a in range(8):
            for b in range(a, 8):
                v = sum((Ys[a][i][j].conj() * Ys[b][i][j] for i, j in nz[a] if Ys[b][i][j] != Z), Z).re
                out[a][b] = out[b][a] = v
        _Y2[key] = out
    return _Y2[key]


def gamma(coef, gc, Y2):
    """Y2 + coef sum_A g_A^2 t_A t_A (coef = 3: the stored Landau form; coef = 2: gauge parameter one)."""
    _, gens = setting()
    G = [[sum(coef * gc[A] ** 2 * sum(gens[A][i][m_] * gens[A][m_][j] for m_ in range(8)) for A in range(4)) for j in range(8)] for i in range(8)]
    return [[Y2[i][j] + G[i][j] for j in range(8)] for i in range(8)]


def gauge_data(phi, gc):
    """N (4 x 8, rows g_A t_A phi), M_V^2 = N N^T (4 x 4), G = N^T N (8 x 8)."""
    _, gens = setting()
    N = [[gc[A] * sum(gens[A][a][j] * phi[j] for j in range(8)) for a in range(8)] for A in range(4)]
    NNt = [[sum(N[A][a] * N[Bq][a] for a in range(8)) for Bq in range(4)] for A in range(4)]
    G = [[sum(N[A][a] * N[A][b] for A in range(4)) for b in range(8)] for a in range(8)]
    return N, NNt, G


def xi_matrix(xi):
    forms, _ = setting()
    return [[2 * sum(xi[j] * forms[j][a][b] for j in range(4)) for b in range(8)] for a in range(8)]


# ---------------------------------------------------------------- sample data (inputs; the checks pin the outputs)
POINTS = [[F(1), F(-2), F(3, 2), F(1, 3), F(-1), F(2, 5), F(1, 2), F(-3, 4)],
          [F(2), F(1), F(-1, 2), F(3), F(1, 4), F(-1), F(5, 3), F(1)],
          [F(-1, 3), F(1, 2), F(2), F(-1), F(3), F(1, 7), F(-2), F(1, 5)],
          [F(3, 4), F(0), F(-1), F(2, 3), F(1, 2), F(-5, 2), F(1), F(2)],
          [F(1), F(1), F(0), F(-2), F(2), F(-1, 3), F(1, 2), F(1)],
          [F(-2), F(1, 4), F(1), F(1), F(0), F(3), F(-1), F(1, 2)]]
VACUUM = [F(0), F(0), F(0), F(0), F(-3), F(0), F(0), F(0)]
K_GEN = [F(1, 3), F(-2, 5), F(1, 2), F(3, 7), F(-1, 4), F(2, 3), F(1, 5), F(-1, 6), F(2, 7), F(5, 4)]
G_GEN, GP_GEN = F(3, 5), F(2, 7)
Y_GEN, YT_GEN = QI(F(2, 3), F(1, 5)), QI(F(-1, 2), F(3, 4))
XI_GEN = [F(2, 7), F(-1, 3), F(3, 5), F(1, 4)]
CONFORMAL = [F(1, 6), F(0), F(0), F(0)]
OMEGA_KAPPA = [(F(1, 2), F(3)), (F(2), F(1, 3)), (F(5, 7), F(5, 7))]
OMEGA_LOW = F(3, 2)
PHI_GEN = POINTS[0]
PHI_TWO = POINTS[:2]
NODES = [F(j) for j in range(1, 22)]
XI_SAMPLES = (F(0), F(1, 6), F(2, 7))
RS_SAMPLES = (F(6), F(5, 2))
K_SAMPLES = (F(2), F(5), F(7, 2))
SPINS2 = [F(0), F(1, 4), F(1)]
MUS = [F(-1), F(2), F(3), F(5), F(-7, 3), F(11, 4)]


def series_coefficients(s2, mu):
    """Coefficients of k^3, k, 1/k in (k^2 - s2) sqrt(k^2 + mu): the series of (1 - s2 x) sqrt(1 + mu x), x = 1/k^2."""
    root = GA.ps_pow_rat([F(1), mu], F(1, 2), 2)
    return GA.ps_mul([F(1), -s2], root, 2)


def static_log(phi, k, gc, y, yt, xi, Rs):
    """The static logarithm B assembled from the spectra on the Einstein static field with curvature scalar Rs
    (unit: the sphere's radius squared is 6/Rs), through the 1/k coefficients of the helicity families:
    scalar-type roots mu of the block (squared frequency k^2 + mu - Rs/6), ghosts at mu = 0 with fermionic sign,
    transverse vectors (s = 1) at M_V^2, Weyl fields (s = 1/2, two states, fermionic sign) at M_F M_F^dag."""
    V2, grad = derivs(tensor_of(k), phi)
    xh = xi_matrix(xi)
    S = [[V2[a][b] + Rs * xh[a][b] for b in range(8)] for a in range(8)]
    _, NNt, G = gauge_data(phi, gc)
    c = Rs / 6
    p1 = tr(NNt) + tr(S)
    p2 = trp(NNt, NNt) + trp(S, S) - 2 * trp(G, S)
    scalar_type = p2 - 2 * c * p1 + 16 * c * c
    ghosts = -8 * c * c
    transverse = 2 * (trp(NNt, NNt) + 4 * c * tr(NNt))
    t1, t2 = fermion_traces(phi, y, yt)
    weyl = -2 * (t2 + c * t1)
    return scalar_type + ghosts + transverse + weyl, V2, grad, xh


def stored_beta_V(phi, k, gc, y, yt):
    """16 pi^2 beta_V of the stored formula (L): (1/2)[tr V''^2 + 3 tr M_V^4 - 2 tr (M_F M_F^dag)^2] + phi.gamma_0.grad V."""
    V2, grad = derivs(tensor_of(k), phi)
    _, NNt, _ = gauge_data(phi, gc)
    _, t2 = fermion_traces(phi, y, yt)
    g0 = gamma(3, gc, y2_matrix(y, yt))
    return (trp(V2, V2) + 3 * trp(NNt, NNt) - 2 * t2) / 2 + sum(phi[a] * g0[a][b] * grad[b] for a in range(8) for b in range(8))


def combination_defect(phi, k, gc, y, yt, xi, Rs, coef):
    """(1/2) B + phi.gamma_coef.grad U - beta_V(stored) - (Rs/2)[2 tr(V'' Xhat) + 2 phi.gamma_0.Xhat.phi]."""
    Bst, V2, grad, xh = static_log(phi, k, gc, y, yt, xi, Rs)
    Y2 = y2_matrix(y, yt)
    g1, g0 = gamma(coef, gc, Y2), gamma(3, gc, Y2)
    gradU = [grad[a] + Rs * sum(xh[a][b] * phi[b] for b in range(8)) for a in range(8)]
    Xh = [[xh[a][b] - (F(1, 6) if a == b else 0) for b in range(8)] for a in range(8)]
    lhs = Bst / 2 + sum(phi[a] * g1[a][b] * gradU[b] for a in range(8) for b in range(8))
    bF = 2 * trp(V2, Xh) + 2 * quad(mm(g0, Xh), phi)
    return lhs - stored_beta_V(phi, k, gc, y, yt) - Rs / 2 * bF, trp(Xh, Xh)


def L_field(k, g, gp, y, yt):
    """The 4 x 4 matrix of X -> 16 pi^2 beta_X on (N, m, Re Q, Im Q), read off the field at the sample points:
    L_ij is the coefficient of 2 B_i in 4 tr(V'' Bhat_j) + 4 phi.gamma_0.Bhat_j.phi. None if it does not close."""
    forms, _ = setting()
    lam = tensor_of(k)
    g0 = gamma(3, [g, g, g, gp], y2_matrix(y, yt))
    rows = [[2 * quad(Bi, p) for Bi in forms] for p in POINTS]
    L = [[None] * 4 for _ in range(4)]
    for j in range(4):
        gB = mm(g0, forms[j])
        rhs = [4 * trp(derivs(lam, p)[0], forms[j]) + 4 * quad(gB, p) for p in POINTS]
        col = solve4(rows, rhs)
        if col is None:
            return None
        for i in range(4):
            L[i][j] = col[i]
    return L


def L_closed(k, g, gp, y, yt):
    """The closed form of the statement."""
    k1, k2, k3, k4, k5, k6, k7, k8, k9, k10 = k
    S = (y.conj() * y + yt.conj() * yt).re
    z = y.conj() * yt
    d0 = 12 * S - F(9, 2) * g * g - F(3, 2) * gp * gp
    return [[d0 + 24 * (k1 + k2) + 16 * k3 + 8 * k10, 24 * (k1 - k2), 12 * (k4 + k6) + 24 * z.re, 12 * (k5 + k7) + 24 * z.im],
            [24 * (k1 - k2), d0 + 24 * (k1 + k2) - 16 * k3 - 8 * k10, 12 * (k4 - k6), 12 * (k5 - k7)],
            [12 * (k4 + k6) + 24 * z.re, 12 * (k4 - k6), d0 + 8 * k3 + 16 * k10 + 24 * k8, 24 * k9],
            [12 * (k5 + k7) + 24 * z.im, 12 * (k5 - k7), 24 * k9, d0 + 8 * k3 + 16 * k10 - 24 * k8]]


def poly_from_values(xs, ys):
    """Coefficient list (lowest first) of the interpolating polynomial through (xs, ys), exact."""
    coef = [F(0)]
    basis = [F(1)]
    dd = list(ys)
    for i in range(len(xs)):
        coef = GA.padd(coef, [dd[i] * c for c in basis])
        basis = GA.pmul(basis, [-xs[i], F(1)])
        dd = dd[:i + 1] + [(dd[j + 1] - dd[j]) / (xs[j + 1] - xs[j - i]) for j in range(i, len(xs) - 1)]
    return coef


# ---------------------------------------------------------------- checks
def check_zero_point_logarithm_of_a_helicity_family_and_the_stored_weights():
    """(k^2 - s^2) sqrt(k^2 + mu) = k^3 + (mu/2 - s^2) k - (mu^2 + 4 s^2 mu)/(8k) + O(k^-3); the L^2 term of the
    regulated sum is -(mu/2 + s^2) L^2 int x f, which gives the stored weights 1 - 6 xi, 1, -4."""
    premise(ATTACH_ID)
    premise(KREIN_ID)
    grid = all(series_coefficients(s2, mu) == [F(1), mu / 2 - s2, -(mu * mu + 4 * s2 * mu) / 8] for s2 in SPINS2 for mu in MUS)
    pins = (series_coefficients(F(1), F(3))[2] == F(-21, 8) and series_coefficients(F(1, 4), F(2))[2] == F(-3, 4)
            and series_coefficients(F(0), F(5))[2] == F(-25, 8))
    GA.check("the 1/k coefficient of (k^2 - s^2) sqrt(k^2 + mu) is -(mu^2 + 4 s^2 mu)/8 on a grid of 18 cases: "
             "-21/8 at s = 1, mu = 3; -3/4 at s = 1/2, mu = 2; -25/8 at s = 0, mu = 5", grid and pins and len(SPINS2) * len(MUS) == 18)
    # the truncated root squares to k^2 + mu up to k^-4: (k + mu/(2k) - mu^2/(8k^3))^2 - (k^2 + mu) = -mu^3/(8k^4) + mu^4/(64k^6)
    sq = True
    for mu in MUS:
        for kk in K_SAMPLES:
            w = kk + mu / (2 * kk) - mu * mu / (8 * kk ** 3)
            sq &= (w * w - (kk * kk + mu) == -mu ** 3 / (8 * kk ** 4) + mu ** 4 / (64 * kk ** 6))
    GA.check("the truncated frequency k + mu/(2k) - mu^2/(8k^3) squares to k^2 + mu up to -mu^3/(8k^4) + mu^4/(64k^6)", sq)
    # smooth cut-offs f = (1 - x^2)^n vanishing at 1: int_0^1 x^2 f' = -2 int_0^1 x f, so the L^2 coefficient
    # (mu/2 - s^2) int x f + (mu/2) int x^2 f' is -(mu/2 + s^2) int x f
    parts = True
    moments = []
    for n in (2, 3):
        f = [F(1)]
        for _ in range(n):
            f = GA.pmul(f, [F(1), F(0), F(-1)])
        xf = GA.ps_int(GA.pmul([F(0), F(1)], f))
        x2df = GA.ps_int(GA.pmul([F(0), F(0), F(1)], GA.pderiv(f)))
        a, b = GA.peval(xf, F(1)), GA.peval(x2df, F(1))
        parts &= (b == -2 * a)
        moments.append(a)
    GA.check("for f = (1 - x^2)^2 and (1 - x^2)^3: int x^2 f' = -2 int x f, with int x f = 1/6 and 1/8",
             parts and moments == [F(1, 6), F(1, 8)])
    # weights in units of (1/2) int x f, bosons +, fermions -: scalar of coupling xi (mu = 6 xi - 1): 1 - 6 xi;
    # Weyl field (two states, s = 1/2, mu = 0, fermionic sign): 1; vector (two states, s = 1, mu = 0): -4
    def l2(s2, mu):
        c = series_coefficients(s2, mu)
        return (c[1] - mu) * 2
    xi = F(2, 7)
    weights = (l2(F(0), 6 * xi - 1), -2 * l2(F(1, 4), F(0)), 2 * l2(F(1), F(0)))
    ok = weights == (1 - 6 * xi, F(1), F(-4)) and l2(F(0), F(0)) == 0
    GA.check("the L^2 coefficients reproduce the stored weights 1 - 6 xi (scalar), 1 (Weyl), -4 (vector), 0 at xi = 1/6", ok)
    return grid and pins and sq and parts and moments == [F(1, 6), F(1, 8)] and ok


def gauge_block(N, NNt, S, om, ka, shift):
    """The 16 x 16 block of one harmonic at Euclidean frequency om: 4 time components, 4 exact parts (their
    squared frequency displaced by shift, zero at gauge parameter one), 8 scalars. Returns (block, p^2)."""
    p2 = om * om + ka * ka
    M = [[F(0)] * 16 for _ in range(16)]
    for A in range(4):
        for Bq in range(4):
            M[A][Bq] = NNt[A][Bq] + (p2 if A == Bq else 0)
            M[4 + A][4 + Bq] = NNt[A][Bq] + (p2 + shift if A == Bq else 0)
        for a in range(8):
            M[A][8 + a] = M[8 + a][A] = om * N[A][a]
            M[4 + A][8 + a] = M[8 + a][4 + A] = -ka * N[A][a]
    for a in range(8):
        for b in range(8):
            M[8 + a][8 + b] = S[a][b] + (p2 if a == b else 0)
    return M, p2


def lowest_block(N, NNt, S, om):
    """The 12 x 12 block of the lowest harmonic (kappa = 0, no exact part)."""
    M = [[F(0)] * 12 for _ in range(12)]
    for A in range(4):
        for Bq in range(4):
            M[A][Bq] = NNt[A][Bq] + (om * om if A == Bq else 0)
        for a in range(8):
            M[A][4 + a] = M[4 + a][A] = om * N[A][a]
    for a in range(8):
        for b in range(8):
            M[4 + a][4 + b] = S[a][b] + (om * om if a == b else 0)
    return M


def two_determinants(NNt, S, GS, x):
    """det(x + M_V^2) and det(x^2 + x S + G S)."""
    d1 = det([[NNt[A][Bq] + (x if A == Bq else 0) for Bq in range(4)] for A in range(4)])
    d2 = det([[(x * x if a == b else 0) + x * S[a][b] + GS[a][b] for b in range(8)] for a in range(8)])
    return d1, d2


def block_defect(N, NNt, S, GS, om, ka, shift):
    """det(block) p^8 - det(p^2 + M_V^2) det(p^4 + p^2 S + G S): zero when the block factorises."""
    M, p2 = gauge_block(N, NNt, S, om, ka, shift)
    d1, d2 = two_determinants(NNt, S, GS, p2)
    return det(M) * p2 ** 4 - d1 * d2


CONTROL_SHIFT = F(2)


def check_gauge_sector_mode_determinant_at_gauge_parameter_one():
    """Time component, exact part and scalars of one harmonic: det = det(p^2 + M_V^2) det(p^4 + p^2 S + G S)/p^8,
    p^2 = omega^2 + kappa^2; the lowest harmonic (no exact part); the power sums of the roots."""
    premise(KREIN_ID)
    premise(CLOSURE_ID)
    premise(LINEAR_ID)
    gc = [G_GEN, G_GEN, G_GEN, GP_GEN]
    V2, _ = derivs(tensor_of(K_GEN), PHI_GEN)
    xh = xi_matrix(XI_GEN)
    S = [[V2[a][b] + RS_SAMPLES[0] * xh[a][b] for b in range(8)] for a in range(8)]
    N, NNt, G = gauge_data(PHI_GEN, gc)
    GS = mm(G, S)
    sizes = len(N) == 4 and len(N[0]) == 8 and len(gauge_block(N, NNt, S, OMEGA_LOW, OMEGA_LOW, F(0))[0]) == 16
    ok = all(block_defect(N, NNt, S, GS, om, ka, F(0)) == 0 for om, ka in OMEGA_KAPPA)
    GA.check("the 16 x 16 block (4 time components, 4 exact parts, 8 scalars) has determinant "
             "det(p^2 + M_V^2) det(p^4 + p^2 S + G S)/p^8 at three (omega, kappa)", ok and sizes and len(OMEGA_KAPPA) == 3)
    # the factorisation needs the exact part at the same squared frequency as the time component (the stored
    # statement at gauge parameter one): with the exact part displaced (no Ricci term) it fails
    control = all(block_defect(N, NNt, S, GS, om, ka, CONTROL_SHIFT) != 0 for om, ka in OMEGA_KAPPA)
    GA.check("with the exact part displaced from the time component the factorisation fails at all three", control)
    # the lowest harmonic: kappa = 0 and no exact part, 12 x 12
    low = det(lowest_block(N, NNt, S, OMEGA_LOW)) * OMEGA_LOW ** 8 == two_determinants(NNt, S, GS, OMEGA_LOW ** 2)[1]
    GA.check("on the lowest harmonic the 12 x 12 block has determinant det(omega^4 + omega^2 S + G S)/omega^8", low)
    # the polynomial x^-4 det(x + M_V^2) det(x^2 + x S + G S) = x^16 + e1 x^15 + e2 x^14 + ...: power sums of the roots
    vals = []
    for x in NODES:
        d1, d2 = two_determinants(NNt, S, GS, x)
        vals.append(d1 * d2)
    pol = poly_from_values(NODES, vals)
    low_zero = [c == 0 for c in pol[:5]]
    shape = len(pol) == 21 and pol[20] == 1 and low_zero == [True, True, True, True, False]
    e1, e2 = pol[19], pol[18]
    sums = e1 == tr(NNt) + tr(S) and e1 * e1 - 2 * e2 == trp(NNt, NNt) + trp(S, S) - 2 * trp(G, S)
    GA.check("the product of the two determinants is x^4 times a monic polynomial of degree 16 with sum of roots' "
             "negatives tr M_V^2 + tr S and sum of their squares tr M_V^4 + tr S^2 - 2 tr(G S)", shape and sums)
    # ranks: all four generators move a generic value; at the stored vacuum one generator is unbroken
    _, _, Gv = gauge_data(VACUUM, gc)
    ranks = GA.rank_of_vectors(G) == 4 and GA.rank_of_vectors(Gv) == 3
    GA.check("G has rank 4 at a generic value and rank 3 at the stored vacuum alpha = 0, beta = (-3, 0)", ranks)
    return ok and sizes and control and low and shape and sums and ranks


def check_static_and_kinetic_logarithms_combine_to_the_conformal_combination():
    """(1/2) B + phi.gamma_1.grad U = beta_V(stored) + (Rs/2) beta_F + (Rs^2/2) tr Xhat^2 with the kinetic
    coefficient 2 of gauge parameter one; neither logarithm of the gauge loop is conformal alone."""
    premise(CLOSURE_ID)
    premise(FORMULA_ID)
    premise(ATTACH_ID)
    premise(KREIN_ID)
    premise(CURV_ID)
    gc = [G_GEN, G_GEN, G_GEN, GP_GEN]
    ok = True
    for phi in PHI_TWO:
        for Rs in RS_SAMPLES:
            d, x2 = combination_defect(phi, K_GEN, gc, Y_GEN, YT_GEN, XI_GEN, Rs, 2)
            ok &= (d == Rs * Rs / 2 * x2)
    d6, x2 = combination_defect(POINTS[0], K_GEN, gc, Y_GEN, YT_GEN, XI_GEN, F(6), 2)
    GA.check("with generic quartics, gauge and family couplings and four generic curvature couplings the identity "
             "holds at two values and two radii; on the unit sphere the remainder is 18 tr Xhat^2 = 96629/1225",
             ok and d6 == F(96629, 1225) and x2 * 18 == d6)
    # the conformal point: no term linear in Rs survives, for every loop together
    conf = all(combination_defect(phi, K_GEN, gc, Y_GEN, YT_GEN, CONFORMAL, F(6), 2) == (F(0), F(0)) for phi in PHI_TWO)
    GA.check("at xihat = 1/6 the running of U on the unit sphere is the stored running of V, with no remainder", conf)
    # the gauge loop alone at the conformal point: static logarithm (Rs/3) tr M_V^2, kinetic logarithm the opposite
    phi = POINTS[1]
    zero_k = [F(0)] * 10
    Bst, _, _, xh = static_log(phi, zero_k, gc, Z, Z, CONFORMAL, F(6))
    _, NNt, _ = gauge_data(phi, gc)
    static_part = Bst / 2 - F(3, 2) * trp(NNt, NNt)
    g_kin = gamma(2, gc, [[F(0)] * 8 for _ in range(8)])
    kinetic_part = sum(phi[a] * g_kin[a][b] * 6 * sum(xh[b][c] * phi[c] for c in range(8)) for a in range(8) for b in range(8))
    alone = static_part == 2 * tr(NNt) and kinetic_part == -2 * tr(NNt) and tr(NNt) == F(3911827, 705600)
    GA.check("gauge loop at the conformal point on the unit sphere: the static logarithm is +2 tr M_V^2 = (Rs/3) tr M_V^2 "
             "and the kinetic one -2 tr M_V^2 (tr M_V^2 = 3911827/705600 at the sample)", alone)
    # the Weyl loop alone: static -(Rs/6) tr M_F M_F^dag, kinetic +(Rs/6) phi.Y2.phi, and phi.Y2.phi = tr M_F M_F^dag
    t1, _ = fermion_traces(phi, Y_GEN, YT_GEN)
    Y2 = y2_matrix(Y_GEN, YT_GEN)
    weyl = quad(Y2, phi) == t1 and t1 != 0
    GA.check("phi.Y2.phi = tr M_F M_F^dag, so the Weyl loop's static term -(Rs/6) tr M_F M_F^dag is cancelled at the "
             "conformal point by its kinetic term", weyl)
    return ok and d6 == F(96629, 1225) and conf and alone and weyl


def radial_laplacian(f):
    """Four dimensions, f a function of s = Q(x) held as {(power of s, power of L): coefficient}, L = ln(mu^2 s):
    lap f = 4 s f'' + 8 f'."""
    def d(h):
        out = {}
        for (p, j), c in h.items():
            for key, v in (((p - 1, j), c * p), ((p - 1, j - 1), c * j)):
                if v != 0:
                    out[key] = out.get(key, F(0)) + v
        return out
    f1 = d(f)
    f2 = d(f1)
    out = {}
    for (p, j), c in f2.items():
        out[(p + 1, j)] = out.get((p + 1, j), F(0)) + 4 * c
    for key, c in f1.items():
        out[key] = out.get(key, F(0)) + 8 * c
    return {key: c for key, c in out.items() if c != 0}


def check_kinetic_logarithm_at_gauge_parameter_one():
    """The stored extension rule on the flat field and the coefficient 2 of the gauge part of the kinetic
    logarithm at gauge parameter one; with it the static logarithm's flat part is the stored formula (L)."""
    premise(POLAR_ID)
    premise(FORMULA_ID)
    premise(CLOSURE_ID)
    # lap s^-n = 4 n (n - 1) s^-(n+1): 1/s is harmonic off the origin, lap s^-2 = 8 s^-3
    powers = (radial_laplacian({(-1, 0): F(1)}) == {} and radial_laplacian({(-2, 0): F(1)}) == {(-3, 0): F(8)}
              and radial_laplacian({(-3, 0): F(1)}) == {(-4, 0): F(24)})
    # the stored rule s^-2 = -(1/4) lap(L/s) off the origin
    rule = radial_laplacian({(-1, 1): F(1)}) == {(-2, 0): F(-4)}
    GA.check("off the origin: lap(1/s) = 0, lap(s^-2) = 8 s^-3, lap(s^-3) = 24 s^-4 and lap(ln(mu^2 s)/s) = -4 s^-2", powers and rule)
    # mu d/dmu of the extensions, in units of pi^2 delta and pi^2 lap(delta), from mu d/dmu L = 2 and lap(1/s) = -4 pi^2 delta
    dmu_s2 = F(-1, 4) * 2 * (-4)
    dmu_s3 = F(1, 8) * dmu_s2
    # kernels: Delta^2 = s^-2/(16 pi^4), so mu d/dmu of its extension is delta/(8 pi^2); the three Wick terms carry
    # 1 + 1/2 + 1/2; Gamma_1 has -1/2 of the second-order term; (t a).(t b) = -a.tt.b; the unit is 1/(16 pi^2)
    wick = 1 + F(1, 2) + F(1, 2)
    gauge_coefficient = 16 * (dmu_s2 / 16) * F(1, 2) * wick
    # Weyl loop: kernel -(1/(4 pi^4)) s^-3 phi.Y2.phi, one integration by parts: 16 pi^2 (1/(4 pi^4)) (pi^2/4) = 1
    weyl_coefficient = 16 * F(1, 4) * dmu_s3
    # scalar loop: -(1/4) tr V''V'' Delta^2 gives -(1/(32 pi^2)) tr V''^2, the (1/2) tr V''^2 of the stored formula
    scalar_coefficient = 16 * F(1, 4) * (dmu_s2 / 16)
    coeffs = (dmu_s2 == 2 and dmu_s3 == F(1, 4) and gauge_coefficient == 2 and weyl_coefficient == 1
              and scalar_coefficient == F(1, 2))
    GA.check("extension logarithms 2 pi^2 delta (s^-2) and (pi^2/4) lap delta (s^-3); kinetic logarithm of the gauge "
             "loop 2 sum g^2 t t at gauge parameter one, of the Weyl loop Y2; scalar loop (1/2) tr V''^2", coeffs)
    # the flat field: the stored formula (L), whose gamma is the Landau one, is recovered with the kinetic
    # coefficient 2 of gauge parameter one, and not with 3 or 1
    gc = [G_GEN, G_GEN, G_GEN, GP_GEN]
    flat = [combination_defect(POINTS[0], K_GEN, gc, Y_GEN, YT_GEN, XI_GEN, F(0), c)[0] for c in (2, 3, 1)]
    GA.check("on the flat field (Rs = 0) the stored formula is recovered with the kinetic coefficient 2 and missed "
             "by equal and opposite amounts with 3 and 1", flat[0] == 0 and flat[1] != 0 and flat[1] == -flat[2])
    return powers and rule and coeffs and flat[0] == 0 and flat[1] != 0 and flat[1] == -flat[2]


def check_stored_heat_kernel_coefficient_gives_the_same_scalar_and_weyl_logarithms():
    """Fact (i): a_4 has integrand (1/360)(180 E^2 + 60 Rs E + ...). Scalar, E = -(v + xi Rs): (1/2)(v + (xi - 1/6) Rs)^2
    up to Rs^2; Weyl component, E = -Rs/4 - m2: (1/2)(m2^2 + (Rs/6) m2) up to Rs^2; these are the 1/k coefficients
    at s = 0 and s = 1/2 on the unit sphere (Rs = 6)."""
    premise(HEAT_ID)
    premise(ATTACH_ID)

    def a4(Ev, Rs):
        return (180 * Ev * Ev + 60 * Rs * Ev) / 360
    ok = True
    for v in MUS:
        for xi in XI_SAMPLES:
            for Rs in RS_SAMPLES:
                sc = a4(-(v + xi * Rs), Rs) - a4(-(xi * Rs), Rs)
                X = xi - F(1, 6)
                ok &= (sc == ((v + X * Rs) ** 2 - (X * Rs) ** 2) / 2)
                wy = a4(-Rs / 4 - v, Rs) - a4(-Rs / 4, Rs)
                ok &= (wy == (v * v + Rs / 6 * v) / 2)
    GA.check("180 E^2 + 60 Rs E gives (1/2)(v + (xi - 1/6) Rs)^2 for a scalar and (1/2)(m2^2 + (Rs/6) m2) for a Weyl "
             "component, field-independent terms apart", ok)
    # against the spectra on the unit sphere: -8 times the 1/k coefficient
    spec = True
    for v in MUS:
        mu = v + 6 * (F(2, 7) - F(1, 6))
        spec &= (-8 * series_coefficients(F(0), mu)[2] == 2 * (a4(-(v + F(2, 7) * 6), F(6)) + F(1, 2)))
        spec &= (-8 * series_coefficients(F(1, 4), v)[2] == 2 * (a4(-F(6) / 4 - v, F(6)) - a4(-F(6) / 4, F(6))))
    GA.check("on the unit sphere these equal mu^2 with mu = v + 6 xi - 1 (s = 0) and m2^2 + m2 (s = 1/2), the values "
             "read from the stored spectra", spec)
    return ok and spec


BLOCK = 24          # 4 generators x 4 vector components, then the 8 scalars


def block_connection(N):
    """The mixing -sum_A A^A.grad(n_A.q) read as a connection: four antisymmetric maps omega_mu of the block."""
    om = []
    for mu in range(4):
        w = [[F(0)] * BLOCK for _ in range(BLOCK)]
        for A in range(4):
            for a in range(8):
                w[4 * A + mu][16 + a] = -N[A][a] / 2
                w[16 + a][4 * A + mu] = -N[A][a] / 2
        om.append(w)
    return om


def bmul(a, b):
    return [[sum((a[r][k] * b[k][c] for k in range(BLOCK) if a[r][k] != 0 and b[k][c] != 0), F(0)) for c in range(BLOCK)] for r in range(BLOCK)]


def btr(a):
    return sum((a[r][r] for r in range(BLOCK)), F(0))


def btrp(a, b):
    return sum((a[r][c] * b[c][r] for r in range(BLOCK) for c in range(BLOCK) if a[r][c] != 0), F(0))


def block_pieces(N, NNt, S, static):
    """E = -W - Ric - omega_mu omega_mu and the sum over mu, nu of tr Omega_{mu nu}^2 for the block, on the flat
    field or on the Einstein static field of unit radius (Ricci diag(0, 2, 2, 2) on the vector index and the
    Riemann map of the unit three-sphere, Omega_{mu nu} e_nu = e_mu on spatial directions)."""
    om = block_connection(N)
    ww = [[F(0)] * BLOCK for _ in range(BLOCK)]
    for mu in range(4):
        m2 = bmul(om[mu], om[mu])
        ww = [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(ww, m2)]
    E = [[-ww[r][c] for c in range(BLOCK)] for r in range(BLOCK)]
    for A in range(4):
        for Bq in range(4):
            for nu in range(4):
                E[4 * A + nu][4 * Bq + nu] -= NNt[A][Bq]
        for nu in range(1, 4):
            if static:
                E[4 * A + nu][4 * A + nu] -= 2
    for a in range(8):
        for b in range(8):
            E[16 + a][16 + b] -= S[a][b]
    om2 = F(0)
    comm2 = F(0)
    for mu in range(4):
        for nu in range(mu + 1, 4):
            x, y = bmul(om[mu], om[nu]), bmul(om[nu], om[mu])
            Om = [[u - v for u, v in zip(r1, r2)] for r1, r2 in zip(x, y)]
            comm2 += 2 * btrp(Om, Om)
            if static and mu > 0:
                for A in range(4):
                    Om[4 * A + mu][4 * A + nu] += 1
                    Om[4 * A + nu][4 * A + mu] -= 1
            om2 += 2 * btrp(Om, Om)
    return E, ww, om2, comm2


def a4_density(E, om2, Rs):
    """The field-dependent part of the integrand of a_4 in units of (4 pi)^-2: (1/2) tr E^2 + (Rs/6) tr E + (1/12) tr Omega^2."""
    return btrp(E, E) / 2 + Rs / 6 * btr(E) + om2 / 12


def bosonic_static_log(NNt, S, G, Rs):
    """The gauge and scalar part of B of clause (iii): tr(S - Rs/6)^2 + 3 tr M_V^4 + Rs tr M_V^2 - 2 tr(G S)."""
    c = Rs / 6
    return trp(S, S) - 2 * c * tr(S) + 8 * c * c + 3 * trp(NNt, NNt) + 6 * c * tr(NNt) - 2 * trp(G, S)


def check_stored_heat_kernel_coefficient_gives_the_static_logarithm_of_the_gauge_and_scalar_block():
    """The 24-dimensional block of vectors and scalars at gauge parameter one, the mixing read as a connection:
    E = -Ric - (3/4) M_V^2 on the vectors and -S + G on the scalars, tr [omega, omega]^2 = -(3/2) tr M_V^4, and
    (1/2) tr E^2 + (Rs/6) tr E + (1/12) tr Omega^2 is (1/2) of the bosonic part of B, on the flat field and on the
    Einstein static field, apart from terms that do not depend on the value of the rung field."""
    premise(HEAT_ID)
    premise(KREIN_ID)
    premise(CLOSURE_ID)
    gc = [G_GEN, G_GEN, G_GEN, GP_GEN]
    xh = xi_matrix(XI_GEN)
    V2, _ = derivs(tensor_of(K_GEN), PHI_GEN)
    N, NNt, G = gauge_data(PHI_GEN, gc)
    N0 = [[F(0)] * 8 for _ in range(4)]
    NN0 = [[F(0)] * 4 for _ in range(4)]
    G0 = [[F(0)] * 8 for _ in range(8)]
    # the flat field: omega_mu omega_mu is -(1/4) M_V^2 on each vector component and -G on the scalars
    Sf = V2
    E, ww, om2, comm2 = block_pieces(N, NNt, Sf, False)
    vec = all(ww[4 * A + nu][4 * Bq + nu] == -NNt[A][Bq] / 4 for A in range(4) for Bq in range(4) for nu in range(4))
    sca = all(ww[16 + a][16 + b] == -G[a][b] for a in range(8) for b in range(8))
    curv = comm2 == F(-3, 2) * trp(NNt, NNt) and om2 == comm2 and len(E) == 24
    GA.check("flat field: omega.omega is -(1/4) M_V^2 on the vectors and -G on the scalars, so E = -(3/4) M_V^2 and "
             "-S + G; the sum of tr [omega_mu, omega_nu]^2 is -(3/2) tr M_V^4", vec and sca and curv)
    flat = a4_density(E, om2, F(0)) == bosonic_static_log(NNt, Sf, G, F(0)) / 2
    GA.check("flat field: (1/2) tr E^2 + (1/12) tr Omega^2 = (1/2)[tr V''^2 + 3 tr M_V^4 - 2 tr(G V'')], the gauge and "
             "scalar part of the static logarithm, with coefficients 9/8 + 1/2 - 1/8 = 3/2 on tr M_V^4",
             flat and F(9, 8) + F(1, 2) - F(1, 8) == F(3, 2))
    # the Einstein static field of unit radius, Rs = 6, with the four generic curvature couplings
    Rs = F(6)
    Ss = [[V2[a][b] + Rs * xh[a][b] for b in range(8)] for a in range(8)]
    S0 = [[Rs * xh[a][b] for b in range(8)] for a in range(8)]
    E1, _, om1, _ = block_pieces(N, NNt, Ss, True)
    E0, _, om0, _ = block_pieces(N0, NN0, S0, True)
    lhs = a4_density(E1, om1, Rs) - a4_density(E0, om0, Rs)
    rhs = (bosonic_static_log(NNt, Ss, G, Rs) - bosonic_static_log(NN0, S0, G0, Rs)) / 2
    cross = om1 - om0 - comm2 == 6 * tr(NNt) and om0 == -48
    static = lhs == rhs and cross
    GA.check("Einstein static field: the same density equals (1/2) of the bosonic part of B with its terms "
             "Rs tr M_V^2 and -(Rs/3) tr S, the curvature of the vector index adding 6 tr M_V^2 = Rs tr M_V^2 to "
             "the sum of tr Omega^2 (-48 without the rung field); coefficients 3/4 - 1/2 + 1/6 + 1/12 = 1/2 on Rs tr M_V^2",
             static and F(3, 4) - F(1, 2) + F(1, 6) + F(1, 12) == F(1, 2))
    return vec and sca and curv and flat and static


def check_linear_system_of_the_four_curvature_couplings():
    """16 pi^2 dX/dt = L X: closes on the four invariants, symmetric, the closed form; the D-term point."""
    premise(CURV_ID)
    premise(CLOSURE_ID)
    premise(DTERM_ID)
    premise(FORMULA_ID)
    # the algebra of the four forms: 2 mhat, 2 ReQ, 2 ImQ square to one and anticommute; t_A t_A = -1/4
    forms, gens = setting()
    one = [[F(1) if a == b else F(0) for b in range(8)] for a in range(8)]
    units = [[[2 * x for x in row] for row in forms[j]] for j in (1, 2, 3)]
    cliff = all(mm(u, u) == one for u in units) and all(
        [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(mm(units[a], units[b]), mm(units[b], units[a]))] == [[F(0)] * 8] * 8
        for a in range(3) for b in range(a + 1, 3))
    casimir = all(mm(t, t) == [[-x / 4 for x in row] for row in one] for t in gens)
    Y2 = y2_matrix(Y_GEN, YT_GEN)
    Sg = (Y_GEN.conj() * Y_GEN + YT_GEN.conj() * YT_GEN).re
    zg = Y_GEN.conj() * YT_GEN
    y2form = Y2 == [[6 * Sg * one[a][b] + 24 * (zg.re * forms[2][a][b] + zg.im * forms[3][a][b]) for b in range(8)] for a in range(8)]
    GA.check("2 mhat, 2 ReQ, 2 ImQ square to one and anticommute pairwise (3 forms, 3 pairs); each generator has "
             "t t = -1/4; Y2 = 6 S + 24 (z1 ReQ + z2 ImQ) as a map", cliff and casimir and y2form and len(gens) == 4)
    Lf = L_field(K_GEN, G_GEN, GP_GEN, Y_GEN, YT_GEN)
    closes = Lf is not None
    same = closes and Lf == L_closed(K_GEN, G_GEN, GP_GEN, Y_GEN, YT_GEN)
    sym = closes and all(Lf[i][j] == Lf[j][i] for i in range(4) for j in range(4))
    GA.check("with generic ten quartics, gauge and family couplings the map closes on N, m, Re Q, Im Q, is symmetric "
             "and equals the closed form", closes and same and sym)
    # the D-term point at g = 2, g' = 1 with y = 1, yt = 1/2 + I4: S = 9/4, z = 1/2 + I4
    y, yt = QI(1), QI(F(1, 2), 1)
    Ld = L_field(d_point(F(2), F(1)), F(2), F(1), y, yt)
    pinned = Ld == [[F(14), F(0), F(12), F(24)], [F(0), F(16), F(0), F(0)], [F(12), F(0), F(1), F(0)], [F(24), F(0), F(0), F(1)]]
    GA.check("D-term point at g = 2, g' = 1, y = 1, yt = 1/2 + I4: L = [[14, 0, 12, 24], [0, 16, 0, 0], [12, 0, 1, 0], "
             "[24, 0, 0, 1]], that is 12 S - (3 g^2 + g'^2), 12 S - 3 g^2 + g'^2, 12 S - (6 g^2 + 2 g'^2) and 24 z", pinned)
    # the tree reading X = (-1/6, 0, 0, 0): slopes; xi_8 + I4 xi_9 runs with -4 z
    slope = [-Ld[i][0] / 6 for i in range(4)]
    tree = slope == [F(-7, 3), F(0), F(-2), F(-4)]
    GA.check("from the tree reading the slopes of (xi_N, xi_m, xi_8, xi_9) are (-7/3, 0, -2, -4): xi_8 + I4 xi_9 runs "
             "with -4 z and xi_N does not stay zero", tree)
    # scalar and gauge loops alone at the D-term point: diagonal -(3 g^2 + g'^2), -3 g^2 + g'^2, -(6 g^2 + 2 g'^2)
    L0 = L_field(d_point(F(2), F(1)), F(2), F(1), Z, Z)
    diag = L0 == [[F(-13), 0, 0, 0], [0, F(-11), 0, 0], [0, 0, F(-26), 0], [0, 0, 0, F(-26)]]
    GA.check("scalar and gauge loops alone at the D-term point (g = 2, g' = 1): diagonal (-13, -11, -26, -26)", diag)
    # one family coupling only: no mixing of N with Q; the couplings to Re Q, Im Q then stay zero
    L1 = L_field(d_point(F(2), F(1)), F(2), F(1), Z, yt)
    one_coupling = L1[2][0] == 0 and L1[3][0] == 0 and L1[0][0] == 12 * F(5, 4) - 13
    GA.check("with one family coupling (y = 0) the entries from N to Re Q, Im Q vanish at the D-term point", one_coupling)
    # one doublet: the factor of the standard one-doublet form, 12 lambda at V = (lambda/4)(phi.phi)^2 on N
    lam = F(3, 7)
    k_one = [lam / 4, lam / 4, lam / 2, F(0), F(0), F(0), F(0), F(0), F(0), F(0)]
    Ls = L_field(k_one, F(0), F(0), Z, Z)
    single = Ls[0][0] == 20 * lam and Ls[1][1] == 4 * lam and Ls[2][2] == 4 * lam
    GA.check("for V = (lambda/4)(phi.phi)^2 on n = 8 components the entry on N is 2(n + 2) lambda = 20 lambda (the "
             "standard 12 lambda at n = 4, one doublet), and 4 lambda on the traceless forms", single)
    # one doublet, as in the literature's form (xi - 1/6)(12 lambda + 6 y_t^2 - (9/2) g^2 - (3/2) g'^2) for
    # V = (lambda/4) phi^4 on four components: k1 = lambda/4, the other quartics zero, the family coupling on c
    # only with y = y_t/sqrt 2, acting on the form A = N + m of the doublet alpha, X = (1, 1, 0, 0)
    yq = QI(F(1, 2))
    k_dbl = [lam / 4, F(0), F(0), F(0), F(0), F(0), F(0), F(0), F(0), F(0)]
    Ldb = L_field(k_dbl, F(2), F(1), yq, Z)
    image = [Ldb[r][0] + Ldb[r][1] for r in range(4)]
    factor = 12 * lam + 6 * F(1, 2) - F(9, 2) * 4 - F(3, 2)
    doublet = image == [factor, factor, F(0), F(0)] and factor == F(-159, 14)
    GA.check("one doublet (k1 = lambda/4 = 3/28, y_t^2 = 1/2, g = 2, g' = 1): the form A is an eigenform with the "
             "factor 12 lambda + 6 y_t^2 - (9/2) g^2 - (3/2) g'^2 = -159/14", doublet)
    return (cliff and casimir and y2form and closes and same and sym and pinned and tree and diag and one_coupling
            and single and doublet)


def check_sign_of_the_departure_and_the_tilt_window():
    """The identity behind the cone criterion; the frozen-coupling instance at the stored inputs; the window."""
    premise(TILT_ID)
    premise(TREE_ID)
    premise(RUNNING_ID)
    # for symmetric L = [[a, b^T], [b, D]]: X^T (eta L + L eta) X = 2 a (X_N^2 - |u|^2) - 2 u^T (D - a) u
    L = L_closed(K_GEN, G_GEN, GP_GEN, Y_GEN, YT_GEN)
    X = [F(-1, 6), F(2, 5), F(-3, 7), F(1, 9)]
    LX = [sum(L[i][j] * X[j] for j in range(4)) for i in range(4)]
    lhs = 2 * (X[0] * LX[0] - sum(X[i] * LX[i] for i in range(1, 4)))
    a = L[0][0]
    rhs = 2 * a * (X[0] ** 2 - sum(X[i] ** 2 for i in range(1, 4))) - 2 * sum(X[i] * (L[i][j] - (a if i == j else 0)) * X[j] for i in range(1, 4) for j in range(1, 4))
    ident = lhs == rhs
    GA.check("d/dt (X_N^2 - |u|^2) = 2 a (X_N^2 - |u|^2) - 2 u.(D - a).u for the symmetric L (generic couplings)", ident)
    # frozen couplings at the stored inputs: g = 0.648, g' = 0.358, yt = 0.662, |y| <= 1/50, D-term point
    g, gp, yt, yb = F(648, 1000), F(358, 1000), F(662, 1000), F(1, 50)
    Lw = L_closed(d_point(g, gp), g, gp, QI(yb), QI(yt))
    b_norm_sq = sum(Lw[0][j] ** 2 for j in range(1, 4))
    beta_bound = F(32, 100)
    dmax = max(Lw[j][j] - Lw[0][0] for j in range(1, 4))
    offdiag = all(Lw[i][j] == 0 for i in range(1, 4) for j in range(1, 4) if i != j)
    shape = offdiag and b_norm_sq <= beta_bound ** 2 and Lw[0][2] == 24 * yb * yt and dmax == 2 * gp * gp
    # t = ln(6e14 GeV / 173 GeV) < 29 since (2718/1000)^29 > 6e14/173; 16 pi^2 > 16 (333/106)^2
    t_ok = F(2718, 1000) ** 29 * 173 > 6 * 10 ** 14 and F(2718, 1000) ** 28 * 173 < 6 * 10 ** 14
    T = F(29) / (16 * F(333, 106) ** 2)
    theta = beta_bound * T / (1 - dmax * T)
    frozen = shape and t_ok and dmax * T < 1 and F(5, 100) < theta < F(7, 100)
    GA.check("frozen couplings at the stored inputs, |y| <= 1/50: |b| <= 0.32, delta = 2 g'^2, ln(6e14/173) < 29, and "
             "the criterion's Theta is below 0.07 (between 0.05 and 0.07 in this bound), far below 1", frozen)
    # the window: a negative departure keeps xi_N below 1/6; the window needs a positive departure 8.135 times 1/6
    lo, hi = F(15225, 10000), F(15481, 10000)
    need = (lo - F(1, 6)) * 6
    window = F(1, 6) < lo < hi and need == F(1627, 200) and (hi - F(1, 6)) * 6 == F(41443, 5000)
    GA.check("the tilt window [1.5225, 1.5481] lies above 1/6: it needs a positive departure between 8.135 and "
             "8.2886 times the size of the tree reading's negative one", window)
    return ident and frozen and window
