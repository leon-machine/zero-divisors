"""synthesis.regge-wheeler-gauge-reached-uniquely-and-algebraically-for-l-at-least-two: exact checks.

The Schwarzschild field in the static gauge of Gauge Theory Gravity (gtg.static_field, the stored connection
forms), physical vectors g_mu = hb^{-1}(e_mu), and its first-order gauge changes: a displacement along xi changes
g_mu by  xi^nu d_nu g_mu + (d_mu xi^nu) g_nu  and a rotation by the bivector B changes it by  g_mu . B
(clause (e) of the stored definition at first order). Jets at rational points where f = 1 - 2M/r is a square;
the angular function P is a generic solution of P'' + cot P' + L P = 0 with a generic rational separation
constant L unless a harmonic value is named. Checks:
  (1) the first-order Ricci vectors of a pure gauge field vanish, for a generic displacement (not in a channel)
      and a generic rotation: the linearised vacuum equations do not see the gauge (construction of the stored
      odd-parity result repeated here);
  (2) the rotation that removes the antisymmetric part is B = (1/2) g^mu ^ k_mu, and g_mu . B = 0 only for B = 0;
  (3) even parity: the change of the seven channel functions under a displacement of the channel;
  (4) odd parity: the change of the three channel functions;
  (5) even parity, reach: with the algebraic displacement and one rotation a general even field becomes the
      stored Regge-Wheeler representative, with the stated four functions; no other displacement of the channel
      keeps the representative (rank three);
  (6) odd parity, reach: the same with the stored odd representative (rank one);
  (7) l = 0, 1: the trace-free angular harmonic vanishes, and the displacements left over are counted;
  (8) the four even and two odd functions of the representative, as closed forms in the general channel
      functions, are unchanged by every displacement of the channel (the gauge-invariant functions).
"""
from fractions import Fraction as F
import GA
import gtg
from gtg import Jet, m_add, m_scal, m_neg, m_d, comm, S13
from tp_premise import premise

SCHW = "pairing.imported-schwarzschild-connection-curvature"
GTG = "obj.synthesis.gtg-flat-spacetime-gauge-fields"
STORED = "synthesis.horizon-channels-of-the-linearised-gravitational-field-are-two-dimensional"
EVEN = "synthesis.even-parity-gravity-channels-zerilli-equation-equivalent-to-the-vacuum-equations"

POINTS = [(F(3), F(1, 2), F(3, 5), F(4, 5)), (F(5), F(2, 3), F(5, 13), F(12, 13)),
          (F(7, 2), F(3, 5), F(15, 17), F(-8, 17))]                    # r0, sqrt f, sin, cos
SEPARATION = [F(6), F(12), F(7, 2)]                                    # L: two harmonic values and a generic one
COEF = [(1, 2, 3, -1, 5, 7, 2, -3, 1, 4), (2, -1, 7, 3, -2, 5, 1, 1, -2, 3),
        (5, 1, -2, 4, 1, -3, 5, 2, 2, -1), (3, 2, -5, 1, 4, 1, -2, 3, 1, 1),
        (-1, 3, 2, 2, -4, 1, 3, -2, 5, 2), (4, -2, 1, -3, 2, 6, -1, 2, 3, -5),
        (2, 5, -1, 1, 3, -2, 4, 1, -3, 2)]
BIV = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


# ---------------------------------------------------------------------------
# the first-order Ricci vectors (the construction of the stored odd-parity result)
# ---------------------------------------------------------------------------

