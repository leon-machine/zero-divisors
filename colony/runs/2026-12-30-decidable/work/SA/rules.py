"""Scratch: classification of threshold rules with the sign rule's frequencies (exact)."""
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import comb, factorial  # scratch only

def ceil_frac(x):
    return -((-x.numerator) // x.denominator)

def y(s):
    return sum(F(b, 2 ** (k + 1)) for k, b in enumerate(s))

PS = [F(9, 25), F(16, 25), F(25, 169), F(64, 289)]

def is_affine(Fmap, n):
    for s in product((0, 1), repeat=n):
        for i, j in combinations(range(n), 2):
            if s[i] or s[j]:
                continue
            si = tuple(1 if k == i else b for k, b in enumerate(s))
            sj = tuple(1 if k == j else b for k, b in enumerate(s))
            sij = tuple(1 if k in (i, j) else b for k, b in enumerate(s))
            if Fmap[sij] - Fmap[si] - Fmap[sj] + Fmap[s] != 0:
                return False
    return True

for n in (1, 2, 3):
    strings = list(product((0, 1), repeat=n))
    vals = [F(m, 2 ** n) for m in range(2 ** n)]
    tot = aff = 0
    affs = []
    for perm in permutations(vals):
        Fmap = dict(zip(strings, perm))
        tot += 1
        if is_affine(Fmap, n):
            aff += 1
            zero = tuple([0] * n)
            coeffs = tuple(Fmap[tuple(1 if k == i else 0 for k in range(n))] - Fmap[zero] for i in range(n))
            affs.append((Fmap[zero], coeffs))
    print(n, tot, aff, 2 ** n * factorial(n))
    ok = all(sorted(abs(c) for c in cs) == [F(1, 2 ** k) for k in range(n, 0, -1)] and
             c0 == sum(-c for c in cs if c < 0) for c0, cs in affs)
    print("  affine ones are signed permutations of 2^-k with c0 = sum of |negative|:", ok)

# Gray code second rule, n = 4
n = 4
strings = list(product((0, 1), repeat=n))
def gray_rank(s):
    # s is the Gray code of m (s_1 most significant); return m
    m = 0; acc = 0
    for b in s:
        acc ^= b
        m = 2 * m + acc
    return m
G = {s: F(gray_rank(s), 2 ** n) for s in strings}
print("gray affine?", is_affine(G, n), sorted(G.values()) == [F(m, 16) for m in range(16)])
for p in PS:
    A = {s for s in strings if y(s) < p}
    B = {s for s in strings if G[s] < p}
    print(p, F(len(A), 16), F(len(B), 16), "differ on", len(A ^ B))
# complement rule, flip top rung, swap order
for p in PS:
    A = {s for s in strings if y(s) < p}
    top = {s for s in strings if y((1 - s[0],) + s[1:]) < p}
    comp = {s for s in strings if y(tuple(1 - b for b in s)) < p}
    rev = {s for s in strings if y(s[::-1]) < p}
    print(p, "topflip", len(A ^ top), "complement", len(A ^ comp), "reversed order", len(A ^ rev), len(top), len(comp), len(rev))
# n = 2 swap
for p in PS:
    st = list(product((0, 1), repeat=2))
    A = {s for s in st if y(s) < p}; B = {s for s in st if y(s[::-1]) < p}
    print("n=2", p, len(A ^ B), len(A), len(B))
# permutation-invariant rules: sizes
for n in (3, 4, 5, 6, 8):
    bins = [comb(n, j) for j in range(n + 1)]
    sizes = set()
    for r in range(n + 2):
        for J in combinations(range(n + 1), r):
            sizes.add(sum(bins[j] for j in J))
    missing = [m for m in range(2 ** n + 1) if m not in sizes]
    print(n, "missing sizes:", missing[:12], "count", len(missing), "max binomial weight", F(max(bins), 2 ** n))
# counting rule (nested): first iff |s| < c(p), c the least c with P(|s| < c) >= p ... choose the nearest
for n in (4, 8, 16):
    bins = [comb(n, j) for j in range(n + 1)]
    cum = [F(sum(bins[:c]), 2 ** n) for c in range(n + 2)]
    for p in PS:
        best = min(range(n + 2), key=lambda c: abs(cum[c] - p))
        print(n, p, "counting rule freq", cum[best], "err", abs(cum[best] - p), "sign rule", F(ceil_frac(p * 2 ** n), 2 ** n))
