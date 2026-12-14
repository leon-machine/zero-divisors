"""Finite-family check of the incidence lemma: a function c(a,b) on incident pairs (a in Q^4, b in the dual,
b(a) = 0), additive in b on the annihilator of a and additive in a on the annihilator of b, odd in each
argument, restricted to points with coordinates in {-R..R}: the solution space should have dimension 15
(bilinear forms modulo the pairing) once the family is rich enough."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import product
import GA

R = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = range(-R, R + 1)


def norm(v):
    """sign-normalised representative and sign."""
    for x in v:
        if x:
            return (v, 1) if x > 0 else (tuple(-y for y in v), -1)
    return None, 0


pts = [v for v in product(rng, repeat=4) if norm(v)[1] == 1]
ptset = set(pts)
pairs = [(a, b) for a in pts for b in pts if sum(x * y for x, y in zip(a, b)) == 0]
index = {p: i for i, p in enumerate(pairs)}
print('points', len(pts), 'incident pairs', len(pairs))


def term(a, b):
    na, sa = norm(a)
    nb, sb = norm(b)
    return index[(na, nb)], sa * sb


rows = set()
for a in pts:
    bs = [b for b in pts if sum(x * y for x, y in zip(a, b)) == 0]
    for i, b1 in enumerate(bs):
        for b2 in bs[i + 1:]:
            for s in (1, -1):
                b3 = tuple(x + s * y for x, y in zip(b1, b2))
                n3, s3 = norm(b3)
                if n3 is None or n3 not in ptset:
                    continue
                # c(a,b3) - c(a,b1) - s c(a,b2) = 0
                row = {}
                for (idx, sg), coef in ((term(a, b3), 1), (term(a, b1), -1), (term(a, b2), -s)):
                    row[idx] = row.get(idx, 0) + sg * coef
                rows.add(tuple(sorted((k, v) for k, v in row.items() if v)))
                # the same with the roles of a and b exchanged
                row = {}
                for (idx, sg), coef in ((term(b3, a), 1), (term(b1, a), -1), (term(b2, a), -s)):
                    row[idx] = row.get(idx, 0) + sg * coef
                rows.add(tuple(sorted((k, v) for k, v in row.items() if v)))
print('relations', len(rows))
# rank by sparse elimination mod a large prime is not allowed as evidence; do exact elimination with Fractions
n = len(pairs)
M = []
for r in rows:
    v = [F(0)] * n
    for k, c in r:
        v[k] = F(c)
    M.append(v)
rank = GA.rank_of_vectors(M)
print('unknowns', n, 'rank', rank, 'solution space', n - rank)
