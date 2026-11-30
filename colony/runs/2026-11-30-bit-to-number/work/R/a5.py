from model import *
from itertools import product
import time
MC = [[-1,-1,1,-1],[-1,1,-1,-1],[1,-1,1,1],[-1,-1,1,-1]]
def q(r): return sum(r[i]*MC[i][j]*r[j] for i in range(4) for j in range(4))
def norm(r): return sum(c*c for c in r)
# table: for 4-vectors in a box: (norm, q) -> exists ; best q per norm
B = 5
best = {}
arg = {}
for r in product(range(-B, B+1), repeat=4):
    n = norm(r)
    if n <= 32:
        v = q(r)
        if n not in best or v > best[n]: best[n] = v; arg[n] = r
print({n: (best[n], arg[n]) for n in sorted(best)})
# three modes: r = (a,b): norm 2^k: max of q(a)+q(b); primitive automatically if we look at max ratio > smaller norms
for N in (1, 2, 4, 8, 16, 32):
    m = max((best[n1] + best[N - n1], n1) for n1 in range(0, N + 1) if n1 in best and (N - n1) in best)
    print("norm", N, "max q sum", m[0], "value", F(m[0], N), "split", m[1], N - m[1], arg[m[1]], arg[N - m[1]])
# two modes: norm 2^k only primitive up to 4: max value
for N in (1, 2, 4, 8, 16, 32):
    print("two modes norm", N, F(best[N], N), arg[N])
t = time.time()
m3 = Modes(3)
A1, A2, B1, B2 = m3.e[0], m3.p[0], m3.prod(m3.e[1], m3.p[0]), m3.p[1]
C = m3.lin((1, m3.prod(A1, B1)), (1, m3.prod(A1, B2)), (1, m3.prod(A2, B1)), (-1, m3.prod(A2, B2)))
M = m3.mat(C)
print("C on three modes is C + C:", all(M[i][j] == (MC[i % 4][j % 4] if i // 4 == j // 4 else 0) for i in range(8) for j in range(8)))
for g in m3.e + m3.f:
    Mg = m3.mat(g); Md = m3.mat(m3.dagger(g))
    assert all(c.denominator == 1 for row in Mg for c in row) and Md == [[Mg[j][i] for j in range(8)] for i in range(8)]
r = (0, 2, -1, -1, 0, 1, -1, 0)
y = m3.lin(*[(r[i], m3.s[i]) for i in range(8)])
Pi = clean(GA.scal(F(1, norm(r)), m3.prod(y, m3.dagger(y))))
print("idempotent", m3.prod(Pi, Pi) == Pi, "self-adjoint", clean(m3.dagger(Pi)) == Pi, "scalar part", Pi.get((), 0))
print("denominators", sorted({c.denominator for c in Pi.values()}), "terms", len(Pi))
print("value of C:", 8 * m3.prod(Pi, C).get((), F(0)))
print(time.time() - t)
