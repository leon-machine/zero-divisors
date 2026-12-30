"""Scratch: two spacelike records on the stored state rho_u, u = -1/2, stored settings. Exact arithmetic."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from functools import reduce
from itertools import product
import GA

ONE = GA.sc(F(1))
SQ = (1, -1, 1, -1)
E = [GA.gen(0), GA.gen(2)]
FF = [GA.gen(1), GA.gen(3)]
def mul(*xs): return reduce(lambda a, b: GA.mul(a, b, SQ), xs)
def dagger(x):
    r = GA.reverse(x)
    return {b: (c if sum(1 for i in b if i % 2 == 1) % 2 == 0 else -c) for b, c in r.items()}
def s0(x): return x.get((), F(0))
PAR = [mul(FF[k], E[k]) for k in range(2)]
A = [E[0], PAR[0]]
B = [mul(E[1], PAR[0]), PAR[1]]
IB = mul(B[0], B[1])
RHO0 = GA.scal(F(1, 4), mul(GA.add(ONE, mul(A[0], B[0])), GA.sub(ONE, mul(A[1], B[1]))))
def rho_of(u):
    y = GA.add(ONE, GA.scal(F(u), IB))
    return GA.scal(1 / (1 + F(u) * F(u)), mul(y, RHO0, dagger(y)))
def val(rho, x): return s0(mul(rho, x)) / s0(rho)
def proj(X, s): return GA.scal(F(1, 2), GA.add(ONE, GA.scal(F(s), X)))

for u in (F(0), F(-1, 2), F(-2, 5)):
    rho = rho_of(u)
    print('u', u, 'marg A', [val(rho, a) for a in A], 'marg B', [val(rho, b) for b in B])
    Eij = [[val(rho, mul(A[i], B[j])) for j in range(2)] for i in range(2)]
    print('  E', Eij, 'S', Eij[0][0] + Eij[0][1] + Eij[1][0] - Eij[1][1])
    for i in range(2):
        for j in range(2):
            assert GA.eq(mul(A[i], B[j]), mul(B[j], A[i]))
            for a in (1, -1):
                for b in (1, -1):
                    Fa, Gb = proj(A[i], a), proj(B[j], b)
                    w = val(rho, mul(Fa, Gb))
                    assert w == (1 + a * b * Eij[i][j]) / 4
                    assert val(rho, mul(Fa, Gb, Fa)) == w == val(rho, mul(Gb, Fa, Gb))

def measure(region_fn, cuts_x, cuts_y):
    """Exact measure of {(x,y) in [0,1)^2 : region_fn(x,y)} for a function constant on the rectangles cut by the cuts."""
    xs = sorted(set([F(0), F(1)] + list(cuts_x)))
    ys = sorted(set([F(0), F(1)] + list(cuts_y)))
    tot = F(0)
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            if region_fn((x0 + x1) / 2, (y0 + y1) / 2):
                tot += (x1 - x0) * (y1 - y0)
    return tot

def seq_rule(pA, pB, pBgA, pAgB):
    """thresholds: pA = P(a=+), pBgA[a] = P(b=+|a), etc. Returns the two orders, in both assignments."""
    def own_AB(x, y):
        a = 1 if x < pA else -1
        b = 1 if y < pBgA[a] else -1
        return a, b
    def own_BA(x, y):
        b = 1 if y < pB else -1
        a = 1 if x < pAgB[b] else -1
        return a, b
    def sh_AB(x, y):
        return own_AB(x, y)
    def sh_BA(x, y):
        b = 1 if x < pB else -1
        a = 1 if y < pAgB[b] else -1
        return a, b
    return own_AB, own_BA, sh_AB, sh_BA

rho = rho_of(F(-1, 2))
print('--- order dependence, rho_{-1/2}')
for i in range(2):
    for j in range(2):
        w = {(a, b): val(rho, mul(proj(A[i], a), proj(B[j], b))) for a in (1, -1) for b in (1, -1)}
        pA = w[(1, 1)] + w[(1, -1)]; pB = w[(1, 1)] + w[(-1, 1)]
        pBgA = {a: w[(a, 1)] / (w[(a, 1)] + w[(a, -1)]) for a in (1, -1)}
        pAgB = {b: w[(1, b)] / (w[(1, b)] + w[(-1, b)]) for b in (1, -1)}
        cuts = [pA, pB] + list(pBgA.values()) + list(pAgB.values())
        oAB, oBA, sAB, sBA = seq_rule(pA, pB, pBgA, pAgB)
        # reproduce the weights
        for rule in (oAB, oBA, sAB, sBA):
            for ab in w:
                assert measure(lambda x, y: rule(x, y) == ab, cuts, cuts) == w[ab], (i, j, ab)
        d_own = measure(lambda x, y: oAB(x, y) != oBA(x, y), cuts, cuts)
        d_sh = measure(lambda x, y: sAB(x, y) != sBA(x, y), cuts, cuts)
        Eij = w[(1, 1)] + w[(-1, -1)] - w[(1, -1)] - w[(-1, 1)]
        print('settings', i + 1, j + 1, 'E', Eij, 'own', d_own, 'pred', abs(Eij) * (2 - abs(Eij)) / 2, 'shared', d_sh, 'pred', (1 - Eij) / 2)

# finite n: the rule of clause (v), n rungs per event
def ceil_frac(q):
    return -((-q.numerator) // q.denominator)
print('--- finite n, own rungs / shared, settings (1,1) E = 3/5 and (2,2) E = -3/5')
for (i, j) in ((0, 0), (0, 1), (1, 1)):
    w = {(a, b): val(rho, mul(proj(A[i], a), proj(B[j], b))) for a in (1, -1) for b in (1, -1)}
    pA = w[(1, 1)] + w[(1, -1)]; pB = w[(1, 1)] + w[(-1, 1)]
    pBgA = {a: w[(a, 1)] / (w[(a, 1)] + w[(a, -1)]) for a in (1, -1)}
    pAgB = {b: w[(1, b)] / (w[(1, b)] + w[(-1, b)]) for b in (1, -1)}
    Eij = w[(1, 1)] + w[(-1, -1)] - w[(1, -1)] - w[(-1, 1)]
    for n in range(1, 8):
        N = 2 ** n
        oAB, oBA, sAB, sBA = seq_rule(pA, pB, pBgA, pAgB)
        d_own = sum(1 for kx in range(N) for ky in range(N) if oAB(F(kx, N), F(ky, N)) != oBA(F(kx, N), F(ky, N)))
        d_sh = sum(1 for kx in range(N) for ky in range(N) if sAB(F(kx, N), F(ky, N)) != sBA(F(kx, N), F(ky, N)))
        cp = ceil_frac(N * (1 + abs(Eij)) / 2); cm = ceil_frac(N * (1 - abs(Eij)) / 2)
        closed_own = 2 * (N * N // 4 - cm * (N - cp))
        print(' ', (i + 1, j + 1), 'n', n, 'own', d_own, F(d_own, N * N), 'closed', closed_own, 'shared', d_sh, F(d_sh, N * N))
