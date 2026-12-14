"""The stored two doublets (even elements of Cl(3,0), weak bivectors on the left, hypercharge y e12 on the right)
with a polynomial potential; builds eng.Model."""
import sys
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA
from eng import Model

SQ3 = (1, 1, 1)
E = [GA.gen(i) for i in range(3)]


def m3(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = GA.mul(r, x, SQ3)
    return r


E12, E02, E01 = m3(E[1], E[2]), m3(E[0], E[2]), m3(E[0], E[1])
EVEN = [GA.sc(1), E12, E02, E01]
TW = [GA.scal(F(1, 2), E12), GA.scal(F(1, 2), m3(E[2], E[0])), GA.scal(F(1, 2), E01)]


def coords(x):
    """Coordinates of an even element in the basis 1, e12, e02, e01 (orthonormal for <~phi psi>_0)."""
    out = []
    for b in EVEN:
        out.append(GA.mul(GA.reverse(b), x, SQ3).get((), F(0)) if isinstance(x, dict) else None)
    return out


def lmat(T):
    cols = [coords(m3(T, b)) for b in EVEN]
    return [[cols[j][i] for j in range(4)] for i in range(4)]


def rmat(T):
    cols = [coords(m3(b, T)) for b in EVEN]
    return [[cols[j][i] for j in range(4)] for i in range(4)]


def block2(M):
    n = len(M)
    Z = [[F(0)] * (2 * n) for _ in range(2 * n)]
    for i in range(n):
        for j in range(n):
            Z[i][j] = M[i][j]
            Z[n + i][n + j] = M[i][j]
    return Z


LT = [lmat(T) for T in TW]                 # unit-normalised weak generators on one doublet
JR = rmat(E12)                             # the complex structure: right multiplication by e12


# --- polynomial in 8 real variables: dict exps -> Fraction
def qadd(a, b):
    r = dict(a)
    for e, c in b.items():
        r[e] = r.get(e, 0) + c
        if not r[e]:
            del r[e]
    return r


def qmul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            r[e] = r.get(e, 0) + c1 * c2
            if not r[e]:
                del r[e]
    return r


def qscal(c, a):
    return {e: F(c) * x for e, x in a.items()} if c else {}


def qvar(i, n=8):
    e = [0] * n
    e[i] = 1
    return {tuple(e): F(1)}


def qconst(c, n=8):
    return {(0,) * n: F(c)} if c else {}


def qform(M, off):
    """phi_d^T M phi_d for doublet d at offset off (4 variables)."""
    r = {}
    for i in range(4):
        for j in range(4):
            if M[i][j]:
                r = qadd(r, qscal(M[i][j], qmul(qvar(off + i), qvar(off + j))))
    return r


def qderiv(p, i):
    r = {}
    for e, c in p.items():
        if e[i]:
            e2 = list(e)
            e2[i] -= 1
            r[tuple(e2)] = c * e[i]
    return r


def qshift_derivs(p, v):
    """All derivatives at the point v up to order 4: grad, hess, third, fourth."""
    n = len(v)

    def ev(q):
        tot = F(0)
        for e, c in q.items():
            t = c
            for i in range(n):
                if e[i]:
                    t *= F(v[i]) ** e[i]
            tot += t
        return tot
    d1 = [qderiv(p, i) for i in range(n)]
    grad = [ev(q) for q in d1]
    d2 = [[qderiv(d1[i], j) for j in range(n)] for i in range(n)]
    hess = [[ev(d2[i][j]) for j in range(n)] for i in range(n)]
    d3 = [[[qderiv(d2[i][j], k) for k in range(n)] for j in range(n)] for i in range(n)]
    t3 = [[[ev(d3[i][j][k]) for k in range(n)] for j in range(n)] for i in range(n)]
    t4 = [[[[ev(qderiv(d3[i][j][k], l)) for l in range(n)] for k in range(n)] for j in range(n)] for i in range(n)]
    return grad, hess, t3, t4


def invariants():
    """n1 = |phi1|^2, n2 = |phi2|^2, mu_j (j = 1, 2, 3), mu_Y as polynomials in the eight components."""
    I4m = [[F(int(i == j)) for j in range(4)] for i in range(4)]
    n1, n2 = qform(I4m, 0), qform(I4m, 4)
    mus = []
    for T in LT:
        JT = [[sum(JR[i][k] * T[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
        mus.append(qadd(qscal(F(1, 2), qform(JT, 0)), qscal(F(-1, 2), qform(JT, 4))))
    muY = qadd(qscal(F(1, 4), n1), qscal(F(-1, 4), n2))
    return n1, n2, mus, muY


def dterm(g, gp, zeta):
    n1, n2, mus, muY = invariants()
    V = {}
    for mu in mus:
        V = qadd(V, qscal(F(g) ** 2 / 2, qmul(mu, mu)))
    d = qadd(muY, qconst(-F(zeta)))
    return qadd(V, qscal(F(gp) ** 2 / 2, qmul(d, d)))


def build(g, gp, v1, v2, Vpoly=None, y=F(1, 2)):
    g, gp, v1, v2 = F(g), F(gp), F(v1), F(v2)
    theta = [[[g * x for x in row] for row in block2(L)] for L in LT]
    theta.append([[gp * F(y) * x for x in row] for row in block2(JR)])
    f = [[[F(0)] * 4 for _ in range(4)] for _ in range(4)]
    # structure constants from [theta_a, theta_b] = f_abc theta_c on the weak block
    for a in range(3):
        for b in range(3):
            A, B = theta[a], theta[b]
            C = [[sum(A[i][k] * B[k][j] - B[i][k] * A[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
            for c in range(3):
                # coefficient: C = sum f_abc theta_c ; theta_c orthogonal under trace
                num = sum(C[i][j] * theta[c][i][j] for i in range(8) for j in range(8))
                den = sum(theta[c][i][j] ** 2 for i in range(8) for j in range(8))
                f[a][b][c] = num / den
            R = [[C[i][j] - sum(f[a][b][c] * theta[c][i][j] for c in range(3)) for j in range(8)] for i in range(8)]
            assert all(x == 0 for r in R for x in r)
    v = [v1, 0, 0, 0, v2, 0, 0, 0]
    if Vpoly is None:
        zeta = (g * g + gp * gp) * (v1 * v1 - v2 * v2) / (4 * gp * gp)
        Vpoly = dterm(g, gp, zeta)
    grad, hess, t3, t4 = qshift_derivs(Vpoly, v)
    md = Model(f, theta, v, hess, t3, t4)
    md.grad = grad
    return md
