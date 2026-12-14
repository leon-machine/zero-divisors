"""Broken-phase one-loop Slavnov-Taylor identity of the two doublets, 't Hooft-Feynman gauge: exact checks.

The two doublets are even elements of Cl(3,0) (weak bivectors on the left, hypercharge (1/2) e12 on the right);
the potential is the stored D-term V_D = (g^2/2) sum_j mu_j^2 + (g'^2/2)(mu_Y - zeta)^2 written on them
(phi_1 = alpha, phi_2 = conj(beta)), and the stored extension W(N) + k8 Re Q^2 + k10 |Q|^2 at the family point.

Bosonic rules (rotated form: each derivative on a leg is the leg's incoming momentum; lines 1/(Q(l) + m^2)):
second-order terms of (1/2) Tr ln K - Tr ln M in a background, K the second variation of the gauge-fixed action at
gauge parameter one, M the stored ghost operator.  Gauge-direction leg of momentum p: A^a with polarisation p and
the scalar -W_a, W_a = theta_a v.  A contracted integrand N/((Q(l) + m^2)(Q(l + k) + n^2)) is brought to the normal
form  B(m, n) R(s) + A(m) a(s) + C c(s)  (two-line, one-line, constant; s = Q(k)) by the line identities, a shift
and the reflection of the loop momentum.  Momenta in the frame l = (l0, l1, 0, 0), k = (k0, 0, 0, 0): polynomial
identities in (l0, l1, k0), every Lorentz scalar of two vectors being a polynomial in Q(l), l.k, Q(k).

Dirac rules (stored Dirac line S(l) = (l - M)^{-1} in Cl(2,3), e the vector of the odd extension, I5 central):
generators T_a = V_a + A_a e, T~_a = V_a - A_a e, a linear map Mof(phi) with Mof(theta_a phi) = T~_a Mof(phi) -
Mof(phi) T_a (equivariance) and Mof(v) = M; gauge-direction vertex G_a = k T_a + Mof(W_a) = S^{-1}(l + k) T_a -
T~_a S^{-1}(l).

(1) the model: representation, invariance of V_D, the valley of stationary neutral points, the spectrum
    (0, M_W^2, M_Z^2 on vectors with multiplicities 1, 2, 1 and on scalars with 2, 4, 2).
(2) the bosonic identity at a point of the valley: for all ten pairs of gauge directions the two-line and constant
    coefficients vanish and the one-line remainder is minus the tadpole on theta_a theta_b v.
(3) the pieces (vector, mixing, scalar; ghost loops) are separately nonzero; without the ghost loops it fails.
(4) the tadpole formula, its component along the flat direction, and the family point.
(5) the stored extended potential at the family point (seven distinct masses).
(6) the Dirac loops of a quark-like doublet: the space of equivariant maps, the integrand identity for all sixteen
    pairs and two choices of the free couplings, the Goldstone tadpole, what the free couplings change.
(7) one field with axial coupling a and mass m: the two-line terms 8, -8, -8, 8 (times a^2 m^2 Q(k)).
"""
import os
import sys
from fractions import Fraction as F
from itertools import permutations

import GA
from tp_premise import premise

HOOFT_ID = "synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge"
LOOP_ID = "synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-logarithms"
CHIRAL_ID = ("synthesis.chiral-couplings-at-first-order-goldstone-couplings-from-the-masses-and-vector-like-"
             "massless-fields")
DTERM_ID = "synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus"
LINEAR_ID = "synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum"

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
        assert mat_mul(Pm, Pm) == Pm, 'not a projector: the listed values are not the spectrum'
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
        if key not in d:
            d[key] = {}
        q = d[key]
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




def to_ga(A):
    return [[GA.add(*[GA.scal(c, b) for c, b in zip(x, RB)]) for x in row] for row in A]