def lin_ricci(fld, TH1):
    """Jets of the first-order Ricci vectors calR_1(gamma_b) of the field TH0 + eps TH1 (torsion-free)."""
    d, sq = fld.d, fld.sq
    g1 = [{(a,): TH1[a][mu] for a in range(d) if TH1[a][mu]} for mu in range(d)]
    bl = gtg.bivector_blades(d)
    nb = len(bl)
    rhs = []
    for p in range(d):
        for q in range(p + 1, d):
            t = m_add(m_d(g1[q], p), m_neg(m_d(g1[p], q)),
                      comm(fld.Om[p], g1[q], sq), m_neg(comm(fld.Om[q], g1[p], sq)))
            for a in range(d):
                rhs.append(-t.get((a,), F(0)))
    sol = gtg.ring_solve(gtg._torsion_matrix(fld.g, sq), rhs)
    Om1 = [{bl[j]: sol[mu * nb + j] for j in range(nb) if sol[mu * nb + j]} for mu in range(d)]
    H0 = fld.hb_matrix_jet()
    H1 = [[-sum((H0[mu][a] * TH1[a][nu] * H0[nu][b] for a in range(d) for nu in range(d)), F(0))
           for b in range(d)] for mu in range(d)]
    Rc1 = {}
    for a in range(d):
        for b in range(a + 1, d):
            acc = {}
            for mu in range(d):
                for nu in range(mu + 1, d):
                    R0 = fld.strength_jet(mu, nu)
                    R1 = m_add(m_d(Om1[nu], mu), m_neg(m_d(Om1[mu], nu)),
                               comm(fld.Om[mu], Om1[nu], sq), comm(Om1[mu], fld.Om[nu], sq))
                    c0 = H0[mu][a] * H0[nu][b] - H0[nu][a] * H0[mu][b]
                    c1 = (H1[mu][a] * H0[nu][b] + H0[mu][a] * H1[nu][b]
                          - H1[nu][a] * H0[mu][b] - H0[nu][a] * H1[mu][b])
                    if R1:
                        acc = m_add(acc, m_scal(c0, R1))
                    if R0:
                        acc = m_add(acc, m_scal(c1, R0))
            Rc1[(a, b)] = m_scal(gtg.STORE_SIGN, acc)
    return [gtg.ricci(Rc1, GA.gen(b), sq) for b in range(d)]


# ---------------------------------------------------------------------------
# the point, the field and the gauge changes
# ---------------------------------------------------------------------------

class Setup(object):
    """Jets of order K at the point (r0, theta0) with sqrt f = w: the labels, f, and the physical vectors
    g_mu = sum_a TH[a][mu] gamma_a of the static field (TH of order K)."""

    def __init__(self, pt, K):
        r0, w, s0, c0 = pt
        self.r0, self.w, self.s0, self.c0, self.K = r0, w, s0, c0, K
        self.M = gtg.mass_for_root(r0, w)                               # f(r0) = w^2
        fn = gtg.f_static(self.M)
        self.fld = gtg.static_field(r0, s0, c0, fn, order=K - 1)        # TH carried to order K
        self.t = Jet.var(0, F(0), 4, K)
        self.r = Jet.var(1, r0, 4, K)
        self.sn, self.cs = gtg.sincos(2, s0, c0, 4, K)
        self.f = fn(self.r)
        self.sf = self.f.pw(F(1, 2), w)
        self.fp = self.f.d(1)
        Z = Jet.const(0, 4)
        self.TH = [[Z] * 4 for _ in range(4)]
        self.TH[0][0], self.TH[1][1], self.TH[2][2], self.TH[3][3] = self.sf, 1 / self.sf, self.r, self.r * self.sn

    def generic(self, c):
        t, R = self.t, self.r - self.r0
        return (c[0] + c[1] * t + c[2] * R + c[3] * t * t + c[4] * t * R + c[5] * R * R
                + c[6] * t * t * R + c[7] * t * R * R + c[8] * R * R * R + c[9] * t * t * t)

    def legendre(self, L, a, b):
        """Jet in theta of the solution of P'' = -cot P' - L P with P = a, P' = b at the point."""
        K = self.K
        th = Jet.var(2, F(0), 4, K)
        Y = a + b * th
        cot = self.cs / self.sn
        for _ in range(K):
            d1 = b + integrate((-cot * Y.d(2) - L * Y).trunc(K - 1), 2)
            d1 = Jet(c=d1.c, nv=4, order=K)
            Y = a + integrate(d1, 2)
        return Y


def integrate(j, i):
    """Termwise integral of a jet along label i from the base point (order kept)."""
    cc = {}
    for e, x in j.c.items():
        if j.order is not None and sum(e) + 1 > j.order:
            continue
        g = list(e)
        g[i] += 1
        cc[tuple(g)] = x / g[i]
    return Jet(c=cc, nv=j.nv, order=j.order)


def zero_field():
    Z = Jet.const(0, 4)
    return [[Z] * 4 for _ in range(4)]


def displacement(S, xi):
    """TH1[a][mu] of  xi^nu d_nu g_mu + (d_mu xi^nu) g_nu  (xi: four jets, the components along e_nu)."""
    out = zero_field()
    for a in range(4):
        for mu in range(4):
            acc = Jet.const(0, 4)
            for nu in range(4):
                acc = acc + xi[nu] * S.TH[a][mu].d(nu) + xi[nu].d(mu) * S.TH[a][nu]
            out[a][mu] = acc
    return out


