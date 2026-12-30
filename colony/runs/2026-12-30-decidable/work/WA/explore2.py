"""Scratch: KA1, KA2, KA3, KA5, KA7 on the pickled least modules (integer matrices)."""
import sys, time, pickle
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA
W = '/home/claude/zero-divisors/colony/runs/2026-12-30-decidable/work/WA/'
MODS = pickle.load(open(W + 'mods.pkl', 'rb'))

def mm(A, B):
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(r, c) if a and b) for c in Bt] for r in A]
def madd(A, B): return [[a + b for a, b in zip(r, s)] for r, s in zip(A, B)]
def msub(A, B): return [[a - b for a, b in zip(r, s)] for r, s in zip(A, B)]
def mscal(c, A): return [[c * a for a in r] for r in A]
def ident(d): return [[F(1) if i == j else F(0) for j in range(d)] for i in range(d)]
def zero(d): return [[F(0)] * d for _ in range(d)]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def T(A): return [list(r) for r in zip(*A)]
def lin(coeffs, mats):
    d = len(mats[0])
    out = zero(d)
    for c, m in zip(coeffs, mats):
        if c:
            out = madd(out, mscal(F(c), m))
    return out
def prod(ms):
    out = ms[0]
    for m in ms[1:]:
        out = mm(out, m)
    return out
def det(rows):
    m = [[F(x) for x in r] for r in rows]
    n = len(m); d = F(1)
    for c in range(n):
        p = next((i for i in range(c, n) if m[i][c] != 0), None)
        if p is None: return F(0)
        if p != c:
            m[c], m[p] = m[p], m[c]; d = -d
        d *= m[c][c]
        for i in range(c + 1, n):
            f = m[i][c] / m[c][c]
            if f:
                m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    return d

def alt_product(Bs):
    """sum over permutations sgn(s) B_s1 ... B_sn, by subsets."""
    n = len(Bs)
    d = len(Bs[0])
    memo = {(): ident(d)}
    def rec(S):
        if S in memo: return memo[S]
        out = zero(d)
        for pos, i in enumerate(S):
            rest = S[:pos] + S[pos + 1:]
            term = mm(Bs[i], rec(rest))
            out = madd(out, term) if pos % 2 == 0 else msub(out, term)
        memo[S] = out
        return out
    return rec(tuple(range(n)))

def pseudoscalar(mats):
    return prod(mats)

for m in range(2, 11):
    mats = MODS[m]; d = len(mats[0])
    I = pseudoscalar(mats)
    I2 = mm(I, I)
    sgn = I2[0][0]
    print('m', m, 'd', d, 'I^2 =', sgn, 'I sym', T(I) == I, 'I antisym', T(I) == mscal(-1, I), 'tr I', tr(I),
          'central', all(mm(I, e) == mm(e, I) for e in mats), 'anticomm', all(mm(I, e) == mscal(-1, mm(e, I)) for e in mats))
    # pole e_m, P_+ projector
    Em, E1 = mats[m - 1], mats[0]
    Pp = mscal(F(1, 2), madd(ident(d), Em))
    print('   rank P_+ =', tr(Pp), ' tr_{P_+} I =', tr(mm(Pp, I)), ' tr_{P_+}(E_1...E_{m-1}) =', tr(mm(Pp, prod(mats[:m - 1]))))

# KA1: top power for m = 5, 9 (and 3, 7 for the trace zero), at integer points
def top_power(m, u, tang):
    mats = MODS[m]; d = len(mats[0])
    E1 = mats[0]
    U = lin(list(u) + [0], mats)
    Bs = [prod([E1, U, lin(list(a) + [0], mats), E1]) for a in tang]
    return alt_product(Bs)

def test_top(m, u, tang):
    mats = MODS[m]; d = len(mats[0]); n = m - 2
    q = sum(x * x for x in u)
    assert all(sum(x * y for x, y in zip(u, a)) == 0 for a in tang)
    t = time.time()
    Om = top_power(m, u, tang)
    dt = det([list(u)] + [list(a) for a in tang])
    E = prod(mats[:m - 1])
    k = (n - 1) // 2
    fact = 1
    for j in range(1, n + 1): fact *= j
    pred = mscal(F((-1) ** (k + 1) * q ** k * fact) * dt, E)
    Pp = mscal(F(1, 2), madd(ident(d), mats[m - 1]))
    print('m', m, 'u', u, 'q', q, 'det', dt, 'Omega == pred:', Om == pred, 'tr_{P_+} Omega =', tr(mm(Pp, Om)), round(time.time() - t, 2), 's')

test_top(5, (1, 0, 0, 0), [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)])
test_top(5, (1, 2, 2, 4), [(2, -1, 0, 0), (0, 0, 2, -1), (4, 8, -5, -10 + 5)]) if False else None
# integer point with integer tangent vectors (not orthonormal): u = (1,2,2,4), |u|^2 = 25
test_top(5, (1, 2, 2, 4), [(2, -1, 0, 0), (0, 1, -1, 0), (0, 0, 2, -1)])
test_top(5, (2, 3, 6, 0), [(3, -2, 0, 0), (0, 2, -1, 0), (0, 0, 0, 5)])
test_top(3, (3, 4), [(4, -3)])
test_top(7, (1, 0, 0, 0, 0, 0), [tuple(1 if j == i else 0 for j in range(6)) for i in range(1, 6)])
test_top(9, (1,) + (0,) * 7, [tuple(1 if j == i else 0 for j in range(8)) for i in range(1, 8)])
test_top(9, (1, 2, 2, 4, 0, 0, 0, 0), [(2, -1, 0, 0, 0, 0, 0, 0), (0, 1, -1, 0, 0, 0, 0, 0), (0, 0, 2, -1, 0, 0, 0, 0),
                                       (0, 0, 0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, -1, 0, 3), (0, 0, 0, 0, 0, 0, 2, 0), (0, 0, 0, 0, 0, 0, 1, 1)])
