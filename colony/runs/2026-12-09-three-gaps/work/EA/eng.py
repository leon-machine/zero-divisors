"""Scratch engine: one-loop two-point functions of a spontaneously broken gauge theory with real scalars,
't Hooft-Feynman gauge, formal symbols (each derivative -> the leg's incoming momentum).  Exact (Fractions).
Momenta in the frame l = (l0, l1, 0, 0), k = (k0, 0, 0, 0); polynomials in (l0, l1, k0)."""
import sys
from fractions import Fraction as F
from itertools import permutations
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA

# ---------------------------------------------------------------- polynomials: dict {exponent tuple: Fraction}
NV = 3
Z0 = (0,) * NV


def P(c=0):
    c = F(c)
    return {Z0: c} if c else {}


def pv(i):
    e = [0] * NV
    e[i] = 1
    return {tuple(e): F(1)}


def padd(a, b):
    r = dict(a)
    for e, c in b.items():
        c2 = r.get(e, 0) + c
        if c2:
            r[e] = c2
        else:
            r.pop(e, None)
    return r


def pscal(c, a):
    c = F(c)
    return {e: c * x for e, x in a.items()} if c else {}


def psub(a, b):
    return padd(a, pscal(-1, b))


def pmul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items():
            e = tuple(x + y for x, y in zip(e1, e2))
            c = r.get(e, 0) + c1 * c2
            if c:
                r[e] = c
            else:
                r.pop(e, None)
    return r


def psum(xs):
    r = {}
    for x in xs:
        r = padd(r, x)
    return r


ETA = (1, -1, -1, -1)
L0, L1, K0 = pv(0), pv(1), pv(2)
LV = [L0, L1, P(0), P(0)]
KV = [K0, P(0), P(0), P(0)]


def vadd(u, w):
    return [padd(a, b) for a, b in zip(u, w)]


def vscal(c, u):
    return [pscal(c, a) for a in u]


def vdot(u, w):
    return psum(pscal(ETA[i], pmul(u[i], w[i])) for i in range(4))


def evec(mu):
    return [P(1) if i == mu else P(0) for i in range(4)]


ZV = [P(0)] * 4


# ---------------------------------------------------------------- model
class Model(object):
    """f[a][b][c] (couplings included), theta[a] (n x n antisymmetric, couplings included), vacuum v,
    V3[i][j][k], V4[i][j][k][l] derivatives of the potential at v, hess (n x n)."""

    def __init__(self, f, theta, v, hess, V3t, V4t):
        self.f, self.theta, self.v, self.hess, self.V3t, self.V4t = f, theta, v, hess, V3t, V4t
        self.ng, self.ns = len(f), len(v)
        ng, ns = self.ng, self.ns
        self.W = [[sum(theta[a][i][j] * v[j] for j in range(ns)) for i in range(ns)] for a in range(ng)]
        self.M2 = [[sum(self.W[a][i] * self.W[b][i] for i in range(ns)) for b in range(ng)] for a in range(ng)]
        self.Ms2 = [[hess[i][j] + sum(self.W[a][i] * self.W[a][j] for a in range(ng)) for j in range(ns)]
                    for i in range(ns)]

    def th(self, a, Zv):
        return [sum(self.theta[a][i][j] * Zv[j] for j in range(self.ns)) for i in range(self.ns)]


def sdot(a, b):
    return sum(x * y for x, y in zip(a, b))


