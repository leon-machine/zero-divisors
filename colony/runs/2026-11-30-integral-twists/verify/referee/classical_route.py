"""Referee's independent route to Phi_{1/3}(sqrt(2/3))^3 = 1 + sqrt2.

Route (classical, does not use the entity's degree-three identity or its octic elimination):
  Z := Phi_{1/3}(sqrt(2/3)) = f1(sqrt6)/f1(sqrt(2/3))   [Weber form, re-derived numerically below]
  f1(sqrt6) f1(sqrt(2/3)) = sqrt2                       [f1(s)=f2(1/s), f f1 f2 = sqrt2, f(s)f1(s)=f1(2s)]
  so Z = f1(sqrt6)^2/sqrt2 = g_6^2, Ramanujan's class invariant g_n = 2^{-1/4} f1(sqrt(-n)).
  Classical: g_n^12 = k_n'^2/(2 k_n) (MathWorld, Ramanujan g- and G-functions eq. 13), and the singular
  modulus k_6 = (2 - sqrt3)(sqrt3 - sqrt2) (MathWorld, Elliptic lambda function eq. 16).
  Exact part (sympy): (1 - k_6^2)/(2 k_6) = 3 + 2 sqrt2 = (1 + sqrt2)^2, hence Z^6 = (1+sqrt2)^2, Z^3 = 1+sqrt2.
Numerical part (mpmath, 60 digits; exploration only): Phi from its defining product in q = e^{-2 pi/r};
k_6 from Jacobi thetas; the entity's c equals k_6.
"""
from fractions import Fraction as Fr
class Q4:
    """a + b sqrt2 + c sqrt3 + d sqrt6 with rational a, b, c, d (exact)."""
    def __init__(s, a=0, b=0, c=0, d=0): s.v = tuple(Fr(x) for x in (a, b, c, d))
    def __add__(s, o): o = o if isinstance(o, Q4) else Q4(o); return Q4(*[x + y for x, y in zip(s.v, o.v)])
    __radd__ = __add__
    def __neg__(s): return Q4(*[-x for x in s.v])
    def __sub__(s, o): return s + (-(o if isinstance(o, Q4) else Q4(o)))
    def __rsub__(s, o): return Q4(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, Q4) else Q4(o)
        a, b, c, d = s.v; e, f, g, h = o.v
        return Q4(a*e + 2*b*f + 3*c*g + 6*d*h, a*f + b*e + 3*c*h + 3*d*g, a*g + c*e + 2*b*h + 2*d*f, a*h + d*e + b*g + c*f)
    __rmul__ = __mul__
    def __eq__(s, o): o = o if isinstance(o, Q4) else Q4(o); return s.v == o.v
    def __repr__(s): return "%s + %s r2 + %s r3 + %s r6" % s.v
R2, R3 = Q4(0, 1), Q4(0, 0, 1)
k6 = (2 - R3) * (R3 - R2)
print("k6 =", k6)
print("EXACT: 1 - k6^2 == 2 k6 (3 + 2 sqrt2), i.e. g_6^12 = (1-k6^2)/(2k6) = (1+sqrt2)^2:", 1 - k6*k6 == 2*k6*(3 + 2*R2))
g = 7 - 4*R3
print("EXACT: k6 solves t^2 - (1-g) t + g = 0 (entity's c, with c d = g, c + d = 1 - c d):", k6*k6 - (1 - g)*k6 + g == 0)
print("EXACT: (1+sqrt2)^2 = 3 + 2 sqrt2:", (1 + R2)*(1 + R2) == 3 + 2*R2)
import mpmath as mp

mp.mp.dps = 60
r = mp.sqrt(mp.mpf(2) / 3)
q = mp.e ** (-2 * mp.pi / r)
def phi(delta, r, K=80):
    q = mp.e ** (-2 * mp.pi / r)
    B2 = delta**2 - delta + mp.mpf(1) / 6
    v = q ** (B2 / 2)
    for k in range(K):
        v *= (1 + q ** (k + delta)) * (1 + q ** (k + 1 - delta))
    return v
