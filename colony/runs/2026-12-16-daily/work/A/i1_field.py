"""I1 scratch: field side. Pol_3 dimension, generation 2 -> 3, slice data bound, constraint from (F)."""
import sys, os, importlib.util, time
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
from fractions import Fraction as F
from itertools import combinations_with_replacement
p = os.path.join(LAB, "store/claims/synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point/check.py")
spec = importlib.util.spec_from_file_location("d2", p); d2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d2)
t0 = time.time()
for n in range(0, 4):
    print("dim_R Pol_%d =" % n, len(d2.solutions(2, n)), "expect", 2 * (n + 1) * (n + 5), "t", round(time.time() - t0, 1))
# generation 2 -> 3
exps = d2.monomials(3)
rows = []
for pp in d2.solutions(2, 2):
    for a in d2.FRAME:
        rows.append(d2.flat(d2.K(a, pp), exps))
print("rank K(Pol_2) =", GA.rank_of_vectors(rows), "t", round(time.time() - t0, 1))
# slice data: symmetric trace-free real 3x3 polynomial matrices of degree n in x1..x3, divergence map rank
def mon3(n):
    out = []
    for combo in combinations_with_replacement(range(3), n):
        e = [0, 0, 0]
        for i in combo: e[i] += 1
        out.append(tuple(e))
    return out
MATS = []
for (i, j) in ((0, 1), (0, 2), (1, 2)):
    m = [[0] * 3 for _ in range(3)]; m[i][j] = m[j][i] = 1; MATS.append(m)
MATS.append([[1, 0, 0], [0, -1, 0], [0, 0, 0]]); MATS.append([[0, 0, 0], [0, 1, 0], [0, 0, -1]])
for n in range(0, 7):
    src = [(e, m) for e in mon3(n) for m in MATS]
    tgt = mon3(n - 1) if n else []
    tix = {e: r for r, e in enumerate(tgt)}
    cols = []
    for (e, m) in src:
        col = [F(0)] * (3 * max(len(tgt), 1))
        for k in range(3):
            for j in range(3):
                if m[j][k] and e[j]:
                    e2 = list(e); e2[j] -= 1
                    col[k * len(tgt) + tix[tuple(e2)]] += F(m[j][k] * e[j])
        cols.append(col)
    rk = GA.rank_of_vectors(cols) if n else 0
    print("n=%d: data %d, rank div %d (onto iff %d), kernel %d, expect %d" % (n, len(src), rk, 3 * len(tgt), len(src) - rk, (n + 1) * (n + 5)))
print("time", time.time() - t0)