def gm_mul(*Ms):
    r = Ms[0]
    for B in Ms[1:]:
        n = len(r)
        r = [[GA.add(*[GA.mul(r[i][k], B[k][j], SQ) for k in range(n)]) for j in range(n)] for i in range(n)]
    return r

def gm_add(*terms):
    n = len(terms[0][1])
    return [[GA.add(*[GA.scal(c, A[i][j]) for c, A in terms]) for j in range(n)] for i in range(n)]

def vec(c):
    return GA.add(*[GA.scal(F(c[i]), G4[i]) for i in range(4)])

def qv(c):
    return F(c[0]) ** 2 - F(c[1]) ** 2 - F(c[2]) ** 2 - F(c[3]) ** 2

def diag(x, n=2):
    return [[x if i == j else {} for j in range(n)] for i in range(n)]

def line(lc, masses):
    """S(l) = (l - M)^{-1} = (l + M)/(Q(l) - M^2), diagonal masses."""
    l = vec(lc)
    return [[GA.scal(1 / (qv(lc) - masses[i] ** 2), GA.add(l, GA.sc(masses[i]))) if i == j else {} for j in range(2)]
            for i in range(2)]

def tr05(A):
    s = GA.add(*[A[i][i] for i in range(len(A))])
    k5 = next(iter(I5))
    return (s.get((), F(0)), s.get(k5, F(0)) / I5[k5])

def solve_affine(cols, target):
    """Solve sum_n c_n cols[n] = target; returns particular solution and kernel basis."""
    n = len(cols)
    rows = [[cols[j][q] for j in range(n)] + [target[q]] for q in range(len(target))]
    piv, red = gauss(rows, n + 1)
    assert n not in piv, 'inconsistent'
    part = [F(0)] * n
    for r, pc in enumerate(piv):
        part[pc] = red[r][n]
    ker = kernel([r[:n] for r in rows], n)
    return part, ker



# ================================================================== samples (inputs, not asserted values)
GW, GY = F(3, 5), F(4, 5)                 # g, g'
V1, V2 = F(1), F(2)                       # a point of the valley, both doublets nonzero
VF = F(2)                                 # the family point (0, VF)
W1C, W2C, K8C, K10C = F(1, 3), F(1, 7), F(1, 5), F(2, 3)
MU_, MD_ = F(3), F(1, 2)                  # Dirac masses of the doublet
MOMENTA = [([3, 1, 2, -1], [2, 5, 1, 1]), ([F(1, 2), 4, -3, 2], [1, 1, 0, 3])]
FREE = [F(1, 3), F(-2), F(1, 5), F(1), F(-1, 2), F(2), F(3, 4), F(-1)]
AB_CASES = [(F(2), F(3), F(5, 2)), (F(-1), F(1, 2), F(4)), (F(0), F(7, 3), F(1))]      # (v, a, m)
_CACHE = {}


def valley():
    """Model and loop data at the valley point (V1, V2) of the pure D-term."""
    if 'valley' not in _CACHE:
        md = build(GW, GY, V1, V2)
        vv = V1 * V1 + V2 * V2
        mw, mz = GW * GW * vv / 4, (GW * GW + GY * GY) * vv / 4
        lp = Loop(md, [F(0), mw, mz], [F(0), mw, mz])
        _CACHE['valley'] = (md, lp, mw, mz, lp.tadpole())
    return _CACHE['valley']


def qpoly_extended(g, gp, v2, w1, w2, k8, k10):
    n1, n2, mus, muY = invariants()
    idm = [[F(int(i == j)) for j in range(4)] for i in range(4)]
    reQ, imQ = qcross(idm), qcross(JR)
    N = qscal(F(1, 2), qadd(n1, n2))
    q2 = qadd(qmul(reQ, reQ), qmul(imQ, imQ))
    n2v = v2 * v2
    zeta = -n2v / 4 - (4 / (gp * gp)) * (g * g * n2v / 16 + w1 / 2 + w2 * n2v / 2)
    V = dterm(g, gp, zeta)
    V = qadd(V, qadd(qscal(w1, N), qscal(w2, qmul(N, N))))
    V = qadd(V, qscal(k10, q2))
    return qadd(V, qscal(k8, qadd(qmul(reQ, reQ), qscal(-1, qmul(imQ, imQ)))))


