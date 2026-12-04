# Referee RH: own-route exact recomputations (Fractions only).
from fractions import Fraction as F
from itertools import product
ok = True
# --- E1: leak integrals by termwise antiderivatives evaluated between 2M and r (no symbolic package)
def w1(lam, m, M, r):   # int_{2M}^{r} (lam^2/s^2 + m^2)/4 ds
    return F(lam*lam, 4)*(F(1)/(2*M) - F(1)/r) + F(m*m)/4*(r - 2*M)
def w2(lam, m, M, r):   # int_{2M}^{r} w1(s) s/(s-2M) ds, integrand = lam^2/(8M) + m^2 s/4 (checked below pointwise)
    return F(lam*lam)/(8*M)*(r - 2*M) + F(m*m)/8*(r*r - 4*M*M)
for lam, m, M in [(F(3), F(1,2), F(1)), (F(-2), F(1,3), F(3,2)), (F(1), F(0), F(5,7))]:
    for r in [2*M*F(5,4), 2*M*F(3,2), 2*M*F(101,100), 2*M*F(7)]:
        f = 1 - 2*M/r
        ok &= w1(lam, m, M, r)/f == lam*lam/(8*M) + m*m*r/4            # the integrand of w2
        rho = r/(2*M)
        ok &= 4*w2(lam, m, M, r) == lam*lam*(rho-1) + 2*M*M*m*m*(rho*rho-1)
        # derivative of w1 by exact difference quotient identity: w1(r+h)-w1(r) = int, check against midpoint-free closed form
        h = F(1, 9)
        ok &= w1(lam, m, M, r+h) - w1(lam, m, M, r) == F(lam*lam,4)*(F(1)/r - F(1)/(r+h)) + m*m*h/4
L0 = 4*w2(F(3), F(1,2), F(1), F(3)); ok &= L0 == F(41, 8) and L0 + L0*L0/2 == F(2337, 128)
L0 = 4*w2(F(-2), F(1,3), F(3,2), F(15,4)); ok &= L0 == F(41, 32) and L0 + L0*L0/2 == F(4305, 2048)
# deviation constant: sqrt2 * 2 w2 squared = L0^2/2 ; leak constant 4 w2 = L0
ok &= 2*(2*w2(F(-2), F(1,3), F(3,2), F(15,4)))**2 == L0*L0/2
print("E1 leak integrals and constants:", ok)
# --- E2: Jordan-Wigner 4x4 matrices, two modes; mixture of product states with occupations n +- n(1-n)
def mat(rows): return [list(map(F, r)) for r in rows]
def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def kron(A, B): return [[A[i][j]*B[k][l] for j in range(len(A[0])) for l in range(len(B[0]))] for i in range(len(A)) for k in range(len(B))]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def add(A, B, a=1, b=1): return [[a*x + b*y for x, y in zip(r, s)] for r, s in zip(A, B)]
I2 = mat([[1,0],[0,1]]); Z = mat([[1,0],[0,-1]]); lo = mat([[0,1],[0,0]]); up = mat([[0,0],[1,0]])   # basis (empty, full)
a1, a2 = kron(lo, I2), kron(Z, lo); a1d, a2d = kron(up, I2), kron(Z, up)
N1, N2 = mm(a1d, a1), mm(a2d, a2)
ok2 = add(mm(a1, a2), mm(a2, a1)) == [[0]*4]*4 and add(mm(a1, a1d), mm(a1d, a1)) == kron(I2, I2)
def rho(n1, n2): return kron(mat([[1-n1,0],[0,n1]]), mat([[1-n2,0],[0,n2]]))
for nf, ng in [(F(1,3), F(1,6)), (F(2,7), F(3,5))]:
    df, dg = nf*(1-nf), ng*(1-ng)
    mix = add(rho(nf+df, ng+dg), rho(nf-df, ng-dg), F(1,2), F(1,2))
    ok2 &= tr(mix) == 1 and tr(mm(mix, N1)) == nf and tr(mm(mix, N2)) == ng and tr(mm(mix, mm(a1d, a2))) == 0 and tr(mm(mix, a1)) == 0
    ok2 &= tr(mm(mix, mm(N1, N2))) - nf*ng == df*dg
