"""A1 (T4): 2-adic size of idempotents of Cl(k,k) over Z[1/2] under conjugation and Witt rescaling.
Exact (Fractions, GA.py)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
from fractions import Fraction as F
import GA

def v2(c):
    c = F(c); n, d = c.numerator, c.denominator; v = 0
    while n % 2 == 0: n //= 2; v += 1
    while d % 2 == 0: d //= 2; v -= 1
    return v
def minval(x): return min(v2(c) for c in x.values())
def norm2(x): return sum(c * c for c in x.values())

def setup(k):
    sq = GA.sig(k, k)  # e_0..e_{k-1} square +1, f_i = index k+i square -1
    e = [GA.gen(i) for i in range(k)]; f = [GA.gen(k + i) for i in range(k)]
    L = [GA.scal(F(1, 2), GA.add(e[i], f[i])) for i in range(k)]
    D = [GA.scal(F(1, 2), GA.sub(e[i], f[i])) for i in range(k)]
    return sq, e, f, L, D

def prod(xs, sq):
    out = GA.sc(1)
    for x in xs: out = GA.mul(out, x, sq)
    return out

def boost(x, k, sq, lam):
    """automorphism L_i -> lam_i L_i, D_i -> D_i / lam_i, i.e. e_i -> lam L + D/lam, f_i -> lam L - D/lam"""
    _, e, f, L, D = setup(k)
    img = {}
    for i in range(k):
        img[i] = GA.add(GA.scal(lam[i], L[i]), GA.scal(F(1) / lam[i], D[i]))
        img[k + i] = GA.sub(GA.scal(lam[i], L[i]), GA.scal(F(1) / lam[i], D[i]))
    out = {}
    for b, c in x.items():
        out = GA.add(out, GA.scal(c, prod([img[j] for j in b], sq)))
    return out

for k in (1, 2):
    sq, e, f, L, D = setup(k)
    # sanity: Witt pairs
    ok = all(GA.eq(GA.add(GA.mul(D[i], L[j], sq), GA.mul(L[j], D[i], sq)), GA.sc(1 if i == j else 0)) for i in range(k) for j in range(k))
    GA.check(f"k={k}: D_i L_j + L_j D_i = delta_ij", ok)
    vac = prod([GA.mul(D[i], L[i], sq) for i in range(k)], sq)
    GA.check(f"k={k}: vacuum projector idempotent", GA.eq(GA.mul(vac, vac, sq), vac))
    print(f"k={k} vacuum: coeffs {sorted(set(vac.values()))}, minval {minval(vac)}, scalar part {vac.get((),0)}, |.|^2 {norm2(vac)}")
    for lam in ([F(2)] * k, [F(4)] * k, [F(2), F(1, 8)][:k]):
        bv = boost(vac, k, sq, lam)
        GA.check(f"k={k} lam={lam}: boost fixes the vacuum projector", GA.eq(bv, vac))
    # non-vacuum code idempotent: prod 1/2(1+e_i)  (code spanned by {e_i}, blades of square +1)
    gens = [e[0]] if k == 1 else [e[0], GA.mul(e[1], f[0], sq)]  # commuting blades of square +1
    P = prod([GA.scal(F(1, 2), GA.add(GA.sc(1), g)) for g in gens], sq)
    GA.check(f"k={k}: code idempotent P idempotent", GA.eq(GA.mul(P, P, sq), P))
    for lam in ([F(2)] * k, [F(4)] * k):
        bP = boost(P, k, sq, lam)
        GA.check(f"k={k}: boosted P idempotent", GA.eq(GA.mul(bP, bP, sq), bP))
        print(f"k={k} P=prod(1+e)/2: minval {minval(P)} -> {minval(bP)} under lam={lam[0]};"
              f" |.|^2 {norm2(P)} -> {norm2(bP)}; scalar part {P.get((),0)} -> {bP.get((),0)}")
    # unipotent conjugation u = 1 + 2^-j L_0, u^-1 = 1 - 2^-j L_0
    for j in (1, 3, 5):
        u = GA.add(GA.sc(1), GA.scal(F(1, 2 ** j), L[0])); ui = GA.sub(GA.sc(1), GA.scal(F(1, 2 ** j), L[0]))
        GA.check(f"k={k} j={j}: u u^-1 = 1", GA.eq(GA.mul(u, ui, sq), GA.sc(1)))
        Pc = prod([u, P, ui], sq)
        GA.check(f"k={k} j={j}: conjugate idempotent", GA.eq(GA.mul(Pc, Pc, sq), Pc))
        print(f"k={k} j={j}: conj of P minval {minval(Pc)}, scalar part {Pc.get((),0)}, |.|^2 {norm2(Pc)}")
print("FAILURES", GA.FAILURES)
