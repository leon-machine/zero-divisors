"""R2(c): mass forms on the stored particle half. Exact."""
import sys
sys.path.insert(0, 'lib')
from fractions import Fraction as F
from itertools import combinations
import GA
exec(open('colony/runs/2026-12-09-promising/work/KB/r1_anomaly.py').read().split("print('dim'")[0])
pairs = [(i, j) for i in range(N) for j in range(i, N)]
pidx = {p: t for t, p in enumerate(pairs)}
def act(T):
    """matrix of mu -> T.mu, (T.mu)(x,y) = -mu(Tx,y) - mu(x,Ty), on symmetric forms (basis mu_ij, i<=j: mu(e_i,e_j)=mu(e_j,e_i)=1)."""
    R = [[F(0)] * len(pairs) for _ in pairs]
    # (T.mu)(e_r,e_s) = -sum_t T[t][r] mu(e_t,e_s) - sum_t T[t][s] mu(e_r,e_t)
    for (r, s) in pairs:
        row = pidx[(r, s)]
        for t in range(N):
            if T[t][r] != 0: R[row][pidx[(min(t, s), max(t, s))]] -= T[t][r]
            if T[t][s] != 0: R[row][pidx[(min(r, t), max(r, t))]] -= T[t][s]
    return R
A = {k: act(v) for k, v in gens.items()}
def kernel_dim(rows, ncol): return ncol - GA.mat_rank(rows) if rows else ncol
allrows = [r for k in A for r in A[k]]
print('invariant symmetric forms under all of g:', kernel_dim(allrows, len(pairs)))
su3rows = [r for k in A if k.startswith('su3') for r in A[k]]
print('su3-invariant symmetric forms:', kernel_dim(su3rows, len(pairs)))
# Dirac forms: supported on (n odd) x (n even)
def nS(i): return nk(half[i])[0]
dirac = [t for t, (i, j) in enumerate(pairs) if (nS(i) + nS(j)) % 2 == 1]
nond = [t for t in range(len(pairs)) if t not in dirac]
# kernel of su3 on forms restricted to dirac support: add rows forcing non-dirac coords zero
unit = [[F(1) if c == t else F(0) for c in range(len(pairs))] for t in nond]
K = GA.field_kernel(su3rows + unit)
print('su3-invariant Dirac forms:', len(K))
Ya = A['Y']; Ha = A['su2_h']
def apply(R, v): return [sum(R[r][c] * v[c] for c in range(len(v)) if R[r][c] != 0) for r in range(len(R))]
# weights of Y, T3 on K: find eigen-decomposition by brute force on basis vectors (they are weight vectors if supported on single pairs sets)
from collections import Counter
wts = Counter()
basis = []
for v in K:
    y = apply(Ya, v); h = apply(Ha, v)
    nz = [c for c in range(len(v)) if v[c] != 0]
    ry = {y[c] / v[c] for c in nz}; rh = {h[c] / v[c] for c in nz}
    sup = sorted({(nk(half[pairs[c][0]]), nk(half[pairs[c][1]])) for c in nz})
    print('  form: Y', ry, '2T3', rh, 'pairs', sup)
    basis.append((v, ry, rh, sup))
def stab(v):
    rows = []  # T = sum c_k gens_k ; T.v = sum c_k A_k v = 0
    cols = [apply(A[k], v) for k in names_]
    M = [[cols[k][r] for k in range(len(names_))] for r in range(len(v))]
    return len(names_) - GA.mat_rank(M)
names_ = list(gens)
def comb(cs):
    v = [F(0)] * len(pairs)
    for c, b in cs:
        for t in range(len(v)): v[t] += F(c) * b[t]
    return v
for b in basis: print('stabiliser dim of single form', stab(b[0]), b[1], b[2], b[3])
print('all eight summed:', stab(comb([(1, b[0]) for b in basis])))