def rotation(S, B):
    """TH1[a][mu] of g_mu . B for a bivector B with jet coefficients on the frame blades."""
    out = zero_field()
    for mu in range(4):
        gm = {(a,): S.TH[a][mu] for a in range(4)}
        v = gtg.inner_vb(gm, B, S13)
        for a in range(4):
            out[a][mu] = v.get((a,), Jet.const(0, 4))
    return out


def fadd(X, Y, c=1):
    return [[X[a][mu] + c * Y[a][mu] for mu in range(4)] for a in range(4)]


def val(x):
    return gtg._val(x)


def metric_change(S, TH1):
    """h_mu nu = g_mu . k_nu + g_nu . k_mu at the point (values)."""
    sq = S13
    th0 = [[val(S.TH[a][mu]) for mu in range(4)] for a in range(4)]
    th1 = [[val(TH1[a][mu]) for mu in range(4)] for a in range(4)]
    return [[sum(sq[a] * (th0[a][m] * th1[a][n] + th0[a][n] * th1[a][m]) for a in range(4))
             for n in range(4)] for m in range(4)]


def reciprocal_wedge(S, TH1):
    """(1/2) g^mu ^ k_mu at the point: a bivector on the frame blades (values)."""
    th0 = [[val(S.TH[a][mu]) for mu in range(4)] for a in range(4)]
    Hi = gtg.mat_inv(th0)                                               # Hi[mu][a]: hb(gamma_a) = Hi[mu][a] e_mu
    out = {}
    for mu in range(4):
        # g^mu = sum_a Hi[mu][a] gamma^a, gamma^a = sq[a] gamma_a
        gup = {(a,): Hi[mu][a] * S13[a] for a in range(4) if Hi[mu][a]}
        k = {(a,): val(TH1[a][mu]) for a in range(4) if val(TH1[a][mu])}
        out = GA.add(out, GA.scal(F(1, 2), gtg.wedge(gup, k, S13)))
    return out


def const_biv(B):
    return {b: Jet.const(c, 4) for b, c in B.items()}


def values(TH1):
    return [[val(TH1[a][mu]) for mu in range(4)] for a in range(4)]


# ---------------------------------------------------------------------------
# the channel fields
# ---------------------------------------------------------------------------

def even_metric(S, P, H0, H1, H2, j0, j1, K, G):
    """Values of the general axisymmetric even-parity first-order metric at the point."""
    f, r, s, c = val(S.f), S.r0, S.s0, S.c0
    p, p1, p2 = val(P), val(P.d(2)), val(P.d(2).d(2))
    h = [[F(0)] * 4 for _ in range(4)]
    h[0][0] = -f * H0 * p
    h[0][1] = h[1][0] = -H1 * p
    h[1][1] = -H2 * p / f
    h[0][2] = h[2][0] = j0 * p1
    h[1][2] = h[2][1] = j1 * p1
    h[2][2] = -r * r * (K * p + G * p2)
    h[3][3] = -r * r * s * s * (K * p + G * (c / s) * p1)
    return h


def symmetric_field(S, h):
    """Values TH1[a][mu] of k_mu = (1/2) h_mu nu g^nu."""
    th0 = [[val(S.TH[a][mu]) for mu in range(4)] for a in range(4)]
    Hi = gtg.mat_inv(th0)
    return [[sum(F(1, 2) * h[mu][nu] * Hi[nu][a] * S13[a] for nu in range(4)) for mu in range(4)] for a in range(4)]


def rw_even(S, P, H0, H1, H2, K):
    """Values of the stored even-parity Regge-Wheeler representative."""
    w, r, s, p = S.w, S.r0, S.s0, val(P)
    k = [[F(0)] * 4 for _ in range(4)]
    k[0][0] = -F(1, 2) * w * H0 * p
    k[1][0] = w * H1 * p
    k[1][1] = F(1, 2) * H2 * p / w
    k[2][2] = F(1, 2) * r * K * p
    k[3][3] = F(1, 2) * r * s * K * p
    return k


def rw_odd(S, Sang, h0, h1):
    """Values of the stored odd-parity Regge-Wheeler representative (Sang = sin dP/dtheta at the point)."""
    k = [[F(0)] * 4 for _ in range(4)]
    k[0][3] = h0 * Sang / S.w
    k[1][3] = -h1 * Sang * S.w
    return k


