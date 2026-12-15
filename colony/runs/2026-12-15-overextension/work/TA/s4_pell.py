"""Scratch 4: the era map with two epochs on the lattice orthogonal to its axis, against the stored Pell step."""
from fractions import Fraction as F
from itertools import product
def G(x, y): return sum(a*b for a, b in zip(x, y)) - sum(x)*sum(y)
E2 = None
def refl(a, v):
    k = 2*G(a, v)/F(G(a, a)); return tuple(F(vi) - k*ai for vi, ai in zip(v, a))
a1, c12, c23 = (1,-1,-1), (1,-1,0), (0,1,-1)
def era2(v):
    for r in (a1, c12, a1, c12, c23):
        v = refl(r, v)
    return v
T = [(1,0,0),(0,1,0),(0,0,1)]
M = [era2(t) for t in T]   # images of axes
print('images of axes', M)
# eigenvector for eigenvalue -1: solve (M + 1) r = 0 by search
sol = [r for r in product(range(-4, 5), repeat=3) if any(r) and tuple(sum(r[j]*M[j][i] for j in range(3)) for i in range(3)) == tuple(-x for x in r)]
print('eigenvalue -1 vectors (small):', sol[:6])
r = min(sol, key=lambda v: sum(abs(x) for x in v))
print('r', r, 'G(r,r)', G(r, r))
# lattice r-perp in Z^3
perp = [v for v in product(range(-3, 4), repeat=3) if any(v) and G(v, r) == 0]
perp.sort(key=lambda v: sum(abs(x) for x in v))
b1 = perp[0]
b2 = next(v for v in perp if abs(v[0]*b1[1]-v[1]*b1[0]) + abs(v[0]*b1[2]-v[2]*b1[0]) + abs(v[1]*b1[2]-v[2]*b1[1]) > 0)
print('basis guess', b1, b2, 'Gram', [[G(x, y) for y in (b1, b2)] for x in (b1, b2)])
for b in (b1, b2):
    print(' era2', b, '->', era2(b))
# null fixed lines: N(u) with u = 1 +- sqrt2; r-perp form: find basis in which form is x^2 - 2 y^2 up to scale
for x, y in product(perp[:40], repeat=2):
    g = [[G(x, x), G(x, y)], [G(x, y), G(y, y)]]
    if g[0][1] == 0 and g[0][0] > 0 and g[1][1] == -2*g[0][0]:
        ex, ey = era2(x), era2(y)
        # express images in basis x, y
        def comp(v):
            return (G(v, x)/F(G(x, x)), G(v, y)/F(G(y, y)))
        print('orthogonal basis', x, y, 'Gram', g, 'era2 x =', comp(ex), 'era2 y =', comp(ey))
        break
