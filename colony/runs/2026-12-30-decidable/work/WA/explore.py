"""Scratch: least modules of Cl(m,0) as left ideals, exact; kill conditions KA1..KA5, KA7."""
import sys, time
from fractions import Fraction as F
from itertools import permutations
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA

def blade(*idx):
    return {tuple(idx): F(1)}

def ideal(n, idem_blades, signs=None):
    """Left ideal Cl(n,0) p, p = prod (1 + s_j b_j)/2. Returns basis (orthogonal), matrices of e_0..e_{n-1}."""
    sq = GA.sig(n, 0)
    signs = signs or [1] * len(idem_blades)
    p = GA.sc(1)
    for b, s in zip(idem_blades, signs):
        p = GA.mul(p, GA.scal(F(1, 2), GA.add(GA.sc(1), GA.scal(s, blade(*b)))), sq)
    assert GA.eq(GA.mul(p, p, sq), p)
    basis, seen = [], []
    for bl in GA.all_blades(n):
        v = GA.mul({bl: F(1)}, p, sq)
        # independent of the earlier ones iff orthogonal to all (blades times p are equal up to sign or orthogonal)
        dup = False
        for w in basis:
            if GA.mul(GA.reverse(w), v, sq).get((), F(0)) != 0:
                dup = True
                break
        if not dup:
            basis.append(v)
    norms = [GA.mul(GA.reverse(w), w, sq).get((), F(0)) for w in basis]
    d = len(basis)
    mats = []
    for i in range(n):
        m = [[F(0)] * d for _ in range(d)]
        for b in range(d):
            img = GA.mul(GA.gen(i), basis[b], sq)
            for a in range(d):
                c = GA.mul(GA.reverse(basis[a]), img, sq).get((), F(0))
                if c != 0:
                    m[a][b] = c / norms[a]
        mats.append(m)
    return basis, norms, mats

def mm(A, B):
    n = len(A)
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(r, c) if a and b) for c in Bt] for r in A]
def madd(A, B): return [[a + b for a, b in zip(r, s)] for r, s in zip(A, B)]
def mscal(c, A): return [[c * a for a in r] for r in A]
def ident(d): return [[F(1) if i == j else F(0) for j in range(d)] for i in range(d)]
def zero(d): return [[F(0)] * d for _ in range(d)]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def T(A): return [list(r) for r in zip(*A)]

IDEM = {1: [(0,)], 2: [(0,)], 3: [(2,)], 4: [(0,1,2,3)], 5: [(0,1,2,3),(4,)], 6: [(0,1,2,3),(4,)],
        7: [(0,1,2,3),(0,1,4,5),(0,2,4,6)], 8: [(0,1,2,3),(0,1,4,5),(0,2,4,6),(0,1,2,3,4,5,6,7)],
        9: [(0,1,2,3),(0,1,4,5),(0,2,4,6),(0,1,2,3,4,5,6,7),(8,)],
        10: [(0,1,2,3),(0,1,4,5),(0,2,4,6),(0,1,2,3,4,5,6,7),(8,)]}

DIMS = {}
MODS = {}
for n in range(1, 11):
    t = time.time()
    basis, norms, mats = ideal(n, IDEM[n])
    d = len(basis)
    DIMS[n] = d
    MODS[n] = mats
    # checks
    ok = all(mm(m, m) == ident(d) for m in mats)
    ok = ok and all(madd(mm(mats[i], mats[j]), mm(mats[j], mats[i])) == zero(d) for i in range(n) for j in range(i))
    ok = ok and all(T(m) == m for m in mats) and len(set(norms)) == 1
    print(n, 'dim', d, 'gens ok', ok, 'norm', norms[0], round(time.time() - t, 2), 's')
print(DIMS)
import pickle
pickle.dump(MODS, open('/home/claude/zero-divisors/colony/runs/2026-12-30-decidable/work/WA/mods.pkl', 'wb'))