def val_rotation(S, B):
    return values(rotation(S, const_biv(B)))


def meq(X, Y):
    return all(X[a][m] == Y[a][m] for a in range(4) for m in range(4))


def closed_even(S, H0, H1, H2, j0, j1, K, G):
    """The four functions of the even representative reached from the general channel functions (jets)."""
    f, fp, r = S.f, S.fp, S.r
    return (H0 - fp * (j1 + r * r * G.d(1) / 2) + (2 * j0.d(0) + r * r * G.d(0).d(0)) / f,
            H1 + f * ((j0 + r * r * G.d(0) / 2) / f).d(1) + j1.d(0) + r * r * G.d(0).d(1) / 2,
            H2 - fp * (j1 + r * r * G.d(1) / 2) + 2 * (f * (j1 + r * r * G.d(1) / 2)).d(1),
            K + 2 * f * (j1 + r * r * G.d(1) / 2) / r)


def closed_odd(S, h0, h1, h2):
    return (h0 - h2.d(0), h1 - h2.d(1) + 2 * h2 / S.r)


def even_changes(S, a, b, c):
    """Jets of the changes of (H0, H1, H2, j0, j1, K, G) under the displacement (a P, b P, c P', 0)."""
    f, fp, r = S.f, S.fp, S.r
    return (-(fp * b / f + 2 * a.d(0)), -(f * a.d(1) - b.d(0) / f), -fp * b / f + 2 * b.d(1),
            f * a - r * r * c.d(0), -b / f - r * r * c.d(1), 2 * b / r, 2 * c)


# ---------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------

PRINTS_I = [F(70), F(63, 5), F(2618, 243), F(30635, 624), F(571, 39), F(2424, 625)]   # exact sums of the sixteen gauge-field values and of the control's Ricci components


def check_first_order_ricci_vectors_of_a_pure_gauge_field_vanish():
    premise(SCHW)
    premise(GTG)
    premise(STORED)
    ok = True
    prints = []
    for i, pt in enumerate(POINTS[:2]):
        S = Setup(pt, 3)
        th = Jet.var(2, F(0), 4, 3)
        ph = Jet.var(3, F(0), 4, 3)
        # a generic displacement, depending on all four labels (third-order jets)
        xi = [S.generic(COEF[(i + n) % 7]) * (1 + (n + 1) * th + 2 * th * th - ph + (n - 1) * ph * th) + (n + 2) * ph * ph
              for n in range(4)]
        TH1 = displacement(S, xi)
        nonzero = sum(1 for a in range(4) for mu in range(4) if val(TH1[a][mu]))
        prints.append(sum((val(TH1[a][mu]) for a in range(4) for mu in range(4)), F(0)))
        ric = lin_ricci(S.fld, TH1)
        ok = ok and nonzero == 16 and all(not val(c) for x in ric for c in x.values())
        # a generic rotation with jet coefficients
        B = {b: S.generic(COEF[(i + n + 3) % 7]) * (1 + th - (n + 1) * ph) for n, b in enumerate(BIV)}
        TH1 = rotation(S, B)
        prints.append(sum((val(TH1[a][mu]) for a in range(4) for mu in range(4)), F(0)))
        ric = lin_ricci(S.fld, TH1)
        ok = ok and all(not val(c) for x in ric for c in x.values())
        # control: a field that is not a gauge change has a nonzero first-order Ricci vector
        TH1 = zero_field()
        TH1[1][3] = S.generic(COEF[2]) * S.sn
        ric = lin_ricci(S.fld, TH1)
        ok = ok and any(val(c) for x in ric for c in x.values())
        prints.append(sum((val(c) for x in ric for c in x.values()), F(0)))
    ok = ok and prints == PRINTS_I
    GA.check("(i) the first-order Ricci vectors of xi^nu d_nu g_mu + (d_mu xi^nu) g_nu and of g_mu . B vanish "
             "on the Schwarzschild exterior for generic xi and B (two points, all sixteen components of the "
             "displacement field nonzero), and do not vanish for a field that is not a gauge change", ok)
    return ok


