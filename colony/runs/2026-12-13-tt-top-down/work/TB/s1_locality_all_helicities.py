"""K5, statistics step at every degree: P(grad)(1/Q) = (-2)^d d! H_P(xi)/Q^(d+1), H_P the harmonic part of P.
Exact, Fractions. Sums: photon (d=2), helicity 3/2 product form (d=3), helicity 2 (d=4, cross-checked against
the stored first-order curvature), helicity 3 (d=6)."""
import sys, itertools
from fractions import Fraction as F
sys.path.insert(0, "lib")
import GA
from GA import add, gen, mul, scal, sub

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
I4 = mul(mul(E[0], E[1], S), mul(E[2], E[3], S), S)

# ---- polynomials in four variables: dict exponent-tuple -> Fraction
def padd(a, b, c=1):
    out = dict(a)
    for m, v in b.items():
        out[m] = out.get(m, 0) + c * v
        if out[m] == 0: del out[m]
    return out
def pmul(a, b):
    out = {}
    for m, v in a.items():
        for n, w in b.items():
            k = tuple(x + y for x, y in zip(m, n))
            out[k] = out.get(k, 0) + v * w
    return {k: v for k, v in out.items() if v != 0}
def pscal(c, a): return {m: c * v for m, v in a.items() if c * v != 0}
def pdiff(a, i):
    out = {}
    for m, v in a.items():
        if m[i]:
            k = list(m); k[i] -= 1
            out[tuple(k)] = out.get(tuple(k), 0) + v * m[i]
    return out
def peval(a, x):
    return sum(v * x[0]**m[0] * x[1]**m[1] * x[2]**m[2] * x[3]**m[3] for m, v in a.items())
def var(i): return {tuple(1 if j == i else 0 for j in range(4)): F(1)}
QP = {}
for i in range(4): QP = padd(QP, pscal(F(ETA[i]), pmul(var(i), var(i))))
def box(a):
    out = {}
    for i in range(4): out = padd(out, pscal(F(ETA[i]), pdiff(pdiff(a, i), i)))
    return out
def deg(a): return max(sum(m) for m in a) if a else -1
def fact(n):
    r = 1
    for i in range(2, n + 1): r *= i
    return r