def qcross(M):
    r = {}
    for i in range(4):
        for j in range(4):
            if M[i][j]:
                r = qadd(r, qscal(M[i][j], qmul(qvar(i), qvar(4 + j))))
    return r


def multiplicity(M, c):
    n = len(M)
    return n - GA.mat_rank([[M[i][j] - (c if i == j else 0) for j in range(n)] for i in range(n)])


def ext_dir(md, n, sign):
    """Gauge-direction leg for the combination n of the four gauge directions."""
    p = vscal(sign, KV)
    legs = [('A', a, vscal(n[a], p), p) for a in range(md.ng) if n[a]]
    legs.append(('h', [-sum(n[a] * md.W[a][i] for a in range(md.ng)) for i in range(md.ns)], p))
    return legs


def tadpole_on(md, tads, Zv, ghost=1):
    tb, tg = tads
    out = NF()
    for i in range(md.ns):
        out.add(tb[i], Zv[i])
        out.add(tg[i], Zv[i] * ghost)
    return out


def one_loop(lp, X, Y, kx=None, ky=None, ghost=1):
    tot = lp.boson_two_point(X, Y, kx, ky)
    tot.add(lp.ghost_two_point(X, Y, kx, ky), ghost)
    return tot


def identity_holds(md, lp, tads, keep=None):
    """All pairs: two-line and constant coefficients of the one-loop function vanish, and the one-line remainder
    plus the tadpole on theta_a theta_b v is zero.  keep: a dict that receives the one-line parts by pair."""
    ok = True
    for a in range(md.ng):
        for b in range(a, md.ng):
            tot = one_loop(lp, lp.ext(a, 1), lp.ext(b, -1))
            ok = ok and not tot.B and not tot.C
            if keep is not None:
                keep[(a, b)] = {m: dict(q) for m, q in tot.A.items()}
            tot.add(tadpole_on(md, tads, md.th(a, md.W[b])))
            ok = ok and tot.is_zero()
    return ok