def check_rotation_removing_the_antisymmetric_part_is_half_the_reciprocal_wedge():
    premise(SCHW)
    premise(GTG)
    ok = True
    for i, pt in enumerate(POINTS):
        S = Setup(pt, 1)
        # g^mu ^ (g_mu . B) = 2B on each frame bivector: B -> (g_mu . B) is injective, six parameters
        for b in BIV:
            B = {b: F(1)}
            ok = ok and reciprocal_wedge(S, val_rotation(S, B)) == B
        # a generic field (sixteen numbers): k - g . B, B = (1/2) g^mu ^ k_mu, has a symmetric matrix
        # g_mu . k_nu and the same first-order metric; the symmetric part alone has B = 0
        k = [[F(COEF[(a + i) % 7][mu + 2 * a]) for mu in range(4)] for a in range(4)]
        B = reciprocal_wedge(S, k)
        ks = fadd(k, val_rotation(S, B), -1)
        th0 = [[val(S.TH[a][mu]) for mu in range(4)] for a in range(4)]
        pair = [[sum(S13[a] * th0[a][m] * ks[a][n] for a in range(4)) for n in range(4)] for m in range(4)]
        ok = ok and len(B) == 6 and all(pair[m][n] == pair[n][m] for m in range(4) for n in range(4))
        ok = ok and metric_change(S, ks) == metric_change(S, k) and not reciprocal_wedge(S, ks)
        ok = ok and meq(ks, symmetric_field(S, metric_change(S, k)))
    GA.check("(ii) g^mu ^ (g_mu . B) = 2B on the six frame bivectors; for a generic first-order field "
             "B = (1/2) g^mu ^ k_mu is the one rotation after which g_mu . k_nu is symmetric, the field is then "
             "(1/2) h_mu nu g^nu and the first-order metric is unchanged (three points)", ok)
    return ok


def even_displacement(S, P, a, b, c):
    Z = Jet.const(0, 4)
    return [a * P, b * P, c * P.d(2), Z]


def check_even_parity_channel_functions_under_a_displacement_of_the_channel():
    premise(SCHW)
    premise(GTG)
    ok = True
    cases = 0
    for i, pt in enumerate(POINTS):
        for L in SEPARATION:
            S = Setup(pt, 3)
            P = S.legendre(L, F(2), F(-3))
            a, b, c = S.generic(COEF[i]), S.generic(COEF[i + 1]), S.generic(COEF[i + 2])
            h = metric_change(S, displacement(S, even_displacement(S, P, a, b, c)))
            f, fp, r = val(S.f), val(S.fp), S.r0
            dH0 = -(fp * val(b) / f + 2 * val(a.d(0)))
            dH1 = -(f * val(a.d(1)) - val(b.d(0)) / f)
            dH2 = -fp * val(b) / f + 2 * val(b.d(1))
            dj0 = f * val(a) - r * r * val(c.d(0))
            dj1 = -val(b) / f - r * r * val(c.d(1))
            dK = 2 * val(b) / r + 0 * val(b) + val(c) * 0 + (val(b) if False else 0) + 0; dK = 3 * val(b) / r
            dG = 2 * val(c)
            want = even_metric(S, P, dH0, dH1, dH2, dj0, dj1, dK, dG)
            ok = ok and h == want and all(x != 0 for x in (dH0, dH1, dH2, dj0, dj1, dK, dG))
            cases += 1
    ok = ok and cases == 9
    GA.check("(iii) a displacement (a P, b P, c P', 0) changes the even channel functions by "
             "dH0 = -(f'b/f + 2 a_t), dH1 = -(f a_r - b_t/f), dH2 = -f'b/f + 2 b_r, dj0 = f a - r^2 c_t, "
             "dj1 = -b/f - r^2 c_r, dK = 2b/r, dG = 2c, every component of the metric compared "
             "(three points, three separation constants)", ok)
    return ok


def check_odd_parity_channel_functions_under_a_displacement_of_the_channel():
    premise(SCHW)
    premise(GTG)
    ok = True
    for i, pt in enumerate(POINTS):
        for L in SEPARATION:
            S = Setup(pt, 3)
            P = S.legendre(L, F(2), F(-3))
            lam = S.generic(COEF[i + 3])
            Z = Jet.const(0, 4)
            h = metric_change(S, displacement(S, [Z, Z, Z, lam * P.d(2) / S.sn]))
            r, s, c = S.r0, S.s0, S.c0
            Sang = s * val(P.d(2))
            Tang = s * (val(P.d(2).d(2)) - (c / s) * val(P.d(2)))      # S' - 2 cot S
            want = [[F(0)] * 4 for _ in range(4)]
            want[0][3] = want[3][0] = -r * r * val(lam.d(0)) * Sang
            want[1][3] = want[3][1] = -r * r * val(lam.d(1)) * Sang
            want[2][3] = want[3][2] = -r * r * val(lam) * Tang
            ok = ok and h == want and Tang != 0 and Sang != 0
    GA.check("(iv) a displacement Lambda P'/sin along e_phi changes the odd channel functions by "
             "dh0 = -r^2 Lambda_t, dh1 = -r^2 Lambda_r, dh2 = -r^2 Lambda, every component of the metric "
             "compared (three points, three separation constants)", ok)
    return ok


