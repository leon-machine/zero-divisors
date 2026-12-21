"""I1 scratch: Einstein's cross term (plane-fronted component x wave of the two free directions), on shell,
in the normalisation of model D's term (day 2, work/A/i2_modelD_delay.py).

Equation (stored four-models result, (viii)): G1[H2] + G2[H1] + ell^4 Theta[h] = -8 pi G T2, h = -(H1 + H1^T).
Cross terms on formal exponentials H1 = Hs e^{k1.x} + Hw e^{l.x}:  2 G2(Hs, Hw)  and  Theta_p[hs, hw].
"""
import sys
from fractions import Fraction as F
sys.path.insert(0, 'lib')
import GA
from GA import add, mul, scal, sub
import gtg

D = 4
S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [GA.gen(i) for i in range(D)]
REC = [scal(ETA[i], E[i]) for i in range(D)]
H = F(1, 2)


class Eps(object):
    __slots__ = ("a",)

    def __init__(self, a):
        self.a = a

    def __add__(self, o):
        x = self.a
        if isinstance(o, Eps):
            y = o.a
            return Eps((x[0] + y[0], x[1] + y[1], x[2] + y[2]))
        return Eps((x[0] + o, x[1], x[2]))
    __radd__ = __add__

    def __neg__(self):
        x = self.a
        return Eps((-x[0], -x[1], -x[2]))

    def __sub__(self, o):
        x = self.a
        if isinstance(o, Eps):
            y = o.a
            return Eps((x[0] - y[0], x[1] - y[1], x[2] - y[2]))
        return Eps((x[0] - o, x[1], x[2]))

    def __rsub__(self, o):
        x = self.a
        return Eps((o - x[0], -x[1], -x[2]))

    def __mul__(self, o):
        x = self.a
        if isinstance(o, Eps):
            y = o.a
            return Eps((x[0] * y[0], x[0] * y[1] + x[1] * y[0], x[0] * y[2] + x[1] * y[1] + x[2] * y[0]))
        return Eps((x[0] * o, x[1] * o, x[2] * o))
    __rmul__ = __mul__

    def inv(self):
        x = self.a
        i0 = F(1) / x[0]
        i1 = -x[1] * i0 * i0
        i2 = -(x[1] * i1 + x[2] * i0) * i0
        return Eps((i0, i1, i2))

    def __truediv__(self, o):
        if isinstance(o, Eps):
            return self * o.inv()
        return self * (F(1) / o)

    def __rtruediv__(self, o):
        return self.inv() * o

    def __eq__(self, o):
        if isinstance(o, Eps):
            return self.a == o.a
        return self.a[0] == o and not self.a[1] and not self.a[2]

    def __ne__(self, o):
        return not self.__eq__(o)
    __hash__ = None

    def __bool__(self):
        x = self.a
        return bool(x[0] or x[1] or x[2])


EPS1 = Eps((F(0), F(1), F(0)))
EPS2 = Eps((F(0), F(0), F(1)))


def part(x, j):
    cc = {}
    for e, c in x.c.items():
        v = c.a[j] if isinstance(c, Eps) else (c if j == 0 else 0)
        if v:
            cc[e] = F(v)
    return gtg.Jet(c=cc, nv=x.nv, order=x.order)


def jz():
    return gtg.Jet.const(0, D)


def omega_from_torsion(TH, HJ):
    z = jz()
    dg = [[[TH[k][nu].d(mu) - TH[k][mu].d(nu) for k in range(D)] for nu in range(D)] for mu in range(D)]
    half = [[[sum((HJ[nu][b] * dg[mu][nu][k] for nu in range(D) if nu != mu), z) for k in range(D)]
             for b in range(D)] for mu in range(D)]
    c = [[[sum((HJ[mu][a] * half[mu][b][k] for mu in range(D)), z) * (-ETA[k]) for k in range(D)]
          for b in range(D)] for a in range(D)]
    om = []
    for a in range(D):
        o = {}
        for b in range(D):
            for k in range(b + 1, D):
                t = (c[a][b][k] - c[b][k][a] + c[k][a][b]) * F(-ETA[b] * ETA[k], 2)
                if t:
                    o[(b, k)] = t
        om.append(o)
    return om


def einstein_orders(H1, H2=None):
    HJ = [[gtg.Jet.const(1 if m == a else 0, D) + H1[m][a] * EPS1 + (H2[m][a] * EPS2 if H2 is not None else 0)
           for a in range(D)] for m in range(D)]
    TH = gtg.mat_inv(HJ)
    fld = gtg.Field(TH, om=omega_from_torsion(TH, HJ), sq=S)
    Rj = fld.curvature_jet()

    def Rop(B):
        out = {}
        for (a, b), co in B.items():
            out = gtg.m_add(out, gtg.m_scal(co, Rj[(a, b)]))
        return out

    Ric = [gtg.ricci(Rop, E[c], S) for c in range(D)]
    sc = jz()
    for c in range(D):
        sc = sc + Ric[c].get((c,), jz())
    Gm = [[Ric[c].get((k,), jz()) - (sc * F(1, 2) if k == c else jz()) for c in range(D)] for k in range(D)]
    G1 = [[part(Gm[k][c], 1).v for c in range(D)] for k in range(D)]
    G2 = [[part(Gm[k][c], 2).v for c in range(D)] for k in range(D)]
    return G1, G2


# ---- vectors and maps as matrices M[k][a]: M(e_a) = sum_k M[k][a] e_k ---------------------------------
def low(v):
    return [v[i] * ETA[i] for i in range(D)]