# ------------------------------------------------------------------ (1) the model
def check_two_doublets_d_term_valley_and_spectrum():
    premise(HOOFT_ID)
    premise(DTERM_ID)
    premise(LINEAR_ID)
    md, lp, mw, mz, tads = valley()
    ok = md.f[0][1][2] == -GW and md.f[1][2][0] == -GW and md.f[0][1][3] == 0
    ok = ok and all(md.theta[a][i][j] == -md.theta[a][j][i] for a in range(4) for i in range(8) for j in range(8))
    # sum of the squared weak moment maps is (N^2 - |Q|^2)/4, the stored formula
    n1, n2, mus, muY = invariants()
    idm = [[F(int(i == j)) for j in range(4)] for i in range(4)]
    reQ, imQ = qcross(idm), qcross(JR)
    N = qscal(F(1, 2), qadd(n1, n2))
    lhs = {}
    for mu in mus:
        lhs = qadd(lhs, qmul(mu, mu))
    rhs = qscal(F(1, 4), qadd(qmul(N, N), qscal(-1, qadd(qmul(reQ, reQ), qmul(imQ, imQ)))))
    ok = ok and lhs == rhs and len(lhs) > 0
    # invariance of the D-term under the four generators, as a polynomial identity
    zeta = (GW * GW + GY * GY) * (V1 * V1 - V2 * V2) / (4 * GY * GY)
    VD = dterm(GW, GY, zeta)
    for a in range(4):
        var = {}
        for i in range(8):
            di = qderiv(VD, i)
            for j in range(8):
                if md.theta[a][i][j]:
                    var = qadd(var, qscal(md.theta[a][i][j], qmul(di, qvar(j))))
        ok = ok and var == {}
    # the valley point is stationary, the Hessian annihilates the Goldstone directions and the two flat directions
    ok = ok and all(x == 0 for x in md.grad)
    hv = lambda Zv: [sum(md.hess[i][j] * Zv[j] for j in range(8)) for i in range(8)]
    ok = ok and all(x == 0 for a in range(4) for x in hv(md.W[a]))
    flat = [V2, 0, 0, 0, V1, 0, 0, 0]
    flat_j = [sum(block2(JR)[i][j] * flat[j] for j in range(8)) for i in range(8)]
    ok = ok and all(x == 0 for x in hv(flat)) and all(x == 0 for x in hv(flat_j)) and any(flat_j)
    # the second null vector of the scalar mass matrix: J on the first doublet and -J on the second
    alt = flat_j[:4] + [-x for x in flat_j[4:]]
    ms = lambda Zv: [sum(md.Ms2[i][j] * Zv[j] for j in range(8)) for i in range(8)]
    ok = ok and all(x == 0 for x in ms(alt)) and all(x == 0 for x in ms(flat)) and any(ms(flat_j))
    # spectrum: vectors 0, M_W^2 (twice), M_Z^2; scalars 0 (twice), M_W^2 (four times), M_Z^2 (twice)
    ok = ok and [multiplicity(md.M2, c) for c in (F(0), mw, mz)] == [1, 2, 1]
    ok = ok and [multiplicity(md.Ms2, c) for c in (F(0), mw, mz)] == [2, 4, 2]
    ok = ok and mw == F(9, 20) and mz == F(5, 4)
    GA.check("two doublets in Cl(3,0): D-term invariant, sum mu_j^2 = (N^2 - |Q|^2)/4, the valley point is "
             "stationary with two flat directions, masses 0, M_W^2, M_Z^2 with multiplicities (1,2,1) and (2,4,2)", ok)
    return ok


# ------------------------------------------------------------------ (2) the bosonic identity on the valley
def check_bosonic_identity_at_a_point_of_the_valley():
    premise(HOOFT_ID)
    premise(LOOP_ID)
    premise(DTERM_ID)
    premise(LINEAR_ID)
    md, lp, mw, mz, tads = valley()
    kept = {}
    ok = identity_holds(md, lp, tads, kept) and len(kept) == 10
    # the W pair (directions 1, 1): the one-loop function is one-line only, with these coefficients
    ok = ok and kept[(1, 1)] == {F(0): {0: F(-81, 2000)}, mw: {0: F(81, 250)}, mz: {0: F(981, 2000)}}
    ok = ok and kept[(2, 2)] == kept[(1, 1)] and kept[(1, 2)] == {}
    # the neutral directions 0 and 3 (the Z pair is in the check of the pieces)
    ok = ok and kept[(0, 3)] == {F(0): {0: F(-27, 500)}, mw: {0: F(54, 125)}, mz: {0: F(327, 500)}}
    # theta_1 theta_1 v = -(g^2/4) v
    ok = ok and md.th(1, md.W[1]) == [-GW * GW * x / 4 for x in md.v]
    GA.check("bosonic one-loop identity at a valley point of the D-term: for all ten pairs the two-line and constant "
             "coefficients vanish and the one-line remainder is minus the tadpole on theta_a theta_b v "
             "(W pair: -81/2000, 81/250, 981/2000; Z pair: -9/80, 9/10, 109/80)", ok)
    return ok