Z = phi(mp.mpf(1) / 3, r)
print("Z^3 - (1+sqrt2) =", mp.nstr(Z**3 - (1 + mp.sqrt(2)), 5))
# thermal test at that point: d/dr ln Phi = 0
print("d ln Phi/dr at sqrt(2/3):", mp.nstr(mp.diff(lambda rr: mp.log(phi(mp.mpf(1)/3, rr)), r), 5))
# entropy sum directly (S = ln Phi + beta E, E=0) vs (1/3) ln(1+sqrt2)
c = 2 * mp.pi / r
S = mp.nsum(lambda k: sum(mp.log(1 + mp.e**(-c*w)) + c*w/(mp.e**(c*w)+1) for w in (k + mp.mpf(1)/3, k + mp.mpf(2)/3)), [0, mp.inf])
print("S - ln(1+sqrt2)/3 =", mp.nstr(S - mp.log(1 + mp.sqrt(2)) / 3, 5))
# k_6 from thetas at nome e^{-pi sqrt6}
nome = mp.e ** (-mp.pi * mp.sqrt(6))
kth = (mp.jtheta(2, 0, nome) / mp.jtheta(3, 0, nome)) ** 2
print("k_6(theta) - (2-sqrt3)(sqrt3-sqrt2) =", mp.nstr(kth - (2 - mp.sqrt(3)) * (mp.sqrt(3) - mp.sqrt(2)), 5))
# Weber f1 and g_6
def f1(s):
    x = mp.e ** (-mp.pi * s)
    return x ** (-mp.mpf(1)/24) * mp.nprod(lambda n: 1 - x ** (2*n - 1), [1, mp.inf])
def f(s):
    x = mp.e ** (-mp.pi * s)
    return x ** (-mp.mpf(1)/24) * mp.nprod(lambda n: 1 + x ** (2*n - 1), [1, mp.inf])
print("Z - f1(3r)/f1(r) =", mp.nstr(Z - f1(3*r)/f1(r), 5))
g6 = 2 ** (-mp.mpf(1)/4) * f1(mp.sqrt(6))
print("Z - g_6^2 =", mp.nstr(Z - g6**2, 5))
A = 1 / mp.sqrt(6)
cnum = (f1(A) / f(A)) ** 4
print("entity c - k_6 =", mp.nstr(cnum - kth, 5))
# the degree-three identity at a random point, and the two-end lemma for a random twist
s = mp.mpf('0.37')
th = lambda j, s: mp.jtheta(j, 0, mp.e ** (-mp.pi * s))
print("deg-3 identity residual:", mp.nstr(th(3,s)*th(3,3*s) - th(4,s)*th(4,3*s) - th(2,s)*th(2,3*s), 5))
# Phi_{1/6}, Phi_0 relations
rr = mp.mpf('0.8')
print("Phi_1/6(1/(3r))Phi_1/6(r) - 1 =", mp.nstr(phi(mp.mpf(1)/6, 1/(3*rr))*phi(mp.mpf(1)/6, rr) - 1, 5))
def f2(s):
    x = mp.e ** (-mp.pi * s)
    return mp.sqrt(2) * x ** (mp.mpf(1)/12) * mp.nprod(lambda n: 1 + x ** (2*n), [1, mp.inf])
def phi0(r, K=80):
    q = mp.e ** (-2 * mp.pi / r)
    v = 2 * q ** (mp.mpf(1)/12)
    for k in range(1, K):
        v *= (1 + q**k) ** 2
    return v
print("Phi_0(1/r) - f2(r)^2 =", mp.nstr(phi0(1/rr) - f2(rr)**2, 5), "; Phi_0(r) - f1(r)^2 =", mp.nstr(phi0(rr) - f1(rr)**2, 5))
# the two ends for a non-integral twist, delta = 0.29 (not on the list): r ln Phi -> -pi B2, ln Phi / r -> pi/12
d = mp.mpf('0.29'); B2 = d*d - d + mp.mpf(1)/6
print("r lnPhi at r=0.02:", mp.nstr(0.02*mp.log(phi(d, mp.mpf('0.02'))), 8), " -pi B2:", mp.nstr(-mp.pi*B2, 8))
print("lnPhi/r at r=400 :", mp.nstr(mp.log(phi(d, mp.mpf(400), K=4000))/400, 6), " pi/12:", mp.nstr(mp.pi/12, 6))
