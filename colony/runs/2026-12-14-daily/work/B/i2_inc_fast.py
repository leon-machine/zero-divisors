import sys, time
from fractions import Fraction as F
from itertools import product

def norm(v):
    for x in v:
        if x:
            return (v, 1) if x > 0 else (tuple(-y for y in v), -1)
    return None, 0

def run(pts):
    ptset = set(pts)
    pairs = [(a, b) for a in pts for b in pts if sum(x * y for x, y in zip(a, b)) == 0]
    index = {p: i for i, p in enumerate(pairs)}
    def term(a, b):
        na, sa = norm(a); nb, sb = norm(b)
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
                    for swap in (0, 1):
                        row = {}
                        for (p, q), coef in (((a, b3), 1), ((a, b1), -1), ((a, b2), -s)):
                            idx, sg = term(q, p) if swap else term(p, q)
                            row[idx] = row.get(idx, 0) + sg * coef
                        rows.add(tuple(sorted((k, v) for k, v in row.items() if v)))
    pivots = {}
    rank = 0
    for r in sorted(rows):
        v = {k: F(c) for k, c in r}
        while v:
            c = min(v)
            if c in pivots:
                pr = pivots[c]
                fac = v[c] / pr[c]
                for k, x in pr.items():
                    nv = v.get(k, 0) - fac * x
                    if nv == 0:
                        v.pop(k, None)
                    else:
                        v[k] = nv
            else:
                pivots[c] = v
                rank += 1
                break
    return len(pts), len(pairs), len(rows), rank, len(pairs) - rank

t = time.time()
pts = [v for v in product((-1, 0, 1), repeat=4) if norm(v)[1] == 1]
print(run(pts), time.time() - t)
t = time.time()
pts2 = [v for v in pts if sum(1 for x in v if x) <= 3]
print(run(pts2), time.time() - t)
pts3 = [v for v in pts if sum(1 for x in v if x) <= 2]
print(run(pts3), time.time() - t)