# ------------------------------------------------------------------ (3) the pieces and the ghost loops
def check_vector_mixing_and_scalar_pieces_and_the_ghost_loops():
    premise(HOOFT_ID)
    premise(LOOP_ID)
    md, lp, mw, mz, tads = valley()
    nz, nph = [GW, 0, 0, GY], [GY, 0, 0, -GW]
    X, Y = ext_dir(md, nz, 1), ext_dir(md, nz, -1)
    aa = one_loop(lp, X, Y, 'A', 'A')
    mix = one_loop(lp, X, Y, 'A', 'h')
    mix.add(one_loop(lp, X, Y, 'h', 'A'))
    hh = one_loop(lp, X, Y, 'h', 'h')
    key = (mw, mw)
    ok = aa.B[key] == {1: F(-63, 250)} and mix.B[key] == {1: F(351, 500)} and hh.B[key] == {1: F(-9, 20)}
    totz = NF()
    for part in (aa, mix, hh):
        totz.add(part)
    ok = ok and totz.B == {} and totz.C == {}
    ok = ok and totz.A == {F(0): {0: F(-9, 80)}, mw: {0: F(9, 10)}, mz: {0: F(109, 80)}}
    # W pair, the two-line term of the lines M_W, M_Z
    X, Y = lp.ext(1, 1), lp.ext(1, -1)
    aw = one_loop(lp, X, Y, 'A', 'A')
    mxw = one_loop(lp, X, Y, 'A', 'h')
    mxw.add(one_loop(lp, X, Y, 'h', 'A'))
    hw = one_loop(lp, X, Y, 'h', 'h')
    kz = (mw, mz)
    ok = ok and aw.B[kz] == {0: F(-4392, 15625), 1: F(-279, 12500)}
    ok = ok and mxw.B[kz] == {0: F(8784, 15625), 1: F(3753, 25000)}
    ok = ok and hw.B[kz] == {0: F(-4392, 15625), 1: F(-639, 5000)}
    # without the ghost loops the identity fails: the Z pair keeps a two-line term of degree two in Q(k)
    X, Y = ext_dir(md, nz, 1), ext_dir(md, nz, -1)
    nogh = one_loop(lp, X, Y, ghost=0)
    ok = ok and nogh.B[key] == {0: F(81, 800), 1: F(81, 500), 2: F(81, 1250)}
    twice = one_loop(lp, X, Y, ghost=2)
    ok = ok and twice.B[key] == {0: F(-81, 800), 1: F(-81, 500), 2: F(-81, 1250)}
    # the photon pair: the vector function alone, zero with the ghost loop and 72/625 Q(k)^2 B(M_W, M_W) without it
    X, Y = ext_dir(md, nph, 1), ext_dir(md, nph, -1)
    ok = ok and one_loop(lp, X, Y).is_zero() and one_loop(lp, X, Y, 'A', 'A').is_zero()
    ok = ok and one_loop(lp, X, Y, ghost=0).B[key] == {2: F(72, 625)}
    ok = ok and all(x == 0 for x in ext_dir(md, nph, 1)[-1][1])
    GA.check("pieces of the identity: Z pair on the lines (M_W, M_W): vector -63/250, mixing 351/500, scalar -9/20 "
             "(times Q(k)); W pair on (M_W, M_Z): -4392/15625, 8784/15625, -4392/15625 at degree zero; without the "
             "ghost loops a two-line term remains (Z: 81/800 + 81/500 Q(k) + 81/1250 Q(k)^2; photon: 72/625 Q(k)^2)", ok)
    return ok


