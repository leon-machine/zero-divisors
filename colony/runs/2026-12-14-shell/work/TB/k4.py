import sys
sys.path.insert(0, "lib")
from fractions import Fraction as Fr
import GA
from GA import mul, add, sub, scal, sc, gen

# T4a: two null momenta do not anticommute to zero
S = GA.sig(1, 3)
k1 = {(0,): Fr(1), (3,): Fr(1)}; k2 = {(0,): Fr(3), (1,): Fr(2), (2,): Fr(2), (3,): Fr(1)}
print("T4a {k1,k2} =", add(mul(k1, k2, S), mul(k2, k1, S)), " (2 k1.k2)")

# T4b: scalar part of a commutator vanishes: sample in Cl(2,4)
S6 = GA.sig(2, 4)
import itertools
bl = GA.all_blades(6)
A = {b: Fr((3 * i + 1) % 5 - 2) for i, b in enumerate(bl) if (3 * i + 1) % 5 != 2}
B = {b: Fr((7 * i + 2) % 9 - 4) for i, b in enumerate(bl) if (7 * i + 2) % 9 != 4}
c = sub(mul(A, B, S6), mul(B, A, S6))
print("T4b scalar part of [A,B] in Cl(2,4):", c.get((), Fr(0)), " scalar part of AB:", mul(A, B, S6).get((), Fr(0)))

# T4c: trace identity h tr(N M) = tr(W [M, N]) for [W, M] = h M, N arbitrary
def mm(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]
def tr(X): return sum(X[i][i] for i in range(len(X)))
def msub(X, Y): return [[a - b for a, b in zip(r, s)] for r, s in zip(X, Y)]
n = 5
w = [Fr(1, 2), Fr(1, 2), Fr(-1, 2), Fr(-1, 2), Fr(3, 2)]
W = [[w[i] if i == j else Fr(0) for j in range(n)] for i in range(n)]
for h in (1, 2):
    M = [[Fr((2 * i + 3 * j) % 7 - 3) if w[i] - w[j] == h else Fr(0) for j in range(n)] for i in range(n)]
    N = [[Fr((5 * i + j * j + 1) % 11 - 5) for j in range(n)] for i in range(n)]
    lhs = h * tr(mm(N, M)); rhs = tr(mm(W, msub(mm(M, N), mm(N, M))))
    print("T4c h =", h, " [W,M] = hM:", msub(mm(W, M), mm(M, W)) == [[h * x for x in r] for r in M], " h tr(NM) =", lhs, " tr(W[M,N]) =", rhs)
# consequence: N commuting with M (N a polynomial in M, or any commuting N) has tr(NM) = 0
M = [[Fr((2 * i + 3 * j) % 7 - 3) if w[i] - w[j] == 1 else Fr(0) for j in range(n)] for i in range(n)]
N = mm(M, M)
print("     N = M^2 commutes with M, tr(NM) =", tr(mm(N, M)))

# T4d: Weyl algebra, one pair [a, a*] = 1, normal-ordered monomials as dict {(i,j): c} meaning a*^i a^j
def wmul(x, y):
    out = {}
    from math import comb
    for (i, j), c in x.items():
        for (k, l), d in y.items():
            # a^j a*^k = sum_r r! C(j,r) C(k,r) a*^(k-r) a^(j-r)
            for r in range(min(j, k) + 1):
                f = 1
                for t in range(1, r + 1): f *= t
                key = (i + k - r, j - r + l)
                out[key] = out.get(key, Fr(0)) + c * d * f * comb(j, r) * comb(k, r)
    return {k: v for k, v in out.items() if v != 0}
def wsub(x, y):
    out = dict(x)
    for k, v in y.items(): out[k] = out.get(k, Fr(0)) - v
    return {k: v for k, v in out.items() if v != 0}
def wadd(x, y):
    out = dict(x)
    for k, v in y.items(): out[k] = out.get(k, Fr(0)) + v
    return {k: v for k, v in out.items() if v != 0}
for d in (1, 2, 3, 4):
    A = {(0, d): Fr(1)}; B = {(d, 0): Fr(1)}
    print("T4d d =", d, " [a^d, a*^d] =", wsub(wmul(A, B), wmul(B, A)), "  {a^d, a*^d} vacuum value:", wadd(wmul(A, B), wmul(B, A)).get((0, 0)))
