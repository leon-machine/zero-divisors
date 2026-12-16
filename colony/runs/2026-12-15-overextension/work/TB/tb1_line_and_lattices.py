#!/usr/bin/env python3
"""TB scratch 1: (A), (C), K1, K2. Exact arithmetic (Fractions, integers) only.
W = Q^3 (logarithmic scales), G(x,y) = sum x_i y_i - (sum x_i)(sum y_i)  (the stored DeWitt form)."""
from fractions import Fraction as F
from itertools import product, permutations

def G(x, y):
    return sum(a*b for a, b in zip(x, y)) - sum(x)*sum(y)
def add(x, y): return tuple(a+b for a, b in zip(x, y))
def sm(c, x): return tuple(c*a for a in x)
def refl(r):            # G-reflection in the vector r, as a function
    q = G(r, r)
    return lambda x: add(x, sm(-F(2)*G(x, r)/q, r))
def matrix(f):          # columns = images of the standard basis
    cols = [f(e) for e in ((1,0,0),(0,1,0),(0,0,1))]
    return tuple(tuple(cols[j][i] for j in range(3)) for i in range(3))
def is_int(M): return all(F(v).denominator == 1 for row in M for v in row)
def det(M):
    (a,b,c),(d,e,f),(g,h,i) = M
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)

def N(u):  return (-u, 1+u, u*(1+u))            # stored p(u) times (1+u+u^2)
def u_of(v):                                     # read u off a null vector proportional to some N(u), with given axis order
    # N = (-u, 1+u, u(1+u)): u = -v1/(v1+v2)  (v1+v2 = 1 up to scale)
    s = v[0]+v[1]
    return None if s == 0 else F(-v[0], 1)/s

print("== (C) the parametrisation as a point embedding")
n0, m, ninf = (0,1,0), (-1,1,1), (0,0,1)
for u in (F(3,2), F(7,3), F(5), F(22,7), F(1001,999), F(-4,9)):
    assert N(u) == add(add(n0, sm(u, m)), sm(u*u, ninf)) and G(N(u), N(u)) == 0
print(" N(u) = n0 + u m + u^2 ninf with n0=(0,1,0), m=(-1,1,1), ninf=(0,0,1)")
print(" G: Q(n0), Q(ninf), B(n0,ninf), Q(m), B(m,n0), B(m,ninf) =",
      G(n0,n0), G(ninf,ninf), G(n0,ninf), G(m,m), G(m,n0), G(m,ninf))
print(" Taub points: N(0) =", N(0), " N(-1) =", N(-1), " leading coefficient (u=inf) =", ninf)

# stored inversion: iota(s, x, t) = (2t, x, s/2) in coordinates s n0 + x + t n_inf with B(n0, n_inf) = -1,
# X(x) = n0 + x + Q(x)/2 n_inf.
def stored_iota_on_u(scale):
    """Form = scale*G. Stored frame: n0 = (0,1,0); n_inf = c*(0,0,1) with scale*G(n0, n_inf) = -1 -> c = 1/scale.
    Line vector x = u m, Q(x) = scale*2 u^2. X(x) = n0 + u m + (scale u^2)(1/scale)(0,0,1) = N(u): always.
    iota: (s, x, t) = (1, u m, scale u^2) -> (2 scale u^2, u m, 1/2) ~ (1, m/(2 scale u), ...): u -> 1/(2 scale u)."""
    out = []
    for u in (F(3,2), F(7,3), F(5)):
        s, xcoef, t = F(1), u, scale*u*u
        s2, x2, t2 = 2*t, xcoef, s/2
        out.append((u, x2/s2))
    return out
print(" stored reciprocal on u, form G      (Q(a)=2):", stored_iota_on_u(F(1)), " i.e. u -> 1/(2u)")
print(" stored reciprocal on u, form G/2    (Q(a)=1):", stored_iota_on_u(F(1,2)), " i.e. u -> 1/u")
# the versor of the stored inversion is e_plus = n_inf/2 - n0 (stored: e_+ = -(n0 - n_inf/2))
for scale in (F(1), F(1,2)):
    c = 1/scale
    eplus = add(sm(c/2, ninf), sm(-1, n0))
    R = refl(eplus)
    us = [u_of(R(N(u))) for u in (F(3,2), F(7,3), F(5))]
    print(f"  form {scale}*G: e_+ = {eplus}, Q(e_+) = {scale*G(eplus,eplus)}, reflection integral on Z^3: {is_int(matrix(R))}, u -> {us}")

print("== (A) reflections")
a = (1,-1,-1)
c12, c23, c13 = (1,-1,0), (0,1,-1), (1,0,-1)
for name, r in (("a", a), ("c12", c12), ("c23", c23), ("c13", c13)):
    R = refl(r); M = matrix(R)
    print(f" {name} = {r}: Q = {G(r,r)}, integral {is_int(M)}, det {det(M)}, u -> {[u_of(R(N(u))) for u in (F(5,2), F(7,3))]}  (from u = 5/2, 7/3)")
# BKL law p' = (-p1, p2+2p1, p3+2p1)/(1+2p1) is the reflection in a up to scale
def bkl(p): return tuple(F(v)/(1+2*p[0]) for v in (-p[0], p[1]+2*p[0], p[2]+2*p[0]))
for u in (F(3,2), F(7,3), F(5), F(22,7), F(1001,999)):
    p = sm(1/(1+u+u*u), N(u)); Rp = refl(a)(p)
    assert sm(1/sum(Rp), Rp) == bkl(p)