def harmonic_part(P):
    d = deg(P); H = {}; cur = dict(P); Qj = {(0,0,0,0): F(1)}
    for j in range(d // 2 + 1):
        c = F((-1)**j * fact(d - j), 4**j * fact(j) * fact(d))
        H = padd(H, pscal(c, pmul(Qj, cur)))
        cur = box(cur); Qj = pmul(Qj, QP)
    return H
# ---- derivatives of 1/Q: grad^alpha (1/Q) = N_alpha / Q^(|alpha|+1); grad^mu = eta^mu d/dxi^mu
MEMO = {(0,0,0,0): {(0,0,0,0): F(1)}}
def Nalpha(alpha):
    if alpha in MEMO: return MEMO[alpha]
    i = next(j for j in range(4) if alpha[j])
    prev = list(alpha); prev[i] -= 1; prev = tuple(prev)
    N = Nalpha(prev); m = sum(prev) + 1
    out = padd(pmul(pdiff(N, i), QP), pscal(F(-m), pmul(N, pdiff(QP, i))))
    out = pscal(F(ETA[i]), out)
    MEMO[alpha] = out
    return out
def P_of_grad_num(P):
    """numerator of P(grad)(1/Q), denominator Q^(d+1), P homogeneous of degree d in contravariant comps."""
    out = {}
    for m, v in P.items(): out = padd(out, pscal(v, Nalpha(m)))
    return out

# ---- the sums
def sc0(x): return x.get((), F(0))
def wedge(a, b): return scal(F(1, 2), sub(mul(a, b, S), mul(b, a, S)))
def L(A, mu):
    """linear form k -> <A (k ^ gamma_mu)>_0 as a polynomial in the contravariant components of k."""
    out = {}
    for nu in range(4):
        c = sc0(mul(A, wedge(E[nu], E[mu]), S))
        if c: out = padd(out, pscal(c, var(nu)))
    return out
def p_sum(A, B):
    out = {}
    for mu in range(4):
        out = padd(out, pscal(F(-ETA[mu]), pmul(L(A, mu), L(B, mu))))
    return out
def q_sum(A, B): return p_sum(A, mul(I4, B, S))
def cmul(x, y): return (padd(pmul(x[0], y[0]), pmul(x[1], y[1]), -1), padd(pmul(x[0], y[1]), pmul(x[1], y[0])))
def herm(A, B): return (p_sum(A, B), q_sum(A, B))

def biv(c):
    out = {}; idx = 0
    for i in range(4):
        for j in range(i + 1, 4):
            if c[idx]: out = add(out, scal(F(c[idx]), mul(E[i], E[j], S)))
            idx += 1
    return out
A1, C1 = biv((1, 2, 0, -1, 3, 1)), biv((2, -1, 1, 0, 1, 4))
A2, C2 = biv((0, 1, 1, 2, -2, 1)), biv((1, 0, 3, -1, 1, 1))
A3, C3 = biv((3, 1, -1, 1, 0, 2)), biv((1, 1, 2, 0, -3, 1))

P2 = p_sum(A1, C1)
h1, h2, h3 = herm(A1, C1), herm(A2, C2), herm(A3, C3)
P4 = cmul(h1, h2)[0]
P6 = cmul(cmul(h1, h2), h3)[0]
ku = padd(pscal(F(2), var(0)), padd(var(1), pscal(F(-1), var(3))))       # k.u-type linear form
kw = padd(var(0), pscal(F(3), var(2)))
P3 = padd(pmul(ku, h1[0]), pmul(kw, h1[1]))
P1 = ku

NULLK = [(3, 2, 2, 1), (1, 0, 0, 1), (5, 3, 0, 4), (-3, 2, 2, 1), (9, 4, 4, 7)]
SPACE = [(0, 1, 0, 0), (1, 2, 0, 0), (1, 1, 2, 3), (2, -1, 3, 1)]
for name, P in [("d=1", P1), ("d=2 photon", P2), ("d=3 (3/2)", P3), ("d=4 (2)", P4), ("d=6 (3)", P6)]:
    d = deg(P)
    homog = all(sum(m) == d for m in P)
    H = harmonic_part(P)
    num = P_of_grad_num(P)
    lemma = (padd(num, pscal(F((-2)**d * fact(d)), H), -1) == {})
    onc = [peval(P, k) for k in NULLK]
    onc_same = [peval(P, k) == peval(H, k) for k in NULLK]
    par = [peval(P, tuple(-x for x in k)) == (-1)**d * peval(P, k) for k in NULLK]
    sp = [peval(num, x) / peval(QP, x)**(d + 1) for x in SPACE]
    print(name, "deg", d, "homog", homog, "boxH=0", box(H) == {}, "lemma", lemma, "P=H on cone", all(onc_same),
          "parity", all(par))
    print("   P on cone:", onc)
    print("   P(grad)(1/Q) at spacelike:", sp)

# ---- cross-check of the degree-4 sum against the stored first-order curvature
def vec(c): 
    out = {}
    for i, x in enumerate(c):
        if x: out[(i,)] = F(x)
    return out
def dot(a, b): return GA.dot(a, b, S)
def g1(x): return {b: c for b, c in x.items() if len(b) == 1}
def vdotB(a, B): return g1(scal(F(1, 2), sub(mul(a, B, S), mul(B, a, S))))
def nplus(m1, m2, a): return sub(scal(dot(a, m1), m1), scal(dot(a, m2), m2))
def ncross(m1, m2, a): return add(scal(dot(a, m1), m2), scal(dot(a, m2), m1))
def riem(n, m1, m2, k, B): return scal(F(-1, 2), wedge(k, n(m1, m2, GA.neg(vdotB(k, B)))))
FR = [((1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)), ((5, 3, 0, 4), (0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))),
      ((-5, 3, 0, 4), (0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))]
ok = True
for kc, m1c, m2c in FR:
    k, m1, m2 = vec(kc), vec(m1c), vec(m2c)
    tot = F(0)
    for n in (nplus, ncross):
        tot += sc0(mul(A1, riem(n, m1, m2, k, A2), S)) * sc0(mul(C1, riem(n, m1, m2, k, C2), S))
    val = peval(P4, kc)
    print("   curvature sum", tot, " Re(h h)/4", val / 4, " ratio ok", tot == val / 4)
    ok = ok and tot == val / 4
print("degree-4 sum is the curvature sum of the two free directions:", ok)
