"""G3(a): is the number generator z a coweight outside the coroot lattice?  (roots of the 78-dim algebra from weights)"""
from fractions import Fraction as F
import itertools
# weights in coordinates (n_1 - 1/2, ..., n_5 - 1/2 ; z)
roots = []
for a in range(5):
    for b in range(5):
        if a != b:
            r = [F(0)] * 6; r[a] += 1; r[b] -= 1; roots.append(tuple(r))       # v_a w_b
        if a < b:
            r = [F(0)] * 6; r[a] += 1; r[b] += 1; roots.append(tuple(r)); roots.append(tuple(-x for x in r))
for S in itertools.product((0, 1), repeat=5):
    if sum(S) % 2 == 0:
        r = tuple([F(s) - F(1, 2) for s in S] + [F(1)]); roots.append(r); roots.append(tuple(-x for x in r))
assert len(set(roots)) == 72
G = [[sum(r[i] * r[j] for r in roots) for j in range(6)] for i in range(6)]
print("Killing on Cartan coordinates:", [[str(x) for x in row] for row in G])
gen = [F(1), F(1, 3), F(1, 9), F(1, 27), F(1, 81), F(1, 5)]
val = lambda r: sum(a * b for a, b in zip(r, gen))
pos = [r for r in roots if val(r) > 0]
sums = {tuple(a + b for a, b in zip(r, s)) for r in pos for s in pos}
simple = [r for r in pos if r not in sums]
# z = (0,0,0,0,0,1) as an element of the Cartan: alpha(z) = alpha[5]
az = [r[5] for r in simple]
print("alpha_i(z):", [str(x) for x in az])
# z = sum c_i coroot_i  <=>  alpha_j(z) = sum_i c_i alpha_j(coroot_i) = sum_i c_i A_{ji}  (A_{ji} = <alpha_j, coroot_i>)
def inv(Gm):
    k = len(Gm); A = [list(r) + [F(int(i == j)) for j in range(k)] for i, r in enumerate(Gm)]
    for c in range(k):
        p = next(r for r in range(c, k) if A[r][c] != 0); A[c], A[p] = A[p], A[c]
        pv = A[c][c]; A[c] = [x / pv for x in A[c]]
        for r in range(k):
            if r != c and A[r][c] != 0:
                f = A[r][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [r[k:] for r in A]
Gi = inv(G)
ip = lambda a, b: sum(a[i] * Gi[i][j] * b[j] for i in range(6) for j in range(6))
A = [[2 * ip(a, b) / ip(b, b) for b in simple] for a in simple]
Ai = inv(A)
c = [sum(Ai[i][j] * az[j] for j in range(6)) for i in range(6)]
print("z in coroot coordinates:", [str(x) for x in c])
print("all root charges integral:", all(r[5].denominator == 1 for r in roots))
