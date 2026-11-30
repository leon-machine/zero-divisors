"""K-b: Lorentz-invariant, dilation-weight-zero elements of Cl(2,4); the reversion-odd part by Lorentz type."""
import sys
sys.path.insert(0, 'lib')
from fractions import Fraction as F
import GA
from GA import gen, mul, sub, add, scal

S = GA.sig(2, 4)        # generators 0,1 square +1; 2..5 square -1
# gamma_0 = g0, e_plus = g1, gamma_1..3 = g2,g3,g4, e_minus = g5
g0, ep, g1, g2, g3, em = [gen(i) for i in range(6)]
print("squares:", [mul(x, x, S) for x in (g0, ep, g1, g2, g3, em)])
lor = [mul(g0, g1, S), mul(g0, g2, S), mul(g0, g3, S), mul(g1, g2, S), mul(g1, g3, S), mul(g2, g3, S)]
E = mul(ep, em, S)
blades = GA.all_blades(6)
print(len(blades))
def bl(b):
    return {b: F(1)}
inv = []
for b in blades:
    x = bl(b)
    if all(GA.commutes(x, L, S) for L in lor) and GA.commutes(x, E, S):
        inv.append(b)
print("blades commuting with the six Lorentz bivectors and E:", inv)
def rev_sign(b):
    x = bl(b)
    r = GA.reverse(x)
    return 1 if GA.eq(r, x) else -1
print("reversion signs:", [(b, rev_sign(b)) for b in inv])
odd = [b for b in blades if rev_sign(b) == -1]
print("reversion-odd dimension:", len(odd), "by grade:", {g: sum(1 for b in odd if len(b) == g) for g in range(7)})
# classify reversion-odd blades: Lorentz-invariant? weight under E: [E, x] = 2 w x on n0/ninf combos; on blades use
# membership: count of {ep, em} indices in blade: 0 or 2 -> commutes with E (weight 0 block), 1 -> weight +-1 mix
def n_added(b):
    return sum(1 for i in b if i in (1, 5))
def lor_inv(b):
    return all(GA.commutes(bl(b), L, S) for L in lor)
tab = {}
for b in odd:
    key = (len(b), n_added(b), lor_inv(b))
    tab[key] = tab.get(key, 0) + 1
for k in sorted(tab):
    print(" grade %d, added-plane vectors %d, Lorentz invariant %s : %d" % (k[0], k[1], k[2], tab[k]))
print("reversion-odd, Lorentz-invariant, weight zero:", [b for b in odd if lor_inv(b) and GA.commutes(bl(b), E, S)])
# the vector module: Lorentz-invariant vectors and their weights
vec_inv = [b for b in blades if len(b) == 1 and lor_inv(b)]
print("Lorentz-invariant vectors:", vec_inv, " commuting with E:", [b for b in vec_inv if GA.commutes(bl(b), E, S)])
# is the kernel of ad spanned by blades? generic check: solve linear system on full 64-dim space
import itertools
idx = {b: i for i, b in enumerate(blades)}
rows = []
for L in lor + [E]:
    for b in blades:
        c = sub(mul(bl(b), L, S), mul(L, bl(b), S))
        row = [F(0)] * 64
        for bb, v in c.items():
            row[idx[bb]] = v
        rows.append((b, row))
# matrix A: columns = input blade, stacked outputs
A = [[F(0)] * 64 for _ in range(64 * 7)]
r = 0
for n, L in enumerate(lor + [E]):
    for b in blades:
        c = sub(mul(bl(b), L, S), mul(L, bl(b), S))
        for bb, v in c.items():
            A[n * 64 + idx[bb]][idx[b]] = v
print("dimension of the joint centraliser (64 - rank):", 64 - GA.mat_rank(A))
