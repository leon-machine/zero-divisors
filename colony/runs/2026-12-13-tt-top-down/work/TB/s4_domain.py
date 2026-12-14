"""Item 3: the first-order free wave against the attachment's domain. Exact."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "lib")
import GA
from GA import add, gen, mul, scal, sub
S = GA.sig(1, 3)
E = [gen(i) for i in range(4)]
def vec(c):
    out = {}
    for i, x in enumerate(c):
        if x: out[(i,)] = F(x)
    return out
def wedge(a, b): return scal(F(1, 2), sub(mul(a, b, S), mul(b, a, S)))
def dot(a, b): return GA.dot(a, b, S)
def g1(x): return {b: c for b, c in x.items() if len(b) == 1}
def vdotB(a, B): return g1(scal(F(1, 2), sub(mul(a, B, S), mul(B, a, S))))
def nplus(m1, m2, a): return sub(scal(dot(a, m1), m1), scal(dot(a, m2), m2))
def ncross(m1, m2, a): return add(scal(dot(a, m1), m2), scal(dot(a, m2), m1))
def riem(n, m1, m2, k, B): return scal(F(-1, 2), wedge(k, n(m1, m2, GA.neg(vdotB(k, B)))))
BIV = [mul(E[i], E[j], S) for i in range(4) for j in range(i + 1, 4)]
EVEN = [{(): F(1)}] + BIV + [mul(mul(E[0], E[1], S), mul(E[2], E[3], S), S)]
ALL = GA.all_blades(4)
def coords(x): return [x.get(b, F(0)) for b in ALL]
for kc, m1c, m2c in [((1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)), ((5, 3, 0, 4), (0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))]:
    k, m1, m2 = vec(kc), vec(m1c), vec(m2c)
    vals = [riem(n, m1, m2, k, B) for n in (nplus, ncross) for B in BIV]
    # Ricci of the wave: sum_b e^b . R(e_b ^ a) = 0
    ric_zero = True
    eta = [1, -1, -1, -1]
    for a in range(4):
        img = {}
        for b in range(4):
            img = add(img, vdotB(scal(F(eta[b]), E[b]), riem(nplus, m1, m2, k, wedge(E[b], E[a]))))
        ric_zero &= GA.is_zero(img)
    span = GA.mat_rank([coords(v) for v in vals])
    # annihilated even spinors: psi with v psi = 0 for every value v
    rows = []
    for v in vals:
        cols = [coords(mul(v, psi, S)) for psi in EVEN]
        for r in range(len(ALL)):
            rows.append([cols[c][r] for c in range(8)])
    rk = GA.mat_rank(rows)
    rows_k = []
    cols = [coords(mul(k, psi, S)) for psi in EVEN]
    for r in range(len(ALL)): rows_k.append([cols[c][r] for c in range(8)])
    rkk = GA.mat_rank(rows_k)
    both = GA.mat_rank(rows + rows_k)
    print("k =", kc, " Ricci of the free wave zero:", ric_zero, " span of the Weyl values:", span,
          " even spinors annihilated by all values: 8 -", rk, "=", 8 - rk, " by k: 8 -", rkk, "=", 8 - rkk,
          " same space:", both == rk == rkk)
