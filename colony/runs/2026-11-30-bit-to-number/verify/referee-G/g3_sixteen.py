"""Referee G, script 3: the sixteen, in my own model.
Cl(5,5) realised as M_32(Z) on the Fock space of five modes (Jordan-Wigner), e_a = v_a + w_a, f_a = v_a - w_a,
v_a creating.  Grade parts by traces: <X>_b = tr(b^{-1} X)/32 (the representation is faithful, 32^2 = 2^10).
S_+ = even-occupancy states; psi_x = |x><0|, phi_t = |0><t|, P = |0><0|.
(1) D_{C_sigma}(psi_x, phi_t) from the definition (trace-dual Casimir of the 45 bilinears on S_+ plus number)
    versus <psi phi>_0 + (1/3)<psi phi>_2 acting on S_+, all 256 pairs; and the coefficient forced.
(2) The 78-dimensional algebra: structure constants exact, Jacobi via ad being a homomorphism (all pairs),
    Killing form, roots, Weyl closure, simple roots, Cartan matrix, determinant.
"""
import itertools, math, sys
from fractions import Fraction as F
import numpy as np

NM = 5; D = 32
def fock():
    c = []
    for a in range(NM):
        M = np.zeros((D, D), dtype=np.int64)
        for s in range(D):
            if s >> a & 1:
                M[s ^ (1 << a), s] = -1 if bin(s & ((1 << a) - 1)).count('1') % 2 else 1
        c.append(M)
    return c
w = fock(); v = [x.T.copy() for x in w]
e = [v[a] + w[a] for a in range(NM)]; f = [v[a] - w[a] for a in range(NM)]
I32 = np.eye(D, dtype=np.int64)
for a in range(NM):
    assert (e[a] @ e[a] == I32).all() and (f[a] @ f[a] == -I32).all()
gens = []
for a in range(NM): gens += [e[a], f[a]]
sq = [1, -1] * NM
for p in range(10):
    for q in range(p + 1, 10):
        assert (gens[p] @ gens[q] + gens[q] @ gens[p] == 0).all()
P = I32.copy()
for a in range(NM): P = P @ (w[a] @ v[a])
assert P[0, 0] == 1 and np.count_nonzero(P) == 1          # P = |0><0|, = prod w_j v_j

even = [s for s in range(D) if bin(s).count('1') % 2 == 0]
assert len(even) == 16
def restrict(X):   # action on S_+ (left multiplication on the ideal = matrix action on the column)
    return [[F(int(X[i, j])) if not isinstance(X[i, j], F) else X[i, j] for j in even] for i in even]

# bivector blades g_p g_q and their inverses
biv = {}
for p in range(10):
    for q in range(p + 1, 10):
        b = gens[p] @ gens[q]
        binv = (gens[q] @ gens[p]) * (sq[p] * sq[q])      # (g_p g_q)^{-1} = g_q g_p / (g_p^2 g_q^2)
        assert (b @ binv == I32).all()
        biv[(p, q)] = (b, binv)
assert len(biv) == 45

def grade02(X):
    """<X>_0 + (1/3)<X>_2 as a 32x32 Fraction matrix, and the pieces"""
    s0 = F(int(np.trace(X)), 32)
    out = [[s0 if i == j else F(0) for j in range(D)] for i in range(D)]
    parts = {}
    for k, (b, binv) in biv.items():
        cf = F(int(np.trace(binv @ X)), 32)
        if cf:
            parts[k] = cf
    return s0, parts

# ---- the family f = 45 bilinears (on S_+) + 1, built from the modes, not from blades
def fmat(X):
    return [[F(int(X[i, j])) for j in even] for i in even]
half = lambda M: M
bil = []; names = []
for a in range(NM):
    for b in range(a + 1, NM):
        bil.append(fmat(v[a] @ v[b])); names.append(('vv', a, b))
        bil.append(fmat(w[a] @ w[b])); names.append(('ww', a, b))
for a in range(NM):
    for b in range(NM):
        if a != b:
            bil.append(fmat(v[a] @ w[b])); names.append(('vw', a, b))
for a in range(NM):
    M = fmat(v[a] @ w[a]); M = [[M[i][j] - (F(1, 2) if i == j else 0) for j in range(16)] for i in range(16)]
    bil.append(M); names.append(('h', a, a))
assert len(bil) == 45
n = 16
ONE = [[F(int(i == j)) for j in range(n)] for i in range(n)]

