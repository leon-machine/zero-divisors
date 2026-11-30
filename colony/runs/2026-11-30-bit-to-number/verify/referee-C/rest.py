"""Referee C, script 3: primitivity and the order hypothesis, scalar parts, even codes, Hamming, Lounesto."""
from fractions import Fraction as F
from itertools import product
import random
from cl import sig, add, scal
from codes import forms, all_singular_codes, perp, is_max, dimof, table, span
from corners import basis_of, idems, eq

def popc(x): return bin(x).count("1")

# --- (iv) order hypothesis: idempotents of Cl(0,1), Cl(0,2) over Z/p by brute force
def idem_count_mod(d, pmod):
    alg = sig(0, d); N = 1 << d; cnt = 0; ex = None
    for coeffs in product(range(pmod), repeat=N):
        x = {k: c for k, c in enumerate(coeffs) if c}
        if alg.mul(x, x, mod=pmod) == x:
            cnt += 1
            if x not in ({}, {0: 1}) and ex is None: ex = x
    return cnt - 2, ex
for d, pm in ((1, 5), (1, 3), (2, 3), (2, 5), (1, 13)):
    print("Cl(0,%d) over Z/%d: nontrivial idempotents" % (d, pm), idem_count_mod(d, pm))

# --- (iv) over Q: no nontrivial idempotent in Cl(0,1), Cl(0,2) with entries in eighths in [-2,2]
for d in (1, 2):
    alg = sig(0, d); grid = [F(k, 8) for k in range(-16, 17)]
    bad = [c for c in product(grid, repeat=1 << d)
           if (lambda x: alg.mul(x, x) == x)({k: v for k, v in enumerate(c) if v}) and any(c[1:])]
    print("Cl(0,%d) eighth-grid idempotents other than 0,1:" % d, len(bad))

# --- (iv) non-maximal codes: idempotent splits (every non-maximal code, n <= 5)
cnt = 0
for n in range(1, 6):
    for p in range(n + 1):
        q = n - p; alg = sig(p, q); qv, bm = forms(alg); V = list(range(1 << n))
        for L in all_singular_codes(V, qv, bm):
            for C in L:
                if is_max(C, V, qv, bm): continue
                T = next(t for t in perp(C, V, bm) if t not in C and qv[t] == 0)
                for P in idems(alg, basis_of(C)).values():
                    Fh = alg.mul({0: F(1, 2), T: F(1, 2)}, P)
                    assert eq(alg.mul(Fh, Fh), Fh) and Fh and not eq(Fh, P)
                    cnt += 1
print("non-maximal code idempotents split:", cnt)

# --- (vi) scalar parts: exhaustive half-grid in Cl(2,1) (m=2, two orbits) and Cl(0,3) (m=1), Cl(3,0) (m=1)
def scalar_parts(p, q, grid):
    alg = sig(p, q); N = 1 << (p + q); seen = {}
    for c in product(grid, repeat=N):
        x = {k: v for k, v in enumerate(c) if v}
        if alg.mul(x, x) == x:
            s = x.get(0, F(0)); seen[s] = seen.get(s, 0) + 1
    return seen
half = [F(k, 2) for k in range(-2, 3)]
for p, q in ((2, 1), (0, 3), (3, 0), (1, 2)):
    print("idempotent scalar parts on half grid", (p, q), "m=%d" % table(p, q)[1], scalar_parts(p, q, half))

