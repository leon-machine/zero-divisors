"""Path independence with one generator: exact checks.

Space is the plane e_0 . x = const of Cl(1,3), signature (+,-,-,-). The first-order field in the gauge
h(e_0) = 0 is a symmetric map h of the three space directions with momentum pi, and the matter enters through
its energy density E, momentum density P_a and stress S_ab, as in the stored closure result, whose polynomial
and flow engines are reused here (same conventions, same sample data).

Part B (flows). For fields with quadratic generators every flow is a linear map A_F(z) = {z, F} of the field
data, and the flow of a bracket is the commutator of the flows; relations between generators are checked as
identities between such maps on polynomial data (the three space labels are the first three variables).
Part T (three test objects). A local functional linear in pi, in a test field theta of symmetric maps and
bilinear in two lapses N, M is a polynomial in three momenta: N ~ e^{p.x}, M ~ e^{q.x}, theta ~ e^{r.x} and
pi ~ e^{k.x} with k = -(p + q + r); equality modulo total derivatives is equality of polynomials. Variables
3..5 are q and 6..8 are r.

Units: gamma = g = s = 1 in Part T (the general case follows by the scaling h -> s h, pi -> s pi of the
stored result).
"""
from fractions import Fraction as F

import GA
from GA import gen
from tp_premise import premise

CLOSURE_ID = "synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order"
MODELS_ID = "synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models"
WEYL_FLAT_ID = ("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-"
                "is-the-trace-free-channel")
MAXWELL_ID = "synthesis.imported-maxwell-stress-spacetime-algebra"

SP = (0, 1, 2)
NVAR = 9


class Poly(object):
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = {} if d is None else {k: v for k, v in d.items() if v != 0}

    @staticmethod
    def const(c):
        return Poly({(0,) * NVAR: F(c)})

    @staticmethod
    def var(i):
        e = [0] * NVAR
        e[i] = 1
        return Poly({tuple(e): F(1)})

    def __add__(self, o):
        if not isinstance(o, Poly):
            o = Poly.const(o)
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return Poly(d)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        if not isinstance(o, Poly):
            o = Poly.const(o)
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, Poly):
            o = F(o)
            return Poly({k: v * o for k, v in self.d.items()})
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                d[k] = d.get(k, 0) + v1 * v2
        return Poly(d)

    __rmul__ = __mul__

    def is_zero(self):
        return not self.d

    def diff(self, i):
        out = {}
        for e, c in self.d.items():
            if e[i]:
                ee = list(e)
                ee[i] -= 1
                out[tuple(ee)] = out.get(tuple(ee), 0) + c * e[i]
        return Poly(out)


ZERO = Poly()
ONE = Poly.const(1)
P = [Poly.var(i) for i in SP]
Q = [Poly.var(len(SP) + i) for i in SP]
K = [-(P[i] + Q[i]) for i in SP]

X = P


def xmono(a, b, c):
    r = ONE
    for i, n in zip(SP, (a, b, c)):
        for _ in range(n):
            r = r * X[i]
    return r


def sample_poly(seed, deg):
    n, f = seed, ZERO
    for a in range(deg + 1):
        for b in range(deg + 1 - a):
            for c in range(deg + 1 - a - b):
                n = (n * 37 + 11) % 103
                co = F((n % 9) - 4, 1 + (n % 5))
                if co:
                    f = f + xmono(a, b, c) * co
    return f


def curl(V):
    return [V[2].diff(1) - V[1].diff(2), V[0].diff(2) - V[2].diff(0), V[1].diff(0) - V[0].diff(1)]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def div3(V):
    return V[0].diff(0) + V[1].diff(1) + V[2].diff(2)


def comm(A, B):
    def C(z):
        return tuple(x - y for x, y in zip(A(B(z)), B(A(z))))
    return C


def lin(*terms):
    def A(z):
        out = None
        for c, T in terms:
            v = tuple(x * c for x in T(z))
            out = v if out is None else tuple(x + y for x, y in zip(out, v))
        return out
    return A


def zeq(a, b):
    return all((x - y).is_zero() for x, y in zip(a, b))


def znonzero(a):
    return sum(1 for x in a if not x.is_zero())


MASS_SQ = F(3, 2)


def scalar_E(N):
    """flow of int N (w^2/2 + (d phi)^2/2 + m^2 phi^2/2) on z = (phi, w), {phi(x), w(y)} = delta."""
    def A(z):
        phi, w = z
        return (N * w, sum((((N * phi.diff(i)).diff(i)) for i in SP), ZERO) - N * phi * MASS_SQ)
    return A


def scalar_P(xi):
    """flow of int xi_a w d_a phi."""
    def A(z):
        phi, w = z
        return (sum((xi[i] * phi.diff(i) for i in SP), ZERO), sum(((xi[i] * w).diff(i) for i in SP), ZERO))
    return A


def scalar_S(Th):
    """flow of int Th_ab S_ab, S_ab = d_a phi d_b phi + delta_ab (w^2/2 - (d phi)^2/2 - m^2 phi^2/2)."""
    trc = Th[0][0] + Th[1][1] + Th[2][2]

    def A(z):
        phi, w = z
        dw = trc * phi * MASS_SQ
        for i in SP:
            for j in SP:
                dw = dw + ((Th[i][j] + Th[j][i]) * phi.diff(j)).diff(i)
            dw = dw - (trc * phi.diff(i)).diff(i)
        return (trc * w, dw)
    return A


def maxwell_flow(e, b):
    """flow of a functional with gradients e = dG/dE, b = dG/dB under {E_i(x), B_j(y)} = -eps_ijk d_k delta:
    dE = curl b, dB = -curl e."""
    return tuple(curl(b)) + tuple(-c for c in curl(e))


def maxwell_E(N):
    def A(z):
        return maxwell_flow([N * x for x in z[:3]], [N * x for x in z[3:]])
    return A


def maxwell_P(xi):
    """P_a = -(E x B)_a."""
    def A(z):
        Ev, Bv = list(z[:3]), list(z[3:])
        return maxwell_flow([-c for c in cross(Bv, xi)], [-c for c in cross(xi, Ev)])
    return A


def maxwell_S(Th):
    """S_ab = -E_a E_b - B_a B_b + delta_ab (E^2 + B^2)/2."""
    trc = Th[0][0] + Th[1][1] + Th[2][2]

    def A(z):
        Ev, Bv = list(z[:3]), list(z[3:])
        e = [sum((-(Th[i][j] + Th[j][i]) * Ev[j] for j in SP), ZERO) + trc * Ev[i] for i in SP]
        b = [sum((-(Th[i][j] + Th[j][i]) * Bv[j] for j in SP), ZERO) + trc * Bv[i] for i in SP]
        return maxwell_flow(e, b)
    return A

