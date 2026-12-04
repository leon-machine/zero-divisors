"""RD's own recomputation for the spherical-harmonic and Hodge entities, independent of their check.py files.

(1) Sphere mean of monomials by the Gamma-function formula int_{S^2} x^a = 2 prod Gamma(b_i)/Gamma(sum b_i), b_i = (a_i+1)/2,
    against the entity's prod (a_i - 1)!!/(|a| + 1)!!, all |a| <= 10.
(2) dim H_m = 2m + 1 for m <= 9 by sympy linear algebra on the coefficients (a different code path).
(3) Delta_S in spherical angles (the textbook Laplace-Beltrami operator) on x1 x2 and on x1^3 - 3 x1 x2^2: -6Y, -12Y;
    and the entity's formula grad^2 F - E^2 F - E F on an arbitrary non-harmonic polynomial against it.
(4) Rank of the 30 tangent fields x.(x ^ e_k x^a), |a| <= 2, restricted to S^2, by evaluation at rational points of
    the sphere (inverse stereographic projection): the entity says 23.
(5) Landau-kernel constants: (1 - 1/n)^n >= 1/4 for n >= 2, and 2 * 36 pi / (9 pi) = 8.
"""
import sympy as sp
from itertools import product

x1, x2, x3 = X = sp.symbols("x1 x2 x3")

# (1)
ok1 = True
for d in range(0, 11):
    for a in product(range(d + 1), repeat=3):
        if sum(a) != d:
            continue
        b = [sp.Rational(ai + 1, 2) for ai in a]
        # the Gamma formula integrates |x^a|; for an odd exponent the signed integral is 0 by x_i -> -x_i
        integral = 2 * sp.gamma(b[0]) * sp.gamma(b[1]) * sp.gamma(b[2]) / sp.gamma(sum(b))
        mean = sp.simplify(integral / (4 * sp.pi)) if all(ai % 2 == 0 for ai in a) else 0
        if all(ai % 2 == 0 for ai in a):
            ent = sp.Rational(sp.factorial2(a[0] - 1) * sp.factorial2(a[1] - 1) * sp.factorial2(a[2] - 1),
                              sp.factorial2(d + 1))
        else:
            ent = 0
        ok1 &= sp.simplify(mean - ent) == 0
print("(1) sphere means of all monomials of degree <= 10 agree with the double-factorial form:", ok1)

# (2)
dims = []
for m in range(0, 10):
    mons = [x1**i * x2**j * x3**(m - i - j) for i in range(m + 1) for j in range(m + 1 - i)]
    cs = sp.symbols("c0:%d" % len(mons))
    P = sum(c * mo for c, mo in zip(cs, mons))
    lap = sp.expand(sum(sp.diff(P, v, 2) for v in X))
    eqs = sp.Poly(lap, *X).coeffs() if lap != 0 else []
    A = sp.Matrix([[sp.diff(e, c) for c in cs] for e in eqs]) if eqs else sp.zeros(0, len(cs))
    dims.append(len(cs) - (A.rank() if eqs else 0))
print("(2) dim H_m, m = 0..9:", dims, dims == [2 * m + 1 for m in range(10)])

# (3)
th, ph = sp.symbols("theta phi")
sub = {x1: sp.sin(th) * sp.cos(ph), x2: sp.sin(th) * sp.sin(ph), x3: sp.cos(th)}


def lb(f):
    g = f.subs(sub)
    return sp.simplify(sp.diff(sp.sin(th) * sp.diff(g, th), th) / sp.sin(th) + sp.diff(g, ph, 2) / sp.sin(th) ** 2)


def ent_lap(F):
    E = lambda h: sum(v * sp.diff(h, v) for v in X)
    return sp.expand(sum(sp.diff(F, v, 2) for v in X) - E(E(F)) - E(F))


ok3 = sp.simplify(lb(x1 * x2) + 6 * (x1 * x2).subs(sub)) == 0
ok3 &= sp.simplify(lb(x1**3 - 3 * x1 * x2**2) + 12 * (x1**3 - 3 * x1 * x2**2).subs(sub)) == 0
Ftest = x1**2 * x3 + 2 * x2 - x1 * x2 * x3**2 + 5
ok3 &= sp.simplify(lb(Ftest) - ent_lap(Ftest).subs(sub)) == 0
print("(3) Laplace-Beltrami in angles: -6Y, -12Y, and Delta_S = grad^2 - E^2 - E on a non-harmonic test:", ok3)

# (4)
pts = []
for s, t in product([sp.Rational(n, d) for n in range(-3, 4) for d in (1, 2, 3)], repeat=2):
    r2 = s * s + t * t
    p = (2 * s / (1 + r2), 2 * t / (1 + r2), (r2 - 1) / (1 + r2))
    if p not in pts:
        pts.append(p)
pts = pts[:120]
fields = []
for k in range(3):
    for dgr in range(3):
        for a in product(range(dgr + 1), repeat=3):
            if sum(a) != dgr:
                continue
            fields.append((k, a))
assert len(fields) == 30
rows = []
for k, a in fields:
    row = []
    for p in pts:
        mon = p[0] ** a[0] * p[1] ** a[1] * p[2] ** a[2]
        f = [mon if i == k else 0 for i in range(3)]
        xf = sum(p[i] * f[i] for i in range(3))
        tf = [f[i] - xf * p[i] for i in range(3)]      # x.(x^f) = f - (x.f) x on the sphere
        row += tf
    rows.append(row)
print("(4) rank of the 30 tangent fields on S^2:", sp.Matrix(rows).rank())

# (5)
print("(5) (1-1/n)^n >= 1/4 for n = 2..50:", all(sp.Rational(n - 1, n) ** n >= sp.Rational(1, 4) for n in range(2, 51)),
      "; constant:", sp.Rational(2 * 36, 9))