# ------------------------------------------------------------------ (4) the tadpole
def check_tadpole_formula_flat_direction_and_family_point():
    premise(DTERM_ID)
    premise(LINEAR_ID)
    premise(HOOFT_ID)
    md, lp, mw, mz, tads = valley()
    # T(Z) = sum_m A(m) [ (3/2) tr(P^G_m dM^2(Z)) + (1/2) tr(P^S_m V'''(Z)) ]
    ok = True
    for i in range(8):
        Zv = [F(int(j == i)) for j in range(8)]
        want = NF()
        for m in (F(0), mw, mz):
            dM = [[sdot(md.W[a], md.th(b, Zv)) + sdot(md.W[b], md.th(a, Zv)) for b in range(4)] for a in range(4)]
            c = F(3, 2) * sum(lp.PG[m][a][b] * dM[b][a] for a in range(4) for b in range(4))
            c += F(1, 2) * sum(lp.PS[m][p][q] * md.V3t[i][q][p] for p in range(8) for q in range(8))
            if c:
                want.add_one_line({(0, 0, 0): c}, m)
        got = tadpole_on(md, tads, Zv)
        ok = ok and got.A == want.A and got.B == {} and got.C == {}
    # along the flat direction (V2, V1) the tadpole is not zero
    flat = [V2, 0, 0, 0, V1, 0, 0, 0]
    tf = tadpole_on(md, tads, flat)
    ok = ok and tf.A == {mw: {0: F(72, 25)}, mz: {0: F(4)}}
    # and theta_1 theta_1 v has a component along it at a valley point with both doublets nonzero
    ok = ok and sdot(md.th(1, md.W[1]), flat) == F(-9, 25)
    # along v
    tv = tadpole_on(md, tads, md.v)
    ok = ok and tv.A == {F(0): {0: F(-9, 20)}, mw: {0: F(18, 5)}, mz: {0: F(109, 20)}}
    # the family point: no tadpole on the first doublet and theta_a theta_b v has no component on it
    mdf = build(GW, GY, 0, VF)
    mwf, mzf = GW * GW * VF * VF / 4, (GW * GW + GY * GY) * VF * VF / 4
    ok = ok and [multiplicity(mdf.M2, x) for x in (F(0), mwf, mzf)] == [1, 2, 1]
    ok = ok and [multiplicity(mdf.Ms2, x) for x in (F(0), mwf, mzf)] == [2, 4, 2]
    lpf = Loop(mdf, [F(0), mwf, mzf], [F(0), mwf, mzf])
    tadf = lpf.tadpole()
    ok = ok and all(tadpole_on(mdf, tadf, [F(int(j == i)) for j in range(8)]).is_zero() for i in range(4))
    ok = ok and all(mdf.th(a, mdf.W[b])[i] == 0 for a in range(4) for b in range(4) for i in range(4))
    ok = ok and tadpole_on(mdf, tadf, mdf.v).A == {F(0): {0: F(-1)}, mwf: {0: F(72, 25)}, mzf: {0: F(5)}}
    GA.check("tadpole: T(Z) = sum_m A(m) [3/2 tr(P_m dM^2(Z)) + 1/2 tr(P_m V'''(Z))]; along the flat direction it "
             "is 72/25 A(M_W) + 4 A(M_Z), and theta_1 theta_1 v has the component -9/25 on it; at the family point "
             "both vanish", ok)
    return ok


# ------------------------------------------------------------------ (5) the extended potential
def check_extended_potential_at_the_family_point():
    premise(LINEAR_ID)
    premise(DTERM_ID)
    premise(HOOFT_ID)
    premise(LOOP_ID)
    V = qpoly_extended(GW, GY, VF, W1C, W2C, K8C, K10C)
    md = build(GW, GY, 0, VF, V)
    ns = VF * VF / 2
    mw, mz = GW * GW * ns / 2, (GW * GW + GY * GY) * ns / 2
    wp, wpp = W1C + 2 * W2C * ns, 2 * W2C
    masses = [mw, mz, mz + 2 * ns * wpp, mw + 2 * wp, 2 * wp + 4 * ns * (K10C + K8C), 2 * wp + 4 * ns * (K10C - K8C)]
    ok = all(x == 0 for x in md.grad)
    ok = ok and [multiplicity(md.Ms2, c) for c in masses] == [2, 1, 1, 2, 1, 1] and len(set(masses)) == 6
    lp = Loop(md, [F(0), mw, mz], sorted(masses))
    tads = lp.tadpole()
    ok = ok and identity_holds(md, lp, tads)
    tot = one_loop(lp, lp.ext(1, 1), lp.ext(1, -1))
    ok = ok and len(tot.A) == 6 and tot.A[mw] == {0: F(6777, 17500)}
    GA.check("extended stored potential at the family point: masses M_W^2 (2), M_Z^2, M_Z^2 + 2 N W'', "
             "M_W^2 + 2 W' (2), 2 W' + 4 N (k10 +- k8); the identity holds for all ten pairs", ok)
    return ok


