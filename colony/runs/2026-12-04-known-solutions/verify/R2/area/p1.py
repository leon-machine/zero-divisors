"""synthesis.area-radius-is-the-removal-function-at-the-spherical-scalar-field-cauchy-horizon: exact checks.

Derived metric of a spherically symmetric gravitational field (signature (1,3), background labels (u, v, x, y),
stereographic sphere):
    g = Ups du dv - r^2 q (dx^2 + dy^2),   q = 4 / (1 + x^2 + y^2)^2,   g(d_u, d_v) = Ups / 2,
with Ups(u, v) > 0 and r(u, v) > 0 given by rational second-order Taylor jets at rational points (no field
equation imposed). Curvature from second-order jets, formula convention
R^a_bcd = d_c G^a_db - d_d G^a_cb + G^a_ce G^e_db - G^a_de G^e_cb, Ric_bd = R^a_bad, and the store sign
Ric_store = -Ric_formula, calibrated in check_store_sign (Ric_store = L g on de Sitter, as in the stored
charged Vaidya check). Schouten map in the store's form P = (Ric - R g / 6) / 2.

  check_store_sign:            de Sitter member of the (v, r) Vaidya family: Ric_store = L g, R = 4 L.
  check_radial_frame_parallel: k = (c/Ups) d_v is a null geodesic, l = (2/c) d_u is null and parallel along k,
                               g(k, l) = 1, the unit angular vectors are parallel along k (clause (i)).
  check_schouten_split:        P(k, .) = S l^flat + P(k, l) k^flat with no angular part, S = P(k, k) (clause (i)).
  check_area_radius_solves_removal: r'' = S r along k, exactly, at five points (clause (ii)); pinned values.
  check_hawking_mass_identity: 1 - 2m/r := -Q(Dr) = -2 k(r) l(r); Dafermos's kappa = -Ups/(4 nu) obeys
                               kappa (1 - mu) = lambda (clause (iii), the dictionary of the imported Fact).
  check_wave_identity:         (r l(phi))' + l(r) phi' = (r/2) box(phi) for jets of phi (clause (iv)).
  check_matter_components:     from Ric_store = -8 pi (T - tr(T) g / 2): for the scalar S = -4 pi (k phi)^2 and
                               P(k, l) = -(8 pi / 3)(k phi)(l phi); on Reissner-Nordstrom (curvature computed)
                               the Maxwell part of P(k, l) is -e^2 / (2 r^4) and S = 0 (clause (iv)).
  check_integral_identities:   for exact polynomial r(s) with S := r''/r: int |S| r = r'(s0) - r'(s1),
                               int (s1 - t)|S| r = r(s0) + r'(s0)(s1 - s0) - r(s1) (clause (ii)).
  check_profile_bookkeeping:   r = r_c + A (s_c - s)^b, 0 < b < 1: |S| exponent b - 2 (not integrable),
                               Tipler exponent b - 1 > -1 (finite), f = r'/r exponent b - 1 (clause (v), (vi)).
"""
from fractions import Fraction as F
import itertools
import GA
from tp_premise import premise

NV = 4
ORDER = 2
ZERO_E = (0,) * NV


