"""Scratch S4 (WB): attack on WA's lead. Exact arithmetic in GA."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../../../lib"))
from fractions import Fraction as F
from itertools import permutations
import GA
from GA import mul, add, gen, sc, scal, reverse

def blade(idx): return {tuple(idx): F(1)}
def prod(xs, sq):
    out = sc(1)
    for x in xs: out = mul(out, x, sq)
    return out
def ideal_basis(m, f):
    sq = GA.sig(m, 0); blades = GA.all_blades(m)
    vecs, keep = [], []
    for b in blades:
        v = mul({b: F(1)}, f, sq)
        row = [v.get(c, F(0)) for c in blades]
        if GA.rank_of_vectors(vecs + [row]) > len(vecs):
            vecs.append(row); keep.append(v)
    return keep
def trace_on(sub, op, m):
    """trace of op on span(sub) (invariant), via the Gram matrix of <a~ b>_0: tr(G^-1 M)."""
    sq = GA.sig(m, 0)
    sp = lambda a, b: mul(reverse(a), b, sq).get((), F(0))
    n = len(sub)
    G = [[sp(a, b) for b in sub] for a in sub]
    M = [[sp(a, op(b)) for b in sub] for a in sub]
    # solve G X = M
    A = [list(G[i]) + list(M[i]) for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if A[r][i] != 0)
        A[i], A[p] = A[p], A[i]
        A[i] = [x / A[i][i] for x in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0:
                A[r] = [x - A[r][i] * y for x, y in zip(A[r], A[i])]
    return sum(A[i][n + i] for i in range(n))

# ---- m = 5: both least modules, trace of the antisymmetrised product of the Maurer-Cartan values at u = e1
m = 5; sq = GA.sig(5, 0)
I5 = blade(range(5)); assert mul(I5, I5, sq) == sc(1)
res = {}
for eps in (1, -1):
    f = mul(add(sc(F(1,2)), scal(F(eps, 2), I5)), add(sc(F(1,2)), scal(F(1,2), gen(4))), sq)
    assert mul(f, f, sq) == f
    S = ideal_basis(5, f); assert len(S) == 8
    pi = add(sc(F(1,2)), scal(F(1,2), gen(4)))
    Sp = []
    blades = GA.all_blades(5)
    for v in S:
        w = mul(pi, v, sq); row = [w.get(c, F(0)) for c in blades]
        if GA.rank_of_vectors([[x.get(c, F(0)) for c in blades] for x in Sp] + [row]) > len(Sp): Sp.append(w)
    assert len(Sp) == 4
    mc = [mul(gen(i), gen(0), sq) for i in (1, 2, 3)]          # e_i e_1, i = 2,3,4
    def sgn(p):
        s = 1
        for i in range(len(p)):
            for j in range(i+1, len(p)):
                if p[i] > p[j]: s = -s
        return s
    top = {}
    for p in permutations(range(3)):
        top = add(top, scal(sgn(p), prod([mc[i] for i in p], sq)))
    assert top == scal(6, blade(range(4))), top                 # 6 e1e2e3e4
    tr = trace_on(Sp, lambda v: mul(top, v, sq), 5)
    res[eps] = tr
    # the clutching values u e1 preserve S_+ and are orthogonal there (rotor-like): (u e1)(u e1)~ = 1
print("m=5 top-power trace on the pole's eigenspace, pseudoscalar +1 / -1:", res)
assert res[1] == -res[-1] and abs(res[1]) == 24

# ---- the frame R(x) = (1 + x e_{m+1})/sqrt2 for m = 3 in the stored conventions (Cl(4,0), e4 symmetric)
sq4 = GA.sig(4, 0)
for x in [(F(3,5), F(4,5), F(0)), (F(2,3), F(-1,3), F(2,3)), (F(0), F(0), F(1)), (F(-6,7), F(2,7), F(3,7))]:
    xv = add(*[scal(x[i], gen(i)) for i in range(3)])
    assert mul(xv, xv, sq4) == sc(1)
    R2 = add(sc(1), mul(xv, gen(3), sq4))                       # sqrt2 * R
    R2inv = add(sc(1), scal(-1, mul(xv, gen(3), sq4)))          # sqrt2 * R^{-1}
    assert mul(R2, R2inv, sq4) == sc(2)
    assert mul(mul(R2, gen(3), sq4), R2inv, sq4) == scal(2, xv)  # R e4 R^{-1} = x
    assert reverse(R2) == R2inv                                  # R~ = R^{-1}: R is a rotor, an isometry of <psi~ phi>_0
print("frame R(x): R e4 R^-1 = x, R~R = 1 (isometry of the stored product) at 4 rational points")

# ---- dimensions of least modules of Cl(m,0), m = 0..16, from the stored table (R, C, H types by m mod 8)
def least_dim(m):
    # Cl(m,0) by m mod 8: R, R+R, R(2), C(2), H(2), H(2)+H(2), H(4), C(8), then x16
    base = {0: (1, 1), 1: (1, 1), 2: (2, 1), 3: (2, 2), 4: (2, 4), 5: (2, 4), 6: (4, 4), 7: (8, 2)}
    n, d = base[m % 8]
    return n * d * 16 ** (m // 8)
dims = [least_dim(m) for m in range(0, 18)]
print("least module dims m=0..17:", dims)
ext = [m for m in range(0, 17) if least_dim(m) == least_dim(m + 1)]
dbl = [m for m in range(0, 17) if 2 * least_dim(m) == least_dim(m + 1)]
print("extends (class zero) for m:", ext, " residues", sorted(set(x % 8 for x in ext)))
print("doubles for m:", dbl, " residues", sorted(set(x % 8 for x in dbl)))
