#!/usr/bin/env python3
"""TB scratch 3: (F), K5, K1 side checks. Exact rationals.
(a) The one-parameter family of kinetic forms G_lam(x,y) = sum x_i y_i - lam (sum x)(sum y) on the logarithmic
    scales (lam = 1 is the stored DeWitt form). Reflection in the hyperplane x_1 = 0 (the curvature wall's
    kernel): its matrix, and whether the composite with the exchange of axes 1,2 is parabolic.
(b) Every degree-2 parametrisation of a conic by null vectors is a stored point embedding (coefficient identities).
(c) Circularity test for (B): a null hyperplane of the vector space of Cl(1,3) completes to that space."""
from fractions import Fraction as F
from itertools import product

def Gl(lam):
    return lambda x, y: sum(a*b for a, b in zip(x, y)) - lam*sum(x)*sum(y)
def mat_of(f, n=3):
    cols = [f(tuple(F(1) if j == i else F(0) for j in range(n))) for i in range(n)]
    return tuple(tuple(cols[j][i] for j in range(n)) for i in range(n))
def mm(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def tr(A): return sum(A[i][i] for i in range(len(A)))
I3 = tuple(tuple(F(int(i == j)) for j in range(3)) for i in range(3))

print("== (a) the family G_lam")
for lam in (F(1), F(3,4), F(2,3), F(2), F(3), F(1,2)+F(1,10), F(5,4)):
    G = Gl(lam)
    # dual vector of the covector (1,0,0): solve G(w, .) = (1,0,0): w = (1 - mu, -mu, -mu), mu = lam/(3 lam - 1)
    mu = lam/(3*lam - 1)
    w = (1 - mu, -mu, -mu)
    assert all(G(w, e) == (1 if i == 0 else 0) for i, e in enumerate(((1,0,0),(0,1,0),(0,0,1))))
    nw = G(w, w)                      # = 1 - mu
    s = lambda x, w=w, G=G, nw=nw: tuple(a - 2*G(x, w)/nw*b for a, b in zip(x, w))
    S = mat_of(s)
    k = 2*mu/(1 - mu)
    assert S == ((F(-1),0,0),(k,1,0),(k,0,1))
    c12 = (F(1), F(-1), F(0))
    e = lambda x, G=G: tuple(a - 2*G(x, c12)/G(c12, c12)*b for a, b in zip(x, c12))
    T = mm(mat_of(e), S)
    # for a product of two reflections in signature (2,1): trace = 1 + 2 cosh or 1 + 2 cos; parabolic iff trace = 3 and T != 1
    N = tuple(tuple(T[i][j] - I3[i][j] for j in range(3)) for i in range(3))
    N2 = mm(N, N); N3 = mm(N2, N)
    unip = all(v == 0 for row in N3 for v in row)
    cos2 = G(w, c12)**2/(G(w, w)*G(c12, c12))
    print(f" lam={lam}: mu={mu}, law p' ~ (-p1, p2 + k p1, p3 + k p1) with k={k}, integral: {k.denominator == 1}; "
          f"cos^2 between the two walls = {cos2}; trace of (exchange 12)(bounce) = {tr(T)}; unipotent: {unip}")
print(" k = 2 lam/(2 lam - 1); k = 2 exactly at lam = 1; cos^2 = (k+2)/4 = 1 exactly at lam = 1")
for lam in (F(1), F(3,4), F(2,3), F(2)):
    assert 2*(lam/(3*lam-1))/(1 - lam/(3*lam-1)) == 2*lam/(2*lam - 1)

print("== (b) degree-2 parametrisations of the null cone")
# N(u) = A + u B + u^2 C null for all u  <=>  Q(A) = 0, B(A,B) = 0, Q(B) + 2 B(A,C) = 0, B(B,C) = 0, Q(C) = 0.
G = Gl(F(1))
def coeffs(A, B, C):
    return (G(A, A), 2*G(A, B), G(B, B) + 2*G(A, C), 2*G(B, C), G(C, C))
print(" stored parametrisation: coefficients of Q(N(u)) in u^0..u^4:", coeffs((0,1,0), (-1,1,1), (0,0,1)))
# another degree-2 parametrisation of the same circle (reparametrise u = 2t + 3): still of that shape
def repar(t):
    u = 2*t + 3
    return (-u, 1 + u, u*(1 + u))
A = repar(F(0)); C = (0, 0, 4); B = tuple(repar(F(1))[i] - A[i] - C[i] for i in range(3))
assert all(repar(t) == tuple(A[i] + t*B[i] + t*t*C[i] for i in range(3)) for t in (F(2), F(-3,7), F(11,5)))
print(" reparametrised u = 2t + 3: A, B, C =", A, B, C, " coefficients:", coeffs(A, B, C), " Q(B) =", G(B, B), " B(A,C) =", G(A, C))

print("== (c) circularity of (B): the same sentence in the space-time algebra's vector space")
eta = lambda x, y: x[0]*y[0] - x[1]*y[1] - x[2]*y[2] - x[3]*y[3]
k = (1, 1, 0, 0)                                   # null
basis_hyper = [(1,1,0,0), (0,0,1,0), (0,0,0,1)]    # k-perp: radical k, nondegenerate part of signature (0,2)
print(" k-perp Gram:", [[eta(x, y) for y in basis_hyper] for x in basis_hyper], " -> p=0, q=2, r=1; minimal completion has signature (1,3)")
