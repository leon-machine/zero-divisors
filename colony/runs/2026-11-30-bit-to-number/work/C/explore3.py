"""GA-level exploration: atoms of maximal codes, corners, matrix units over Z[1/2], Hamming code."""
import sys, time
sys.path.insert(0, "/home/claude/zero-divisors/lib")
from fractions import Fraction as F
import GA

def pc(x): return bin(x).count("1")
def blade(mask, n): return {tuple(i for i in range(n) if mask >> i & 1): F(1)}
def mask_of(b): return sum(1 << i for i in b)

def forms(p, q):
    n = p + q
    neg = sum(1 << i for i in range(p, n))
    qf = lambda s: (pc(s) * (pc(s) - 1) // 2 + pc(s & neg)) % 2
    bf = lambda s, t: (pc(s) * pc(t) + pc(s & t)) % 2
    return n, qf, bf

def greedy_max_code(n, qf, bf, order=None):
    basis, C = [], [0]
    for s in (order or range(1, 2 ** n)):
        if s in C or qf(s): continue
        if all(bf(s, c) == 0 for c in C):
            basis.append(s); C = C + [c ^ s for c in C]
    return basis, C

def atoms(basis, n, S):
    m = len(basis)
    out = {}
    for chi in range(2 ** m):
        P = GA.sc(1)
        for i, s in enumerate(basis):
            sign = -1 if chi >> i & 1 else 1
            P = GA.mul(P, GA.scal(F(1, 2), GA.add(GA.sc(1), GA.scal(sign, blade(s, n)))), S)
        out[chi] = P
    return out

def predicted(p, q):
    n = p + q; r = (p - q) % 8
    if r in (0, 2): return n // 2, 0, 1
    if r in (4, 6): return n // 2 - 1, 2, 1
    if r == 1: return (n + 1) // 2, 0, 2
    if r == 5: return (n - 1) // 2, 2, 2
    return (n - 1) // 2, 1, 1

def det_frac(M):
    M = [row[:] for row in M]; n = len(M); d = F(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None: return F(0)
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d *= M[c][c]
        inv = 1 / M[c][c]
        for r in range(c + 1, n):
            if M[r][c] != 0:
                f = M[r][c] * inv
                for k in range(c, n): M[r][k] -= f * M[c][k]
    return d

def is_pow2(x):
    x = abs(x)
    if x == 0: return False
    a, b = x.numerator, x.denominator
    return a & (a - 1) == 0 and b & (b - 1) == 0

t0 = time.time()
for n in range(1, 6):
    for p in range(n, -1, -1):
        q = n - p
        _, qf, bf = forms(p, q)
        S = GA.sig(p, q)
        basis, C = greedy_max_code(n, qf, bf)
        m, d, blocks = predicted(p, q)
        assert len(basis) == m
        A = atoms(basis, n, S)
        P0 = A[0]
        # coefficients +-2^-m on the blades of C
        assert set(mask_of(b) for b in P0) == set(C) and all(abs(c) == F(1, 2 ** m) for c in P0.values())
        for x in A:
            assert GA.eq(GA.mul(A[x], A[x], S), A[x])
            for y in A:
                if x != y: assert GA.is_zero(GA.mul(A[x], A[y], S))
        assert GA.eq(GA.add(*A.values()), GA.sc(1))
        perp = [t for t in range(2 ** n) if all(bf(t, c) == 0 for c in C)]
        # corner
        for t in range(2 ** n):
            z = GA.mul(GA.mul(P0, blade(t, n), S), P0, S)
            if t in perp: assert GA.eq(z, GA.mul(blade(t, n), P0, S))
            else: assert GA.is_zero(z)
        # coset reps of perp/C
        reps, seen = [], set()
        for t in perp:
            if t not in seen:
                reps.append(t); seen |= {t ^ c for c in C}
        assert len(reps) == 2 ** d
        # corner algebra = Cl(0,d): generators
        gensT = []
        span = {0}
        for t in reps:
            if t not in span:
                gensT.append(t); span |= {x ^ t for x in span}
        # span here is in terms of reps xor; reduce mod C
        assert len(gensT) >= d
        us = [GA.mul(blade(t, n), P0, S) for t in reps if t != reps[0]]
        for u in us:
            assert GA.eq(GA.mul(u, u, S), GA.neg(P0))
        if d == 2:
            assert GA.is_zero(GA.add(GA.mul(us[0], us[1], S), GA.mul(us[1], us[0], S)))
        # orbits of characters under blades
        def char_of_blade(t): return sum(((bf(t, s)) << i) for i, s in enumerate(basis))
        orbit = sorted({char_of_blade(t) for t in range(2 ** n)})
        assert len(orbit) == 2 ** m // blocks
        g = {}
        for t in range(2 ** n):
            g.setdefault(char_of_blade(t), t)
        # matrix units basis: g_s c g_s'^{-1}; with second block from atom with chi = the missing character
        blocks_reps = [0] if blocks == 1 else [0, min(set(range(2 ** m)) - set(orbit))]
        vecs = []
        allb = [mask_of(b) for b in GA.all_blades(n)]
        elems = []
        for blk, chi0 in enumerate(blocks_reps):
            Pb = A[chi0]
            for s in orbit:
                gs = blade(g[s], n)
                for s2 in orbit:
                    gs2 = blade(g[s2], n)
                    gs2inv = GA.scal(1 / GA.mul(gs2, gs2, S)[()], gs2)
                    for t in reps:
                        el = GA.mul(GA.mul(GA.mul(gs, blade(t, n), S), Pb, S), gs2inv, S)
                        elems.append(((blk, s, s2, t), el))
                        vecs.append([el.get(tuple(i for i in range(n) if mk >> i & 1), F(0)) for mk in allb])
        assert len(vecs) == 2 ** n, (p, q, len(vecs))
        dt = det_frac(vecs)
        assert dt != 0 and is_pow2(dt), (p, q, dt)
        # multiplicativity on matrix units (n <= 4)
        if n <= 4:
            idx = {k: e for k, e in elems}
            for (b1, s, s2, t), e1 in elems:
                for (b2, r, r2, t2), e2 in elems:
                    prod = GA.mul(e1, e2, S)
                    if b1 != b2 or s2 != r:
                        assert GA.is_zero(prod), (p, q)
        print(f"({p},{q}) ok: m={m} d={d} blocks={blocks} det={dt}")
print("time", time.time() - t0)
