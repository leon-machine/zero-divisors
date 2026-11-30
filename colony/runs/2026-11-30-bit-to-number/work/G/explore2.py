"""Killing form and root system of the 78-dimensional algebra (exact)."""
import sys
sys.argv = ["x"]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open("explore1.py").read().split("import random")[0])
from fractions import Fraction as F
# ad matrices in the basis: 46 f, 16 V, 16 V*
B = [basis(i) for i in range(dimg)]
ad = []
for i in range(dimg):
    cols = [flat(bracket(B[i], B[j])) for j in range(dimg)]
    ad.append(cols)   # ad[i][j] = coordinates of [b_i, b_j]
def kill(i, j):
    # tr(ad_i ad_j) = sum_k (ad_i ad_j)_{kk} ; (ad_j b_k) = ad[j][k]; ad_i of that
    tot = F(0)
    for k in range(dimg):
        v = ad[j][k]
        # coefficient k of ad_i v = sum_m v[m] ad[i][m][k]
        tot += sum(v[m] * ad[i][m][k] for m in range(dimg) if v[m])
    return tot
# so(10) block vs trace form
import itertools
print("B(M0,M1)/tr:", kill(1, 5), trprod(SO[1], SO[5]), "| B(M_1,M_5) with M_5 = E_10:", )
pairs = [(i, j) for i in range(45) for j in range(45) if trprod(SO[i], SO[j]) != 0][:6]
print([(kill(i, j) / trprod(SO[i], SO[j])) for i, j in pairs])
print("B(1,1) =", kill(45, 45), " B(1, so) all zero:", all(kill(45, j) == 0 for j in range(45)))
print("B(e_x, e_t*) for x=t:", kill(46, 62), kill(47, 63), " x!=t:", kill(46, 63), " B(V,V):", kill(46, 47), " B(f,V):", kill(3, 46))
# Cartan: h_a = n_a - 1/2 (indices of FB: a*5+a), and 1 (index 45)
H = [a * 5 + a for a in range(5)] + [45]
# roots: for each basis vector of g that is a weight vector: so(10) root vectors E_ab (a!=b), cc, aa; V, V*
roots = []
for j in range(dimg):
    if j in H: continue
    w = []
    ok = True
    for h in H:
        v = ad[h][j]
        nz = [m for m in range(dimg) if v[m]]
        if nz and nz != [j]: ok = False
        w.append(v[j] if nz else F(0))
    assert ok
    roots.append(tuple(w))
print("number of roots:", len(roots), "distinct:", len(set(roots)))
# inner product on h*: inverse of Killing form on h
G = [[kill(a, b) for b in H] for a in H]
Gi = inv(G)
def ipr(a, b): return sum(a[i] * Gi[i][j] * b[j] for i in range(6) for j in range(6))
norms = {ipr(r, r) for r in roots}
print("Killing Gram on h:", G[0][:2], G[5][5], " root norms:", norms)
# positive system by a generic functional
gen = [F(1), F(1, 3), F(1, 9), F(1, 27), F(1, 81), F(1, 5)]   # generic values on coordinates
def val(r): return sum(a * b for a, b in zip(r, gen))
assert all(val(r) != 0 for r in roots)
pos = [r for r in set(roots) if val(r) > 0]
possum = {tuple(a + b for a, b in zip(r, s)) for r in pos for s in pos}
simple = [r for r in pos if r not in possum]
print("positive:", len(pos), "simple:", len(simple))
nrm = ipr(simple[0], simple[0])
cart = [[2 * ipr(a, b) / ipr(b, b) for b in simple] for a in simple]
for row in cart: print([str(x) for x in row])
deg = [sum(1 for j in range(len(simple)) if j != i and cart[i][j] != 0) for i in range(len(simple))]
print("degrees:", sorted(deg))
def det(M):
    M = [list(r) for r in M]; d = F(1); k = len(M)
    for c in range(k):
        p = next((r for r in range(c, k) if M[r][c] != 0), None)
        if p is None: return F(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, k):
            f = M[r][c] / M[c][c]
            M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return d
print("det Cartan:", det(cart))
# arms from the trivalent node
tri = deg.index(3)
adj = {i: [j for j in range(6) if j != i and cart[i][j] != 0] for i in range(6)}
arms = []
for st in adj[tri]:
    L, prev, cur = 1, tri, st
    while True:
        nx = [j for j in adj[cur] if j != prev]
        if not nx: break
        prev, cur = cur, nx[0]; L += 1
    arms.append(L)
print("arms:", sorted(arms), " which simple roots have nonzero charge:", [str(s[5]) for s in simple])
