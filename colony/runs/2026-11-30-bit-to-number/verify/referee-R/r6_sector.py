from fractions import Fraction as F
from math import gcd
from ra_algebra import Cl, rank
A = Cl(2); A.setup_modes()
e1, f1, e2, f2 = A.e(0), A.f(0), A.e(1), A.f(1)
p1, p2 = A.prod(f1, e1), A.prod(f2, e2)
A1, A2, B1, B2 = e1, p1, A.prod(e2, p1), p2
C = A.add((1, A.prod(A1, B1)), (1, A.prod(A1, B2)), (1, A.prod(A2, B1)), (-1, A.prod(A2, B2)))
K = A.prod(e1, f2); Cp = A.prod(C, B1, B2)
mC, mK, mCp = A.mat(C), A.mat(K), A.mat(Cp)
Kmi = [[mK[i][j] - (1 if i == j else 0) for j in range(4)] for i in range(4)]
print("dim of +1 eigenspace of m(K):", 4 - rank(Kmi), " contains (1,0,0,1),(0,1,-1,0):",
      all(sum(mK[i][j]*v[j] for j in range(4)) == v[i] for v in ((1, 0, 0, 1), (0, 1, -1, 0)) for i in range(4)))
def q(M, r): return F(sum(r[i]*M[i][j]*r[j] for i in range(4) for j in range(4)), sum(c*c for c in r))
def primes(n):
    out, p = set(), 2
    while n > 1:
        while n % p == 0: out.add(p); n //= p
        p += 1
    return out
def coeff_primes(r):
    y = A.add(*[(r[i], A.s[i]) for i in range(4)])
    Pi = A.add((F(1, sum(c*c for c in r)), A.prod(y, A.dag(y))))
    s = set()
    for c in Pi.values(): s |= primes(c.denominator)
    return s - {2}
bad = 0; n = 0
for x in range(-25, 26):
    for y in range(-25, 26):
        if (x, y) == (0, 0) or gcd(x, y) != 1: continue
        a = (x, y, -y, x); X, Y = q(mC, a), q(mCp, a); n += 1
        if X*X + Y*Y != 8: bad += 1
        P = coeff_primes(a)
        if abs(X) != 2 and not any(p % 4 == 1 for p in P): bad += 1
        if abs(X) == 2 and P: bad += 1
print("sector atoms tested:", n, " violations of X^2+Y^2=8 / prime-1-mod-4 law:", bad)
for r in ((-1, 1, -1, 0), (-1, 1, -2, -1), (-1, 2, -2, -1)):
    print(r, "value", q(mC, r), "odd coefficient primes", coeff_primes(r))
