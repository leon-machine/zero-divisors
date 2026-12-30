"""Scratch: KA2 (clutching), KA4 (extra generators), KA5 (I, I(x)J), KA7 (m = 3), the frame of the extension."""
import sys, time
from fractions import Fraction as F
W = '/home/claude/zero-divisors/colony/runs/2026-12-30-decidable/work/WA/'
sys.path.insert(0, W)
from modlib import ideal_matrices, IDEM
import GA

def mm(A, B):
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(r, c) if a and b) for c in Bt] for r in A]
def madd(A, B): return [[a + b for a, b in zip(r, s)] for r, s in zip(A, B)]
def mscal(c, A): return [[c * a for a in r] for r in A]
def ident(d): return [[1 if i == j else 0 for j in range(d)] for i in range(d)]
def zero(d): return [[0] * d for _ in range(d)]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def T(A): return [list(r) for r in zip(*A)]
def lin(coeffs, mats):
    out = zero(len(mats[0]))
    for c, m in zip(coeffs, mats):
        if c: out = madd(out, mscal(c, m))
    return out
def prod(ms):
    out = ms[0]
    for m in ms[1:]: out = mm(out, m)
    return out
def rank(M): return GA.rank_of_vectors([[F(x) for x in r] for r in M]) if M else 0

def sphere_point(seed):
    """stereographic: rational unit vector of R^{len+1} with last coordinate (|s|^2-1)/(|s|^2+1)."""
    s = [F(x) for x in seed]; q = sum(x * x for x in s)
    return [2 * x / (q + 1) for x in s] + [(q - 1) / (q + 1)]

def n_extra(mats):
    """dimension of the space of symmetric maps anticommuting with every generator (exact linear system)."""
    d = len(mats[0])
    idx = [(i, j) for i in range(d) for j in range(i, d)]
    rows = []
    for E in mats:
        # (E X + X E)_{ab} = sum_c E_ac X_cb + X_ac E_cb
        for a in range(d):
            for b in range(d):
                row = {}
                for c in range(d):
                    if E[a][c]:
                        k = (min(c, b), max(c, b)); row[k] = row.get(k, 0) + E[a][c]
                    if E[c][b]:
                        k = (min(a, c), max(a, c)); row[k] = row.get(k, 0) + E[c][b]
                r = [F(row.get(k, 0)) for k in idx]
                if any(r): rows.append(r)
    return len(idx) - GA.rank_of_vectors(rows)

for m in range(1, 10):
    d, mats = ideal_matrices(m, IDEM[m])
    t = time.time()
    ne = n_extra(mats)
    # does the module of Cl(m+1,0) of the same dimension exist?
    d1, mats1 = ideal_matrices(m + 1, IDEM[m + 1])
    print('m', m, 'd_m', d, 'd_{m+1}', d1, 'dim of symmetric anticommuting maps on the least module:', ne, round(time.time() - t, 1), 's')

# frame of the extension: on the least ideal of Cl(m+1,0) for m = 4, 6, 7, 8, R(x) = 1 + x e_{m+1}
for m in (4, 6, 7, 8, 12):
    d, mats = ideal_matrices(m + 1, IDEM[m + 1])
    okall = True
    for seed in ([1] * (m - 1), [F(1, 2), -3] + [0] * (m - 3), list(range(m - 1)), [0] * (m - 1)):
        x = sphere_point(seed)
        X = lin(x, mats[:m]); E = mats[m]
        R = madd(ident(d), mm(X, E))
        ok = mm(R, E) == mm(X, R)                       # R e R^{-1} = x
        ok = ok and mm(T(R), R) == mscal(2, ident(d))   # R/sqrt2 orthogonal
        okall = okall and ok
    xoff = [F(1, 2)] + [0] * (m - 1)
    X = lin(xoff, mats[:m]); R = madd(ident(d), mm(X, mats[m]))
    print('m', m, 'frame R(x) carries E_{m+1} to x at 4 rational points:', okall, '; off the sphere fails:', mm(R, mats[m]) != mm(X, R))

