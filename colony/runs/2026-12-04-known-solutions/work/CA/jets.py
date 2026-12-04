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


