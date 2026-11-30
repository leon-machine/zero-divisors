"""Referee E: does model C keep the Newtonian matching (N)? Static exchange of two bodies at rest under
G^mu_p[h] = T, compared with the stored operator, at several spatial momenta. Own route (components)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from recompute_E1 import einstein, madd, ETAM, dyad, dot, tr, pair, flat, rank, R4

def solve_h(op, S, p):
    """find h with op(h, p) = S (exact Gaussian elimination over the 10 symmetric components)."""
    basis = []
    for a in R4:
        for b in range(a, 4):
            M = [[F(0)] * 4 for _ in R4]; M[a][b] = F(1); M[b][a] = F(1); basis.append(M)
    cols = [flat(op(B, p)) for B in basis]
    rows = [[cols[j][r] for j in range(10)] + [flat(S)[r]] for r in range(16)]
    # elimination
    n = 10; piv_cols = []; rk = 0
    for c in range(n):
        piv = next((i for i in range(rk, 16) if rows[i][c] != 0), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        pv = rows[rk][c]; rows[rk] = [x / pv for x in rows[rk]]
        for i in range(16):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c]; rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        piv_cols.append(c); rk += 1
    assert all(rows[i][n] == 0 for i in range(rk, 16)), "inconsistent"
    x = [F(0)] * n
    for i, c in enumerate(piv_cols): x[c] = rows[i][n]
    return madd(*[(x[j], basis[j]) for j in range(n)])

mu = F(1, 27)
def gmu(h, p):
    G = einstein(h, p); Rs = -tr(G)
    return madd((F(1), G), (mu * Rs, madd((dot(p, p), ETAM), (F(-1), dyad(p)))))
e0 = [F(1), F(0), F(0), F(0)]
T1, T2 = dyad(e0), dyad(e0)
for p in ([F(0), F(1), F(0), F(0)], [F(0), F(2), F(1), F(2)], [F(0), F(5), F(0), F(0)], [F(0), F(30), F(0), F(0)]):
    hE, hC = solve_h(einstein, T2, p), solve_h(gmu, T2, p)
    xE, xC = pair(T1, hE) / 2, pair(T1, hC) / 2
    Q = dot(p, p)
    print("Q(p) =", Q, " model C / stored static exchange =", xC / xE,
          " 1 - (1/3) Q/(Q - m^2) with m^2 = 1/(3 mu) =", 1 - F(1, 3) * Q / (Q - 1 / (3 * mu)))