def mm(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B)) if A[i][k]), F(0)) for j in range(len(B[0]))] for i in range(len(A))]
def tr(A): return sum((A[i][i] for i in range(len(A))), F(0))
def inv(G):
    m = len(G); A = [row[:] + [F(int(i == j)) for j in range(m)] for i, row in enumerate(G)]
    for c in range(m):
        p = next(r for r in range(c, m) if A[r][c] != 0); A[c], A[p] = A[p], A[c]
        pv = A[c][c]; A[c] = [x / pv for x in A[c]]
        for r in range(m):
            if r != c and A[r][c] != 0:
                q = A[r][c]; A[r] = [x - q * y for x, y in zip(A[r], A[c])]
    return [row[m:] for row in A]

G = [[tr(mm(A, B)) for B in bil] for A in bil]
Gi = inv(G)
# lambda and K for so(10)
dual = [[[sum((Gi[a][b] * bil[b][i][j] for b in range(45) if Gi[a][b]), F(0)) for j in range(n)] for i in range(n)] for a in range(45)]
Kso = [[F(0)] * n for _ in range(n)]
for A, Ad in zip(bil, dual):
    Pm = mm(Ad, A)
    for i in range(n):
        for j in range(n): Kso[i][j] += Pm[i][j]
assert all(Kso[i][j] == (F(45, 16) if i == j else 0) for i in range(n) for j in range(n))
X = bil[0]; acc = [[F(0)] * n for _ in range(n)]
def comm(A, B):
    P1, P2 = mm(A, B), mm(B, A); return [[P1[i][j] - P2[i][j] for j in range(n)] for i in range(n)]
for A, Ad in zip(bil, dual):
    Cm = comm(Ad, comm(A, X))
    for i in range(n):
        for j in range(n): acc[i][j] += Cm[i][j]
assert all(acc[i][j] == 4 * X[i][j] for i in range(n) for j in range(n))
print("K_so10 = 45/16 * 1 and lambda_so10 = 4 recomputed in my model")

# tensor entries C_{xy,zu} for kappa = (k_so, k_N)
def tensor(kso, kN):
    C = {}
    for A, Ad in zip(bil, dual):
        for x, y in itertools.product(range(n), repeat=2):
            if Ad[x][y] == 0: continue
            for z, u in itertools.product(range(n), repeat=2):
                if A[z][u]:
                    C[(x, y, z, u)] = C.get((x, y, z, u), F(0)) + kso * Ad[x][y] * A[z][u]
    for x in range(n):
        for z in range(n):
            C[(x, x, z, z)] = C.get((x, x, z, z), F(0)) + kN * F(1, 16)
    return C

def A_of(C):
    g = lambda k: C.get(k, F(0))
    return {(a, b, c, d): g((a, c, b, d)) - g((a, d, b, c)) for a, b, c, d in itertools.product(range(n), repeat=4)}

Cso, CN = tensor(F(1), F(0)), tensor(F(0), F(1))
Aso, AN = A_of(Cso), A_of(CN)
nz = [k for k in AN if AN[k] or Aso[k]]
assert all(Aso[k] == -3 * AN[k] for k in AN) and len([k for k in AN if AN[k]]) == 480
print("A_so10 = -3 A_N on all 16^4 quadruples (480 nonzero entries); solution line kso:kN = 1/6 : 1/2 = 1 : 3")

Csig = tensor(F(1, 6), F(1, 2))
def Dmat(C, x, t):   # D(e_x, e_t*)_{wu} = C_{tx,wu}
    return [[C.get((t, x, ww, u), F(0)) for u in range(n)] for ww in range(n)]

# compare with the GA formula on all 256 pairs; also check 1/2 in place of 1/3 fails
mism = 0; mism_half = 0
for xi, x in enumerate(even):
    for ti, t in enumerate(even):
        Xm = np.zeros((D, D), dtype=np.int64); Xm[x, t] = 1          # psi_x phi_t = |x><t|
        s0, parts = grade02(Xm)
        for coef in (F(1, 3), F(1, 2)):
            M = [[s0 if i == j else F(0) for j in range(n)] for i in range(n)]
            for k, cf in parts.items():
                b = biv[k][0]
                for i, ii in enumerate(even):
                    for j, jj in enumerate(even):
                        if b[ii, jj]: M[i][j] += coef * cf * int(b[ii, jj])
            ok = M == Dmat(Csig, xi, ti)
            if coef == F(1, 3): mism += (not ok)
            else: mism_half += (not ok)
