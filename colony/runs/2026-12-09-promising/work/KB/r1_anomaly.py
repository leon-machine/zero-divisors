"""R1: every anomaly coefficient of the stored generation, from the stored charges on the five-mode module.
Modes 1,2 slots, 3,4,5 pairs; Y = (3n-2k)/6; particle half = n+k even (left-handed). Exact."""
from fractions import Fraction as F
from itertools import combinations, product
modes = range(5)
states = [frozenset(c) for r in range(6) for c in combinations(modes, r)]
def nk(S): return (len([i for i in S if i < 2]), len([i for i in S if i >= 2]))
half = [S for S in states if sum(nk(S)) % 2 == 0]
idx = {S: i for i, S in enumerate(half)}
N = len(half)
def E(i, j):
    """a^dag_i a_j on the particle half (number conserving, preserves n+k parity)."""
    M = [[F(0)] * N for _ in range(N)]
    for S in half:
        if j in S:
            S1 = set(S); s = (-1) ** len([x for x in S if x < j]); S1.remove(j)
            if i in S1: continue
            s *= (-1) ** len([x for x in S1 if x < i]); S1.add(i)
            M[idx[frozenset(S1)]][idx[S]] += s
    return M
def lin(cs):
    M = [[F(0)] * N for _ in range(N)]
    for c, A in cs:
        for r in range(N):
            for q in range(N): M[r][q] += F(c) * A[r][q]
    return M
def mm(A, B): return [[sum(A[r][t] * B[t][q] for t in range(N)) for q in range(N)] for r in range(N)]
def tr(A): return sum(A[r][r] for r in range(N))
gens = {}
gens['su2_12'] = E(0, 1); gens['su2_21'] = E(1, 0); gens['su2_h'] = lin([(1, E(0, 0)), (-1, E(1, 1))])
for i in range(2, 5):
    for j in range(2, 5):
        if i != j: gens['su3_%d%d' % (i, j)] = E(i, j)
gens['su3_h1'] = lin([(1, E(2, 2)), (-1, E(3, 3))]); gens['su3_h2'] = lin([(1, E(3, 3)), (-1, E(4, 4))])
gens['Y'] = lin([(F(1, 2), E(0, 0)), (F(1, 2), E(1, 1))] + [(F(-1, 3), E(i, i)) for i in range(2, 5)])
print('dim', N, 'generators', len(gens))
# hypercharge eigenvalues
Yd = [gens['Y'][r][r] for r in range(N)]
assert all(Yd[idx[S]] == F(3 * nk(S)[0] - 2 * nk(S)[1], 6) for S in half)
from collections import Counter
print('components (n,k): dim, Y', sorted(Counter((nk(S), Yd[idx[S]]) for S in half).items()))
print('tr X:', {k: tr(v) for k, v in gens.items() if tr(v) != 0} or 'all zero')
names = list(gens)
bad = []
dvals = Counter()
for a, b, c in product(names, repeat=3):
    X, Y_, Z = gens[a], gens[b], gens[c]
    d = tr(mm(X, mm(Y_, Z))) + tr(mm(X, mm(Z, Y_)))
    if d != 0: bad.append((a, b, c, d))
print('nonzero d(X,Y,Z) on the 12 generators:', len(bad), 'of', 12 ** 3)
print('sum Y', sum(Yd), 'sum Y^2', sum(y * y for y in Yd), 'sum Y^3', sum(y ** 3 for y in Yd), 'sum Y^4', sum(y ** 4 for y in Yd))
# sub-sums: SU(3)^2 U(1): sum of Y over colour (anti)triplet states / 3 ; SU(2)^2U(1): over doublet states / 2
comp = Counter()
for S in half: comp[nk(S)] += 1
trip = {nk_: c for nk_, c in comp.items() if nk_[1] in (1, 2)}
dbl = {nk_: c for nk_, c in comp.items() if nk_[0] == 1}
print('[SU3]^2 U1:', sum(F(3 * n - 2 * k, 6) * c / 3 for (n, k), c in trip.items()),
      '[SU2]^2 U1:', sum(F(3 * n - 2 * k, 6) * c / 2 for (n, k), c in dbl.items()))
print('[SU3]^3: triplets (k=1) minus antitriplets (k=2), per colour multiplet:',
      sum(c // 3 for (n, k), c in comp.items() if k == 1) - sum(c // 3 for (n, k), c in comp.items() if k == 2))
print('weak doublets (global count):', sum(c // 2 for (n, k), c in dbl.items()))
# per-field d, quark doublet alone
qd = [Yd[idx[S]] ** 3 for S in half if nk(S) == (1, 1)]
print('quark doublet alone Y^3:', sum(qd))
# without the neutral singlet (fifteen components)
print('fifteen: sums unchanged since the singlet has Y=0 and is a gauge singlet:', [Yd[idx[frozenset()]]])
# other 31 gauge-commuting halvings: flip sign of chirality of whole conjugate pairs -> count anomaly-free ones

# ---- fix round (bridge B4): adjoin X = 5 - 2N (N = n + k); equivalently B - L up to Y
def rows(sts):
    X = [F(5 - 2 * len(S)) for S in sts]
    Yv = [F(3 * nk(S)[0] - 2 * nk(S)[1], 6) for S in sts]
    dbl = sum(x for x, S in zip(X, sts) if nk(S)[0] == 1) / 2      # [SU2]^2 X : sum over doublet states / 2
    trp = sum(x for x, S in zip(X, sts) if nk(S)[1] in (1, 2)) / 3  # [SU3]^2 X
    return (sum(X), sum(x ** 3 for x in X), sum(x * x * y for x, y in zip(X, Yv)),
            sum(x * y * y for x, y in zip(X, Yv)), dbl, trp)
full = frozenset(range(5))
print('X rows (trX, trX^3, trX^2Y, trXY^2, [SU2]^2X, [SU3]^2X):')
print(' sixteen, empty state as singlet:', rows(half))
print(' fifteen:', rows([S for S in half if S != frozenset()]))
print(' full state as the singlet:', rows([S for S in half if S != frozenset()] + [full]))
print(' tr N on sixteen / fifteen:', sum(len(S) for S in half), sum(len(S) for S in half if S))
