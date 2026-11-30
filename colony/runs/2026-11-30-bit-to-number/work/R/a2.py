# all dyadic observables on two modes (symmetric elements of O_4(Z[1/2])), all configurations, 24 atoms. integers scaled by 2.
from itertools import product
import time
units = []   # doubled coordinates
for i in range(4):
    for s in (2, -2):
        v = [0]*4; v[i] = s; units.append(tuple(v))
for v in product((1, -1), repeat=4): units.append(v)
assert len(units) == 24
def dot(a, b): return sum(x*y for x, y in zip(a, b))
# orthonormal frames -> matrices with columns (doubled)
G = []
def ext(cols):
    if len(cols) == 4:
        G.append(tuple(cols)); return
    for u in units:
        if all(dot(u, c) == 0 for c in cols):
            ext(cols + [u])
ext([])
print("order of O_4(Z[1/2]):", len(G))
# matrix M2[i][j] = cols[j][i] (doubled)
def tomat(cols): return tuple(tuple(cols[j][i] for j in range(4)) for i in range(4))
mats = [tomat(c) for c in G]
sym = [M for M in mats if all(M[i][j] == M[j][i] for i in range(4) for j in range(4))]
print("symmetric (observables):", len(sym))
from collections import Counter
print("traces/2:", Counter(sum(M[i][i] for i in range(4))//2 for M in sym))
def mm(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)) for i in range(4))  # scaled by 4
def apply(M, r): return tuple(sum(M[i][j]*r[j] for j in range(4)) for i in range(4))  # scaled by 2
rays = set()
for r in product((-1, 0, 1), repeat=4):
    n = dot(r, r)
    if n in (1, 2, 4):
        s = next(c for c in r if c); rays.add(tuple(c*s for c in r))
rays = sorted(rays)
idx = {M: i for i, M in enumerate(sym)}
n = len(sym)
comm = [[mm(sym[i], sym[j]) == mm(sym[j], sym[i]) for j in range(n)] for i in range(n)]
t = time.time()
best = 0; bestcfg = None; count = 0
hist = Counter()
for r in rays:
    nr = dot(r, r)
    img = [apply(M, r) for M in sym]   # 2*M r
    # E(a,b) = (A r).(B r)/|r|^2 = img_a.img_b/(4 nr)
    gram = [[dot(img[a], img[b]) for b in range(n)] for a in range(n)]
    for a1 in range(n):
        for a2 in range(n):
            cb = [b for b in range(n) if comm[a1][b] and comm[a2][b]]
            for b1 in cb:
                g11 = gram[a1][b1]; g21 = gram[a2][b1]
                for b2 in cb:
                    v = g11 + gram[a1][b2] + g21 - gram[a2][b2]
                    count += 1
                    if abs(v) * 1 > best * 4 * nr / 1 if False else False: pass
                    # value = v/(4 nr)
                    if v * bestden_cmp if False else False: pass
                    key = (v, 4*nr)
                    hist[key] += 1
print("configs*atoms:", count, "time", time.time()-t)
from fractions import Fraction as F
vals = Counter()
for (v, d), c in hist.items(): vals[F(v, d)] += c
for k in sorted(vals): print(k, vals[k])