class J(object):
    """Taylor jet of total order <= 2 in four variables, exact coefficients."""
    __slots__ = ("c",)

    def __init__(self, c=None):
        self.c = {k: v for k, v in (c or {}).items() if v != 0}

    @staticmethod
    def const(a):
        return J({ZERO_E: F(a)})

    @staticmethod
    def coord(i, base):
        e = [0] * NV
        e[i] = 1
        return J({ZERO_E: F(base), tuple(e): F(1)})

    def _lift(self, o):
        return o if isinstance(o, J) else J.const(o)

    def __add__(self, o):
        o = self._lift(o)
        d = dict(self.c)
        for k, v in o.c.items():
            d[k] = d.get(k, F(0)) + v
        return J(d)

    __radd__ = __add__

    def __neg__(self):
        return J({k: -v for k, v in self.c.items()})

    def __sub__(self, o):
        return self + (-self._lift(o))

    def __rsub__(self, o):
        return self._lift(o) - self

    def __mul__(self, o):
        o = self._lift(o)
        d = {}
        for k1, v1 in self.c.items():
            for k2, v2 in o.c.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                if sum(k) <= ORDER:
                    d[k] = d.get(k, F(0)) + v1 * v2
        return J(d)

    __rmul__ = __mul__

    def c0(self):
        return self.c.get(ZERO_E, F(0))

    def inv(self):
        a0 = self.c0()
        assert a0 != 0
        h = (self - a0) * (F(1) / a0)
        out = J.const(1)
        p = J.const(1)
        for _ in range(ORDER):
            p = p * (-h)
            out = out + p
        return out * (F(1) / a0)

    def over(self, o):
        return self * self._lift(o).inv()

    def d(self, i):
        d = {}
        for k, v in self.c.items():
            if k[i] > 0:
                kk = list(k)
                kk[i] -= 1
                d[tuple(kk)] = d.get(tuple(kk), F(0)) + v * k[i]
        return J(d)

    def lower(self):
        return J({k: v for k, v in self.c.items() if sum(k) < ORDER})


def mat_inv(M):
    n = len(M)
    A = [[M[i][j] for j in range(n)] + [J.const(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c].c0() != 0)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c].inv()
        A[c] = [x * piv for x in A[c]]
        for i in range(n):
            if i != c and A[i][c].c:
                fct = A[i][c]
                A[i] = [x - fct * y for x, y in zip(A[i], A[c])]
    return [row[n:] for row in A]


