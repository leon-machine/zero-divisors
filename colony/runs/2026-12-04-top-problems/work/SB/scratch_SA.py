# attack on SA route 3: sharp finite counter-family. N Majoranas mu_i (mu_i^2 = 1, anticommuting), cyclic shift
# sigma(mu_i) = mu_{i+1} (an automorphism). X = (1/r) sum mu_i with r^2 = N: X^2 = 1, rho = (1 + X)/2 an
# idempotent (positive), shift-invariant, and omega(mu_i) = <rho mu_i>_0 / <rho>_0 = 1/r = 1/sqrt(N).
import sys
sys.path.insert(0, '/home/claude/phys-graph/lib')
from GA import mul, add, scal, sc, gen, eq
from fractions import Fraction as F
for r in (2, 3):
    N = r * r
    sq = tuple([1] * N)
    X = scal(F(1, r), add(*[gen(i) for i in range(N)]))
    rho = scal(F(1, 2), add(sc(1), X))
    assert eq(mul(X, X, sq), sc(1)) and eq(mul(rho, rho, sq), rho)
    # shift invariance: relabel generators
    shifted = {tuple(sorted((i + 1) % N for i in bl)): c for bl, c in rho.items()}
    assert eq(shifted, rho)
    vals = [mul(rho, gen(i), sq).get((), F(0)) / rho[()] for i in range(N)]
    print(N, vals[0], all(v == F(1, r) for v in vals))