print(f"[psi,phi] = <psi phi>_0 + 1/3 <psi phi>_2 vs D_(C_sigma): mismatches {mism}/256; with 1/2: {mism_half}/256")
assert mism == 0 and mism_half > 0

# ---------------- the 78-dimensional algebra
fb = bil + [ONE]                                  # 46
Gf = [[tr(mm(A, B)) for B in fb] for A in fb]; Gfi = inv(Gf)
def trp(A, Z):
    return sum((A[i][j] * Z[j][i] for i in range(n) for j in range(n) if A[i][j] and Z[j][i]), F(0))
def coords(Z):
    b = [trp(A, Z) for A in fb]
    return [sum((Gfi[i][j] * b[j] for j in range(46) if Gfi[i][j]), F(0)) for i in range(46)]
N = 16 + 46 + 16      # (phi_t)_t , f , (psi_x)_x
FF = {}
for i in range(46):
    for j in range(46):
        FF[(i, j)] = coords(comm(fb[i], fb[j]))
def build(C):
    Dc = {(x, t): coords(Dmat(C, x, t)) for x in range(n) for t in range(n)}
    c = np.zeros((N, N, N), dtype=object); c[:] = F(0)
    for i in range(46):
        for j in range(46):
            cc = FF[(i, j)]
            for k in range(46): c[16 + i, 16 + j, 16 + k] = cc[k]
        for x in range(n):         # [X, psi_x] = X psi_x = sum_y X_{yx} psi_y
            for y in range(n):
                if fb[i][y][x]:
                    c[16 + i, 62 + x, 62 + y] = fb[i][y][x]; c[62 + x, 16 + i, 62 + y] = -fb[i][y][x]
        for t in range(n):         # [X, phi_t] = -phi_t X = -sum_y X_{ty} phi_y
            for y in range(n):
                if fb[i][t][y]:
                    c[16 + i, t, y] = -fb[i][t][y]; c[t, 16 + i, y] = fb[i][t][y]
    for x in range(n):
        for t in range(n):
            for k in range(46):
                if Dc[(x, t)][k]:
                    c[62 + x, t, 16 + k] = Dc[(x, t)][k]; c[t, 62 + x, 16 + k] = -Dc[(x, t)][k]
    return c

def jacobi_and_killing(c):
    den = 1
    for val in c.flat:
        if val: den = den * val.denominator // math.gcd(den, val.denominator)
    ci = np.array([[[int(c[i, j, k] * den) for k in range(N)] for j in range(N)] for i in range(N)], dtype=np.float64)
    assert np.abs(ci).max() < 2 ** 20
    ad = [ci[i].T.copy() for i in range(N)]     # (ad_i)_{k j} = c[i, j, k]  (scaled by den)
    fails = 0; adarr = np.array(ad)
    for i in range(N):
        for j in range(i + 1, N):
            lhs = ad[i] @ ad[j] - ad[j] @ ad[i]
            rhs = np.tensordot(ci[i, j], adarr, axes=(0, 0))
            if not np.array_equal(lhs, rhs):
                fails += 1
    Bk = np.array([[np.trace(ad[i] @ ad[j]) for j in range(N)] for i in range(N)])
    B = [[F(int(round(Bk[i, j])), den * den) for j in range(N)] for i in range(N)]
    assert np.array_equal(Bk, np.round(Bk))
    return fails, B, ad, den

c = build(Csig)
fails, B, ad, den = jacobi_and_killing(c)
print(f"78-dim algebra, kappa = (1/6, 1/2): pairs (i<j) with ad[x_i,x_j] != [ad x_i, ad x_j]: {fails} of {N*(N-1)//2}")
assert fails == 0
cbad = build(tensor(F(1, 6), F(1, 3)))
fb_, _, _, _ = jacobi_and_killing(cbad)
print(f"   perturbed kappa = (1/6, 1/3): failing pairs {fb_}")
assert fb_ > 0
cbad2 = build(tensor(F(1, 4), F(1, 2)))
fb2, _, _, _ = jacobi_and_killing(cbad2)
print(f"   perturbed kappa = (1/4, 1/2): failing pairs {fb2}")
assert fb2 > 0

# Killing values
for i in range(45):
    for j in range(45):
        assert B[16 + i][16 + j] == 6 * tr(mm(fb[i], fb[j]))