# random conjugation in Cl(3,2) (m=3, two orbits) and Cl(1,3) (m=1,d=2), Cl(4,0)
random.seed(1)
for p, q in ((3, 2), (1, 3), (4, 0), (2, 3)):
    alg = sig(p, q); n = p + q; qv, bm = forms(alg); V = list(range(1 << n))
    C = sorted(all_singular_codes(V, qv, bm)[-1], key=sorted)[0]
    I = list(idems(alg, basis_of(C)).values()); m = table(p, q)[1]
    for trial in range(6):
        r = random.randint(0, len(I)); E = add(*random.sample(I, r)) if r else {}
        y, yi = {0: F(1)}, {0: F(1)}
        for _ in range(3):
            t = random.choice(V[1:]); a = F(random.randint(1, 5)); b = F(random.randint(1, 5), random.randint(1, 4))
            nrm = a * a - b * b * alg.sqsign(t)
            if nrm == 0: continue
            y = alg.mul(y, {0: a, t: b}); yi = alg.mul(scal(1 / nrm, {0: a, t: -b}), yi)
        assert alg.mul(y, yi) == {0: F(1)}
        E2 = alg.mul(alg.mul(y, E), yi)
        assert alg.mul(E2, E2) == E2 and E2.get(0, F(0)) == F(r, 2 ** m)
print("random conjugated sums of atoms: scalar part r/2^m confirmed")

# --- (vii) even codes: Gauss sum over even sets and maximal dimensions, all signatures n <= 8 exhaustive
half_sigs = []
for n in range(1, 9):
    for p in range(n + 1):
        q = n - p; alg = sig(p, q); qv, bm = forms(alg)
        E = [s for s in range(1 << n) if popc(s) % 2 == 0]
        GE = sum(1 - 2 * qv[s] for s in E)
        Gpq = table(p, q)[0]; Gqp = table(q, p)[0]
        assert 2 * GE == Gpq + Gqp
        L = all_singular_codes(E, qv, bm)
        assert all(is_max(C, E, qv, bm) for C in L[-1])
        r = (p - q) % 8
        want = {0: n // 2, 2: n // 2 - 1, 4: n // 2 - 1, 6: n // 2 - 1, 1: (n - 1) // 2, 7: (n - 1) // 2,
                3: (n - 3) // 2, 5: (n - 3) // 2}[r]
        allmax = [C for Lv in L for C in Lv if is_max(C, E, qv, bm)]
        assert all(dimof(C) == want for C in allmax), (p, q)
        if 2 * (len(L) - 1) == n: half_sigs.append((p, q))
print("half-dim even codes exist in:", half_sigs)
# n = 9, 10: exhaustive maximum dimension of even singular codes in definite signature
for n in (9, 10):
    for p, q in ((n, 0), (0, n)):
        alg = sig(p, q); qv, bm = forms(alg)
        E = [s for s in range(1 << n) if popc(s) % 2 == 0]
        L = all_singular_codes(E, qv, bm)
        print("definite", (p, q), "max even code dim", len(L) - 1, "half?", 2 * (len(L) - 1) == n)

# --- Hamming code in Cl(8,0), (0,8), (4,4)
Hm = span([0b00001111, 0b00110011, 0b01010101, 0b11111111])
print("Hamming weights", sorted(popc(s) for s in Hm))
for p, q in ((8, 0), (0, 8), (4, 4)):
    alg = sig(p, q); qv, bm = forms(alg)
    assert all(qv[s] == 0 for s in Hm)
alg = sig(8, 0); qv, bm = forms(alg)
I = idems(alg, basis_of(Hm)); z = 255
plus = sum(1 for P in I.values() if eq(alg.mul({z: F(1)}, P), P))
assert all(len(P) == 16 and all(abs(c) * 16 == 1 for c in P.values()) for P in I.values())
print("Hamming idempotents", len(I), "with e_z P = P:", plus)
E8 = [s for s in range(256) if popc(s) % 2 == 0]
allmax = all_singular_codes(list(range(256)), qv, bm)[-1]
evmax = [C for C in allmax if all(popc(s) % 2 == 0 for s in C)]
print("Cl(8,0) maximal codes", len(allmax), "even", len(evmax), "Hamming among them", Hm in evmax)

# --- Lounesto k = q - r_{q-p}
def rh(i):
    base = [0, 1, 2, 2, 3, 3, 3, 3]
    return base[i % 8] + 4 * (i // 8)
ok = all(q - rh(q - p) == table(p, q)[1] for p in range(17) for q in range(17) if p + q >= 1)
print("Lounesto k agrees with m for p,q <= 16:", ok)