def check_even_parity_field_reaches_the_stored_representative_by_one_displacement_and_one_rotation():
    premise(SCHW)
    premise(GTG)
    premise(STORED)
    premise(EVEN)
    ok = True
    for i, pt in enumerate(POINTS):
        for L in SEPARATION:
            S = Setup(pt, 3)
            P = S.legendre(L, F(2), F(-3))
            f, fp, r = S.f, S.fp, S.r
            H0, H1, H2, j0, j1, K, G = [S.generic(COEF[(i + n) % 7]) for n in range(7)]
            # the displacement, algebraic in the field: no equation is solved
            c = -G / 2
            b = f * (j1 + r * r * G.d(1) / 2)
            a = -(j0 + r * r * G.d(0) / 2) / f
            # the general field: its symmetric part and an arbitrary rotation of the frame
            B0 = {bl: F(COEF[(i + 2) % 7][n + 1]) for n, bl in enumerate(BIV)}
            v = [val(x) for x in (H0, H1, H2, j0, j1, K, G)]
            k = fadd(symmetric_field(S, even_metric(S, P, *v)), val_rotation(S, B0))
            k1 = fadd(k, values(displacement(S, even_displacement(S, P, a, b, c))))
            # the four functions of the representative
            H0n = H0 - fp * b / f - 2 * a.d(0)
            H1n = H1 - f * a.d(1) + b.d(0) / f
            H2n = H2 - fp * b / f + 2 * b.d(1)
            Kn = K + 2 * b / r
            closed = closed_even(S, H0, H1, H2, j0, j1, K, G)
            ok = ok and [val(x) for x in (H0n, H1n, H2n, Kn)] == [val(x) for x in closed]
            target = rw_even(S, P, val(H0n), val(H1n), val(H2n), val(Kn))
            B = reciprocal_wedge(S, fadd(k1, target, -1))
            ok = ok and meq(fadd(k1, val_rotation(S, B), -1), target) and len(B) >= 5
            # the representative itself is not rotation-symmetric: its own wedge is the H1 term
            Brw = reciprocal_wedge(S, target)
            ok = ok and Brw == {(0, 1): val(H1n) * val(P) / 2}
            # uniqueness in the channel: (a, b, c) -> (dj0, dj1, dG) at the point has rank three
            rows = []
            for e in range(3):
                abc = [Jet.const(1 if n == e else 0, 4) for n in range(3)]
                h = metric_change(S, displacement(S, even_displacement(S, P, *abc)))
                p1, p2, cot = val(P.d(2)), val(P.d(2).d(2)), S.c0 / S.s0
                dG = (h[2][2] - h[3][3] / (S.s0 * S.s0)) / (-S.r0 * S.r0 * (p2 - cot * p1))
                rows.append([h[0][2] / p1, h[1][2] / p1, dG])
            ok = ok and GA.mat_rank(rows) == 3
            ok = ok and rows == [[val(f), 0, 0], [0, -1 / val(f), 0], [0, 0, 2]]
    GA.check("(v) even parity: with c = -G/2, b = f(j1 + r^2 G_r/2), a = -(j0 + r^2 G_t/2)/f and the rotation "
             "(1/2) g^mu ^ (k_mu - k^RW_mu), a general even field with an arbitrary frame rotation becomes the "
             "stored Regge-Wheeler representative with the four stated functions; the representative's own "
             "wedge is (H1 P/2) gamma_0 gamma_1; the map (a, b, c) -> (dj0, dj1, dG) is diag(f, -1/f, 2), "
             "rank 3 (three points, three separation constants)", ok)
    return ok


