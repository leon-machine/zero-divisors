"""A4b: test of the walls attacker's uniform bound e(L^{boxtimes N}) <= d(e): paravectors a(u) = u0 + sum u_i f_i in
Cl(0, e-1) satisfy conj(a) a = Q_E(u) (Euclidean), so a(u^1)...a(u^N) f != 0 for nonzero u^i and a primitive idempotent f.
Exact, e = 3, 4, 5, N up to 4, rational vectors including ones with zero entries."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
from fractions import Fraction as F
from itertools import product
import GA

def conj(x):  # Clifford conjugation: reverse composed with grade involution
    return GA.reverse(GA.grade_inv(x))
for e in (3, 4, 5):
    n = e - 1; sq = GA.sig(0, n)
    def a(u): return GA.add(GA.sc(u[0]), *[GA.scal(u[i + 1], GA.gen(i)) for i in range(n)])
    vecs = [tuple(F(c) for c in v) for v in product((0, 1, -2, F(1, 3)), repeat=e) if any(v)][:40]
    ok = all(GA.eq(GA.mul(conj(a(u)), a(u), sq), GA.sc(sum(c * c for c in u))) for u in vecs)
    GA.check(f"e={e}: conj(a(u)) a(u) = sum u_i^2 on {len(vecs)} vectors", ok)
    # a primitive idempotent of Cl(0,n): product of commuting square-one blades 1/2(1 + B)
    blades = [b for b in GA.all_blades(n) if b and GA.blade_mul(b, b, sq)[0] == 1]
    chosen = []
    for b in blades:
        if all(GA.commutes(GA.gen_b, GA.gen_b, sq) if False else GA.commutes({b: F(1)}, {c: F(1)}, sq) for c in chosen):
            # skip if b is a product of chosen (keep independent): crude check by span closure
            chosen.append(b)
    f = GA.sc(1)
    picked = []
    for b in chosen:
        g = GA.mul(f, GA.scal(F(1, 2), GA.add(GA.sc(1), {b: F(1)})), sq)
        if not GA.is_zero(g) and GA.eq(GA.mul(g, g, sq), g):
            if g != f: f = g; picked.append(b)
    # dimension of left ideal Cl f
    cols = [GA.mul({b: F(1)}, f, sq) for b in GA.all_blades(n)]
    allb = GA.all_blades(n)
    d = GA.mat_rank([[c.get(b, F(0)) for b in allb] for c in cols])
    print(f"e={e}: idempotent from blades {picked}, scalar part {f.get((),0)}, left ideal dim {d}")
    ok = True
    for N in (2, 3, 4):
        for idx in range(0, len(vecs) - N, 7):
            us = vecs[idx: idx + N]
            x = f
            for u in reversed(us): x = GA.mul(a(u), x, sq)
            ok = ok and not GA.is_zero(x)
    GA.check(f"e={e}: a(u^1)...a(u^N) f nonzero for sampled nonzero u's, N = 2..4", ok)
print("FAILURES", GA.FAILURES)
