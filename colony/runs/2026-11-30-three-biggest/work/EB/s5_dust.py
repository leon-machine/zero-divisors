"""Two dusts with couplings 1 and c: exact second-order model. Helper code after the stored second-order check."""
import sys, time
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/leon-machine/zero-divisors/lib')
import GA
from GA import gen, scal
import gtg

D = 4
S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(D)]
X0 = (F(1, 2), F(1, 3), F(-1, 4), F(1, 5))
KAPPA = F(3)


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
        if not x[0]:
            raise ZeroDivisionError("Eps: not a unit")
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


def part(x, j):
    cc = {}
    for e, c in x.c.items():
        v = c.a[j] if isinstance(c, Eps) else (c if j == 0 else 0)
        if v:
            cc[e] = F(v)
    return gtg.Jet(c=cc, nv=x.nv, order=x.order)


def jz():
    return gtg.Jet.const(0, D)


def labels(order):
    return [gtg.Jet.var(i, X0[i], D, order) for i in range(D)]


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


def einstein_orders(H1):
    HJ = [[gtg.Jet.const(1 if m == a else 0, D) + H1[m][a] * EPS1 for a in range(D)] for m in range(D)]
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
    flat = all(not part(Gm[k][c], 0) for k in range(D) for c in range(D))
    G1 = [[part(Gm[k][c], 1) for c in range(D)] for k in range(D)]
    G2 = [[part(Gm[k][c], 2) for c in range(D)] for k in range(D)]
    return G1, G2, flat


def flat_div(M):
    return [sum((M[k][c].d(k) for k in range(D)), jz()) for c in range(D)]


def dust_stress(rho0, rho1, v1):
    T2 = [[jz() for _ in range(D)] for _ in range(D)]
    for k in range(D):
        for c in range(D):
            v = jz()
            if k == 0 and c == 0:
                v = v + rho1
            if k == 0:
                v = v + rho0 * v1[c] * ETA[c]
            if c == 0:
                v = v + rho0 * v1[k]
            T2[k][c] = v
    return T2


def species(rho0, phi, strength, w, t, extra):
    """dust of first-order density rho0 falling in the potential strength * phi: velocity, second-order density
    from the continuity equation, second-order stress."""
    v1 = [jz()] + [t * phi.d(k) * F(-1, 2) * strength + w[k] for k in (1, 2, 3)]
    fd = sum(((rho0 * v1[k]).d(k) for k in (1, 2, 3)), jz())
    A = fd.d(0)
    rho1 = -(t * t * A * F(1, 2) + t * (fd - t * A)) + extra
    return dust_stress(rho0, rho1, v1)


def two_dusts(order, c):
    t, x, y, z = labels(order + 2)
    phi = x * x * F(1, 2) + y * y * z * F(1, 3) - x * z * z * z * F(1, 4) + x * y * F(1, 5) + z * z * F(2, 3)
    lap = phi.d(1).d(1) + phi.d(2).d(2) + phi.d(3).d(3)
    rhoB = x * F(1, 2) + y * z * F(1, 3) + F(2, 5)
    rhoA = lap * (F(1) / KAPPA) - rhoB * c            # so that E[h] = -kappa (T_A1 + c T_B1)
    H1 = [[(phi * F((1 if k == a else 0) - (2 if k == a == 0 else 0), 2)).trunc(order) for a in range(D)]
          for k in range(D)]
    wA = [jz(), y * F(1, 3) + x * z * F(1, 4), z * z * F(1, 5) - x * F(1, 2), x * y * F(1, 6) + y * F(1, 7)]
    wB = [jz(), z * F(1, 2) - x * y * F(1, 3), x * F(1, 4), y * y * F(1, 5)]
    TA2 = species(rhoA, phi, F(1), wA, t, x * y * F(1, 3) + z * F(1, 4))
    TB2 = species(rhoB, phi, F(1), wB, t, y * F(1, 2))
    TB2c = species(rhoB, phi, c, wB, t, y * F(1, 2))       # B falling in c * phi (one generator)
    T1A = [[rhoA if k == a == 0 else jz() for a in range(D)] for k in range(D)]
    T1B = [[rhoB if k == a == 0 else jz() for a in range(D)] for k in range(D)]
    return H1, T1A, T1B, TA2, TB2, TB2c


t0 = time.time()
c = F(3)
H1, T1A, T1B, TA2, TB2, TB2c = two_dusts(3, c)
G1, G2, flat = einstein_orders(H1)
print("flat at order zero:", flat, time.time() - t0)
# first order: G1 = -kappa (T1A + c T1B)
ok1 = all((G1[k][a] + (T1A[k][a] + T1B[k][a] * c) * KAPPA).trunc(1) == jz().trunc(1) if True else 0 for k in range(D) for a in range(D))
print("first order:", [[(G1[k][a] + (T1A[k][a] + T1B[k][a] * c) * KAPPA).v for a in range(D)] for k in range(D)])
dA, dB, dBc, dG = [[d.v for d in flat_div(M)] for M in (TA2, TB2, TB2c, G2)]
print("div TA2:", dA)
print("div TB2:", dB)
print("div TB2 (in c phi):", dBc)
print("div G2/kappa:", [g / KAPPA for g in dG])
print("closure, each in the field:", [a + c * b + g / KAPPA for a, b, g in zip(dA, dB, dG)])
print("closure, B in c phi:", [a + c * b + g / KAPPA for a, b, g in zip(dA, dBc, dG)])
print("predicted (c^2 - c) div TB2:", [(c * c - c) * b for b in dB])
