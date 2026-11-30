from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from ra_algebra import Cl
B = Cl(3); B.setup_modes()
e1, f1, e2, f2 = B.e(0), B.f(0), B.e(1), B.f(1)
p1, p2 = B.prod(f1, e1), B.prod(f2, e2)
A1, A2, B1, B2 = e1, p1, B.prod(e2, p1), p2
C = B.add((1, B.prod(A1, B1)), (1, B.prod(A1, B2)), (1, B.prod(A2, B1)), (-1, B.prod(A2, B2)))
M = B.mat(C)
c2 = [[int(M[i][j]) for j in range(4)] for i in range(4)]
print("m3(C) = two copies:", all(M[i][j] == (c2[i % 4][j % 4] if i//4 == j//4 else 0) for i in range(8) for j in range(8)))
r = (0, 2, -1, -1, 0, 1, -1, 0)
y = B.add(*[(r[i], B.s[i]) for i in range(8)]); Pi = B.add((F(1, 8), B.prod(y, B.dag(y))))
dy = lambda q: (F(q).denominator & (F(q).denominator-1)) == 0
print("atom r.r=8: idempotent", B.prod(Pi, Pi) == Pi, "self-adjoint", B.dag(Pi) == Pi, "dyadic coeffs", all(dy(c) for c in Pi.values()), "value 8<Pi C>_0 =", 8*B.sc(B.prod(Pi, C)))
def val(v): n = sum(c*c for c in v); return F(sum(v[i]*M[i][j]*v[j] for i in range(8) for j in range(8)), n)
# exhaustive search of dyadic rays in Q^8 with entries |c|<=2: max value
best = F(0)
for v in product(range(-2, 3), repeat=8):
    n = sum(c*c for c in v)
    if n and n & (n-1) == 0:
        x = val(v)
        if x > best: best, arg = x, v
print("max over dyadic rays in Q^8 with |entries|<=2:", best, arg, float(best))
# own approach construction: approximate the irrational top eigenvector direction of m(C) by dyadic rays
# top eigenvector of 4x4 block: solve via sector a(x,y) with value 2D/N; use convergents of the Pell pairs, then pad
def foursq(n):
    a = isqrt(n)
    for a in range(isqrt(n), -1, -1):
        for b in range(min(a, isqrt(n-a*a)), -1, -1):
            for c in range(min(b, isqrt(n-a*a-b*b)), -1, -1):
                d2 = n-a*a-b*b-c*c; d = isqrt(d2)
                if d*d == d2 and d <= c: return (a, b, c, d)
for (x0, y0) in ((-2, 5), (-5, 12), (-12, 29), (-29, 70)):
    for k in (30, 60):
        N0 = x0*x0+y0*y0; m = isqrt(2**(k-1) // N0)
        a = (m*x0, m*y0, -m*y0, m*x0)
        rem = 2**k - (a[0]**2+a[1]**2+a[2]**2+a[3]**2)       # a.a = 2 m^2 N0 ; target total 2^k
        if rem < 0: continue
        z = foursq(rem)                     # put the remainder on the spectator block (any vector there)
        v = a + z
        n = sum(c*c for c in v); assert n == 2**k
        print("  pair", (x0, y0), "k", k, "value", float(val(v)), " 8 - v^2 =", float(8 - val(v)**2))
# extension of omega_1/2 to three modes: natural one rho' = rho (+) rho halved; negative on a dyadic atom?
A2m = Cl(2); A2m.setup_modes()
# omega_1/2 has density D = m(rho_1/2) = (I + m(K) + m(C))/4 on two modes; any extension to three modes has
# density D' (8x8) with D'_11 + D'_22 = D. Natural one: D' = diag(D, D)/2.  Dyadic three-mode atom with a = (1,0,-1,1):
K3 = B.prod(e1, f2); Kk = B.mat(K3)
D = [[(F(1 if i == j else 0) + Kk[i][j] + M[i][j])/4 for j in range(4)] for i in range(4)]
def wD(v):
    n = sum(c*c for c in v)
    return F(sum(v[i]*D[i % 4][j % 4]*v[j] for i in range(8) for j in range(8) if i//4 == j//4), 2*n)
print("natural extension of omega_1/2 on 3-mode dyadic atom (1,0,-1,1,1,0,0,0):", wD((1, 0, -1, 1, 1, 0, 0, 0)), " r.r =", 4)
# best (most negative) over 3-mode dyadic rays with first block (1,0,-1,1)-ish
print("its value on (1,0,-1,1, 0,0,0,1):", wD((1, 0, -1, 1, 0, 0, 0, 1)))