assert B[61][61] == 32 and all(B[61][16 + i] == 0 for i in range(45))
assert all(B[62 + x][t] == (1 if x == t else 0) for x in range(n) for t in range(n))
Bnp = np.array([[float(x) for x in row] for row in B])
print(f"Killing: 6 tr_16 on bivectors, B(1,1)=32, B(psi_x,phi_t)=delta; rank {np.linalg.matrix_rank(Bnp)} of 78")

# roots: Cartan = h_a (indices 16+40..16+44) and 1 (index 61)
H = [16 + 40 + a for a in range(5)] + [61]
roots = {}
for k in range(N):
    if k in H: continue
    vec = []
    for h in H:
        col = [c[h, k, m] for m in range(N)]
        nzs = [m for m in range(N) if col[m]]
        assert nzs in ([k], []), (k, h, nzs)       # eigenvector
        vec.append(col[k])
    roots[k] = tuple(vec)
for h in H:
    for k in range(N):
        pass
R = list(roots.values())
assert len(R) == 72 and len(set(R)) == 72 and all(any(r) for r in R)
GH = [[B[h][g] for g in H] for h in H]; GHi = inv(GH)
ip = lambda a, b: sum((a[i] * GHi[i][j] * b[j] for i in range(6) for j in range(6)), F(0))
lens = {ip(r, r) for r in R}
print(f"72 distinct nonzero roots; squares in the dual Killing form: {[str(x) for x in lens]}")
assert lens == {F(1, 12)}
# u(1) charges
ch = [r[5] for r in R]
print(f"charges under the number generator: 0 x{ch.count(0)}, 1 x{ch.count(1)}, -1 x{ch.count(-1)}")
# positive / simple roots
func = [F(1000), F(100), F(10), F(1), F(1, 10), F(7, 3)]
val = lambda r: sum((a * b for a, b in zip(r, func)), F(0))
assert all(val(r) != 0 for r in R)
pos = [r for r in R if val(r) > 0]
Rs = set(R)
addv = lambda a, b: tuple(x + y for x, y in zip(a, b))
simple = [r for r in pos if not any(addv(a, b) == r for a in pos for b in pos)]
assert len(pos) == 36 and len(simple) == 6
cart = [[2 * ip(a, b) / ip(b, b) for b in simple] for a in simple]
print("Cartan matrix:"); [print("  ", [int(x) for x in row]) for row in cart]
# determinant
M = [row[:] for row in cart]; det = F(1)
for col in range(6):
    p = next(r for r in range(col, 6) if M[r][col]);
    if p != col: M[col], M[p] = M[p], M[col]; det = -det
    det *= M[col][col]
    for r in range(col + 1, 6):
        q = M[r][col] / M[col][col]; M[r] = [x - q * y for x, y in zip(M[r], M[col])]
deg = sorted(sum(1 for j in range(6) if j != i and cart[i][j]) for i in range(6))
print(f"det = {det}; node degrees {deg}; edges {sum(1 for i in range(6) for j in range(i+1,6) if cart[i][j])}")
# arms from the degree-3 node
adj = {i: [j for j in range(6) if j != i and cart[i][j]] for i in range(6)}
centre = [i for i in range(6) if len(adj[i]) == 3][0]
arms = []
for s in adj[centre]:
    L, prev, cur = 1, centre, s
    while len(adj[cur]) == 2:
        nxt = [y for y in adj[cur] if y != prev][0]; prev, cur = cur, nxt; L += 1
    arms.append(L)
print(f"arms from the branch node: {sorted(arms)}")
# every root an integer combination of simples with one sign; Weyl closure
S = [list(s) for s in simple]; Si = inv(S)
for r in R:
    co = [sum((r[j] * Si[j][i] for j in range(6)), F(0)) for i in range(6)]
    assert all(x.denominator == 1 for x in co) and (all(x >= 0 for x in co) or all(x <= 0 for x in co))
for s in simple:
    for r in R:
        refl = tuple(x - 2 * ip(r, s) / ip(s, s) * y for x, y in zip(r, s))
        assert refl in Rs
print("every root an integral combination of the simple roots of one sign; the set is closed under the simple reflections")
assert det == 3 and sorted(arms) == [1, 2, 2] and deg == [1, 1, 1, 2, 2, 3]
assert all(cart[i][j] == cart[j][i] and cart[i][j] in (0, -1) for i in range(6) for j in range(6) if i != j)
print("ALL OK")