def vdot(u, v):
    return sum(u[i] * v[i] * ETA[i] for i in range(D))


def outer_map(u, v):
    """a -> (a.v) u"""
    vl = low(v)
    return [[F(u[k]) * vl[a] for a in range(D)] for k in range(D)]


def madd(A, B, c=1):
    return [[A[m][a] + B[m][a] * c for a in range(D)] for m in range(D)]


def mscal(c, A):
    return [[A[m][a] * c for a in range(D)] for m in range(D)]


def transpose(A):
    return [[A[a][m] * (ETA[m] * ETA[a]) for a in range(D)] for m in range(D)]


def pairm(A, B):
    return sum(A[k][a] * B[k][a] * (ETA[k] * ETA[a]) for k in range(D) for a in range(D))


def tt_maps(m1, m2):
    return (madd(outer_map(m1, m1), outer_map(m2, m2), -1), madd(outer_map(m1, m2), outer_map(m2, m1)))


def exp_field(M, k):
    """the 2-jet at the origin of M e^{k.x}."""
    X = [gtg.Jet.var(i, 0, D, 2) for i in range(D)]
    kl = low(k)
    phi = sum((X[i] * kl[i] for i in range(D)), jz())
    e = gtg.Jet.const(1, D) + phi + phi * phi * H
    return [[e * M[m][a] for a in range(D)] for m in range(D)]


def G2_cross(Ms, ks, Mw, kw):
    """the part of G2[H1] bilinear in Hs e^{ks.x} and Hw e^{kw.x}, at the origin: 2 G2(Hs, Hw)."""
    Hs, Hw = exp_field(Ms, ks), exp_field(Mw, kw)
    _, a = einstein_orders(madd(Hs, Hw))
    _, b = einstein_orders(Hs)
    _, c = einstein_orders(Hw)
    return [[a[k][j] - b[k][j] - c[k][j] for j in range(D)] for k in range(D)]


def G1_sym(M, k):
    g1, _ = einstein_orders(exp_field(M, k))
    return g1


# ---- model D's term with GA.py (as in the day 2 script) ------------------------------------------------
def gvec(c):
    return add(*[scal(F(x), E[i]) for i, x in enumerate(c)] + [{}])


def g(x, r):
    return {b: v for b, v in x.items() if len(b) == r and v != 0}


def gwedge(a, b):
    return g(scal(H, sub(mul(a, b, S), mul(b, a, S))), 2)


def bdotv(B, a):
    return g(scal(H, sub(mul(B, a, S), mul(a, B, S))), 1)


def sp(A, B):
    return mul(A, B, S).get((), F(0))


def mapv(M, a):
    """apply a matrix map to a GA vector."""
    comp = [a.get((i,), F(0)) for i in range(D)]
    out = [sum(M[k][j] * comp[j] for j in range(D)) for k in range(D)]
    return gvec(out)


def curv(k, M):
    kk = gvec(k)
    return lambda B: scal(-H, gwedge(kk, mapv(M, bdotv(B, kk))))


def theta_map(p, R1, R2):
    pp = gvec(p)
    out = [[None] * D for _ in range(D)]
    for k in range(D):
        for a in range(D):
            pb = gwedge(pp, E[a])
            v = add(R1(R2(pb)), R2(R1(pb)))
            out[k][a] = sp(gwedge(pp, REC[k]), v)   # e^k . Theta(e_a) = component along e_k
    return out


def run(omega, q1, q2, verbose=True):
    k = [F(1), F(0), F(0), F(1)]
    l = [F(omega), F(0), F(0), F(-omega)]
    q = [F(0), F(q1), F(q2), F(0)]
    kl = vdot(k, l)
    lam = -vdot(q, q) / (2 * kl)
    k1 = [q[i] + lam * k[i] for i in range(D)]
    p = [l[i] + k1[i] for i in range(D)]
    assert vdot(p, p) == 0
    m1, m2 = [F(0), F(1), F(0), F(0)], [F(0), F(0), F(1), F(0)]
    kp = vdot(k, p)
    m1p = [m1[i] - vdot(m1, p) / kp * k[i] for i in range(D)]
    m2p = [m2[i] - vdot(m2, p) / kp * k[i] for i in range(D)]
    ins = tt_maps(m1, m2)
    outs = tt_maps(m1p, m2p)
    hs = outer_map(k, k)                       # h_s = P_k
    ME, MD = [], []
    for eo in outs:
        rowE, rowD = [], []
        for ei in ins:
            C = G2_cross(mscal(-H, hs), k1, mscal(-H, ei), l)
            rowE.append(pairm(eo, C))
            Th = theta_map(p, curv(k1, hs), curv(l, ei))
            rowD.append(pairm(eo, Th))
        ME.append(rowE)
        MD.append(rowD)
    if verbose:
        print("omega", omega, "q", (q1, q2), "kl", kl)
        print("   Einstein M/(kl)^2:", [[str(x / kl ** 2) for x in r] for r in ME])
        print("   model D  M/(kl)^2:", [[str(x / kl ** 2) for x in r] for r in MD])
    return ME, MD, kl


if __name__ == "__main__":
    import time
    t0 = time.time()
    for omega, q1, q2 in ((1, 1, 0), (1, 0, 1), (2, 1, 1), (1, 2, 1), (3, 1, -2), (1, 3, 4)):
        run(omega, q1, q2)
        print("   t", round(time.time() - t0, 1))
