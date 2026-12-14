"""Scratch: the Dirac loops of a quark-like doublet with chiral generators and an equivariant Yukawa map."""
import sys
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA
from model import build

SQ = (1, -1, -1, -1, 1)
G4 = [GA.gen(i) for i in range(4)]
EX = GA.gen(4)


def mul(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = GA.mul(r, x, SQ)
    return r


I4 = mul(*G4)
I5 = mul(I4, EX)
RB = [GA.sc(1), I5, EX, mul(I5, EX)]          # basis of the commutative ring R = span{1, I5, e, I5 e}
RKEY = [tuple(sorted(next(iter(b)))) for b in RB]


def rcoords(x):
    out = []
    for b in RB:
        key = next(iter(b))
        out.append(x.get(key, F(0)) / b[key])
    assert GA.eq(x, GA.add(*[GA.scal(c, b) for c, b in zip(out, RB)]))
    return out


RT = [[rcoords(mul(RB[r], RB[s])) for s in range(4)] for r in range(4)]     # multiplication table


def rmul(x, y):
    out = [F(0)] * 4
    for r in range(4):
        if x[r]:
            for s in range(4):
                if y[s]:
                    for t in range(4):
                        if RT[r][s][t]:
                            out[t] += x[r] * y[s] * RT[r][s][t]
    return out


def rtil(x):                                   # e -> -e
    return [x[0], x[1], -x[2], -x[3]]


def rm_mul(A, B):
    n = len(A)
    out = [[[F(0)] * 4 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                p = rmul(A[i][k], B[k][j])
                out[i][j] = [a + b for a, b in zip(out[i][j], p)]
    return out


def rm_lin(*terms):
    n = len(terms[0][1])
    out = [[[F(0)] * 4 for _ in range(n)] for _ in range(n)]
    for c, A in terms:
        for i in range(n):
            for j in range(n):
                out[i][j] = [a + F(c) * b for a, b in zip(out[i][j], A[i][j])]
    return out


def rm_til(A):
    return [[rtil(x) for x in row] for row in A]


def gauss(rows, ncols):
    """Row-reduce; returns (pivots, reduced rows)."""
    rows = [list(r) for r in rows if any(r)]
    piv = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                fct = rows[i][c]
                rows[i] = [x - fct * y for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
        if r == len(rows):
            break
    return piv, rows[:r]


def kernel(rows, ncols):
    piv, red = gauss(rows, ncols)
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for fc in free:
        vec = [F(0)] * ncols
        vec[fc] = F(1)
        for r, pc in enumerate(piv):
            vec[pc] = -red[r][fc]
        out.append(vec)
    return out


def generators(g, gp, eps=1, epsY=-1, YL=F(1, 6), YU=F(2, 3), YD=F(-1, 3)):
    """T_a = T^R P_R + T^L P_L as 2x2 matrices over R; returns list of four."""
    g, gp = F(g), F(gp)
    h = F(1, 2)
    one, i5, e, i5e = [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]
    PR = [h, 0, h, 0]
    PL = [h, 0, -h, 0]

    def el(re, im):                     # re + im * (eps I5)
        return [F(re), F(im) * eps, 0, 0]
    z = [F(0)] * 4
    TL = [[[el(0, g * h), z], [z, el(0, -g * h)]],              # I sigma_3 / 2
          [[z, el(0, g * h)], [el(0, g * h), z]],              # I sigma_1 / 2
          [[z, el(g * h, 0)], [el(-g * h, 0), z]],             # I sigma_2 / 2 (real)
          [[[0, epsY * gp * YL, 0, 0], z], [z, [0, epsY * gp * YL, 0, 0]]]]
    TR = [[[z, z], [z, z]]] * 3 + [[[[0, epsY * gp * YU, 0, 0], z], [z, [0, epsY * gp * YD, 0, 0]]]]
    out = []
    for a in range(4):
        out.append([[[x + y for x, y in zip(rmul(TR[a][i][j], PR), rmul(TL[a][i][j], PL))] for j in range(2)]
                    for i in range(2)])
    return out


def yukawa_space(md, T):
    """Kernel of M(theta_a Z) = T~_a M(Z) - M(Z) T_a: basis as lists over i of 2x2 R-matrices."""
    ns = md.ns
    nun = ns * 16

    def unit(n):
        Ms = [[[[F(0)] * 4 for _ in range(2)] for _ in range(2)] for _ in range(ns)]
        i, rest = divmod(n, 16)
        r, rest = divmod(rest, 8)
        c, t = divmod(rest, 4)
        Ms[i][r][c][t] = F(1)
        return Ms

    def resid(Ms):
        out = []
        for a in range(4):
            Tt = rm_til(T[a])
            for i in range(ns):
                lhs = rm_lin(*[(md.theta[a][j][i], Ms[j]) for j in range(ns)])
                rhs = rm_lin((1, rm_mul(Tt, Ms[i])), (-1, rm_mul(Ms[i], T[a])))
                for r in range(2):
                    for c in range(2):
                        out.extend([x - y for x, y in zip(lhs[r][c], rhs[r][c])])
        return out
    cols = [resid(unit(n)) for n in range(nun)]
    rows = [[cols[n][q] for n in range(nun)] for q in range(len(cols[0]))]
    ker = kernel(rows, nun)
    basis = []
    for vec in ker:
        Ms = [[[[vec[i * 16 + r * 8 + c * 4 + t] for t in range(4)] for c in range(2)] for r in range(2)]
              for i in range(ns)]
        basis.append(Ms)
    return basis


if __name__ == '__main__':
    g, gp = F(3, 5), F(4, 5)
    md = build(g, gp, 1, 2)
    for eps in (1, -1):
        for epsY in (1, -1):
            T = generators(g, gp, eps, epsY)
            # commutators
            okc = True
            for a in range(4):
                for b in range(4):
                    C = rm_lin((1, rm_mul(T[a], T[b])), (-1, rm_mul(T[b], T[a])))
                    Rr = rm_lin(*[(md.f[a][b][c], T[c]) for c in range(4)])
                    okc = okc and C == Rr
            basis = yukawa_space(md, T)
            # M(v) for each basis element
            Mv = [rm_lin(*[(md.v[i], B[i]) for i in range(8)]) for B in basis]
            print('eps', eps, 'epsY', epsY, 'rep ok', okc, 'dim', len(basis))
            for B in Mv:
                print('   ', [[tuple(str(x) for x in B[r][c]) for c in range(2)] for r in range(2)])
