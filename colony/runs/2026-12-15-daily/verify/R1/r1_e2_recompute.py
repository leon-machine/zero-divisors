#!/usr/bin/env python3
"""R1 own recomputation for E2: D^4 f for f = -kappa log(y1^2 + y2^2), kappa = 1, by direct exact
differentiation of rational functions N / R^k (R = y1^2 + y2^2), not through the complex derivative.
Also: the displacement identity Delta[xi](a) = 2 g chi (a.k) k with polynomial chi, in GA (Cl(1,3)).
"""
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../lib'))
import GA

def padd(p, q):
    out = dict(p)
    for k, v in q.items(): out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}
def pmul(p, q):
    out = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = (k1[0] + k2[0], k1[1] + k2[1]); out[k] = out.get(k, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}
def pscal(c, p): return {k: c * v for k, v in p.items() if c * v != 0}
def pder(p, i):
    out = {}
    for k, v in p.items():
        if k[i]:
            kk = list(k); kk[i] -= 1; out[tuple(kk)] = out.get(tuple(kk), 0) + v * k[i]
    return {k: v for k, v in out.items() if v != 0}
def peval(p, b): return sum(v * b[0] ** k[0] * b[1] ** k[1] for k, v in p.items())
Rp = {(2, 0): Fr(1), (0, 2): Fr(1)}
def rder(N, k, i):  # d_i (N / R^k) = (d_i N R - k N d_i R) / R^(k+1)
    return padd(pmul(pder(N, i), Rp), pscal(-k, pmul(N, pder(Rp, i)))), k + 1
def deriv(orders):
    # f = -log R ; d_1 f = -2 y1 / R ; d_2 f = -2 y2 / R
    n1, n2 = orders
    if n1 > 0: N, k = {(1, 0): Fr(-2)}, 1; n1 -= 1
    else: N, k = {(0, 1): Fr(-2)}, 1; n2 -= 1
    for _ in range(n1): N, k = rder(N, k, 0)
    for _ in range(n2): N, k = rder(N, k, 1)
    return N, k
def val(orders, b):
    N, k = deriv(orders)
    return peval(N, b) / (b[0] ** 2 + b[1] ** 2) ** k

ok = True
for b in ([Fr(1), Fr(2)], [Fr(-3, 2), Fr(1, 3)], [Fr(5), Fr(0)], [Fr(2, 7), Fr(-1)]):
    f40, f31, f22, f13, f04 = (val((4, 0), b), val((3, 1), b), val((2, 2), b), val((1, 3), b), val((0, 4), b))
    dpp = f40 - 2 * f22 + f04
    dpx = 2 * (f31 - f13)
    dxx = 4 * f22
    r2 = b[0] ** 2 + b[1] ** 2
    lap2 = f40 + 2 * f22 + f04
    # eigenvalues of [[dpp, dpx],[dpx, dxx]]: trace 0, det = dpp*dxx - dpx^2 = -(48/r^4)^2 expected
    det = dpp * dxx - dpx * dpx
    print('b =', [str(x) for x in b], 'd++ =', dpp, 'd+x =', dpx, 'dxx =', dxx,
          ' trace', dpp + dxx, ' det*r^8 =', det * r2 ** 4, ' (expected -2304)')
    ok &= lap2 == 0 and dpp + dxx == 0 and det * r2 ** 4 == -2304
    # compare d++ - B d+x = 48 z^-4 : real and B parts of 48 / z^4 with z = b1 + B b2
    zr, zi = b[0], b[1]
    # z^-4 = conj(z)^4 / r^8
    cr, ci = zr, -zi
    def cm(a, c): return (a[0] * c[0] - a[1] * c[1], a[0] * c[1] + a[1] * c[0])
    w = (Fr(1), Fr(0))
    for _ in range(4): w = cm(w, (cr, ci))
    exp_r, exp_i = 48 * w[0] / r2 ** 4, 48 * w[1] / r2 ** 4
    ok &= dpp == exp_r and -dpx == exp_i
print('D^4 log check:', ok)

# displacement identity in GA, Cl(1,3), k = e0 + e3, m1 = e1, m2 = e2, chi(u) = 1 + 3u - u^2
S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
# fields as dicts monomial(x0..x3) -> vector components [4]
def vfield(pairs): return pairs
k = [1, 0, 0, 1]
beta = [0, Fr(2), Fr(-5), 0]  # b1 m1 + b2 m2 with b1 = 2, b2 = -5
alpha = Fr(3, 4)
def dot(a, b): return sum(ETA[m] * a[m] * b[m] for m in range(4))
# polynomials in x0..x3 as dict of exponent 4-tuples
def P(d): return {k_: v for k_, v in d.items() if v != 0}
def Padd(*ps):
    out = {}
    for p in ps:
        for k_, v in p.items(): out[k_] = out.get(k_, 0) + v
    return P(out)
def Pmul(p, q):
    out = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            kk = tuple(a + b for a, b in zip(k1, k2)); out[kk] = out.get(kk, 0) + v1 * v2
    return P(out)
def Ps(c, p): return P({k_: c * v for k_, v in p.items()})
def Pd(p, m):
    out = {}
    for k_, v in p.items():
        if k_[m]:
            kk = list(k_); kk[m] -= 1; out[tuple(kk)] = out.get(tuple(kk), 0) + v * k_[m]
    return P(out)
def lin(c): return P({tuple(1 if i == m else 0 for i in range(4)): Fr(c[m]) for m in range(4)})
ONE = {(0, 0, 0, 0): Fr(1)}
u = lin([ETA[m] * k[m] for m in range(4)])          # u = k . x
g = Padd(Ps(alpha, ONE), lin([ETA[m] * beta[m] for m in range(4)]))   # g = alpha + beta . x
def poly_u(coeffs):  # sum c_n u^n
    out, pw = {}, ONE
    for c in coeffs:
        out = Padd(out, Ps(Fr(c), pw)); pw = Pmul(pw, u)
    return out
chi = poly_u([1, 3, -1])
X = poly_u([0, 1, Fr(3, 2), Fr(-1, 3)])
X2 = poly_u([0, 0, Fr(1, 2), Fr(1, 2), Fr(-1, 12)])
xi = [Padd(Pmul(Pmul(g, X), Ps(k[m], ONE)), Ps(-beta[m], X2)) for m in range(4)]
def Delta(a):
    # (a . grad) xi + grad (a . xi);  a . grad = a^m d_m ; grad phi = sum e^m d_m phi, component m: ETA[m] d_m phi
    adg = [Padd(*[Ps(a[n], Pd(xi[m], n)) for n in range(4)]) for m in range(4)]
    axi = Padd(*[Ps(ETA[m] * a[m], xi[m]) for m in range(4)])
    gr = [Ps(ETA[m], Pd(axi, m)) for m in range(4)]
    return [Padd(adg[m], gr[m]) for m in range(4)]
ok2 = True
for a in ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [2, -1, 3, 5]):
    lhs = Delta(a)
    rhs = [Ps(2 * dot(a, k) * k[m], Pmul(g, chi)) for m in range(4)]
    ok2 &= all(Padd(lhs[m], Ps(-1, rhs[m])) == {} for m in range(4))
print('displacement identity Delta[xi](a) = 2 g chi (a.k) k:', ok2)
print('ALL OK' if ok and ok2 else 'SOMETHING FAILED')
