from model import *
from itertools import product, combinations
MC = [[-1,-1,1,-1],[-1,1,-1,-1],[1,-1,1,1],[-1,-1,1,-1]]
def norm(r): return sum(c*c for c in r)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
rays = set()
for r in product((-1, 0, 1), repeat=4):
    if norm(r) in (1, 2, 4):
        s = next(c for c in r if c); rays.add(tuple(c * s for c in r))
rays = sorted(rays)
frames = [f for f in combinations(rays, 4) if all(dot(f[i], f[j]) == 0 for i in range(4) for j in range(i))]
print("frames among the 24 rays:", len(frames))
rows = [[F(1) if r in f else F(0) for r in rays] for f in frames]
print("rank of frame incidence:", GA.mat_rank(rows))
# zero-sum frame functions: dimension 24 - rank(with differences)...  frame functions with equal sums: kernel of differences
diff = [[a - b for a, b in zip(rows[i], rows[0])] for i in range(1, len(rows))]
print("dim of functions with equal frame sums:", 24 - GA.mat_rank(diff))
from collections import Counter
print("frames per ray:", Counter(sum(r in f for f in frames) for r in rays))
# the eighteen
BASES = [
    [(0, 0, 0, 1), (0, 0, 1, 0), (1, 1, 0, 0), (1, -1, 0, 0)],
    [(0, 0, 0, 1), (0, 1, 0, 0), (1, 0, 1, 0), (1, 0, -1, 0)],
    [(1, -1, 1, -1), (1, -1, -1, 1), (1, 1, 0, 0), (0, 0, 1, 1)],
    [(1, -1, 1, -1), (1, 1, 1, 1), (1, 0, -1, 0), (0, 1, 0, -1)],
    [(0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 1), (1, 0, 0, -1)],
    [(1, -1, -1, 1), (1, 1, 1, 1), (1, 0, 0, -1), (0, 1, -1, 0)],
    [(1, 1, -1, 1), (1, 1, 1, -1), (1, -1, 0, 0), (0, 0, 1, 1)],
    [(1, 1, -1, 1), (-1, 1, 1, 1), (1, 0, 1, 0), (0, 1, 0, -1)],
    [(1, 1, 1, -1), (-1, 1, 1, 1), (1, 0, 0, 1), (0, 1, -1, 0)],
]
def canon(r):
    s = next(c for c in r if c); return tuple(c*s for c in r)
eight = sorted({canon(r) for b in BASES for r in b})
print("eighteen in the 24:", len(eight), all(r in rays for r in eight), "missing:", [r for r in rays if r not in eight])
# the functional of value 4
rho = [[F(0),F(-1,4),F(1,4),F(0)],[F(-1,4),F(1,2),F(-1,2),F(-1,4)],[F(1,4),F(-1,2),F(1,2),F(1,4)],[F(0),F(-1,4),F(1,4),F(0)]]
def q(M, r): return sum(r[i]*M[i][j]*r[j] for i in range(4) for j in range(4))
print("trace", sum(rho[i][i] for i in range(4)), "L(C) =", sum(rho[i][j]*MC[i][j] for i in range(4) for j in range(4)))
print("weights:", sorted(Counter(q(rho, r)/norm(r) for r in rays).items()))
# smallest rational rays where it is negative
neg = []
for r in product(range(-3, 4), repeat=4):
    if any(r) and canon(r) == r:
        from math import gcd
        g = 0
        for c in r: g = gcd(g, abs(c))
        if g == 1 and q(rho, r) < 0: neg.append((norm(r), r, q(rho, r)/norm(r)))
neg.sort()
print(neg[:8])
print("most negative in box:", min(neg, key=lambda t: t[2]))
# does it reproduce a PR box at the stored settings? correlators
m2 = Modes(2)
A1, A2, B1, B2 = m2.e[0], m2.p[0], m2.prod(m2.e[1], m2.p[0]), m2.p[1]
def L(x):
    M = m2.mat(x); return sum(rho[i][j]*M[i][j] for i in range(4) for j in range(4))
print("correlators:", [L(m2.prod(a, b)) for a in (A1, A2) for b in (B1, B2)], "marginals:", [L(x) for x in (A1, A2, B1, B2)])
rhoel = m2.unmat(rho)
print("rho as element:", rhoel)
# compare with stored lambda = <(1+C)x>_0 : element (1+C)/4
