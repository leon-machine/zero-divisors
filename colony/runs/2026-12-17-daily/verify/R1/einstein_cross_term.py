"""Referee R1: Einstein's cross term recomputed from the definition of the Einstein map
(obj.synthesis.gtg-flat-spacetime-gauge-fields), without the entity's functions and without lib/gtg.py.

Fields are elements of the truncated ring Q[eps, A, B]/(eps^3, A^{amax+1}, B^{bmax+1}) with
multivector coefficients (GA.py dicts); A = e^{k1.x}, B = e^{l.x} are formal exponentials, so
e_nu . grad acts on A^i B^j as multiplication by (i k1 + j l) . e_nu.  Omega is solved order by order
from the torsion equation  sum_nu g^nu ^ (d_nu g^mu + Omega(e_nu) . g^mu) = 0,  g^mu = hb^T(e^mu);
R(a^b) = a.grad Omega(b) - b.grad Omega(a) + Omega(a) x Omega(b); calR(B) = -R(hb(B));
calR(b) = sum_a e^a . calR(e_a ^ b); G(b) = calR(b) - b calR / 2.  Exact Fractions only.
"""
import sys
from fractions import Fraction as F
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import GA
from GA import add, mul, scal, sub

S = GA.sig(1, 3)
D = 4
ETA = [1, -1, -1, -1]
E = [GA.gen(i) for i in range(D)]
EUP = [scal(ETA[i], E[i]) for i in range(D)]


def vec(c):
    return add(*[scal(F(x), E[i]) for i, x in enumerate(c)] + [{}])


def g(x, r):
    return {b: v for b, v in x.items() if len(b) == r}


def dot(a, b):
    return mul(a, b, S).get((), F(0))


def wedge(a, b):          # vectors
    return g(scal(F(1, 2), sub(mul(a, b, S), mul(b, a, S))), 2)


def comm(X, Y):
    return scal(F(1, 2), sub(mul(X, Y, S), mul(Y, X, S)))


def outer(x, y):          # wedge of general multivectors (only vector ^ vector and vector ^ bivector used)
    out = {}
    for b1, c1 in x.items():
        for b2, c2 in y.items():
            s, b = GA.blade_mul(b1, b2, S)
            if len(b) == len(b1) + len(b2) and s:
                out[b] = out.get(b, F(0)) + c1 * c2 * s
    return {b: c for b, c in out.items() if c}


class Ring(object):
    def __init__(self, amax, bmax, emax=2):
        self.amax, self.bmax, self.emax = amax, bmax, emax


def fadd(*fs):
    out = {}
    for f in fs:
        for key, mv in f.items():
            out[key] = add(out.get(key, {}), mv)
    return {k: v for k, v in out.items() if v}


def fscal(c, f):
    return {k: scal(c, v) for k, v in f.items() if c}


def fbin(op, f1, f2, R):
    out = {}
    for (e1, i1, j1), x in f1.items():
        for (e2, i2, j2), y in f2.items():
            key = (e1 + e2, i1 + i2, j1 + j2)
            if key[0] > R.emax or key[1] > R.amax or key[2] > R.bmax:
                continue
            z = op(x, y)
            if z:
                out[key] = add(out.get(key, {}), z)
    return {k: v for k, v in out.items() if v}


def fderiv(f, nu, k1, l):
    """e_nu . grad"""
    out = {}
    for (e, i, j), x in f.items():
        c = i * dot(k1, E[nu]) + j * dot(l, E[nu])
        if c:
            out[(e, i, j)] = scal(c, x)
    return out


def const(mv):
    return {(0, 0, 0): mv} if mv else {}


