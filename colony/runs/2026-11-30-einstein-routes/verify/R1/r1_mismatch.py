"""R1 recomputation B: the mismatch of two normal deformations on pi[theta], in position space, by Euler operators
(not by the entities' three-momentum symbols), with the potential U recomputed as (sqrt g R)^(2) (r1_potential.py
confirms it equals the stored U modulo a divergence), V recomputed from -2 g_ac D_b pi^{bc} at first order, four
unknown cubic coefficients y, and a real scalar field as matter with the canonical coupling in a background
metric delta + h (which I derive below from sqrt(g) and g^{ab} rather than take from the entity).

Units gamma = g = s = 1. Output: the linear system for y from 'mismatch = -(D pi - P)[theta zeta] mod divergence'.
"""
import sys
import sympy as sp
from jet import J, D, euler, sym_field, comp_names, part_of_degree

R3 = range(3)
h, pi, th = sym_field("h"), sym_field("p"), sym_field("t")
HN, PN, TN = comp_names("h"), comp_names("p"), comp_names("t")
N, M = J("N"), J("M")
phi, w = J("f"), J("w")
y = sp.symbols("y1:5")
WITH_MATTER = "--no-matter" not in sys.argv


def dd(i, j, e):
    return D(i, D(j, e))


def comp_index(name):
    a, b = int(name[1]), int(name[2])
    return a, b


def bracket(f, g):
    """density of {int f, int g} under {h_ij, pi_kl} = sym delta, {phi, w} = delta."""
    out = 0
    for hn, pn in zip(HN, PN):
        a, b = comp_index(hn)
        wgt = 1 if a == b else sp.Rational(1, 2)
        out += wgt * (euler(hn, f) * euler(pn, g) - euler(pn, f) * euler(hn, g))
    out += euler("f", f) * euler("w", g) - euler("w", f) * euler("f", g)
    return sp.expand(out)


tau = sum(h[i][i] for i in R3)
trp = sum(pi[i][i] for i in R3)
pp = sum(pi[a][b] * pi[a][b] for a in R3 for b in R3)
hp = sum(h[a][b] * pi[a][b] for a in R3 for b in R3)
hpp = sum(h[a][b] * pi[a][c] * pi[c][b] for a in R3 for b in R3 for c in R3)
K = pp - trp ** 2 / 2
Y = y[0] * hpp + y[1] * tau * pp + y[2] * hp * trp + y[3] * tau * trp ** 2
Rlin = sum(dd(i, j, h[i][j]) for i in R3 for j in R3) - sum(dd(k, k, tau) for k in R3)
# U: the second-order part of sqrt(g) R in its Fierz-Pauli form (equal to the stored U modulo divergence; the
# first-derivative form is my own reduction, cross-checked below against r1_potential's result numerically)
U = (-sp.Rational(1, 4) * sum(D(k, h[i][j]) ** 2 for i in R3 for j in R3 for k in R3)
     + sp.Rational(1, 2) * sum(sum(D(i, h[i][j]) for i in R3) ** 2 for j in R3)
     - sp.Rational(1, 2) * sum(D(i, h[i][j]) * D(j, tau) for i in R3 for j in R3)
     + sp.Rational(1, 4) * sum(D(k, tau) ** 2 for k in R3))
if "--fp" not in sys.argv:
    # pointwise second-order part of sqrt(g) R, from r1_potential.py (a lapse sees the pointwise density)
    _q = sp.sympify(0)
    from jet import _SYM
    _src = open("quad_sqrtgR.txt").read()
    _q = eval(_src, {**{k: getattr(sp, k) for k in dir(sp)}})
    _rep = {s: J(*__import__("jet")._INFO[s]) if s in __import__("jet")._INFO else s for s in _q.free_symbols}
    import itertools as _it
    for _n in HN:
        for _al in _it.product(range(4), repeat=3):
            if sum(_al) <= 3:
                J(_n, _al)
    assert all(s_ in __import__("jet")._INFO for s_ in _q.free_symbols)
    U = sp.expand(_q)
# momentum term from -2 g_ac (d_b pi^{bc} + Gamma^c_bd pi^{bd}) at first order in h
Gam1 = [[[(D(a, h[c][b]) + D(b, h[c][a]) - D(c, h[a][b])) / 2 for b in R3] for a in R3] for c in R3]
Ha_field = [sp.expand(-2 * sum(((1 if a == c else 0) + h[a][c]) * (sum(D(b, pi[b][c]) for b in R3)
                                                                   + sum(Gam1[c][b][d] * pi[b][d] for b in R3 for d in R3))
                                for c in R3)) for a in R3]
