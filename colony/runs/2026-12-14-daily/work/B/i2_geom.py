"""I2 scratch: spinor-module checks. Fock matrices over Fractions."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations, product
import GA


def fock(n):
    N = 1 << n
    def create(j):
        M = [[F(0)] * N for _ in range(N)]
        for s in range(N):
            if not (s >> j) & 1:
                sign = (-1) ** bin(s & ((1 << j) - 1)).count('1')
                M[s | (1 << j)][s] = F(sign)
        return M
    v = [create(j) for j in range(n)]
    w = [[list(r) for r in zip(*m)] for m in v]
    e = [madd(v[j], w[j]) for j in range(n)]
    f = [madd(v[j], w[j], -1) for j in range(n)]
    return e, f


def madd(A, B, c=1):
    return [[a + c * b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def mmul(A, B):
    Bt = list(zip(*B))
    return [[sum(a * b for a, b in zip(r, col) if a and b) for col in Bt] for r in A]


def mscal(c, A):
    return [[c * a for a in r] for r in A]


def lin(coeffs, mats):
    N = len(mats[0])
    out = [[F(0)] * N for _ in range(N)]
    for c, m in zip(coeffs, mats):
        if c:
            out = madd(out, m, F(c))
    return out


def kernel(M):
    """basis of the kernel of M (rows = equations)."""
    rows = [list(r) for r in M]
    ncol = len(rows[0])
    piv = []
    r = 0
    for c in range(ncol):
        p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        inv = 1 / rows[r][c]
        rows[r] = [x * inv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [x - fac * y for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
        if r == len(rows):
            break
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for fc in free:
        vct = [F(0)] * ncol
        vct[fc] = F(1)
        for i, pc in enumerate(piv):
            vct[pc] = -rows[i][fc]
        basis.append(vct)
    return basis


def apply(M, x):
    return [sum(a * b for a, b in zip(r, x) if a and b) for r in M]


def dotp(x, y):
    return sum(a * b for a, b in zip(x, y))


def four_modes():
    n = 4
    e, f = fock(n)
    N = 16
    even = [s for s in range(N) if bin(s).count('1') % 2 == 0]
    B = mmul(mmul(f[0], f[1]), mmul(f[2], f[3]))
    Bp = mmul(mmul(e[0], e[1]), mmul(e[2], e[3]))
    # B symmetric, B^2 = 1, preserves parity, trace zero on the even block
    sym = all(B[i][j] == B[j][i] for i in range(N) for j in range(N))
    sq = mmul(B, B) == [[F(int(i == j)) for j in range(N)] for i in range(N)]
    tr_even = sum(B[s][s] for s in even)
    print('B symmetric', sym, 'B^2=1', sq, 'trace on even block', tr_even)
    Beven = [[B[i][j] for j in even] for i in even]
    Bpeven = [[Bp[i][j] for j in even] for i in even]
    print('e1e2e3e4 = +-B on even block:', Bpeven == Beven, Bpeven == mscal(-1, Beven))
    print('signature of beta on the even block', GA.congruence_signature(Beven))
    gens = e + f   # e_j symmetric, f_j antisymmetric

    def emb(x8):
        v = [F(0)] * N
        for c, s in zip(x8, even):
            v[s] = c
        return v

    def annih(x8):
        """vectors v = sum a_i e_i + b_i f_i with v x = 0: kernel of the 16 x 8 system."""
        x = emb(x8)
        cols = [apply(g, x) for g in gens]
        M = [[cols[c][r] for c in range(8)] for r in range(N)]
        return kernel(M)

    def beta(x, y):
        return dotp(x, apply(Beven, y))

    # (2) null rays of beta are the vacua: annihilator of dimension 4; non-null rays: dimension 0
    samples = [(1, 0, 0, 0, 0, 0, 0, 0), (1, 1, 0, 0, 0, 0, 0, 0), (1, 0, 0, 0, 0, 0, 0, 1), (1, 2, 3, 0, 0, 0, 0, 0),
               (1, 2, 0, 1, 0, 3, 0, 0), (1, 1, 1, 1, 1, 1, 1, 1), (2, 1, 0, 0, 1, 0, 0, 0), (0, 1, 1, 0, 0, 0, 0, 0)]
    for x in samples:
        x = [F(c) for c in x]
        print('   x', [int(c) for c in x], 'beta(x,x)', beta(x, x), 'dim annihilator', len(annih(x)))
    return e, f, even, Beven, gens, annih, beta, emb


def mode_spaces(e, f, even, u, up):
    """U_w = ker(w) in the even block, w = (u + u')/2, u in V+, u' in V-."""
    N = 16
    wm = madd(lin(u, e), lin(up, f))
    M = [[wm[r][c] for c in even] for r in range(N)]
    return kernel(M)


if __name__ == '__main__':
    e, f, even, Beven, gens, annih, beta, emb = four_modes()
    # (1) for modes w: U_w has dimension 4, is beta-null, and U_{w^dagger} is its orthogonal complement
    modes = [((1, 0, 0, 0), (1, 0, 0, 0)), ((1, 1, 0, 0), (1, 0, 1, 0)), ((1, 2, 2, 0), (0, 0, 0, 3)),
             ((1, 1, 1, 1), (2, 0, 0, 0)), ((3, 4, 0, 0), (0, 5, 0, 0)), ((1, 2, 0, 2), (2, 2, 1, 0))]
    for u, up in modes:
        U = mode_spaces(e, f, even, u, up)
        Ud = mode_spaces(e, f, even, u, [-c for c in up])
        null = all(beta(x, y) == 0 for x in U for y in U)
        orth = all(dotp(x, y) == 0 for x in U for y in Ud)
        print('mode', u, up, 'dim U_w', len(U), 'beta-null', null, 'dim U_wdag', len(Ud), 'orthogonal', orth)
    # (3) L = U_w, L' = U_wdag for the first mode; P a 2-plane of L, P0 = its beta-annihilator in L'
    L = mode_spaces(e, f, even, (1, 0, 0, 0), (1, 0, 0, 0))
    Lp = mode_spaces(e, f, even, (1, 0, 0, 0), (-1, 0, 0, 0))
    planes = [((1, 0, 0, 0), (0, 1, 0, 0)), ((1, 1, 0, 0), (0, 1, 2, 0)), ((1, 2, 3, 4), (0, 1, -1, 2)),
              ((1, 0, 1, 0), (0, 1, 0, 3)), ((2, 1, 0, 1), (1, 0, 0, -1))]
    for c1, c2 in planes:
        P = [[sum(F(c) * x[i] for c, x in zip(cc, L)) for i in range(8)] for cc in (c1, c2)]
        # P0: b = sum t_j Lp_j with beta(b, P) = 0
        M = [[beta(lp, p) for lp in Lp] for p in P]
        ker = kernel(M)
        P0 = [[sum(t * x[i] for t, x in zip(tt, Lp)) for i in range(8)] for tt in ker]
        Wsp = P + P0
        # common annihilator in V of the four vectors
        rows = []
        for x in Wsp:
            xx = emb(x)
            cols = [[sum(a * b for a, b in zip(r, xx)) for r in g] for g in gens]
            rows += [[cols[c][r] for c in range(8)] for r in range(16)]
        ann = kernel(rows)
        a = ann[0] if ann else None
        nullq = None
        if a:
            nullq = sum(a[i] ** 2 for i in range(4)) - sum(a[4 + i] ** 2 for i in range(4))
        print('plane', c1, c2, 'dim P0', len(P0), 'dim common annihilator', len(ann), 'Q of it', nullq,
              'vector', [str(c) for c in a] if a else None)