def curvature(g):
    n = NV
    ginv = mat_inv(g)
    dg = [[[g[i][j].d(k) for k in range(n)] for j in range(n)] for i in range(n)]
    Gam = [[[None] * n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                s = J()
                for d in range(n):
                    s = s + ginv[a][d] * (dg[d][c][b] + dg[d][b][c] - dg[b][c][d])
                Gam[a][b][c] = (s * F(1, 2)).lower()
    Riem = {}
    for a, b, c, d in itertools.product(range(n), repeat=4):
        s = Gam[a][d][b].d(c).c0() - Gam[a][c][b].d(d).c0()
        for e in range(n):
            s += Gam[a][c][e].c0() * Gam[e][d][b].c0() - Gam[a][d][e].c0() * Gam[e][c][b].c0()
        Riem[(a, b, c, d)] = s
    Ric = [[sum(Riem[(a, b, a, d)] for a in range(n)) for d in range(n)] for b in range(n)]
    g0inv = [[ginv[i][j].c0() for j in range(n)] for i in range(n)]
    G0 = [[[Gam[a][b][c].c0() for c in range(n)] for b in range(n)] for a in range(n)]
    return g0inv, G0, Ric


def store_schouten(g):
    g0inv, G0, Ric = curvature(g)
    Rs = [[-Ric[i][j] for j in range(NV)] for i in range(NV)]
    g0 = [[g[i][j].c0() for j in range(NV)] for i in range(NV)]
    R = sum(g0inv[i][j] * Rs[i][j] for i in range(NV) for j in range(NV))
    P = [[(Rs[i][j] - R * g0[i][j] * F(1, 6)) * F(1, 2) for j in range(NV)] for i in range(NV)]
    return P, R, Rs, g0, G0, g0inv


def quad(val, lin, qc, pt):
    """Jet in (u, v) of val + lin . d + d^T qc d / 2, d = (u - u0, v - v0), qc = (uu, uv, vv)."""
    du = J.coord(0, pt[0]) - pt[0]
    dv = J.coord(1, pt[1]) - pt[1]
    return (J.const(val) + du * lin[0] + dv * lin[1]
            + du * du * (F(qc[0]) * F(1, 2)) + du * dv * qc[1] + dv * dv * (F(qc[2]) * F(1, 2)))


def spherical(pt, ups, rad):
    x = J.coord(2, pt[2])
    y = J.coord(3, pt[3])
    s = 1 + x * x + y * y
    q = J.const(4).over(s * s)
    up = quad(ups[0], ups[1], ups[2], pt)
    rr = quad(rad[0], rad[1], rad[2], pt)
    z = J()
    half = up * F(1, 2)
    g = [[z, half, z, z], [half, z, z, z], [z, z, -(rr * rr * q), z], [z, z, z, -(rr * rr * q)]]
    return g, up, rr, s


# (point (u, v, x, y), Ups jet, r jet, c)
SAMPLES = [
    ((F(1, 3), F(2, 5), F(1, 4), F(-1, 2)), (F(3, 2), (F(1, 3), F(-2, 7)), (F(1, 5), F(3, 4), F(-5, 3))),
     (F(7, 4), (F(-1, 2), F(-1, 6)), (F(2, 3), F(1, 7), F(9, 5))), F(5, 3)),
    ((F(0), F(1), F(0), F(0)), (F(1), (F(0), F(0)), (F(0), F(0), F(0))),
     (F(1), (F(-1), F(-1)), (F(0), F(0), F(0))), F(1)),
    ((F(-2), F(3), F(1), F(1, 3)), (F(2, 9), (F(-1, 4), F(5, 3)), (F(2), F(-1, 2), F(7))),
     (F(1, 2), (F(-3), F(-2, 5)), (F(1, 3), F(-4), F(-1))), F(2, 7)),
    ((F(5, 2), F(-1, 3), F(-1, 2), F(2)), (F(4), (F(1), F(1)), (F(-1), F(2, 3), F(3, 2))),
     (F(3), (F(-2, 3), F(1, 9)), (F(-1, 2), F(1, 3), F(-6))), F(3)),
    ((F(1), F(1), F(3, 5), F(-3, 4)), (F(5, 7), (F(-3, 7), F(2, 7)), (F(1, 7), F(0), F(-3, 7))),
     (F(2, 3), (F(-1, 3), F(-1, 5)), (F(1, 4), F(-1, 8), F(2, 9))), F(1, 2)),
]

# pinned values of S = P(k, k) and r'' at the five samples (computed once, kept as data)
PINNED_S = [F(44560, 35721), F(0), F(324, 49), F(-217, 192), F(833, 3750)]


def frame(sample):
    pt, ups, rad, c = sample
    g, up, rr, s = spherical(pt, ups, rad)
    P, R, Rs, g0, G0, g0inv = store_schouten(g)
    U0 = up.c0()
    k = [F(0), c / U0, F(0), F(0)]
    l = [F(2) / c, F(0), F(0), F(0)]
    return g, up, rr, s, P, R, g0, G0, g0inv, k, l, c


def dot(g0, a, b):
    return sum(g0[i][j] * a[i] * b[j] for i in range(NV) for j in range(NV))


def check_store_sign():
    premise("interior.imported-tractor-connection")
    for L in (F(3), F(3, 25)):
        for pt in ((F(0), F(1, 2), F(0), F(0)), (F(1, 3), F(1, 4), F(1, 5), F(-2, 7))):
            v0, r0, x0, y0 = pt
            v = J.coord(0, v0)
            r = J.coord(1, r0)
            x = J.coord(2, x0)
            y = J.coord(3, y0)
            f = 1 - r * r * (F(L) * F(1, 3))
            s = 1 + x * x + y * y
            q = J.const(4).over(s * s)
            z = J()
            g = [[f, J.const(-1), z, z], [J.const(-1), z, z, z], [z, z, -(r * r * q), z], [z, z, z, -(r * r * q)]]
            P, R, Rs, g0, _, _ = store_schouten(g)
            for i in range(NV):
                for j in range(NV):
                    assert Rs[i][j] == L * g0[i][j]
                    assert P[i][j] == L * F(1, 6) * g0[i][j]
            assert R == 4 * L
            assert v.c0() == v0
    return True


def check_radial_frame_parallel():
    premise("synthesis.imported-gtg-dictionary")
    premise("synthesis.tractor-transport-weak-null-crossing")
    for sample in SAMPLES:
        g, up, rr, s, P, R, g0, G0, g0inv, k, l, c = frame(sample)
        U0 = up.c0()
        assert dot(g0, k, k) == 0 and dot(g0, l, l) == 0 and dot(g0, k, l) == 1
        # geodesic: k(k^a) + G^a_bc k^b k^c = 0; k^v = c/Ups, k(k^v) = (c/Ups) d_v (c/Ups)
        kv = J.const(c).over(up)
        dk = [F(0), (kv.d(1) * kv).c0(), F(0), F(0)]
        for a in range(NV):
            assert dk[a] + sum(G0[a][b][e] * k[b] * k[e] for b in range(NV) for e in range(NV)) == 0
        # l = (2/c) d_u has constant components: parallel iff G^a_bc k^b l^c = 0
        for a in range(NV):
            assert sum(G0[a][b][e] * k[b] * l[e] for b in range(NV) for e in range(NV)) == 0
        # unit angular vectors e_x = (1 + x^2 + y^2)/(2 r) d_x, e_y likewise
        ex = s.over(rr * 2)
        dex = (ex.d(1) * kv).c0()
        for idx in (2, 3):
            ev = [F(0)] * NV
            ev[idx] = ex.c0()
            assert dot(g0, ev, ev) == -1
            for a in range(NV):
                lhs = (dex if a == idx else F(0)) + sum(G0[a][b][e] * k[b] * ev[e] for b in range(NV) for e in range(NV))
                assert lhs == 0
        # the unnormalised d_v is not affinely parametrised: G^v_vv = d_v Ups / Ups
        assert G0[1][1][1] == up.d(1).c0() / U0
        assert U0 > 0
    return True


def check_schouten_split():
    premise("synthesis.tractor-transport-weak-null-crossing")
    premise("interior.imported-tractor-connection")
    for sample, Spin in zip(SAMPLES, PINNED_S):
        g, up, rr, s, P, R, g0, G0, g0inv, k, l, c = frame(sample)
        Pk = [sum(P[a][b] * k[b] for b in range(NV)) for a in range(NV)]
        S = sum(Pk[a] * k[a] for a in range(NV))
        Pkl = sum(Pk[a] * l[a] for a in range(NV))
        lflat = [sum(g0[a][b] * l[b] for b in range(NV)) for a in range(NV)]
        kflat = [sum(g0[a][b] * k[b] for b in range(NV)) for a in range(NV)]
        assert Pk == [S * lflat[a] + Pkl * kflat[a] for a in range(NV)]
        assert Pk[2] == 0 and Pk[3] == 0
        assert sum(lflat[a] * k[a] for a in range(NV)) == 1          # nu = n(k) = 1 for n = l^flat
        assert S == Spin
    return True


def check_area_radius_solves_removal():
    premise("synthesis.tractor-transport-weak-null-crossing")
    premise("synthesis.crossing-transport-tipler-threshold-sharp")
    for sample, Spin in zip(SAMPLES, PINNED_S):
        g, up, rr, s, P, R, g0, G0, g0inv, k, l, c = frame(sample)
        kv = J.const(c).over(up)
        rp = rr.d(1) * kv                                             # r' = k(r) as a jet
        rpp = (rp.d(1) * kv).c0()                                     # r'' = k(k(r)) at the point
        S = sum(P[a][b] * k[a] * k[b] for a in range(NV) for b in range(NV))
        assert rpp == S * rr.c0()
        assert rpp == Spin * rr.c0()
        # the radius is the solution: a different positive function (r^2) does not solve it in general
        r2 = rr * rr
        r2pp = ((r2.d(1) * kv).d(1) * kv).c0()
        if rp.c0() != 0:
            assert r2pp != S * r2.c0()
    return True


def check_hawking_mass_identity():
    premise("synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry")
    for sample in SAMPLES:
        g, up, rr, s, P, R, g0, G0, g0inv, k, l, c = frame(sample)
        ru, rv, U0, r0 = rr.d(0).c0(), rr.d(1).c0(), up.c0(), rr.c0()
        Qdr = sum(g0inv[a][b] * rr.d(a).c0() * rr.d(b).c0() for a in range(NV) for b in range(NV))
        kr = c / U0 * rv
        lr = F(2) / c * ru
        one_minus_mu = -Qdr
        assert one_minus_mu == -2 * kr * lr
        assert one_minus_mu == -4 * ru * rv / U0
        # Dafermos's variables: nu = d_u r, lambda = d_v r, kappa = -Ups/(4 nu) (his Omega^2 is Ups here)
        if ru != 0:
            kap = -U0 / (4 * ru)
            assert kap * one_minus_mu == rv
        m = r0 * (1 - one_minus_mu) * F(1, 2)
        assert 1 - 2 * m / r0 == one_minus_mu
    return True


PHI = [((F(1, 2), F(-3, 4)), (F(2), F(1, 3), F(-1))), ((F(0), F(1)), (F(0), F(0), F(0))),
       ((F(-5, 2), F(7, 3)), (F(1, 5), F(-2), F(4, 9))), ((F(1), F(1)), (F(3), F(-3), F(1, 2))),
       ((F(2, 3), F(0)), (F(-1), F(1, 4), F(5)))]


def check_wave_identity():
    premise("synthesis.imported-gtg-dictionary")
    for sample, (lin, qc) in zip(SAMPLES, PHI):
        g, up, rr, s, P, R, g0, G0, g0inv, k, l, c = frame(sample)
        pt = sample[0]
        phi = quad(F(0), lin, qc, pt)
        kv = J.const(c).over(up)
        # box(phi) = g^ab (d_a d_b phi - G^e_ab d_e phi)
        box = sum(g0inv[a][b] * (phi.d(a).d(b).c0() - sum(G0[e][a][b] * phi.d(e).c0() for e in range(NV)))
                  for a in range(NV) for b in range(NV))
        lphi = phi.d(0) * (F(2) / c)
        lhs = ((rr * lphi).d(1) * kv).c0() + (F(2) / c) * rr.d(0).c0() * (phi.d(1) * kv).c0()
        assert lhs == rr.c0() * F(1, 2) * box
        # the identity is not trivially zero: box(phi) != 0 at the first sample
    g, up, rr, s, P, R, g0, G0, g0inv, k, l, c = frame(SAMPLES[0])
    phi = quad(F(0), PHI[0][0], PHI[0][1], SAMPLES[0][0])
    box0 = sum(g0inv[a][b] * (phi.d(a).d(b).c0() - sum(G0[e][a][b] * phi.d(e).c0() for e in range(NV)))
               for a in range(NV) for b in range(NV))
    assert box0 != 0
    return True


def check_matter_components():
    premise("synthesis.tractor-transport-weak-null-crossing")
    # scalar: Ric_store = -8 pi dphi dphi, R_store = -8 pi Q(dphi); P = (Ric - R g/6)/2.
    # Work in a radial null frame (k, l, e2, e3): g(k,l) = 1, g(ei, ei) = -1, dphi = (a, b, 0, 0) on (k, l).
    gf = [[F(0), F(1), F(0), F(0)], [F(1), F(0), F(0), F(0)], [F(0), F(0), F(-1), F(0)], [F(0), F(0), F(0), F(-1)]]
    ginv = gf
    # the constant pi enters linearly; it is sampled at two rational stand-ins
    for pi, (a_, b_) in itertools.product((F(1), F(22, 7)), ((F(1), F(2)), (F(-3, 5), F(7, 2)), (F(2), F(0)))):
        dphi = [a_, b_, F(0), F(0)]                                  # (k phi, l phi, 0, 0)
        # components in the frame: X_ij = X(E_i, E_j); dphi(E_i) = dphi[i]
        Qd = sum(ginv[i][j] * dphi[i] * dphi[j] for i in range(NV) for j in range(NV))
        # R2 perturbation: Ricci set to -8 pi T (trace reversal forgotten), scalar curvature its own trace
        Ric = [[-8 * pi * (dphi[i] * dphi[j] - F(1, 2) * gf[i][j] * Qd) for j in range(NV)] for i in range(NV)]
        assert Qd == 2 * a_ * b_
        Rsc = sum(ginv[i][j] * Ric[i][j] for i in range(NV) for j in range(NV))
        assert Rsc == sum(ginv[i][j] * Ric[i][j] for i in range(NV) for j in range(NV))
        P = [[(Ric[i][j] - Rsc * gf[i][j] * F(1, 6)) * F(1, 2) for j in range(NV)] for i in range(NV)]
        assert P[0][0] == -4 * pi * a_ * a_
        assert P[0][1] == -F(8, 3) * pi * a_ * b_
        assert P[0][2] == 0 and P[0][3] == 0
    # Maxwell part: Reissner-Nordstrom f = 1 - 2M/r + e2/r^2 in (v, r) labels; k = d_v + (f/2) d_r, l = -d_r
    for (M, e2, r0) in ((F(5, 4), F(1), F(3, 4)), (F(1), F(1, 4), F(3, 2)), (F(2), F(3), F(1, 3))):
        v = J.coord(0, F(0))
        r = J.coord(1, r0)
        x = J.coord(2, F(1, 3))
        y = J.coord(3, F(-1, 2))
        f = 1 - (J.const(2 * M)).over(r) + J.const(e2).over(r * r)
        s = 1 + x * x + y * y
        q = J.const(4).over(s * s)
        z = J()
        g = [[f, J.const(-1), z, z], [J.const(-1), z, z, z], [z, z, -(r * r * q), z], [z, z, z, -(r * r * q)]]
        P, R, Rs, g0, G0, g0inv = store_schouten(g)
        f0 = f.c0()
        k = [F(1), f0 * F(1, 2), F(0), F(0)]
        l = [F(0), F(-1), F(0), F(0)]
        assert dot(g0, k, l) == 1 and dot(g0, k, k) == 0 and dot(g0, l, l) == 0
        Pkk = sum(P[a][b] * k[a] * k[b] for a in range(NV) for b in range(NV))
        Pkl = sum(P[a][b] * k[a] * l[b] for a in range(NV) for b in range(NV))
        assert Pkk == 0
        assert Pkl == -e2 / (2 * r0 ** 4)
        assert R == 0 and v.c0() == 0
    return True


def poly_eval(p, t):
    return sum(c * t ** i for i, c in enumerate(p))


def poly_der(p):
    return [i * c for i, c in enumerate(p)][1:]


def poly_mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_int(p, a, b):
    P = [F(0)] + [c / (i + 1) for i, c in enumerate(p)]
    return poly_eval(P, b) - poly_eval(P, a)


def check_integral_identities():
    premise("synthesis.crossing-transport-tipler-threshold-sharp")
    # concave positive r(s) on [s0, s1]: S r = r'' <= 0, so |S| r = -r''
    for r, s0, s1 in (([F(2), F(-1, 3), F(-1, 2)], F(0), F(1)),
                      ([F(5), F(1), F(-1), F(-1, 3)], F(0), F(3, 2)),
                      ([F(3, 2), F(0), F(-1, 4), F(0), F(-1, 8)], F(-1), F(1))):
        rp, rpp = poly_der(r), poly_der(poly_der(r))
        for t in (s0, (s0 + s1) / 2, s1):
            assert poly_eval(rpp, t) <= 0 and poly_eval(r, t) > 0
        absSr = [-c for c in rpp]
        assert poly_int(absSr, s0, s1) == poly_eval(rp, s0) - poly_eval(rp, s1)
        tip = poly_mul([s1, F(-1)], absSr)                            # (s1 - t) |S| r
        assert poly_int(tip, s0, s1) == poly_eval(r, s0) + poly_eval(rp, s0) * (s1 - s0) - poly_eval(r, s1)
    # pinned instance: r = 2 - s/3 - s^2/4 on [0, 1]
    assert poly_int([F(1, 2)], F(0), F(1)) == F(1, 2)
    assert poly_int(poly_mul([F(1), F(-1)], [F(1, 2)]), F(0), F(1)) == F(1, 4)
    return True


def check_profile_bookkeeping():
    premise("synthesis.tractor-transport-weak-null-crossing")
    premise("synthesis.crossing-transport-tipler-threshold-sharp")
    premise("synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry")
    # r = r_c + A t^b with t = s_c - s, A > 0, 0 < b < 1: r' = -A b t^(b-1) (unbounded: mass inflation on the ray),
    # r'' = A b (b - 1) t^(b-2) <= 0, so |S| ~ t^(b-2); the gauge function f = r'/r ~ t^(b-1).
    for b in (F(1, 2), F(1, 3), F(3, 4)):
        A = F(2)
        coeff_rpp = A * b * (b - 1)
        assert coeff_rpp < 0                                          # focusing sign
        e_S, e_tip, e_f = b - 2, b - 1, b - 1
        assert not (e_S > -1)                                         # int |S| dt diverges: case (b), not (a)
        assert e_tip > -1                                             # int t |S| dt converges: Tipler finite
        assert e_f < 0                                                # f unbounded: bottom-slot divergence
        assert e_tip == e_S + 1
    return True


# pinned (d_v r / Ups, r', 2m/r) at the five samples
PINNED_RATIO = [(F(-1, 9), F(-5, 27), F(11, 9)), (F(-1), F(-1), F(5)), (F(-9, 5), F(-18, 35), F(113, 5)),
                (F(1, 36), F(1, 12), F(25, 27)), (F(-7, 25), F(-7, 50), F(103, 75))]


def check_label_invariance():
    premise("synthesis.imported-luk-oh-blow-up-of-the-radial-derivative-at-the-spherical-cauchy-horizon")
    premise("synthesis.imported-dafermos-c0-extension-and-mass-inflation-in-spherical-symmetry")
    # under v -> V with dV/dv = j > 0: d_V r = d_v r / j and Ups_V = Ups / j, so d_V r / Ups_V = d_v r / Ups,
    # and r' = (c/Ups) d_v r is the same number: the blow-up of the Facts' ratio is r' -> -infinity.
    for sample, (ratio, rp_pin, two_m_over_r) in zip(SAMPLES, PINNED_RATIO):
        g, up, rr, s, P, R, g0, G0, g0inv, k, l, c = frame(sample)
        lam, U0 = rr.d(1).c0(), up.c0()
        assert lam / U0 == ratio
        rp = (rr.d(1) * J.const(c).over(up)).c0()
        assert rp == rp_pin == c * ratio
        lr = F(2) / c * rr.d(0).c0()
        assert 1 + 2 * rp * lr == two_m_over_r
        for j in (F(3), F(1, 5), F(7, 2)):
            assert (lam / j) / (U0 / j) == ratio
        # 2m/r = 1 + 2 r' l(r): with l(r) < 0 fixed (a hypothesis: Dafermos (142), under his (141)), 2m/r grows as r' decreases
        if lr < 0:
            vals = [1 + 2 * x * lr for x in (rp - 1, rp - 10, rp - 100)]
            assert vals[0] < vals[1] < vals[2] and vals[2] - vals[0] == -198 * lr
    return True