# legs: ('A', a, u, p) with u, p 4-vectors of polys; ('h', Z, p) with Z a numeric list
def V3(md, legs):
    kinds = ''.join(sorted(l[0] for l in legs))
    if kinds == 'AAA':
        tot = {}
        for s in permutations(range(3)):
            (_, a, ua, pa), (_, b, ub, pb), (_, c, uc, pc) = legs[s[0]], legs[s[1]], legs[s[2]]
            fc = md.f[a][b][c]
            if fc:
                tot = padd(tot, pscal(-fc, pmul(vdot(pa, ub), vdot(ua, uc))))
        return tot
    if kinds == 'AAh':
        As = [l for l in legs if l[0] == 'A']
        Zv = [l for l in legs if l[0] == 'h'][0][1]
        (_, a, u1, _), (_, b, u2, _) = As
        c = sdot(md.W[a], md.th(b, Zv)) + sdot(md.W[b], md.th(a, Zv))
        return pscal(c, vdot(u1, u2))
    if kinds == 'Ahh':
        A = [l for l in legs if l[0] == 'A'][0]
        (_, Z1, p1), (_, Z2, p2) = [l for l in legs if l[0] == 'h']
        c = sdot(Z1, md.th(A[1], Z2))
        return pscal(c, vdot(vadd(p1, vscal(-1, p2)), A[2]))
    if kinds == 'hhh':
        Z1, Z2, Z3 = [l[1] for l in legs]
        n = md.ns
        c = sum(md.V3t[i][j][k] * Z1[i] * Z2[j] * Z3[k] for i in range(n) for j in range(n) for k in range(n)
                if Z1[i] and Z2[j] and Z3[k])
        return P(-c)
    raise ValueError(kinds)


def V4(md, legs):
    kinds = ''.join(sorted(l[0] for l in legs))
    if kinds == 'AAAA':
        tot = {}
        for s in permutations(range(4)):
            (_, b, ub, _), (_, c, uc, _), (_, d, ud, _), (_, e, ue, _) = [legs[i] for i in s]
            cf = sum(md.f[x][b][c] * md.f[x][d][e] for x in range(md.ng))
            if cf:
                tot = padd(tot, pscal(-F(1, 4) * cf, pmul(vdot(ub, ud), vdot(uc, ue))))
        return tot
    if kinds == 'AAhh':
        (_, a, u1, _), (_, b, u2, _) = [l for l in legs if l[0] == 'A']
        Z1, Z2 = [l[1] for l in legs if l[0] == 'h']
        c = sdot(md.th(a, Z1), md.th(b, Z2)) + sdot(md.th(b, Z1), md.th(a, Z2))
        return pscal(c, vdot(u1, u2))
    if kinds == 'hhhh':
        Zs = [l[1] for l in legs]
        n = md.ns
        c = 0
        for i in range(n):
            if not Zs[0][i]:
                continue
            for j in range(n):
                if not Zs[1][j]:
                    continue
                for k in range(n):
                    if not Zs[2][k]:
                        continue
                    for l in range(n):
                        if Zs[3][l]:
                            c += md.V4t[i][j][k][l] * Zs[0][i] * Zs[1][j] * Zs[2][k] * Zs[3][l]
        return P(-c)
    if kinds in ('AAAh', 'Ahhh'):
        return {}
    raise ValueError(kinds)