# ------------------------------------------------------------------ (6) the Dirac loops of a doublet
def dirac_data():
    if 'dirac' not in _CACHE:
        md = valley()[0]
        T = generators(GW, GY, 1, -1)
        basis = yukawa_space(md, T)

        def flat(Ms):
            return [x for r in range(2) for c in range(2) for x in Ms[r][c]]
        cols = [flat(rm_lin(*[(md.v[i], B[i]) for i in range(8)])) for B in basis]
        target = [MU_, 0, 0, 0] + [0] * 8 + [MD_, 0, 0, 0]
        part, ker = solve_affine(cols, target)
        maps = []
        for ts in ([F(0)] * len(ker), FREE):
            co = [p + sum(t * kv[n] for t, kv in zip(ts, ker)) for n, p in enumerate(part)]
            maps.append([rm_lin(*[(co[n], basis[n][i]) for n in range(len(basis))]) for i in range(8)])
        _CACHE['dirac'] = (md, T, len(basis), len(ker), maps)
    return _CACHE['dirac']


def check_dirac_loops_of_a_doublet_and_the_free_yukawa_couplings():
    premise(CHIRAL_ID)
    premise(HOOFT_ID)
    md, T, dim, free, maps = dirac_data()
    ok = dim == 16 and free == 8
    # the generators represent the gauge algebra with the structure constants of the scalar side
    for a in range(4):
        for b in range(4):
            C = rm_lin((1, rm_mul(T[a], T[b])), (-1, rm_mul(T[b], T[a])))
            ok = ok and C == rm_lin(*[(md.f[a][b][c], T[c]) for c in range(4)])
    TG = [to_ga(t) for t in T]
    flatd = [V2, 0, 0, 0, V1, 0, 0, 0]
    samples = []
    for Ybas in maps:
        def Mof(Zv, Ybas=Ybas):
            return rm_lin(*[(Zv[i], Ybas[i]) for i in range(8)])
        z = [F(0)] * 4
        ok = ok and Mof(md.v) == [[[MU_, 0, 0, 0], z], [z, [MD_, 0, 0, 0]]]
        for lc, kc in MOMENTA:
            lpc = [x + y for x, y in zip(lc, kc)]
            S, Sp = line(lc, [MU_, MD_]), line(lpc, [MU_, MD_])
            Sm = line([-x for x in lc], [MU_, MD_])
            kk = diag(vec(kc))
            for a in range(4):
                MWa = to_ga(Mof(md.W[a]))
                ok = ok and tr05(gm_mul(S, MWa)) == (0, 0)                  # no tadpole on a Goldstone direction
                for b in range(4):
                    MWb = to_ga(Mof(md.W[b]))
                    Ga = gm_add((1, gm_mul(kk, TG[a])), (1, MWa))
                    Gb = gm_add((-1, gm_mul(kk, TG[b])), (1, MWb))
                    pi = tr05(gm_mul(Ga, S, Gb, Sp))
                    tad = tr05(gm_mul(S, to_ga(Mof(md.th(a, md.W[b])))))
                    hA = gm_mul(gm_add((1, MWa), (1, gm_mul(kk, TG[a]))), TG[b])
                    h1, h0 = tr05(gm_mul(hA, Sp)), tr05(gm_mul(hA, S))
                    comm = gm_add(*[(md.f[a][b][c], TG[c]) for c in range(4)])
                    o1, o2 = tr05(gm_mul(kk, comm, S)), tr05(gm_mul(kk, comm, Sm))
                    ok = ok and pi[0] + tad[0] == h1[0] - h0[0] + o1[0] and pi[1] + tad[1] == h1[1] - h0[1] + o1[1]
                    ok = ok and o1[0] + o2[0] == 0 and o1[1] + o2[1] == 0
            ok = ok and tad[0] != 0
        samples.append(([Mof(md.W[a]) for a in range(4)], [Mof(md.th(a, md.W[b])) for a in range(4) for b in range(4)],
                        Mof(flatd)))
    # what the free couplings change: not the Goldstone couplings, not the couplings of theta_a theta_b v,
    # but the coupling of the flat direction
    ok = ok and samples[0][0] == samples[1][0] and samples[0][1] == samples[1][1] and samples[0][2] != samples[1][2]
    GA.check("Dirac loops of a doublet (chiral generators, masses 3 and 1/2): the equivariant maps form a space of "
             "dimension 16, of dimension 8 at fixed masses; for both choices and all sixteen pairs the contracted loop "
             "plus the tadpole on theta_a theta_b v is a shift difference plus a reflection-odd term; the free "
             "couplings change only the couplings of other scalars", ok)
    return ok


