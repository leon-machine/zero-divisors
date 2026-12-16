"""I1 scratch: oscillator module. Monomials a1^k1 a2^k2 b1^k3 b2^k4; helicity s = (Na - Nb)/2; level n = min(Na, Nb)."""
import sys, os, time
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import GA
from fractions import Fraction as F
from itertools import product

def monos(na, nb):
    return [(i, na - i, j, nb - j) for i in range(na + 1) for j in range(nb + 1)]

def lower(i, j, k):
    """d/da_i d/db_j on a monomial: (coefficient, monomial) or None."""
    if k[i] == 0 or k[2 + j] == 0: return None
    m = list(k); c = k[i] * k[2 + j]; m[i] -= 1; m[2 + j] -= 1
    return c, tuple(m)

def raise_(i, j, k):
    m = list(k); m[i] += 1; m[2 + j] += 1
    return 1, tuple(m)

def kernel_dim(twos, n):
    """dimension of the common kernel of the four lowering operators on level n of helicity twos/2."""
    na, nb = (n + twos, n) if twos >= 0 else (n, n - twos)
    src = monos(na, nb)
    if n == 0:
        return len(src), len(src)
    tgt = monos(na - 1, nb - 1); tix = {m: r for r, m in enumerate(tgt)}
    rows = []
    for (i, j) in product(range(2), repeat=2):
        blk = [[F(0)] * len(src) for _ in tgt]
        for c, k in enumerate(src):
            r = lower(i, j, k)
            if r: blk[tix[r[1]]][c] = F(r[0])
        rows += blk
    cols = [[rows[r][c] for r in range(len(rows))] for c in range(len(src))]
    return len(src), len(src) - GA.rank_of_vectors(cols)

t0 = time.time()
for twos in (4, -4, 0, 1, 2, -1, 3):
    out = []
    for n in range(0, 5):
        d, kd = kernel_dim(twos, n)
        assert d == (n + 1) * (n + abs(twos) + 1), (twos, n, d)
        out.append((d, kd))
    print("2s = %+d: (dim, kernel of lowering) per level:" % twos, out)
# Euler identity sum a_i b_j d_ai d_bj = Na Nb
ok = True
for k in product(range(4), repeat=4):
    tot = {}
    for (i, j) in product(range(2), repeat=2):
        r = lower(i, j, k)
        if r:
            c, m = r; c2, m2 = raise_(i, j, m)
            tot[m2] = tot.get(m2, 0) + c * c2
    na, nb = k[0] + k[1], k[2] + k[3]
    ok &= (tot == ({k: na * nb} if na * nb else {}))
print("Euler identity on monomials of degree <= 3 per variable:", ok)
# control 1: all helicities together, total degree d: kernel = polynomials in a only or in b only: 2(d+1) (d >= 1)
for d in range(1, 6):
    src = [k for k in product(range(d + 1), repeat=4) if sum(k) == d]
    tgt = [k for k in product(range(d + 1), repeat=4) if sum(k) == d - 2]; tix = {m: r for r, m in enumerate(tgt)}
    cols = []
    for k in src:
        col = [F(0)] * (4 * max(len(tgt), 1))
        for q, (i, j) in enumerate(product(range(2), repeat=2)):
            r = lower(i, j, k)
            if r: col[q * len(tgt) + tix[r[1]]] = F(r[0])
        cols.append(col)
    print("all helicities, degree %d: dim %d, kernel %d (expect %d)" % (d, len(src), len(src) - GA.rank_of_vectors(cols), 2 * (d + 1)))
print("time", time.time() - t0)