# ---------------------------------------------------------------- spectral data
def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_id(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def projectors(M, eigs):
    """Spectral projectors of a diagonalisable rational matrix with the given distinct rational eigenvalues."""
    n = len(M)
    out = {}
    for m in eigs:
        Pm = mat_id(n)
        for q in eigs:
            if q != m:
                Pm = mat_mul(Pm, [[(M[i][j] - (q if i == j else 0)) / (m - q) for j in range(n)] for i in range(n)])
        out[m] = Pm
    S = [[sum(out[m][i][j] for m in eigs) for j in range(n)] for i in range(n)]
    assert S == mat_id(n), 'eigenvalues do not resolve the identity'
    R = [[sum(m * out[m][i][j] for m in eigs) for j in range(n)] for i in range(n)]
    assert R == [[F(x) for x in r] for r in M], 'spectral sum is not the matrix'
    return out


# ---------------------------------------------------------------- conversion to invariants and the normal form
def to_inv(p):
    """A polynomial in (l0, l1, k0) that is a function of X = l0^2 - l1^2, Y = l0 k0, S = k0^2 -> dict (i,j,s): c."""
    p = dict(p)
    out = {}
    while p:
        e = max(p, key=lambda e: (e[1], e[0], e[2]))
        c = p[e]
        b, a2, cc = e
        assert a2 % 2 == 0 and (cc - b) % 2 == 0 and cc >= b, ('not an invariant', e)
        a, s = a2 // 2, (cc - b) // 2
        # monomial X^a Y^b S^s, leading term (-1)^a l1^(2a) l0^b k0^(b+2s)
        co = c * (-1) ** a
        out[(a, b, s)] = out.get((a, b, s), 0) + co
        mono = P(co)
        Xp = psub(pmul(L0, L0), pmul(L1, L1))
        for _ in range(a):
            mono = pmul(mono, Xp)
        for _ in range(b):
            mono = pmul(mono, pmul(L0, K0))
        for _ in range(s):
            mono = pmul(mono, pmul(K0, K0))
        p = psub(p, mono)
    return out


class NF(object):
    """Normal form: B[(m,n)] -> poly in S (dict s->c), A[m] -> poly in S, const -> poly in S."""

    def __init__(self):
        self.B, self.A, self.C = {}, {}, {}

    @staticmethod
    def _acc(d, key, s, c):
        if not c:
            return
        q = d.setdefault(key, {})
        q[s] = q.get(s, 0) + c
        if not q[s]:
            del q[s]
        if not q:
            del d[key]

    def add_two_line(self, inv, m, n, coef=1):
        """coef * N / ((X + m)(X + 2Y + S + n)), m, n squared masses, N in invariants (formal symbols)."""
        # X = D1 - m, Y = (D2 - D1 + m - n - S)/2 ; expand in D1^i D2^j S^s
        exp = {}
        for (a, b, s), c in inv.items():
            # (D1 - m)^a * ((D2 - D1 + m - n - S)/2)^b * S^s
            term = {(0, 0, 0): F(c) * coef}
            for _ in range(a):
                t2 = {}
                for (i, j, ss), cc in term.items():
                    t2[(i + 1, j, ss)] = t2.get((i + 1, j, ss), 0) + cc
                    t2[(i, j, ss)] = t2.get((i, j, ss), 0) - m * cc
                term = t2
            for _ in range(b):
                t2 = {}
                for (i, j, ss), cc in term.items():
                    h = cc / 2
                    t2[(i, j + 1, ss)] = t2.get((i, j + 1, ss), 0) + h
                    t2[(i + 1, j, ss)] = t2.get((i + 1, j, ss), 0) - h
                    t2[(i, j, ss)] = t2.get((i, j, ss), 0) + h * (m - n)
                    t2[(i, j, ss + 1)] = t2.get((i, j, ss + 1), 0) - h
                term = t2
            for (i, j, ss), cc in term.items():
                exp[(i, j, ss + s)] = exp.get((i, j, ss + s), 0) + cc
        for (i, j, s), c in exp.items():
            if not c:
                continue
            if i == 0 and j == 0:
                key = (m, n) if m <= n else (n, m)
                self._acc(self.B, key, s, c)
            elif j == 0 and i == 1:
                self._acc(self.A, n, s, c)
            elif i == 0 and j == 1:
                self._acc(self.A, m, s, c)
            elif i == 1 and j == 1:
                self._acc(self.C, 0, s, c)
            elif j == 0 and i == 2:       # D1/D2 -> 1 + (S + m - n) A(n)
                self._acc(self.C, 0, s, c)
                self._acc(self.A, n, s + 1, c)
                self._acc(self.A, n, s, c * (m - n))
            elif i == 0 and j == 2:       # D2/D1 -> 1 + (S + n - m) A(m)
                self._acc(self.C, 0, s, c)
                self._acc(self.A, m, s + 1, c)
                self._acc(self.A, m, s, c * (n - m))
            else:
                raise ValueError(('degree', i, j))

    def add_one_line(self, inv, m, coef=1):
        for (a, b, s), c in inv.items():
            assert a == 0 and b == 0, 'one-line numerator not constant'
            self._acc(self.A, m, s, F(c) * coef)

    def add(self, other, coef=1):
        for d, o in ((self.B, other.B), (self.A, other.A), (self.C, other.C)):
            for key, q in o.items():
                for s, c in q.items():
                    self._acc(d, key, s, c * coef)

    def is_zero(self):
        return not (self.B or self.A or self.C)

    def show(self, name=''):
        print(name, 'B:', {k: dict(v) for k, v in self.B.items()})
        print(' ' * len(name), 'A:', {k: dict(v) for k, v in self.A.items()}, 'C:', dict(self.C.get(0, {})))


# ---------------------------------------------------------------- the one-loop functions
class Loop(object):
    def __init__(self, md, geigs, seigs):
        self.md = md
        self.PG = projectors(md.M2, geigs)
        self.PS = projectors(md.Ms2, seigs)
        ng, ns = md.ng, md.ns
        # internal states: gauge (a, mu) and scalar i ; metric: gauge eta^{mu nu} P_ab, scalar -P_ij
        self.states = [('A', a, mu) for a in range(ng) for mu in range(4)] + [('h', i) for i in range(ns)]
        self.masses = sorted(set(geigs) | set(seigs))

    def leg(self, st, p):
        if st[0] == 'A':
            return ('A', st[1], evec(st[2]), p)
        Zv = [F(0)] * self.md.ns
        Zv[st[1]] = F(1)
        return ('h', Zv, p)

    def metric(self, m):
        """Numeric matrix on states: the residue of the line at squared mass m (formal denominator Q + m)."""
        n = len(self.states)
        Mx = [[F(0)] * n for _ in range(n)]
        for I, s in enumerate(self.states):
            for J, t in enumerate(self.states):
                if s[0] == 'A' and t[0] == 'A' and s[2] == t[2] and m in self.PG:
                    Mx[I][J] = ETA[s[2]] * self.PG[m][s[1]][t[1]]
                elif s[0] == 'h' and t[0] == 'h' and m in self.PS:
                    Mx[I][J] = -self.PS[m][s[1]][t[1]]
        return Mx

    def ext(self, a, sign):
        """External composite leg u^a: A^a with polarisation sign*k and h = W_a, momentum sign*k."""
        p = vscal(sign, KV)
        return [('A', a, p, p), ('h', [-x for x in self.md.W[a]], p)]

    def K1(self, extlegs, p1, p2, kind):
        """Matrix [I][J] = sum over the external composite leg of V3(ext; I(p1), J(p2))."""
        n = len(self.states)
        out = [[{} for _ in range(n)] for _ in range(n)]
        for I, s in enumerate(self.states):
            for J, t in enumerate(self.states):
                tot = {}
                for e in extlegs:
                    if kind and e[0] != kind:
                        continue
                    tot = padd(tot, V3(self.md, [e, self.leg(s, p1), self.leg(t, p2)]))
                out[I][J] = tot
        return out

    def boson_two_point(self, X, Y, kindX=None, kindY=None):
        """Normal form of the bosonic one-loop function of two composite legs X (momentum k), Y (momentum -k):
        1/2 G V4(X, Y) - 1/2 Tr[G V3(X) G V3(Y)]."""
        nf = NF()
        LK = vadd(LV, KV)
        A1 = self.K1(X, LV, vscal(-1, LK), kindX)       # V3(X(k); I(l), J(-l-k))
        A2 = self.K1(Y, vscal(-1, LV), LK, kindY)       # V3(Y(-k); I'(-l), J'(l+k))
        n = len(self.states)
        mets = {m: self.metric(m) for m in self.masses}
        for m in self.masses:
            # R[I][J'] = sum_I' met_m[I][I'] A2[I'][J']
            Rm = [[psum(pscal(mets[m][I][Ip], A2[Ip][Jp]) for Ip in range(n) if mets[m][I][Ip]) for Jp in range(n)]
                  for I in range(n)]
            for q in self.masses:
                num = {}
                for I in range(n):
                    for J in range(n):
                        if not A1[I][J]:
                            continue
                        r = psum(pscal(mets[q][J][Jp], Rm[I][Jp]) for Jp in range(n) if mets[q][J][Jp])
                        if r:
                            num = padd(num, pmul(A1[I][J], r))
                if num:
                    nf.add_two_line(to_inv(num), m, q, F(-1, 2))
        # quartic (seagull) terms
        for m in self.masses:
            num = {}
            for I, s in enumerate(self.states):
                for J, t in enumerate(self.states):
                    if not mets[m][I][J]:
                        continue
                    tot = {}
                    for e1 in X:
                        if kindX and e1[0] != kindX:
                            continue
                        for e2 in Y:
                            if kindY and e2[0] != kindY:
                                continue
                            tot = padd(tot, V4(self.md, [e1, e2, self.leg(s, LV), self.leg(t, vscal(-1, LV))]))
                    num = padd(num, pscal(mets[m][I][J], tot))
            if num:
                nf.add_one_line(to_inv(num), m, F(1, 2))
        return nf

    def ghost_two_point(self, X, Y, kindX=None, kindY=None):
        """+ Tr[G_gh V(X) G_gh V(Y)], G_gh = -P/(Q + m)."""
        md = self.md
        ng = md.ng
        nf = NF()
        LK = vadd(LV, KV)

        def vert(ext, pbar, kind):
            out = [[{} for _ in range(ng)] for _ in range(ng)]      # [a (antighost)][c (ghost)]
            for a in range(ng):
                for c in range(ng):
                    tot = {}
                    for e in ext:
                        if kind and e[0] != kind:
                            continue
                        if e[0] == 'A':
                            tot = padd(tot, pscal(md.f[a][e[1]][c], vdot(pbar, e[2])))
                        else:
                            tot = padd(tot, P(-sdot(md.W[a], md.th(c, e[1]))))
                    out[a][c] = tot
            return out
        VX = vert(X, vscal(-1, LK), kindX)      # antighost incoming -(l+k), ghost incoming l
        VY = vert(Y, vscal(-1, LV), kindY)      # antighost incoming -l, ghost incoming l+k
        for m in self.PG:
            for q in self.PG:
                num = {}
                for a in range(ng):
                    for c in range(ng):
                        if not VX[a][c]:
                            continue
                        for ap in range(ng):
                            if not self.PG[m][c][ap]:
                                continue
                            for cp in range(ng):
                                if self.PG[q][cp][a] and VY[ap][cp]:
                                    num = padd(num, pscal(self.PG[m][c][ap] * self.PG[q][cp][a],
                                                          pmul(VX[a][c], VY[ap][cp])))
                if num:
                    nf.add_two_line(to_inv(num), m, q, 1)
        return nf

    def tadpole(self):
        """T_i (boson part and ghost part) as normal forms (one-line terms)."""
        md = self.md
        outb, outg = [], []
        for i in range(md.ns):
            Zv = [F(0)] * md.ns
            Zv[i] = F(1)
            zl = ('h', Zv, ZV)
            nb, ngh = NF(), NF()
            for m in self.masses:
                met = self.metric(m)
                num = {}
                for I, s in enumerate(self.states):
                    for J, t in enumerate(self.states):
                        if met[I][J]:
                            num = padd(num, pscal(met[I][J], V3(md, [zl, self.leg(s, LV), self.leg(t, vscal(-1, LV))])))
                if num:
                    nb.add_one_line(to_inv(num), m, F(1, 2))
            for m in self.PG:
                c = 0
                for a in range(md.ng):
                    for cc in range(md.ng):
                        c += -sdot(md.W[a], md.th(cc, Zv)) * (-self.PG[m][cc][a])
                if c:
                    ngh.add_one_line({(0, 0, 0): c}, m, -1)
            outb.append(nb)
            outg.append(ngh)
        return outb, outg

    def tau(self, a, b):
        """tau_ab(Z) = V3(u^a(k), u^b(-k), Z(0)) as a list over Z = e_i of invariants polys."""
        md = self.md
        X, Y = self.ext(a, 1), self.ext(b, -1)
        out = []
        for i in range(md.ns):
            Zv = [F(0)] * md.ns
            Zv[i] = F(1)
            zl = ('h', Zv, ZV)
            tot = {}
            for e1 in X:
                for e2 in Y:
                    tot = padd(tot, V3(md, [e1, e2, zl]))
            out.append(to_inv(tot))
        return out
