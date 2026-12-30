"""Fast exact builder of left ideals Cl(n,0) p as integer matrices of the generators (uses GA.blade_mul)."""
import sys
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA


def ideal_matrices(n, idem, signs=None):
    """Left multiplications of e_0..e_{n-1} on Cl(n,0) p, p = prod_j (1 + s_j b_j)/2, in the basis e_A p.

    The b_j are commuting blades of square one. The group they generate fixes p up to sign: g p = chi(g) p.
    Blades A, A' give the same basis vector up to sign iff A' = A g. Returns (d, matrices) with integer entries."""
    sq = GA.sig(n, 0)
    signs = signs or [1] * len(idem)
    group = {(): 1}                                   # blade -> chi
    for b, s in zip(idem, signs):
        c2, b2 = GA.blade_mul(tuple(b), tuple(b), sq)
        assert b2 == () and c2 == 1, "idempotent blade must have square one"
        new = {}
        for g, chi in group.items():
            c, gb = GA.blade_mul(g, tuple(b), sq)
            c_rev, bg = GA.blade_mul(tuple(b), g, sq)
            assert c == c_rev, "idempotent blades must commute"
            new[gb] = chi * s * int(c)
        group.update(new)
    assert len(group) == 2 ** len(idem)
    rep = {}                                          # blade -> (index of representative, sign): e_A p = sign * basis[index]
    reps = []
    for A in GA.all_blades(n):
        if A in rep:
            continue
        idx = len(reps)
        reps.append(A)
        for g, chi in group.items():
            c, Ag = GA.blade_mul(A, g, sq)            # e_A g = c e_{Ag}; so e_{Ag} p = c * chi * e_A p
            rep[Ag] = (idx, int(c) * chi)
    d = len(reps)
    mats = []
    for i in range(n):
        m = [[0] * d for _ in range(d)]
        for col, A in enumerate(reps):
            c, B = GA.blade_mul((i,), A, sq)          # e_i e_A = c e_B
            row, s = rep[B]
            m[row][col] = int(c) * s
        mats.append(m)
    return d, mats


IDEM = {1: [(0,)], 2: [(0,)], 3: [(2,)], 4: [(0, 1, 2, 3)], 5: [(0, 1, 2, 3), (4,)], 6: [(0, 1, 2, 3), (4,)],
        7: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6)],
        8: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7)],
        9: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (8,)],
        10: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (8,)],
        11: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (10,)],
        12: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (8, 9, 10, 11)],
        13: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (8, 9, 10, 11), (12,)]}

if __name__ == '__main__':
    import pickle, time
    W = '/home/claude/zero-divisors/colony/runs/2026-12-30-decidable/work/WA/'
    MODS = pickle.load(open(W + 'mods.pkl', 'rb'))
    for n in range(1, 14):
        t = time.time()
        d, mats = ideal_matrices(n, IDEM[n])
        same = None
        if n in MODS:
            same = [[int(x) for x in r] for r in MODS[n][0]] == mats[0] and all(
                [[int(x) for x in r] for r in MODS[n][i]] == mats[i] for i in range(n))
        print(n, d, 'same as slow build:', same, round(time.time() - t, 2))