def solve(M, rhs):
    n = len(M)
    A = [row[:] + [rhs[i]] for i, row in enumerate(M)]
    m = len(M[0])
    piv = []
    r = 0
    for c in range(m):
        p = next((i for i in range(r, n) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        inv = 1 / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(n):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    for i in range(r, n):
        assert A[i][m] == 0, "inconsistent torsion system"
    x = [F(0)] * m
    for i, c in enumerate(piv):
        x[c] = A[i][m]
    return x


BIV = [(a, b) for a in range(D) for b in range(a + 1, D)]


def L_matrix():
    """unknowns Omega_nu = sum w[nu, (a,b)] e_a e_b; equations sum_nu e^nu ^ (Omega_nu . e^mu), components."""
    cols = []
    for nu in range(D):
        for (a, b) in BIV:
            Om = {(a, b): F(1)}
            col = []
            for mu in range(D):
                t = outer(EUP[nu], g(comm(Om, EUP[mu]), 1))
                col += [t.get(bb, F(0)) for bb in BIV]
            cols.append(col)
    return [[cols[j][i] for j in range(len(cols))] for i in range(24)]


LM = L_matrix()


def einstein(Hmaps, k1, l, R):
    """Hmaps[a] = field: H1(e_a) (vector-valued), already carrying eps^1.  Returns G(e_b) fields."""
    hb = [fadd(const(E[a]), Hmaps[a]) for a in range(D)]
    # hb^T(e^mu) = sum_a e^a (hb(e_a) . e^mu)
    gup = []
    for mu in range(D):
        f = {}
        for a in range(D):
            comp = {k: {(): dot(v, EUP[mu])} for k, v in hb[a].items() if dot(v, EUP[mu])}
            f = fadd(f, {k: scal(c[()], EUP[a]) for k, c in comp.items()})
        gup.append(f)
    Om = [dict() for _ in range(D)]
    for order in range(1, R.emax + 1):
        res = []
        for mu in range(D):
            t = {}
            for nu in range(D):
                inner = fadd(fderiv(gup[mu], nu, k1, l), fbin(lambda X, v: g(comm(X, v), 1), Om[nu], gup[mu], R))
                t = fadd(t, fbin(outer, gup[nu], inner, R))
            res.append(t)
        keys = set(k for t in res for k in t if k[0] == order)
        for key in keys:
            rhs = []
            for mu in range(D):
                mv = res[mu].get(key, {})
                rhs += [-mv.get(bb, F(0)) for bb in BIV]
            w = solve(LM, rhs)
            for nu in range(D):
                mv = {bb: w[nu * 6 + s] for s, bb in enumerate(BIV) if w[nu * 6 + s]}
                if mv:
                    Om[nu] = fadd(Om[nu], {key: mv})
    # field strength on background planes
    def Rplane(a, b):
        return fadd(fderiv(Om[b], a, k1, l), fscal(-1, fderiv(Om[a], b, k1, l)), fbin(comm, Om[a], Om[b], R))
    RP = {(a, b): Rplane(a, b) for (a, b) in BIV}

    def Rof(Bf):     # R(sum c_ab e_a^e_b) = sum c_ab R(e_a^e_b), c_ab fields
        out = {}
        for (a, b) in BIV:
            coef = {k: {(): v[(a, b)]} for k, v in Bf.items() if v.get((a, b))}
            out = fadd(out, fbin(lambda s_, X: scal(s_[()], X), coef, RP[(a, b)], R))
        return out
    calR = {}
    for (a, b) in BIV:
        hbB = fbin(outer, hb[a], hb[b], R)
        calR[(a, b)] = fscal(-1, Rof(hbB))

    def calR_plane(a, b):
        if a == b:
            return {}
        if a < b:
            return calR[(a, b)]
        return fscal(-1, calR[(b, a)])
    Ric = []
    for bb in range(D):
        f = {}
        for a in range(D):
            f = fadd(f, fbin(lambda v, X: g(scal(F(1, 2), sub(mul(v, X, S), mul(X, v, S))), 1),
                             const(EUP[a]), calR_plane(a, bb), R))
        Ric.append(f)
    sc = {}
    for bb in range(D):
        sc = fadd(sc, fbin(lambda v, X: g(scal(F(1, 2), add(mul(v, X, S), mul(X, v, S))), 0), const(EUP[bb]), Ric[bb], R))
    G = [fadd(Ric[bb], fscal(F(-1, 2), fbin(lambda s, v: mul(s, v, S), sc, const(E[bb]), R))) for bb in range(D)]
    return G


def map_fields(Mfun, mono):
    """H(e_a) = Mfun(e_a) * monomial, Mfun a python function vector->vector (GA dict)."""
    return [{mono: Mfun(E[a])} if Mfun(E[a]) else {} for a in range(D)]


def Pmap(x):
    return lambda a: scal(dot(a, x), x)


def nplus(m1, m2):
    return lambda a: sub(scal(dot(a, m1), m1), scal(dot(a, m2), m2))


def ncross(m1, m2):
    return lambda a: add(scal(dot(a, m1), m2), scal(dot(a, m2), m1))


def pair_map_field(n, Gcoef):
    """<n, G> = sum_a n(e_a) . G(e^a), G given by its images G(e_b) (vectors) at a fixed monomial."""
    return sum(dot(n(E[a]), scal(ETA[a], Gcoef[a])) for a in range(D))
