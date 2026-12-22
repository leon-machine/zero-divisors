#!/usr/bin/env python3
"""T4 'dyadic': 2-adic valuation and Euclidean coefficient norm of rung idempotents.
Exact arithmetic only (Fractions, GA.py). Rung a: e_a = generator 2a (square +1), f_a = 2a+1 (square -1)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
from fractions import Fraction as F
import GA
from GA import mul, add, sub, scal, sc, gen, eq, check

def sq(k): return tuple([1, -1] * k)
def e(a): return gen(2 * a)
def f(a): return gen(2 * a + 1)
H = F(1, 2)
def v(a): return scal(H, add(e(a), f(a)))
def w(a): return scal(H, sub(e(a), f(a)))

def v2int(n):
    n = abs(n); c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
def v2(x):  # 2-adic valuation of an element: min over blade coefficients
    return min(v2int(c.numerator) - v2int(c.denominator) for c in x.values())
def N(x):  # Euclidean coefficient norm squared, blades orthonormal
    return sum(c * c for c in x.values())
def s0(x): return x.get((), F(0))

def prod(xs, S):
    out = sc(1)
    for x in xs: out = mul(out, x, S)
    return out

# 1. vacuum projector of k rungs
for k in (1, 2, 3):
    S = sq(k)
    P = prod([mul(w(a), v(a), S) for a in range(k)], S)
    code = prod([scal(H, add(sc(1), mul(e(a), f(a), S))) for a in range(k)], S)
    check(f"k={k}: w_a v_a = (1/2)(1+e_a f_a) and p_off is that code idempotent", eq(P, code))
    check(f"k={k}: p_off idempotent, annihilated by every w_a", eq(mul(P, P, S), P) and all(mul(w(a), P, S) == {} for a in range(k)))
    check(f"k={k}: 2^k coefficients all +-2^-k, v2 = -k", len(P) == 2 ** k and all(abs(c) == F(1, 2 ** k) for c in P.values()) and v2(P) == -k)
    check(f"k={k}: N(p_off) = <p_off>_0 = 2^-k", N(P) == s0(P) == F(1, 2 ** k))

# 2. Witt rescaling (boost) on rung 0 by lam = 2^j, as the automorphism fixed on generators
def boost_gen(lam, S, k):
    c = (lam + 1 / lam) / 2; s = (lam - 1 / lam) / 2
    img = {}
    for a in range(k):
        img[2 * a], img[2 * a + 1] = e(a), f(a)
    img[0] = add(scal(c, e(0)), scal(s, f(0)))
    img[1] = add(scal(s, e(0)), scal(c, f(0)))
    return img
def apply(img, x, S):
    out = {}
    for b, cf in x.items():
        out = add(out, scal(cf, prod([img[i] for i in b], S)))
    return out

k = 1; S = sq(1)
P = mul(w(0), v(0), S)
E = scal(H, add(sc(1), e(0)))  # idempotent of the code {0, {e}}, primitive in Cl(1,1)
rows = []
for j in range(0, 5):
    lam = F(2) ** j
    img = boost_gen(lam, S, 1)
    ok_rel = eq(mul(img[0], img[0], S), sc(1)) and eq(mul(img[1], img[1], S), sc(-1)) and \
        add(mul(img[0], img[1], S), mul(img[1], img[0], S)) == {}
    vb = apply(img, v(0), S); wb = apply(img, w(0), S)
    check(f"j={j}: boost is an automorphism and rescales v -> 2^j v, w -> 2^-j w", ok_rel and eq(vb, scal(lam, v(0))) and eq(wb, scal(1 / lam, w(0))))
    check(f"j={j}: boost fixes the vacuum projector", eq(apply(img, P, S), P))
    Eb = apply(img, E, S)
    check(f"j={j}: boosted E idempotent, scalar part 1/2", eq(mul(Eb, Eb, S), Eb) and s0(Eb) == H)
    rows.append((j, v2(Eb), N(Eb)))
print("boost family E_j = boost_j((1+e)/2): (j, v2, N):")
for r in rows: print("  ", r, " 2^-v2 * N =", F(2) ** (-r[1]) * r[2], " N*4^j =", r[2] * 4 ** r[0])

# 3. change of Witt basis in Cl(2,2) by the unipotent U = 1 + t w0 w1 (U^-1 = 1 - t w0 w1)
k = 2; S = sq(2)
P = prod([mul(w(a), v(a), S) for a in range(k)], S)
n01 = mul(w(0), w(1), S)
check("w0 w1 squares to zero", mul(n01, n01, S) == {})
for t in (F(1), F(3), F(1, 2), F(1, 4), F(3, 8), F(1, 3)):
    U = add(sc(1), scal(t, n01)); Ui = sub(sc(1), scal(t, n01))
    Pp = mul(mul(U, P, S), Ui, S)
    vs = [mul(mul(U, v(a), S), Ui, S) for a in range(k)]
    ws = [mul(mul(U, w(a), S), Ui, S) for a in range(k)]
    car = all(mul(x, x, S) == {} for x in vs + ws) and all(
        eq(add(mul(vs[a], ws[b], S), mul(ws[b], vs[a], S)), sc(1 if a == b else 0)) for a in range(k) for b in range(k))
    vecs = all(all(len(bl) == 1 for bl in x) for x in vs + ws)
    check(f"t={t}: new pair is a Witt basis of vectors, Pp idempotent, its vacuum, scalar part 1/4",
          car and vecs and eq(mul(Pp, Pp, S), Pp) and all(mul(x, Pp, S) == {} for x in ws) and s0(Pp) == F(1, 4))
    print(f"   t={t}: v2(Pp) = {v2(Pp)}, N(Pp) = {N(Pp)}, terms = {len(Pp)}")

# 4. orthogonal change with odd denominators (Pythagorean rotation of e0, e1, both square +1)
for (a, b, cc) in ((3, 4, 5), (5, 12, 13)):
    cs, sn = F(a, cc), F(b, cc)
    img = {i: gen(i) for i in range(4)}
    img[0] = add(scal(cs, e(0)), scal(sn, e(1))); img[2] = add(scal(-sn, e(0)), scal(cs, e(1)))
    Pr = apply(img, P, S)
    check(f"rotation {a}/{cc}: image idempotent, v2 = -2, N = 1/4 unchanged", eq(mul(Pr, Pr, S), Pr) and v2(Pr) == -2 and N(Pr) == F(1, 4))

print("FAILURES:", GA.FAILURES)