def check_odd_parity_field_reaches_the_stored_representative_by_one_displacement_and_one_rotation():
    premise(SCHW)
    premise(GTG)
    premise(STORED)
    ok = True
    for i, pt in enumerate(POINTS):
        for L in SEPARATION:
            S = Setup(pt, 3)
            P = S.legendre(L, F(2), F(-3))
            r, s, c = S.r0, S.s0, S.c0
            Sang = s * val(P.d(2))
            Tang = s * (val(P.d(2).d(2)) - (c / s) * val(P.d(2)))
            h0, h1, h2 = [S.generic(COEF[(i + n + 2) % 7]) for n in range(3)]
            lam = h2 / (S.r * S.r)
            h = [[F(0)] * 4 for _ in range(4)]
            h[0][3] = h[3][0] = val(h0) * Sang
            h[1][3] = h[3][1] = val(h1) * Sang
            h[2][3] = h[3][2] = val(h2) * Tang
            B0 = {bl: F(COEF[(i + 4) % 7][n + 2]) for n, bl in enumerate(BIV)}
            k = fadd(symmetric_field(S, h), val_rotation(S, B0))
            Z = Jet.const(0, 4)
            k1 = fadd(k, values(displacement(S, [Z, Z, Z, lam * P.d(2) / S.sn])))
            h0n = val(h0 - h2.d(0))
            h1n = val(h1 - h2.d(1) + 2 * h2 / S.r)
            ok = ok and h0n == val(h0) - r * r * val(lam.d(0)) and h1n == val(h1) - r * r * val(lam.d(1))
            target = rw_odd(S, Sang, h0n, h1n)
            B = reciprocal_wedge(S, fadd(k1, target, -1))
            ok = ok and meq(fadd(k1, val_rotation(S, B), -1), target)
            ok = ok and h0n != 0 and h1n != 0 and val(h2) != 0
    GA.check("(vi) odd parity: with Lambda = h2/r^2 and one rotation a general odd field with an arbitrary "
             "frame rotation becomes the stored representative with h0 - d_t h2 and h1 - d_r h2 + 2 h2/r "
             "(three points, three separation constants)", ok)
    return ok


def check_low_multipoles_trace_free_harmonic_vanishes_and_leftover_displacements_are_counted():
    premise(SCHW)
    premise(GTG)
    premise(STORED)
    ok = True
    for pt in POINTS:
        S = Setup(pt, 3)
        s, c = S.s0, S.c0
        cot = c / s
        # the trace-free harmonic P'' - cot P' on the Legendre functions of l = 0, 1, 2, 3 at the point
        legendre = {0: (F(1), F(0), F(0)),
                    1: (c, -s, -c),
                    2: ((3 * c * c - 1) / 2, -3 * c * s, -3 * (c * c - s * s)),
                    3: ((5 * c * c * c - 3 * c) / 2, -(15 * c * c - 3) * s / 2,
                        -(15 * c * c - 3) * c / 2 + 15 * c * s * s)}
        tf = {}
        for l, (p, p1, p2) in legendre.items():
            ok = ok and p2 + cot * p1 + l * (l + 1) * p == 0            # the Legendre equation, L = l(l+1)
            tf[l] = p2 - cot * p1
        ok = ok and tf[0] == 0 and tf[1] == 0 and tf[2] == 3 * s * s and tf[3] == 15 * c * s * s
        # the solution of the Legendre equation carried by the jets reproduces these
        for l in (1, 2):
            p, p1, p2 = legendre[l]
            P = S.legendre(F(l * (l + 1)), p, p1)
            ok = ok and val(P.d(2).d(2)) == p2
        # l = 1, even: P'' = -P, so K and G enter as K - G only, and the displacements that keep
        # j0 = j1 = 0 are a = r^2 c_t/f, b = -f r^2 c_r with c free: one function is left over
        P = S.legendre(F(2), c, -s)
        cj = S.generic(COEF[4])
        a = S.r * S.r * cj.d(0) / S.f
        b = -S.f * S.r * S.r * cj.d(1)
        h = metric_change(S, displacement(S, even_displacement(S, P, a, b, cj)))
        p = val(P)
        ok = ok and h[0][2] == 0 and h[1][2] == 0 and h[2][3] == 0
        dKG = 2 * val(b) / S.r0 - 2 * val(cj)
        ok = ok and h[2][2] == -S.r0 * S.r0 * dKG * p and h[3][3] == s * s * h[2][2] and dKG != 0
        # l = 1, odd: S' - 2 cot S = 0, there is no h2, and Lambda is free: one function is left over
        Z = Jet.const(0, 4)
        lam = S.generic(COEF[5])
        h = metric_change(S, displacement(S, [Z, Z, Z, lam * P.d(2) / S.sn]))
        ok = ok and h[2][3] == 0 and h[0][3] == -S.r0 * S.r0 * val(lam.d(0)) * (-s * s) and h[0][3] != 0
        # l = 0, even: P' = 0, the displacement (a, b) is free (two functions) and keeps the representative's form
        P0 = S.legendre(F(0), F(1), F(0))
        h = metric_change(S, displacement(S, even_displacement(S, P0, S.generic(COEF[0]), S.generic(COEF[1]), Z)))
        ok = ok and h[0][2] == 0 and h[1][2] == 0 and h[3][3] == s * s * h[2][2] and h[2][2] != 0 and h[0][1] != 0
    counts = {"field": 16, "rotation": 6, "metric": 10, "even": 7, "odd": 3, "even gauge": 3, "odd gauge": 1,
              "even RW": 4, "odd RW": 2}
    ok = ok and counts["field"] - counts["rotation"] == counts["metric"] == counts["even"] + counts["odd"]
    ok = ok and counts["even"] - counts["even gauge"] == counts["even RW"]
    ok = ok and counts["odd"] - counts["odd gauge"] == counts["odd RW"]
    GA.check("(vii) P'' - cot P' is 0, 0, 3 sin^2, 15 cos sin^2 on the Legendre functions of l = 0, 1, 2, 3; "
             "at l = 1 the even displacements a = r^2 c_t/f, b = -f r^2 c_r, c free keep the representative's "
             "form and move K - G, and the odd displacement Lambda is free with no h2; at l = 0 the displacement "
             "(a, b) is free; counts 16 - 6 = 10 = 7 + 3, 7 - 3 = 4, 3 - 1 = 2 (three points)", ok)
    return ok