# KA2: clutching on several modules
def clutch_test(m, mats, seeds):
    d = len(mats[0]); Em = mats[m - 1]; E1 = mats[0]
    Pp = madd(ident(d), Em)                 # 2 * projector on P_+
    ok = True
    for seed in seeds:
        u = sphere_point(seed) + [0]        # equator point in R^m
        assert sum(c * c for c in u) == 1
        U = lin(u, mats)
        piu = madd(ident(d), U)             # 2 pi(u)
        g = mm(U, E1)
        ok = ok and mm(g, Em) == mm(Em, g)                       # preserves P_+
        ok = ok and mm(mm(piu, E1), Pp) == mm(mm(piu, g), Pp)    # south frame = north frame after u e_1
        ok = ok and mm(T(g), g) == ident(d)
    return ok
for m in range(2, 11):
    d, mats = ideal_matrices(m, IDEM[m])
    seeds = [[0] * (m - 2), [1] * (m - 2), [F(2, 3), -1] + [0] * (m - 4) if m >= 4 else [F(2, 3)] * (m - 2), list(range(1, m - 1))]
    print('m', m, 'clutching function is u e_1 on P_+:', clutch_test(m, mats, seeds))

# frames: Gram of pi(x)v, v in P_+, is (1 + x_m)/2 Gram(v)
for m in (3, 5, 6, 9):
    d, mats = ideal_matrices(m, IDEM[m]); Em = mats[m - 1]; E1 = mats[0]
    Pp = mscal(F(1, 2), madd(ident(d), Em)); Pm = mscal(F(1, 2), madd(ident(d), mscal(-1, Em)))
    ok = True
    for seed in ([1] * (m - 1), [F(1, 2), -3] + [0] * (m - 3), [0] * (m - 1), [F(1,3)] * (m - 1)):
        x = sphere_point(seed); X = lin(x, mats); pi = mscal(F(1, 2), madd(ident(d), X))
        N = mm(pi, Pp); S = mm(pi, mm(E1, Pp))
        ok = ok and mm(T(N), N) == mscal((1 + x[-1]) / 2, Pp) and mm(T(S), S) == mscal((1 - x[-1]) / 2, Pp)
        ok = ok and mm(X, N) == N and mm(X, S) == S
    print('m', m, 'north/south frames have Gram (1 +- x_m)/2:', ok)

# KA5
for m in (2, 4, 6, 8, 10, 12):
    d, mats = ideal_matrices(m, IDEM[m]); I = prod(mats)
    if m % 4 == 0:
        print('m', m, 'I symmetric square one anticommuting:', T(I) == I, mm(I, I) == ident(d), all(mm(I, e) == mscal(-1, mm(e, I)) for e in mats))
    else:
        # I (x) J on two copies
        Z = zero(d)
        def blk(a, b, c, e): return [ra + rb for ra, rb in zip(a, b)] + [rc + re for rc, re in zip(c, e)]
        EJ = blk(Z, mscal(-1, I), I, Z)
        gens2 = [blk(e, Z, Z, e) for e in mats]
        print('m', m, 'I(x)J symmetric square one anticommuting on two copies:', T(EJ) == EJ, mm(EJ, EJ) == ident(2 * d),
              all(mm(EJ, e) == mscal(-1, mm(e, EJ)) for e in gens2))

# KA7: m = 3 clutching matrix in the stored basis p, e1e2 p of P_+
d, mats = ideal_matrices(3, IDEM[3])
print('m=3 basis order: reps are blades', [A for A in GA.all_blades(3)][:8])
E1, E2, E3 = mats
for (a, b) in [(2, 1), (1, 1), (-1, 2)]:
    c = F(a * a - b * b, a * a + b * b); s = F(2 * a * b, a * a + b * b)
    g = mm(lin([c, s, 0], mats), E1)
    # P_+ of e3: find basis vectors with E3 = +1
    plus = [i for i in range(d) if E3[i][i] == 1]
    print('  angle (c,s)=', c, s, 'P_+ index', plus, 'g on P_+ =', [[g[i][j] for j in plus] for i in plus])
