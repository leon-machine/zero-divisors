import sys
sys.path.insert(0, '/home/claude/phys-graph/lib')
from fractions import Fraction as F
from itertools import product
import GA

def P(*terms):
    out = {}
    for c, e in terms:
        out[e] = out.get(e, F(0)) + F(c)
    return {e: c for e, c in out.items() if c != 0}
def padd(*ps):
    out = {}
    for p in ps:
        for e, c in p.items():
            out[e] = out.get(e, F(0)) + c
    return {e: c for e, c in out.items() if c != 0}
def pscale(k, p):
    return {e: F(k) * c for e, c in p.items() if F(k) * c != 0}
def pmul(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            out[e] = out.get(e, F(0)) + c1 * c2
    return {e: c for e, c in out.items() if c != 0}
def pd(p, i):
    out = {}
    for e, c in p.items():
        if e[i]:
            ee = list(e); ee[i] -= 1
            out[tuple(ee)] = out.get(tuple(ee), F(0)) + c * e[i]
    return {e: c for e, c in out.items() if c != 0}
X = [P((1, (1, 0, 0))), P((1, (0, 1, 0))), P((1, (0, 0, 1)))]
ONE = P((1, (0, 0, 0)))
R2 = padd(*[pmul(x, x) for x in X])
def lap(p):
    return padd(*[pd(pd(p, i), i) for i in range(3)])
def euler(p):
    return padd(*[pmul(X[i], pd(p, i)) for i in range(3)])
def mons(m):
    return [(a, b, m - a - b) for a in range(m + 1) for b in range(m + 1 - a)]
def fischer(p, q):
    # p(grad) q for homogeneous of equal degree: sum alpha! p_a q_a
    s = F(0)
    for e, c in p.items():
        if e in q:
            f = 1
            for k in e:
                for t in range(2, k + 1): f *= t
            s += c * q[e] * f
    return s
def fact(n):
    r = 1
    for t in range(2, n + 1): r *= t
    return r
def dfact(n):
    r = 1
    while n > 1: r *= n; n -= 2
    return r
def mean_moment(e):
    if any(k % 2 for k in e): return F(0)
    return F(dfact(e[0] - 1) * dfact(e[1] - 1) * dfact(e[2] - 1), dfact(sum(e) + 1))
def homog(p, d):
    return {e: c for e, c in p.items() if sum(e) == d}
def mean_pizzetti(p):
    s = F(0)
    for d in set(sum(e) for e in p):
        if d % 2: continue
        q = homog(p, d)
        for _ in range(d // 2): q = lap(q)
        s += q.get((0, 0, 0), F(0)) / fact(d + 1)
    return s
def mean(p):
    return sum((c * mean_moment(e) for e, c in p.items()), F(0))

# Pizzetti vs moments
ok = all(mean_moment(e) == mean_pizzetti({e: F(1)}) for d in range(0, 11) for e in mons(d))
print("pizzetti", ok)
# Fischer split, harmonic bases
def lapmat(m):
    rows = mons(m - 2) if m >= 2 else []
    cols = mons(m)
    M = [[lap({c: F(1)}).get(r, F(0)) for c in cols] for r in rows]
    return M, cols
H = {}
for m in range(0, 8):
    if m < 2:
        H[m] = [{e: F(1)} for e in mons(m)]
    else:
        M, cols = lapmat(m)
        ker = GA.field_kernel(M)
        H[m] = [{cols[i]: v[i] for i in range(len(cols)) if v[i] != 0} for v in ker]
    print(m, len(H[m]), 2 * m + 1, (GA.mat_rank(lapmat(m)[0]) if m >= 2 else None))