# ------------------------------------------------------------------ (7) one field: the axial defect
def check_axial_defect_cancels_against_the_mixing_and_goldstone_functions():
    premise(CHIRAL_ID)
    ok = True
    for (cv, ca, m) in AB_CASES:
        Tg = GA.add(GA.sc(cv), GA.scal(ca, EX))
        MW = GA.scal(-2 * ca * m, EX)                   # T~ M - M T
        MX = GA.sub(mul(GA.add(GA.sc(cv), GA.scal(-ca, EX)), MW), mul(MW, Tg))
        ok = ok and GA.eq(MX, GA.sc(4 * ca * ca * m))
        for lc, kc in MOMENTA:
            lpc = [x + y for x, y in zip(lc, kc)]
            l, lp_, k = vec(lc), vec(lpc), vec(kc)
            D, Dp, s = qv(lc) - m * m, qv(lpc) - m * m, qv(kc)
            Nl, Nlp = GA.add(l, GA.sc(m)), GA.add(lp_, GA.sc(m))
            kT = mul(k, Tg)
            tr = lambda x: 4 * x.get((), F(0))
            aa = tr(mul(kT, Nl, GA.neg(kT), Nlp))
            m1 = tr(mul(kT, Nl, MW, Nlp))
            m2 = tr(mul(MW, Nl, GA.neg(kT), Nlp))
            hh = tr(mul(MW, Nl, MW, Nlp))
            td = tr(mul(Nl, MX))
            a2m2 = ca * ca * m * m
            ok = ok and aa == -2 * (cv * cv + ca * ca) * ((Dp - D) ** 2 - s * (D + Dp)) + 8 * a2m2 * s
            ok = ok and m1 == -8 * a2m2 * s and m2 == -8 * a2m2 * s
            ok = ok and hh == 8 * a2m2 * (s - D - Dp)
            ok = ok and td == 16 * a2m2
    GA.check("one Dirac field with insertion v + a e and mass m: two-line terms 8 a^2 m^2 Q(k) (vector), -8 and -8 "
             "(mixing), 8 (Goldstone), sum zero; one-line -8 a^2 m^2 (1/D + 1/D') against the tadpole 16 a^2 m^2/D", ok)
    return ok


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, "..", "..", "..", "lib"))
    for fn in (check_two_doublets_d_term_valley_and_spectrum, check_bosonic_identity_at_a_point_of_the_valley,
               check_vector_mixing_and_scalar_pieces_and_the_ghost_loops,
               check_tadpole_formula_flat_direction_and_family_point, check_extended_potential_at_the_family_point,
               check_dirac_loops_of_a_doublet_and_the_free_yukawa_couplings,
               check_axial_defect_cancels_against_the_mixing_and_goldstone_functions):
        fn()
    sys.exit(1 if GA.FAILURES else 0)
