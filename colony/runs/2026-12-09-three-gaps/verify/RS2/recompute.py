"""RS2: independent exact recomputation in the blade engine of GA.py (no fock.py, no partition counting).
Commutant of K computed as 4^l - rank(ad_K) on the blade basis of Cl(l,l)."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import GA

def setup(l):
    sq = tuple([1, -1] * l)                      # e_j = 2j (sq +1), f_j = 2j+1 (sq -1)
    M = lambda *xs: _mul(xs, sq)
    half = lambda x: GA.scal(F(1, 2), x)
    v = [half(GA.add(GA.gen(2*j), GA.gen(2*j+1))) for j in range(l)]
    w = [half(GA.sub(GA.gen(2*j), GA.gen(2*j+1))) for j in range(l)]
    on = [M(v[j], w[j]) for j in range(l)]
    return sq, M, v, w, on

def _mul(xs, sq):
    out = xs[0]
    for x in xs[1:]:
        out = GA.mul(out, x, sq)
    return out

def commutant_dim(weights):
    l = len(weights)
    sq, M, v, w, on = setup(l)
    K = GA.add(*[GA.scal(F(wt), on[j]) for j, wt in enumerate(weights)])
    blades = GA.all_blades(2*l)
    idx = {b: i for i, b in enumerate(blades)}
    rows = []
    for b in blades:
        x = {b: F(1)}
        c = GA.sub(M(K, x), M(x, K))
        row = [F(0)] * len(blades)
        for bb, cc in c.items():
            row[idx[bb]] = cc
        rows.append(row)
    return len(blades) - GA.mat_rank(rows)

def odd_part_of_commutant_zero(weights):
    """every X with KX = XK has zero odd-grade part (stationary densities are even)"""
    l = len(weights)
    sq, M, v, w, on = setup(l)
    K = GA.add(*[GA.scal(F(wt), on[j]) for j, wt in enumerate(weights)])
    odd = [b for b in GA.all_blades(2*l) if len(b) % 2]
    even = [b for b in GA.all_blades(2*l) if len(b) % 2 == 0]
    # ad_K preserves grade parity; commutant within the odd blades must be {0}
    idx = {b: i for i, b in enumerate(odd)}
    rows = []
    for b in odd:
        c = GA.sub(M(K, {b: F(1)}), M({b: F(1)}, K))
        row = [F(0)] * len(odd)
        for bb, cc in c.items():
            row[idx[bb]] = cc
        rows.append(row)
    return GA.mat_rank(rows) == len(odd)

if __name__ == "__main__":
    out = {}
    for l in (1, 2, 3, 4):
        out[("one side", l)] = commutant_dim([F(2*j+1, 2) for j in range(l)])
    out[("straddle", 1, "-1/2")] = commutant_dim([F(-1, 2)])
    out[("straddle", 2)] = commutant_dim([F(-1, 2), F(1, 2)])
    out[("straddle", 3)] = commutant_dim([F(-3, 2), F(-1, 2), F(1, 2)])
    out[("straddle", 3, "-1/2,1/2,3/2")] = commutant_dim([F(-1, 2), F(1, 2), F(3, 2)])
    out[("non-adjacent", 2, "-3/2,1/2")] = commutant_dim([F(-3, 2), F(1, 2)])
    for k, val in out.items():
        print(k, val)
    print("odd commutant zero, straddle 2:", odd_part_of_commutant_zero([F(-1, 2), F(1, 2)]))
    print("odd commutant zero, straddle 3:", odd_part_of_commutant_zero([F(-3, 2), F(-1, 2), F(1, 2)]))
    # straddle analogue of (iv)(c) at two modes: z = (1 + v0 v1) P_empty; stationary, pure, on_j = 1/2
    sq, M, v, w, on = setup(2)
    one = GA.sc(1)
    off = [GA.sub(one, o) for o in on]
    P0 = M(off[0], off[1])
    K = GA.add(GA.scal(F(-1, 2), on[0]), GA.scal(F(1, 2), on[1]))
    z = M(GA.add(one, M(v[0], v[1])), P0)
    def dag(x):
        return {bl: c * (-1) ** sum(1 for i in bl if sq[i] == -1) for bl, c in GA.reverse(x).items()}
    zz = M(z, dag(z)); tau = lambda x: x.get((), F(0))
    Pi = GA.scal(tau(P0) / tau(M(dag(z), z)), zz)
    print("Pi_z projector:", GA.eq(M(Pi, Pi), Pi), "commutes with K:", GA.eq(M(K, Pi), M(Pi, K)),
          "on_j values:", [tau(M(Pi, o)) / tau(Pi) for o in on],
          "Kz:", GA.eq(M(K, z), GA.scal(0, z)) or GA.is_zero(M(K, z)))
