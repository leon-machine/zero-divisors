import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib'); sys.path.insert(0, sys.argv[1])
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
from check import *
sq, e, f, v, w, p, n, P0 = modes(2)
for q in (F(1, 2), F(2, 3), F(3)):
    y = lin((1, ONE), (q, prod(sq, w[0], w[1]))); A = orbit_atom(sq, P0, y)
    t = tau(prod(sq, A, n[0])) / tau(A)
    print(t, tau(prod(sq, A, n[1])) / tau(A), restricted_density(density(A), 1), lin((2 * t, n[0]), (2 * (1 - t), GA.sub(ONE, n[0]))), all(c == 0 for b, c in A.items() if len(b) % 2))
for a, b in [(1, 2), (3, -1), (2, 5)]:
    sols = [(c, d) for c in range(-6, 7) for d in range(-6, 7) if a * c + b * d == 0]
    print(len(sols), all(c * b == -d * a for c, d in sols), [F(c * c + d * d, a * a + b * b) for c,d in sols])
print(is_rational_square(F(1, 2)), is_rational_square(F(7)), is_rational_square(F(4, 9)), is_rational_square(F(0)))
sq, e, f, v, w, p, n, P0 = modes(3)
target = lin((1, ONE), (HALF, e[0])); up = lin((1, ONE), (1, w[0])); dn = lin((1, ONE), (-1, w[0]))
sq1, e1, f1, v1, w1, p1, n1, P01 = modes(1)
print(orbit_atom(sq1, P01, lin((1, ONE), (1, w1[0]))), orbit_atom(sq1, P01, lin((1, ONE), (-1, w1[0]))))
y = GA.add(up, prod(sq, up, w[1]), prod(sq, up, w[2]), prod(sq, dn, w[1], w[2]))
A = orbit_atom(sq, P0, y)
print(is_projector(sq, A), tau(A), restricted_density(density(A), 1), tau(prod(sq, density(A), n[1])), tau(prod(sq, target, n[1])))
r2 = prod(sq, target, target); print(GA.sub(r2, GA.scal(tau(r2), target)))
d = GA.sub(density(A), target)
print({b: c for b, c in d.items()})
print(tau(prod(sq, density(A), n[1], n[2])), tau(prod(sq, target, n[1], n[2])))
