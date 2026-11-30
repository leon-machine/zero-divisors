"""Dyadic atoms in dims 2,4 (box search up to 9), dim 8 growth, group O_4(Z[1/2]), observables, projectors."""
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd
from functools import reduce
def dy(q): d = F(q).denominator; return d & (d-1) == 0
def prim(r):
    g = reduce(gcd, [abs(c) for c in r]); s = next(c for c in r if c)
    return tuple(c//(g if s > 0 else -g) for c in r)
def atom_dyadic(r):
    n = sum(c*c for c in r); return all(dy(F(a*b, n)) for a in r for b in r)
for dim, box in ((2, 30), (3, 12), (4, 9)):
    rays = {prim(r) for r in product(range(-box, box+1), repeat=dim) if any(r)}
    d = sorted(r for r in rays if atom_dyadic(r))
    print("dim", dim, "box", box, "dyadic rays:", len(d), sorted({sum(c*c for c in r) for r in d}))
# dim 8: count primitive dyadic rays with entries |c|<=3 by norm (shows growth beyond 4)
cnt = {}
for r in product(range(-3, 4), repeat=8):
    if any(r) and prim(r) == r:
        n = sum(c*c for c in r)
        if n & (n-1) == 0: cnt[n] = cnt.get(n, 0)+1
print("dim 8, entries<=3, primitive rays by power-of-two norm:", dict(sorted(cnt.items())))
# group: all 4x4 orthogonal matrices over Z[1/2], search columns among ALL dyadic unit vectors with denominator up to 8
units = set()
for den in (1, 2, 4, 8):
    for a in product(range(-den, den+1), repeat=4):
        if sum(c*c for c in a) == den*den:
            units.add(tuple(F(c, den) for c in a))
units = sorted(units); print("dyadic unit vectors in Q^4 with denominator <= 8:", len(units))
def dot(a, b): return sum(x*y for x, y in zip(a, b))
G = []
def ext(cols):
    if len(cols) == 4: G.append(tuple(tuple(cols[j][i] for j in range(4)) for i in range(4))); return
    for u in units:
        if all(dot(u, c) == 0 for c in cols): ext(cols+[u])
ext([])
print("|O_4(Z[1/2])| =", len(G))
obs = [g for g in G if all(g[i][j] == g[j][i] for i in range(4) for j in range(4))]
from collections import Counter
print("symmetric (observables):", len(obs), "by trace:", sorted(Counter(sum(g[i][i] for i in range(4)) for g in obs).items()))
# dyadic projectors = (1 - X)/2 for X observable
import pickle; pickle.dump((units, G, obs), open("group.pkl", "wb"))
