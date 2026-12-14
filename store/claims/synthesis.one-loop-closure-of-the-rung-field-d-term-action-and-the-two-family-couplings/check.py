"""One-loop renormalisation of the rung field's D-term action, and the two family couplings: exact checks.

The rung field c = sum_a (alpha_a v_a + beta_a w_a) in Cl(3,5) (spacetime and the two rung planes), coefficients in
span{1, I4}; eight real components phi = (Re a4, Im a4, Re a5, Im a5, Re b4, Im b4, Re b5, Im b5), each with kinetic
coefficient one. The slot U(2) generators are commutators with rung bivectors (times I4), built in the GA engine;
Q(c) = c^2 is read off the GA product. The potential is the stored ten-invariant quartic
V = k1 A^2 + k2 B^2 + k3 AB + A(k4 ReQ + k5 ImQ) + B(k6 ReQ + k7 ImQ) + k8 Re Q^2 + k9 Im Q^2 + k10 |Q|^2,
A = |alpha|^2, B = |beta|^2. The D-term point: k1 = k2 = (g^2 + g'^2)/32, k3 = (g^2 - g'^2)/16, k10 = -g^2/8.

One family of Weyl fields q, u^c, d^c in three colours with the coupling
    eps(q, alpha yu + conj(beta) ytu) u^c - (q . (beta yd + conj(alpha) ytd)) d^c,
gauge invariant for all four numbers; the stored covariant completion is yu = yd = y, ytu = ytd = yt.
With S = |y|^2 + |yt|^2 and m = conj(y) yt (Gaussian rationals; the unit is I4):

One loop (Landau gauge, the stored formula):
    16 pi^2 beta_V = (1/2)[Tr V''^2 + 3 Tr M_V^4 - 2 Tr (M_F M_F^dag)^2] + phi.gamma.grad V,
    gamma = Y2(S) + 3 sum_A g_A^2 t_A t_A.
(1) the four-number coupling is invariant; with one coupling the two masses at a lift point are in the ratio H^2/lambda^2.
(2) at the D-term point, scalar and gauge loops: beta_k1 = beta_k2 = (g^4 + g'^4)/8, beta_k3 = (g^4 - g^2 g'^2 + g'^4)/4,
    beta_k10 = g^4 + (5/4) g^2 g'^2, so R = k1 + k2 + k3 + k10 (zero on every D-term potential) has
    beta_R = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4; with the covariant coupling beta_R loses 12 S^2 + 24 |m|^2.
(3) with both couplings, on k4 = .. = k7 = 0: the form Y2 is 12 S N + 24 Re(m conj(Q)); the odd quartics run with
    k4 + I4 k5 = 24[(2 k1 + k3 + k10 - S) m + (k8 + I4 k9) conj(m)], k6 + I4 k7 the same with k2; k8 + I4 k9 gains
    24 S (k8 + I4 k9) - 24 m^2; at the D-term point k4 + I4 k5 = k6 + I4 k7 = -24 S m, and the running potential
    has the slope 24 S m lambda^3 along the normal pair at the vacuum alpha = 0, beta = (-lambda, 0).
Exact arithmetic throughout (Fractions, Gaussian rationals).
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations

import GA
from tp_premise import premise

QI = GA.QI

LOCUS_ID = "synthesis.rung-field-on-the-lift-locus"
DTERM_ID = "synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus"
LINEAR_ID = "synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum"
RUNNING_ID = "synthesis.rung-field-quartics-run-to-strong-coupling-within-a-few-tev-on-the-transmutation-branch"
COUPLING_ID = "synthesis.rung-field-coupling-to-its-conjugate-is-the-second-family-matrix"
FORMULA_ID = "synthesis.imported-general-quartic-running-and-two-doublet-renormalisation-group-equations"

# ---------------------------------------------------------------- Clifford setting
SQ = GA.sig(1, 3) + (F(1), F(-1), F(1), F(-1))


def mul(x, y):
    return GA.mul(x, y, SQ)


I4 = mul(mul(GA.gen(0), GA.gen(1)), mul(GA.gen(2), GA.gen(3)))
VV = {4: GA.scal(F(1, 2), GA.add(GA.gen(4), GA.gen(5))), 5: GA.scal(F(1, 2), GA.add(GA.gen(6), GA.gen(7)))}
WW = {4: GA.scal(F(1, 2), GA.sub(GA.gen(4), GA.gen(5))), 5: GA.scal(F(1, 2), GA.sub(GA.gen(6), GA.gen(7)))}


def cnum(re, im):
    return GA.add(GA.sc(re), GA.scal(im, I4))


def field_of(phi):
    """c = sum_a alpha_a v_a + beta_a w_a for the real components phi."""
    parts = []
    for j, a in enumerate((4, 5)):
        parts.append(mul(cnum(phi[2 * j], phi[2 * j + 1]), VV[a]))
        parts.append(mul(cnum(phi[4 + 2 * j], phi[5 + 2 * j]), WW[a]))
    return GA.add(*parts)


def split(x):
    """(scalar part, I4 part) of an element of span{1, I4}."""
    ib = tuple(range(4))
    if any(b not in ((), ib) for b, v in x.items() if v != 0):
        raise ValueError("not in span{1, I4}")
    return x.get((), F(0)), x.get(ib, F(0)) / I4[ib]


def coeffs_of(c):
    """Real components of a rung vector: alpha_a = {w_a, c}, beta_a = {v_a, c}."""
    out = []
    for a in (4, 5):
        out.extend(split(GA.add(mul(WW[a], c), mul(c, WW[a]))))
    for a in (4, 5):
        out.extend(split(GA.add(mul(VV[a], c), mul(c, VV[a]))))
    return [F(x) for x in out]


E = [[F(1) if i == j else F(0) for i in range(8)] for j in range(8)]


def comm(b, x):
    return GA.sub(mul(b, x), mul(x, b))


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
    """Real 8x8 matrix t with (t phi) the components of [bivector, c(phi)]."""
    cols = [coeffs_of(comm(BIV[name], field_of(E[j]))) for j in range(8)]
    return [[cols[j][i] for j in range(8)] for i in range(8)]


def unit_matrix():
    """Real 8x8 matrix of c -> I4 c on the components."""
    cols = [coeffs_of(mul(I4, field_of(E[j]))) for j in range(8)]
    return [[cols[j][i] for j in range(8)] for i in range(8)]


def qform():
    """c^2 = phi^T QR phi + I4 phi^T QIm phi, from GA products of basis fields."""
    QR = [[F(0)] * 8 for _ in range(8)]
    QIm = [[F(0)] * 8 for _ in range(8)]
    fs = [field_of(E[j]) for j in range(8)]
    for i in range(8):
        for j in range(8):
            s, t = split(GA.scal(F(1, 2), GA.add(mul(fs[i], fs[j]), mul(fs[j], fs[i]))))
            QR[i][j], QIm[i][j] = s, t
    return QR, QIm


_SETTING = []


def setting():
    if not _SETTING:
        QR, QIm = qform()
        _SETTING.append((QR, QIm, [gen_matrix(n) for n in NAMES]))
    return _SETTING[0]


# ---------------------------------------------------------------- the potential
def quad(M, phi):
    return sum(M[i][j] * phi[i] * phi[j] for i in range(8) for j in range(8) if M[i][j] != 0)


def invariants(phi, QR, QIm):
    A = sum(x * x for x in phi[:4])
    Bn = sum(x * x for x in phi[4:])
    rq, iq = quad(QR, phi), quad(QIm, phi)
    return [A * A, Bn * Bn, A * Bn, A * rq, A * iq, Bn * rq, Bn * iq, rq * rq - iq * iq, 2 * rq * iq, rq * rq + iq * iq]


def build(k, QR, QIm):
    def V(phi):
        return sum(c * p for c, p in zip(k, invariants(phi, QR, QIm)) if c != 0)
    return V


_TENSORS = {}


def tensor_of(k):
    key = tuple(k)
    if key not in _TENSORS:
        QR, QIm, _ = setting()
        _TENSORS[key] = tensor(build(k, QR, QIm))
    return _TENSORS[key]


def tensor(V, n=8):
    """lam_abcd = d^4 V by polarisation: sum over subsets S of (-1)^(4-|S|) V(sum_S e)."""
    lam = {}
    for idx in combinations_with_replacement(range(n), 4):
        tot = F(0)
        for mask in range(16):
            vec = [F(0)] * n
            for b in range(4):
                if mask >> b & 1:
                    vec[idx[b]] += 1
            sgn = -1 if (4 - bin(mask).count("1")) % 2 else 1
            tot += sgn * V(vec)
        for p in set(permutations(idx)):
            lam[p] = tot
    return lam


def derivs(lam, phi, n=8):
    """V'' (matrix) and grad V at phi for a homogeneous quartic with fourth derivative lam."""
    V3 = {}
    for e in range(n):
        for g in range(n):
            for h in range(n):
                V3[(e, g, h)] = sum(lam[(e, g, h, a)] * phi[a] for a in range(n))
    V2 = [[sum(V3[(e, f, a)] * phi[a] for a in range(n)) / 2 for f in range(n)] for e in range(n)]
    grad = [sum(V2[e][a] * phi[a] for a in range(n)) / 3 for e in range(n)]
    return V2, grad


def d_point(g, gp):
    s, t = g * g, gp * gp
    return [(s + t) / 32, (s + t) / 32, (s - t) / 16, F(0), F(0), F(0), F(0), F(0), F(0), -s / 8]


# ---------------------------------------------------------------- the family coupling
FERM = [("q", 0, c) for c in range(3)] + [("q", 1, c) for c in range(3)] + [("u", c) for c in range(3)] + [("d", c) for c in range(3)]
FI = {f: i for i, f in enumerate(FERM)}
Z = QI(0)


def doublets(phi):
    return [QI(phi[0], phi[1]), QI(phi[2], phi[3])], [QI(phi[4], phi[5]), QI(phi[6], phi[7])]


def yukawa(phi, ys, up_conj=True):
    """Complex symmetric Weyl mass matrix: eps(q, alpha yu + conj(beta) ytu) u^c - (q.(beta yd + conj(alpha) ytd)) d^c."""
    yu, ytu, yd, ytd = ys
    al, be = doublets(phi)
    p = [al[i] * yu + (be[i].conj() if up_conj else be[i]) * ytu for i in range(2)]
    r = [be[i] * yd + al[i].conj() * ytd for i in range(2)]
    M = [[Z] * 12 for _ in range(12)]
    for c in range(3):
        terms = [(("q", 0, c), ("u", c), p[1]), (("q", 1, c), ("u", c), -p[0]),
                 (("q", 0, c), ("d", c), -r[0]), (("q", 1, c), ("d", c), -r[1])]
        for f1, f2, co in terms:
            M[FI[f1]][FI[f2]] = M[FI[f1]][FI[f2]] + co
            M[FI[f2]][FI[f1]] = M[FI[f2]][FI[f1]] + co
    return M


def cmm(A, B):
    n = len(A)
    return [[sum((A[i][k] * B[k][j] for k in range(n) if A[i][k] != Z and B[k][j] != Z), Z) for j in range(n)] for i in range(n)]


def dag(A):
    n = len(A)
    return [[A[j][i].conj() for j in range(n)] for i in range(n)]


def fermion_gens():
    """Generators on the Weyl fields matching the scalar ones (SU(2) on q; hypercharges 1/6, -2/3, 1/3)."""
    sig = {"T1": [[QI(0), QI(1)], [QI(1), QI(0)]], "T2": [[QI(0), QI(0, -1)], [QI(0, 1), QI(0)]], "T3": [[QI(1), QI(0)], [QI(0), QI(-1)]]}
    out = {}
    for name, s in sig.items():
        M = [[Z] * 12 for _ in range(12)]
        for c in range(3):
            for i in range(2):
                for j in range(2):
                    M[FI[("q", i, c)]][FI[("q", j, c)]] = QI(0, F(1, 2)) * s[i][j]
        out[name] = M
    M = [[Z] * 12 for _ in range(12)]
    for f in FERM:
        M[FI[f]][FI[f]] = QI(0, {"q": F(1, 6), "u": F(-2, 3), "d": F(1, 3)}[f[0]])
    out["Y"] = M
    return out


def variation_vanishes(phi, ys, gens, up_conj=True):
    """M_F(t phi) + tau^T M_F + M_F tau = 0 for the four generators."""
    fg = fermion_gens()
    M = yukawa(phi, ys, up_conj)
    for t, name in zip(gens, NAMES):
        tphi = [sum(t[i][j] * phi[j] for j in range(8)) for i in range(8)]
        Mt = yukawa(tphi, ys, up_conj)
        tau = fg[name]
        tT = [[tau[j][i] for j in range(12)] for i in range(12)]
        X, Y = cmm(tT, M), cmm(M, tau)
        if any(Mt[i][j] + X[i][j] + Y[i][j] != Z for i in range(12) for j in range(12)):
            return False
    return True


def y2_matrix(ys):
    """Y2(S)_ab = (1/2) Tr(Y^a^dag Y^b + Y^b^dag Y^a), Y^a = M_F(e_a)."""
    Ys = [yukawa(E[a], ys) for a in range(8)]
    return [[sum((Ys[a][i][j].conj() * Ys[b][i][j] + Ys[b][i][j].conj() * Ys[a][i][j] for i in range(12) for j in range(12)), Z).re / 2
             for b in range(8)] for a in range(8)]


def beta_V(lam, phi, gens, gcoup, ys, Y2):
    """16 pi^2 beta_V at the field point phi, from the one-loop formula."""
    V2, grad = derivs(lam, phi)
    trH2 = sum(V2[e][f] * V2[e][f] for e in range(8) for f in range(8))
    tphi = [[sum(t[i][j] * phi[j] for j in range(8)) for i in range(8)] for t in gens]
    MV = [[gcoup[A] * gcoup[B] * sum(tphi[A][i] * tphi[B][i] for i in range(8)) for B in range(4)] for A in range(4)]
    trMV4 = sum(MV[A][B] * MV[B][A] for A in range(4) for B in range(4))
    trF = F(0)
    if ys is not None:
        M = yukawa(phi, ys)
        MM = cmm(M, dag(M))
        tr = sum((MM[i][j] * MM[j][i] for i in range(12) for j in range(12)), Z)
        if tr.im != 0:
            raise ValueError("trace not real")
        trF = tr.re
    G = [[sum(3 * gcoup[A] ** 2 * sum(gens[A][i][m] * gens[A][m][j] for m in range(8)) for A in range(4)) for j in range(8)] for i in range(8)]
    gam = sum(phi[a] * ((Y2[a][b] if Y2 else 0) + G[a][b]) * grad[b] for a in range(8) for b in range(8))
    return (trH2 + 3 * trMV4 - 2 * trF) / 2 + gam


POINTS = [[F(1), F(-2), F(3, 2), F(1, 3), F(-1), F(2, 5), F(1, 2), F(-3, 4)],
          [F(2), F(1), F(-1, 2), F(3), F(1, 4), F(-1), F(5, 3), F(1)],
          [F(-1, 3), F(1, 2), F(2), F(-1), F(3), F(1, 7), F(-2), F(1, 5)],
          [F(3, 4), F(0), F(-1), F(2, 3), F(1, 2), F(-5, 2), F(1), F(2)],
          [F(1), F(1), F(0), F(-2), F(2), F(-1, 3), F(1, 2), F(1)],
          [F(-2), F(1, 4), F(1), F(1), F(0), F(3), F(-1), F(1, 2)],
          [F(1, 2), F(-1), F(2, 3), F(2), F(-3, 2), F(1), F(0), F(-1)],
          [F(0), F(3), F(1), F(-1, 2), F(1), F(1), F(-2, 3), F(2)],
          [F(2), F(-1, 3), F(-1), F(0), F(1, 5), F(2), F(1), F(-1)],
          [F(-1), F(2), F(1, 2), F(1), F(-2), F(0), F(3, 2), F(1, 3)],
          [F(1, 3), F(1), F(-2), F(1, 2), F(1), F(-1), F(2), F(0)],
          [F(3), F(-1), F(1), F(1, 4), F(-1, 2), F(2, 3), F(-1), F(1)]]


def running(k, g, gp, ys):
    """The ten coefficients of 16 pi^2 beta_V in the invariants, read off the field at the sample points.
    Returns None unless the ten invariants are independent on the points and beta_V lies in their span."""
    QR, QIm, gens = setting()
    lam = tensor_of(k)
    Y2 = y2_matrix(ys) if ys is not None else None
    rows = [invariants(p, QR, QIm) for p in POINTS]
    if GA.rank_of_vectors(rows) != 10:
        return None
    rhs = [beta_V(lam, p, gens, [g, g, g, gp], ys, Y2) for p in POINTS]
    aug = [r + [x] for r, x in zip(rows, rhs)]
    if GA.rank_of_vectors(aug) != 10:
        return None
    # exact elimination
    m = [r[:] for r in aug]
    for col in range(10):
        piv = next(r for r in range(col, len(m)) if m[r][col] != 0)
        m[col], m[piv] = m[piv], m[col]
        m[col] = [x / m[col][col] for x in m[col]]
        for r in range(len(m)):
            if r != col and m[r][col] != 0:
                f = m[r][col]
                m[r] = [x - f * y for x, y in zip(m[r], m[col])]
    return [m[i][10] for i in range(10)]


def base_running(k, g, gp):
    """Scalar and gauge loops on k4 = k5 = k6 = k7 = 0: the stored closed forms without the family coupling."""
    k1, k2, k3, _, _, _, _, k8, k9, k10 = k
    s, t = g * g, gp * gp
    sq = k8 * k8 + k9 * k9
    Gd = F(9, 32) * s * s + F(3, 16) * s * t + F(3, 32) * t * t
    w = 9 * s + 3 * t
    mix = 16 * (k1 + k2) + 32 * k3 + 48 * k10 - w
    return [96 * k1 ** 2 + 8 * k3 ** 2 + 8 * k3 * k10 + 4 * k10 ** 2 + 4 * sq + Gd - w * k1,
            96 * k2 ** 2 + 8 * k3 ** 2 + 8 * k3 * k10 + 4 * k10 ** 2 + 4 * sq + Gd - w * k2,
            48 * (k1 + k2) * k3 + 16 * (k1 + k2) * k10 + 16 * k3 ** 2 + 8 * k10 ** 2 + 8 * sq
            + F(9, 16) * s * s - F(3, 8) * s * t + F(3, 16) * t * t - w * k3,
            F(0), F(0), F(0), F(0), mix * k8, mix * k9,
            16 * (k1 + k2) * k10 + 16 * k10 ** 2 + 32 * k10 * k3 + 32 * sq + F(3, 4) * s * t - w * k10]


def covariant_running(k, g, gp, y, yt):
    """The claimed closed forms on k4 = .. = k7 = 0 with the covariant coupling (y on c, yt on c*)."""
    k1, k2, k3, _, _, _, _, k8, k9, k10 = k
    b = base_running(k, g, gp)
    S = (y.conj() * y + yt.conj() * yt).re
    m = y.conj() * yt
    mm = (m.conj() * m).re
    d2 = ((y.conj() * y).re - (yt.conj() * yt).re) ** 2
    y4 = (y.conj() * y).re ** 2 + (yt.conj() * yt).re ** 2
    kap = QI(k8, k9)
    wA = (m * (2 * k1 + k3 + k10 - S) + kap * m.conj()) * 24
    wB = (m * (2 * k2 + k3 + k10 - S) + kap * m.conj()) * 24
    m2 = m * m
    return [b[0] + 24 * S * k1 - 6 * y4, b[1] + 24 * S * k2 - 6 * y4, b[2] + 24 * S * k3 - 24 * mm - 12 * d2,
            wA.re, wA.im, wB.re, wB.im, b[7] + 24 * S * k8 - 24 * m2.re, b[8] + 24 * S * k9 - 24 * m2.im,
            b[9] + 24 * S * k10 - 24 * mm + 12 * d2]


# ---------------------------------------------------------------- checks
def check_four_number_coupling_is_gauge_invariant_and_one_coupling_gives_the_mass_ratio_of_the_lift():
    """The coupling with four independent numbers is invariant under the four generators (built from rung
    bivectors); its entries at a rung-4 point are the stored mass formulas; with one coupling the two masses at a
    lift point are in the ratio H^2 : lambda^2."""
    premise(LOCUS_ID)
    premise(COUPLING_ID)
    QR, QIm, gens = setting()
    ys = (QI(F(1, 2), F(1, 3)), QI(F(2, 3), F(-1, 5)), QI(F(1, 4), F(1)), QI(F(-1, 3), F(1, 7)))
    inv = [variation_vanishes(phi, ys, gens) for phi in POINTS[:2]]
    wrong = variation_vanishes(POINTS[0], ys, gens, up_conj=False)
    GA.check("the coupling with four independent numbers is invariant under T1, T2, T3, Y at two points; with beta "
             "in place of conj(beta) in the up-type term it is not", all(inv) and len(inv) == 2 and not wrong)
    # generators: antisymmetric, weak su(2) relations, Y commutes
    def mm8(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
    t1, t2, t3, ty = gens
    c12 = [[x - y for x, y in zip(r1, r2)] for r1, r2 in zip(mm8(t1, t2), mm8(t2, t1))]
    alg = all(c12[i][j] == -t3[i][j] or c12[i][j] == t3[i][j] for i in range(8) for j in range(8)) and c12 != [[F(0)] * 8] * 8
    anti = all(t[i][j] == -t[j][i] for t in gens for i in range(8) for j in range(8))
    GA.check("the generators from rung bivectors are antisymmetric and [T1, T2] = +-T3", alg and anti)
    # mass entries at a rung-4 point: alpha = (a, 0), beta = (b, 0)
    a, b = QI(F(2), F(1)), QI(F(-1), F(3))
    phi = [a.re, a.im, F(0), F(0), b.re, b.im, F(0), F(0)]
    M = yukawa(phi, ys)
    Mu = a * ys[0] + b.conj() * ys[1]
    Md = b * ys[2] + a.conj() * ys[3]
    entries = M[FI[("q", 1, 0)]][FI[("u", 0)]] == -Mu and M[FI[("q", 0, 0)]][FI[("d", 0)]] == -Md
    GA.check("at a rung-4 point the entries are M_u = alpha yu + conj(beta) ytu, M_d = beta yd + conj(alpha) ytd", entries)
    # the lift point alpha = H^2/lambda, beta = -lambda at H^2 = 1, lambda = 3; one coupling only
    lamb = F(3)
    al, be = F(1) / lamb, -lamb
    y = QI(F(2, 5), F(1, 5))
    def sqmod(x):
        return (x.conj() * x).re
    only_c = (sqmod(y * al), sqmod(y * be))          # Y on c only: M_u = alpha y, M_d = beta y
    only_cs = (sqmod(y * be), sqmod(y * al))         # Ytilde on c* only
    ratio = only_c[0] / only_c[1]
    GA.check("with one coupling the squared masses at the lift point (H^2 = 1, lambda = 3) are in the ratio 1/81 "
             "(on c: up to down) or 81 (on c*)", ratio == F(1, 81) and only_cs[0] / only_cs[1] == 81)
    return all(inv) and not wrong and alg and anti and entries and ratio == F(1, 81)


def check_scalar_and_gauge_loops_leave_the_d_term_surface():
    """V_D built from the moment maps is the ten-invariant quartic at the D-term point; there the scalar and gauge
    loops give beta_k1 = beta_k2 = (g^4 + g'^4)/8, beta_k3 = (g^4 - g^2 g'^2 + g'^4)/4, beta_k10 = g^4 + (5/4) g^2 g'^2,
    so beta_R = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4 for R = k1 + k2 + k3 + k10."""
    premise(DTERM_ID)
    premise(LINEAR_ID)
    premise(RUNNING_ID)
    premise(FORMULA_ID)
    QR, QIm, gens = setting()
    J = unit_matrix()
    ok_d = True
    g, gp = F(2, 3), F(1, 2)
    for phi in POINTS[:3]:
        Jphi = [sum(J[i][j] * phi[j] for j in range(8)) for i in range(8)]
        # mu_a = G(I4 c, T_a c) = G(c, -I4 T_a c), G(c, d) = (1/2) phi.phi'
        mu = []
        for t in gens:
            tphi = [sum(t[i][j] * phi[j] for j in range(8)) for i in range(8)]
            mu.append(sum(Jphi[i] * tphi[i] for i in range(8)) / 2)
        VD = g * g / 2 * sum(x * x for x in mu[:3]) + gp * gp / 2 * mu[3] ** 2
        ok_d = ok_d and VD == build(d_point(g, gp), QR, QIm)(phi) and VD != 0
    GA.check("V_D = (g^2/2) sum mu_j^2 + (g'^2/2) mu_Y^2 from the bivector generators is the quartic with "
             "k1 = k2 = (g^2 + g'^2)/32, k3 = (g^2 - g'^2)/16, k10 = -g^2/8 (three points)", ok_d)
    ok = True
    vals = []
    for g, gp in ((F(2, 3), F(1, 2)), (F(1), F(0)), (F(1, 2), F(3, 2))):
        s, t = g * g, gp * gp
        b = running(d_point(g, gp), g, gp, None)
        want = [(s * s + t * t) / 8, (s * s + t * t) / 8, (s * s - s * t + t * t) / 4, 0, 0, 0, 0, 0, 0, s * s + F(5, 4) * s * t]
        ok = ok and b is not None and b == want and b == base_running(d_point(g, gp), g, gp)
        R = b[0] + b[1] + b[2] + b[9]
        ok = ok and R == F(3, 2) * s * s + s * t + t * t / 2
        vals.append(R)
    GA.check("at the D-term point: beta_k1 = beta_k2 = (g^4 + g'^4)/8, beta_k3 = (g^4 - g^2 g'^2 + g'^4)/4, "
             "beta_k10 = g^4 + (5/4) g^2 g'^2, the others zero (three coupling pairs, read off the field)", ok)
    GA.check("beta_R = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4: 379/864 at (2/3, 1/2), 3/2 at (1, 0), 51/16 at (1/2, 3/2)",
             vals == [F(379, 864), F(3, 2), F(51, 16)])
    # off the D-term point by the one free number of the closed family: R enters as k10 -> k10 + R
    g, gp = F(2, 3), F(1, 2)
    k = d_point(g, gp)
    k[9] += F(1, 7)
    b = running(k, g, gp, None)
    closed = b is not None and b[0] == b[1] and b[3:9] == [0] * 6 and b == base_running(k, g, gp)
    GA.check("the family k1 = k2, k4 = .. = k9 = 0 (N^2, m^2, |Q|^2) is preserved by the scalar and gauge loops", closed)
    return ok_d and ok and closed and vals == [F(379, 864), F(3, 2), F(51, 16)]


def check_both_family_couplings_generate_the_odd_quartics_and_mix_the_two_kinetic_forms():
    """With y on c and yt on c* (covariant completion): closed forms of the one-loop running on k4 = .. = k7 = 0;
    Y2 = 12 S N + 24 Re(m conj Q); the integer instance g = 1, g' = 1/2, y = yt = 1 at the D-term point."""
    premise(DTERM_ID)
    premise(LINEAR_ID)
    premise(RUNNING_ID)
    premise(COUPLING_ID)
    premise(FORMULA_ID)
    QR, QIm, gens = setting()
    g, gp = F(2, 3), F(1, 2)
    s, t = g * g, gp * gp
    y, yt = QI(F(1, 2), F(1, 3)), QI(F(2, 3), F(-1, 5))
    S = (y.conj() * y + yt.conj() * yt).re
    m = y.conj() * yt
    # the form Y2
    Y2 = y2_matrix((y, yt, y, yt))
    okY = True
    for phi in POINTS[:4]:
        inv = invariants(phi, QR, QIm)
        A = sum(x * x for x in phi[:4])
        Bn = sum(x * x for x in phi[4:])
        rq, iq = quad(QR, phi), quad(QIm, phi)
        form = sum(phi[a] * Y2[a][b] * phi[b] for a in range(8) for b in range(8))
        okY = okY and form == 6 * S * (A + Bn) + 24 * (m.re * rq + m.im * iq)
    GA.check("Y2(phi, phi) = 12 S N + 24 Re(m conj(Q)): the Hermitian form and the bilinear form mix (four points)",
             okY and Y2[0][4] == 12 * m.re and Y2[0][4] == F(16, 5))
    # generic couplings on the branch
    k = [F(1, 3), F(1, 5), F(-1, 7), F(0), F(0), F(0), F(0), F(1, 11), F(1, 13), F(2, 9)]
    b = running(k, g, gp, (y, yt, y, yt))
    okG = b is not None and b == covariant_running(k, g, gp, y, yt)
    GA.check("closed forms of the ten runnings with both couplings at generic k1, k2, k3, k8, k9, k10", okG)
    # integer instance: g = 1, g' = 1/2, y = yt = 1
    b1 = running(d_point(F(1), F(1, 2)), F(1), F(1, 2), (QI(1), QI(1), QI(1), QI(1)))
    okI = b1 is not None and b1[3:9] == [-48, 0, -48, 0, -24, 0] and b1[0] == F(17, 128) + F(15, 8) - 12 and b1[9] == F(21, 16) - 6 - 24
    GA.check("instance g = 1, g' = 1/2, y = yt = 1: k4 and k6 run with -48, k8 with -24, k5 = k7 = k9 = 0", okI)
    return okY and okG and okI and Y2[0][4] == F(16, 5)


def check_at_the_d_term_point_both_couplings_tilt_the_stored_vacuum_and_one_coupling_does_not():
    """At the D-term point with y on c and yt on c*: k4 + I4 k5 = k6 + I4 k7 = -24 S m,
    beta_R = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4 - 12 S^2 - 24 |m|^2, and the running potential has the slope
    24 S m lambda^3 along the normal pair at alpha = 0, beta = (-lambda, 0); with one coupling the odd quartics
    stay zero and the slope vanishes."""
    premise(DTERM_ID)
    premise(LINEAR_ID)
    premise(RUNNING_ID)
    premise(COUPLING_ID)
    premise(FORMULA_ID)
    QR, QIm, gens = setting()
    g, gp = F(2, 3), F(1, 2)
    s, t = g * g, gp * gp
    y, yt = QI(F(1, 2), F(1, 3)), QI(F(2, 3), F(-1, 5))
    S = (y.conj() * y + yt.conj() * yt).re
    m = y.conj() * yt
    Y2 = y2_matrix((y, yt, y, yt))
    kd = d_point(g, gp)
    bd = running(kd, g, gp, (y, yt, y, yt))
    w = m * (-24 * S)
    okD = bd is not None and bd == covariant_running(kd, g, gp, y, yt) and QI(bd[3], bd[4]) == w and QI(bd[5], bd[6]) == w
    R = bd[0] + bd[1] + bd[2] + bd[9]
    okR = R == F(3, 2) * s * s + s * t + t * t / 2 - 12 * S * S - 24 * (m.conj() * m).re
    GA.check("at the D-term point k4 + I4 k5 = k6 + I4 k7 = -24 S m, and beta_R = (3/2) g^4 + g^2 g'^2 + (1/2) g'^4 "
             "- 12 S^2 - 24 |m|^2", okD and okR and w != Z)
    # one coupling: the odd quartics and k8, k9 stay zero
    b0 = running(kd, g, gp, (Z, yt, Z, yt))
    b2 = running(kd, g, gp, (y, Z, y, Z))
    okO = b0 is not None and b2 is not None and b0[3:9] == [0] * 6 and b2[3:9] == [0] * 6 and b0[0] == b0[1]
    GA.check("with one coupling only (on c* or on c) the odd quartics and k8, k9 do not run at the D-term point", okO)
    # the stored vacuum alpha = 0, beta = (-lambda, 0) is not a stationary point of the running potential
    lamb = F(3)
    lamD = tensor_of(kd)
    ysc = (y, yt, y, yt)

    def slope(direction, ys, Y2m):
        f = {}
        for e in (-2, -1, 1, 2):
            phi = [F(0)] * 8
            phi[4] = -lamb
            phi[direction] = F(e)
            f[e] = beta_V(lamD, phi, gens, [g, g, g, gp], ys, Y2m)
        return (8 * (f[1] - f[-1]) - (f[2] - f[-2])) / 12

    sl = QI(slope(0, ysc, Y2), slope(1, ysc, Y2))
    one = (Z, yt, Z, yt)
    sl1 = QI(slope(0, one, y2_matrix(one)), slope(1, one, y2_matrix(one)))
    okT = sl == m * (24 * S * lamb ** 3) and sl != Z and sl1 == Z and lamb ** 3 == 27
    GA.check("at alpha = 0, beta = (-lambda, 0), lambda = 3, the running potential has the slope 24 S m lambda^3 along "
             "alpha_4 (the normal pair) with both couplings, and zero slope with one", okT)
    return okD and okR and okO and okT and S == F(761, 900)


if __name__ == "__main__":
    check_four_number_coupling_is_gauge_invariant_and_one_coupling_gives_the_mass_ratio_of_the_lift()
    check_scalar_and_gauge_loops_leave_the_d_term_surface()
    check_both_family_couplings_generate_the_odd_quartics_and_mix_the_two_kinetic_forms()
    check_at_the_d_term_point_both_couplings_tilt_the_stored_vacuum_and_one_coupling_does_not()
    raise SystemExit(1 if GA.FAILURES else 0)