ok2 &= F(1,3)*F(2,3)*F(1,6)*F(5,6) == F(5, 162)
# across the edge: pure state of rotated mode b = c a1 + s a2 filled, orthogonal mode empty, mixed with product of marginals
c, s = F(3,5), F(4,5)
b = add(a1, a2, c, s); bd = add(a1d, a2d, c, s); b2 = add(a1, a2, -s, c); b2d = add(a1d, a2d, -s, c)
pure = mm(mm(bd, b), mm(b2, b2d))                 # projector: b-mode full, b2-mode empty
ok2 &= mm(pure, pure) == pure and tr(pure) == 1
x, y, z = tr(mm(pure, N1)), tr(mm(pure, N2)), tr(mm(pure, mm(a1d, a2)))
for lam in (F(1,2), F(1,3)):
    mx = add(pure, rho(x, y), lam, 1-lam)
    zm = tr(mm(mx, mm(a1d, a2)))
    ok2 &= tr(mm(mx, mm(N1, N2))) - (x*y - zm*zm) == -lam*(1-lam)*z*z
ok2 &= (x, y, abs(z)) == (F(9,25), F(16,25), F(12,25))
# dyadic weight: int int_{[s,2s]^2} du dv/(u+v)^2 = ln((3s)^2/(2s*4s)) = ln(9/8)
ok2 &= F(9, 8) == F(3*3, 2*4)
print("E2 mixtures (truncated four-point d_f d_g = 5/162; -lam(1-lam)|z|^2):", ok2)
# --- E3: two-band tuning, geometric series, image form (A) at a twist other than 1/2
ok3 = True
a, e, b, T = F(2), F(4), F(500), F(1)
p = (1/(1+T*e) - 1/(1+T*b))/(1/(1+T*a) - 1/(1+T*b))      # solved directly, not by the entity's formula
ok3 &= p == F(248, 415) == (b-e)*(1+T*a)/((b-a)*(1+T*e)) and p/(1+a) + (1-p)/(1+b) == F(1, 5)
for X in (F(3), F(7,5)):
    ok3 &= sum(X**(-(2*k+1)) for k in range(6)) == (1 - X**(-12))/(X - 1/X)
# form (A) at twist delta = 1/3, r = 1: with y = e^{-kappa z/3}, P = e^{-beta kappa/3} (so e^{-kappa z} = y^3, Q = P^3),
# sum_k y^{3k+1}/(1+P^{3k+1}) over k in Z  =  sum_n (-1)^n S(y P^n), S(t) = t/(1-t^3), two-sided, within exact tails
y, P = F(4, 5), F(1, 2)      # need P < y^? : convergence needs P^{3k+1}/y^{3k+1}... i.e. P < y < 1
K = 30
direct = sum(y**(3*k+1)/(1+P**(3*k+1)) for k in range(K)) + sum((P/y)**(3*j+2)/(1+P**(3*j+2)) for j in range(K))
S = lambda t: t/(1-t**3); S2 = lambda t: t*t/(1-t**3)   # k>=0 branch and the k<0 branch (weights -(3j+2))
images = sum((-1)**n*S(y*P**n) for n in range(60)) + sum((-1)**(n-1)*S2(P**n/y) for n in range(1, 61))
tail = y**(3*K+1)/(1-y**3) + (P/y)**(3*K+2)/(1-(P/y)**3) + S(y*P**60) + S2(P**61/y)
ok3 &= abs(direct - images) <= tail < F(1, 10**8)
print("E3 tuning 248/415 -> n = 1/5; geometric series; image form (A) at twist 1/3:", ok3)
print("ALL:", ok and ok2 and ok3)