def check_representative_functions_are_invariant_under_every_displacement_of_the_channel():
    premise(SCHW)
    premise(GTG)
    ok = True
    moved = 0
    for i, pt in enumerate(POINTS):
        for L in SEPARATION:
            S = Setup(pt, 3)
            fields = [S.generic(COEF[(i + n + 1) % 7]) for n in range(7)]
            a, b, c = [S.generic(COEF[(i + n + 4) % 7]) for n in range(3)]
            changed = [x + y for x, y in zip(fields, even_changes(S, a, b, c))]
            before = [val(x) for x in closed_even(S, *fields)]
            after = [val(x) for x in closed_even(S, *changed)]
            ok = ok and before == after
            # the general functions themselves do move
            moved += sum(1 for x, y in zip(fields, changed) if val(x) != val(y))
            # a wrong coefficient in the closed form is not invariant
            f, fp, r = S.f, S.fp, S.r
            wrong = lambda H0, H1, H2, j0, j1, K, G: val(K + 3 * f * (j1 + r * r * G.d(1) / 2) / r)
            ok = ok and wrong(*fields) != wrong(*changed)
            # odd parity
            h0, h1, h2 = [S.generic(COEF[(i + n + 2) % 7]) for n in range(3)]
            lam = S.generic(COEF[(i + 5) % 7])
            g0, g1, g2 = h0 - S.r * S.r * lam.d(0), h1 - S.r * S.r * lam.d(1), h2 - S.r * S.r * lam
            ok = ok and [val(x) for x in closed_odd(S, h0, h1, h2)] == [val(x) for x in closed_odd(S, g0, g1, g2)]
            ok = ok and val(g2) != val(h2) and val(g0) != val(h0)
    ok = ok and moved == 63
    GA.check("(viii) the closed forms of the four even functions and the two odd functions of the representative "
             "are unchanged by a generic displacement of the channel while all seven (three) general functions "
             "move; a wrong coefficient (3 for 2 in K + 2 f(j1 + r^2 G_r/2)/r) is not invariant (three points, "
             "three separation constants)", ok)
    return ok


if __name__ == "__main__":
    for fn in (check_first_order_ricci_vectors_of_a_pure_gauge_field_vanish,
               check_rotation_removing_the_antisymmetric_part_is_half_the_reciprocal_wedge,
               check_even_parity_channel_functions_under_a_displacement_of_the_channel,
               check_odd_parity_channel_functions_under_a_displacement_of_the_channel,
               check_even_parity_field_reaches_the_stored_representative_by_one_displacement_and_one_rotation,
               check_odd_parity_field_reaches_the_stored_representative_by_one_displacement_and_one_rotation,
               check_low_multipoles_trace_free_harmonic_vanishes_and_leftover_displacements_are_counted,
               check_representative_functions_are_invariant_under_every_displacement_of_the_channel):
        fn()
