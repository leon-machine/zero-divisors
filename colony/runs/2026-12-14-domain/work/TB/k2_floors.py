"""K2 on floors and mode algebras: the split space is a tube only when a central rotation exists. Exact."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations
import GA

def centre_dim(p, q):
    """dimension of the centre of k = so(p)+so(q) inside the bivectors of Cl(p,q), by exact linear algebra."""
    n = p + q
    SQ = tuple([1]*p + [-1]*q)
    Eg = [GA.gen(i) for i in range(n)]
    mul = lambda a, b: GA.mul(a, b, SQ)
    kb = [mul(Eg[i], Eg[j]) for i, j in combinations(range(n), 2) if SQ[i] == SQ[j]]
    idx = {tuple(sorted(list(b.keys())[0])): t for t, b in enumerate(kb)}
    # unknown c in span(kb): [c, k_j] = 0 for all j. Rows: coefficients.
    rows = []
    allb = [tuple(c) for c in combinations(range(n), 2)]
    pos = {b: t for t, b in enumerate(allb)}
    for kj in kb:
        cols = []
        for ki in kb:
            cm = GA.sub(mul(ki, kj), mul(kj, ki))
            col = [F(0)]*len(allb)
            for key, val in cm.items():
                if len(key) == 2: col[pos[tuple(key)]] = val
            cols.append(col)
        for r in range(len(allb)):
            rows.append([cols[c][r] for c in range(len(kb))])
    rk = GA.mat_rank(rows) if rows else 0
    return len(kb) - rk, len(kb), p*q

for (p, q) in [(1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (2, 4), (4, 2), (3, 3), (1, 5), (3, 5), (4, 4), (4, 6)]:
    c, dk, ds = centre_dim(p, q)
    print('Cl(%d,%d): dim k = %2d, centre of k = %d, split space dim pq = %2d' % (p, q, dk, c, ds))