print(" stored law = reflection in a followed by sum p = 1: OK on the five pre-test values")

print("== K1.4 dynamics versus relabelling: the three curvature-wall reflections alone")
a1, a2, a3 = (1,-1,-1), (-1,1,-1), (-1,-1,1)
Ms = [matrix(refl(r)) for r in (a1, a2, a3)]
print(" Gram of (a1,a2,a3):", [[G(x,y) for y in (a1,a2,a3)] for x in (a1,a2,a3)], " det of lattice basis:", det((a1,a2,a3)))
print(" each reflection = identity mod 2:", [all((int(M[i][j]) - (i==j)) % 2 == 0 for i in range(3) for j in range(3)) for M in Ms])
T1 = None
# unit translation u -> u+1 : composite of reflection in a (u -> -u) and the exchange fixing inf swapping 0,-1 (axes 1,2): u -> -1-u
def comp(f, g): return lambda x: f(g(x))
tr = comp(refl(c12), refl(a))
print(" c12 after a : u ->", [u_of(tr(N(u))) for u in (F(5,2), F(7,3))], " matrix", matrix(tr), " = identity mod 2:",
      all((int(matrix(tr)[i][j]) - (i==j)) % 2 == 0 for i in range(3) for j in range(3)))
print(" (so u -> u-1 and u -> 1/u, not being the identity mod 2, are not in the group of the three curvature reflections)")
maps = {"a1": refl(a1), "a2": refl(a2), "a3": refl(a3)}
for k, f in maps.items():
    print(f"  {k}: u -> {[u_of(f(N(u))) for u in (F(5,2), F(7,3))]}")

print("== K2 lattices (form G unless stated)")
def gram(basis, sc=F(1)): return [[sc*G(x,y) for y in basis] for x in basis]
def gdet(basis, sc=F(1)):
    g = gram(basis, sc); return det(tuple(tuple(r) for r in g))
L  = ((1,0,0),(0,1,0),(0,0,1))
walls = (a, (-1,1,0), (0,-1,1))
print(" wall vectors (duals of 2b1, b2-b1, b3-b2):", walls, " Gram", gram(walls), " det", gdet(walls), " index in Z^3:", abs(det(walls)))
print(" L = Z^3: Gram", gram(L), "det", gdet(L), "; G(x,x) = -2 e2(x) is even on Z^3")
curv = (a1, a2, a3)
print(" curvature-wall lattice: det", gdet(curv), " index in Z^3:", abs(det(curv)))
eminus, eplus = (0,1,1), (0,-1,1)
K = (m, eplus, eminus)
print(" K = Z m + Z e_+ + Z e_- (orthonormal for G/2):", gram(K, F(1,2)), " index in Z^3:", abs(det(K)))
half = F(1,2)
aM = sm(half, a)
LM = (aM, (-1,1,0), (0,-1,1))
print(" Maxwell normalisation (stored form omega = alpha_1): root", aM, "Q =", G(aM,aM), " Gram", gram(LM), " det", gdet(LM))
print("   Cartan matrix 2(ai,aj)/(ai,ai):", [[str(F(2)*G(x,y)/F(G(x,x))) for y in LM] for x in LM])
print("   Cartan matrix of the curvature normalisation:", [[str(F(2)*G(x,y)/F(G(x,x))) for y in walls] for x in walls])

# does the unit translation preserve K?  does the exchange c12?
def in_lattice(v, basis):
    # solve v = sum c_i basis_i over Q, check integrality (3x3 Cramer)
    D = det(tuple(zip(*basis)))
    cs = []
    for i in range(3):
        cols = [list(b) for b in basis]; cols[i] = list(v)
        cs.append(F(det(tuple(zip(*cols))), 1)/D)
    return all(c.denominator == 1 for c in cs)
def preserves(f, basis): return all(in_lattice(f(b), basis) for b in basis)
tr1 = comp(refl(c12), refl(a))                     # u -> u - 1 or u + 1
tr2 = comp(tr1, tr1)
print(" unit translation preserves L:", preserves(tr1, L), " preserves K:", preserves(tr1, K), "; translation by 2 preserves K:", preserves(tr2, K))
print(" exchange c12 preserves K:", preserves(refl(c12), K), "; exchange c23 (= reflection in e_+):", preserves(refl(c23), K))
r = add(m, eplus)
print(" r = m + e_+ =", r, " (G/2)(r,r) =", F(G(r,r), 2), "; reflection in r preserves K:", preserves(refl(r), K), " preserves L:", preserves(refl(r), L),
      " u ->", [u_of(refl(r)(N(u))) for u in (F(5,2), F(7,3))])
# integral completions of the era lattice M = Z a + Z c12 (radical Z e3): add n with given pairings
print(" era lattice M: Gram", gram((a, c12)), " radical vector a - c12 =", add(a, sm(-1, c12)))
for n, label in (((0,1,0), "n = eps_2 (gives L)"), ((0,2,0), "n = 2 eps_2"), ((-1,-1,1), "n = a3 (third curvature wall)"), ((0,1,1),"n = e_- = eps_2+eps_3")):
    B3 = (a, c12, n)
    print(f"   M + Z n, {label}: G(n, radical) = {G(n, add(a, sm(-1, c12)))}, G(n,n) = {G(n,n)}, det = {gdet(B3)}, index in Z^3 = {abs(det(B3))}")