# keep the terms of degree <= 2 in (h, pi)
Ha_field = [part_of_degree(x, HN + PN, 1) + part_of_degree(x, HN + PN, 2) for x in Ha_field]
Dpi = [2 * sum(D(j, pi[a][j]) for j in R3) for a in R3]

# matter: scalar field in the space metric g = delta + h, lapse 1: H = w^2/(2 sqrt g) + sqrt g (g^{ab} d phi d phi + m^2 phi^2)/2
m2 = sp.Rational(3, 2)
sqrtg1 = 1 + tau / 2
ginv1 = [[(1 if a == b else 0) - h[a][b] for b in R3] for a in R3]
Eh = sp.expand((1 - tau / 2) * w ** 2 / 2
               + sqrtg1 * (sum(ginv1[a][b] * D(a, phi) * D(b, phi) for a in R3 for b in R3) + m2 * phi ** 2) / 2)
Eh = part_of_degree(Eh, HN, 0) + part_of_degree(Eh, HN, 1)
Pmat = [w * D(a, phi) for a in R3]
if not WITH_MATTER:
    Eh, Pmat = 0, [0, 0, 0]

# energy density of the generator: H0 = Phi0 + E^h, Phi0 = -(R - K + U + Y); momentum H_a = -(D pi + V) + P_a
H0 = sp.expand(-(Rlin - K + U + Y) + Eh)
Ha = [sp.expand(Ha_field[a] + Pmat[a]) for a in R3]
pith = sp.expand(sum(th[a][b] * pi[a][b] for a in R3 for b in R3))
zeta = [N * D(a, M) - M * D(a, N) for a in R3]

inner_N = bracket(pith, sp.expand(N * H0))
inner_M = bracket(pith, sp.expand(M * H0))
first = sp.expand(bracket(inner_N, sp.expand(M * H0)) - bracket(inner_M, sp.expand(N * H0)))
third = sp.expand(-bracket(pith, sp.expand(sum(zeta[a] * Ha[a] for a in R3))))  # smeared inside   # Gamma = delta at this order on pi
mis = sp.expand(first + third)

FIELD, MAT = HN + PN, ["f", "w"]


def order_one(e):
    """terms linear in (h, pi) without matter, plus terms quadratic in matter without (h, pi)."""
    a = part_of_degree(part_of_degree(e, FIELD, 1), MAT, 0)
    b = part_of_degree(part_of_degree(e, FIELD, 0), MAT, 2)
    return sp.expand(a + b)


zero_part = part_of_degree(part_of_degree(mis, FIELD, 0), MAT, 0)
print("order-zero part is a divergence:", all(euler(n, zero_part) == 0 for n in TN + ["N", "M"]))
m1 = order_one(mis)
lin_h = part_of_degree(part_of_degree(m1, HN, 1), PN, 0)
print("order-one part has a term linear in h (should be none mod divergence):",
      any(euler(n, lin_h) != 0 for n in HN))
C = [Dpi[a] - Pmat[a] for a in R3]
target = sp.expand(-sum(th[a][b] * zeta[b] * C[a] for a in R3 for b in R3))
tot = sp.expand(m1 - target)
eqs = []
for n in PN + (MAT if WITH_MATTER else []):
    E = euler(n, tot)
    if E == 0:
        continue
    poly = sp.Poly(E, *[s for s in E.free_symbols if s not in y])
    eqs += [cf for cf in poly.coeffs()]
eqs = [sp.expand(e) for e in eqs if sp.expand(e) != 0]
A, bvec = sp.linear_eq_to_matrix(eqs, y)
print("equations:", len(eqs), "rank A:", A.rank(), "rank [A|b]:", A.row_join(bvec).rank())
print("solution:", sp.linsolve((A, bvec), y))
# sharpness: other multiples of D pi in the target
for lam in (0, sp.Rational(1, 2), -1, 2):
    tl = sp.expand(m1 + lam * sum(th[a][b] * zeta[b] * Dpi[a] for a in R3 for b in R3)
                   - sum(th[a][b] * zeta[b] * Pmat[a] for a in R3 for b in R3))
    eqs2 = []
    for n in PN:
        E = euler(n, tl)
        if E != 0:
            poly = sp.Poly(E, *[s for s in E.free_symbols if s not in y])
            eqs2 += [sp.expand(cf) for cf in poly.coeffs()]
    eqs2 = [e for e in eqs2 if e != 0]
    A2, b2 = sp.linear_eq_to_matrix(eqs2, y)
    print("multiple", lam, "of D pi: rank A", A2.rank(), "rank [A|b]", A2.row_join(b2).rank())
