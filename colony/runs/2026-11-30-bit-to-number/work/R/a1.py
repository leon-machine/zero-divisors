from model import *
m2 = Modes(2)
# s convention check vs stored: s1 = v1 P0, s2 = v2 P0, s3 = v1 v2 P0
assert m2.s[1] == m2.prod(m2.v[0], m2.P0) and m2.s[2] == m2.prod(m2.v[1], m2.P0) and m2.s[3] == m2.prod(m2.v[0], m2.v[1], m2.P0)
mats = {}
for b in m2.blades:
    M = m2.mat(b)
    assert all(c.denominator == 1 for row in M for c in row)
    key = next(iter(b))
    mats[key] = M
    # transpose = dagger
    Md = m2.mat(m2.dagger(b))
    assert Md == [[M[j][i] for j in range(4)] for i in range(4)]
print("all 16 blades map to integer matrices; dagger = transpose")
# matrix units as blade combos: denominators
dens = set()
for i in range(4):
    for j in range(4):
        E = m2.prod(m2.s[i], m2.dagger(m2.s[j]))
        dens |= {c.denominator for c in E.values()}
print("denominators of matrix units in the blade basis:", sorted(dens))
# index of the blade lattice in M_4(Z): det of 16x16
rows = [[c for row in mats[next(iter(b))] for c in row] for b in m2.blades]
# determinant via fraction elimination
def det(m):
    m = [r[:] for r in m]; n = len(m); d = F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None: return F(0)
        if p != c: m[c], m[p] = m[p], m[c]; d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            m[r] = [a - f * b for a, b in zip(m[r], m[c])]
    return d
print("index of Cl_Z(2,2) in M_4(Z):", det(rows))
for name, x in [("e1", m2.e[0]), ("f1", m2.f[0]), ("e2", m2.e[1]), ("f2", m2.f[1]), ("p1", m2.p[0]), ("p2", m2.p[1])]:
    print(name, m2.mat(x))
A1, A2, B1, B2 = m2.e[0], m2.p[0], m2.prod(m2.e[1], m2.p[0]), m2.p[1]
C = m2.lin((1, m2.prod(A1, B1)), (1, m2.prod(A1, B2)), (1, m2.prod(A2, B1)), (-1, m2.prod(A2, B2)))
K = m2.prod(m2.e[0], m2.f[1])
print("C blades", C)
MC = m2.mat(C); MK = m2.mat(K)
print("C", MC); print("K", MK)
# 24 rays
def norm(r): return sum(c*c for c in r)
rays = set()
for r in product((-1, 0, 1), repeat=4):
    if norm(r) in (1, 2, 4):
        # normalise sign: first nonzero positive
        s = next(c for c in r if c)
        rays.add(tuple(c * s for c in r))
rays = sorted(rays)
print(len(rays))
def val(M, r): return F(sum(r[i]*M[i][j]*r[j] for i in range(4) for j in range(4)), norm(r))
vals = {r: val(MC, r) for r in rays}
from collections import Counter
print(Counter(vals.values()))
for r in rays: print(r, vals[r], val(MK, r))
