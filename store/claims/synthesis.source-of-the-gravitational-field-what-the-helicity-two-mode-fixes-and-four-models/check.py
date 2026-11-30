"""The source of the gravitational field: what the helicity-two mode fixes, and four models. Exact checks.

Cl(1,3), signature (+,-,-,-). A symmetric map is held as a matrix H with h(a) = sum H[m][n] (a.e_m) e_n, the
convention of the stored first-order results; the stored first-order curvature at momentum p is
R_p[h](B) = -1/2 p ^ h(B.p), with Ricci map, scalar and Einstein map G_p formed from it.

(i)    for null k and v orthogonal to k the rotor 1 + k v/2 fixes k and carries each transverse trace-free map
       to itself plus the displacement of xi = eps(v) + 1/2 (v.eps(v)) k;
(ii)   the pairing of the mode with a source J is unchanged by those rotors exactly when J(k) is a multiple of k;
       the mode does not see the identity;
(iii)  the soft factor of matter with momenta p_n is unchanged exactly when the couplings are equal (or all zero);
(iv)   in the algebra of a canonical pair on polynomials with coefficients in a second algebra, an element
       that the second factor reads through the pair fails to commute with the pair by the element read;
(v)    model A, a scalar admixture in the source: the transverse trace-free part on the cone is unchanged at
       a fixed constant, the static coupling is multiplied by 1 - beta/3;
(vi)   model B, two dusts with couplings 1 and c: the second-order source closes for every c when each dust
       falls in the field, and fails by (c^2 - c) times the force on the second when it falls in c times it;
(vii)  model C, a term of fourth order giving a massive mode: the kernel at null momentum is unchanged, the
       static coupling gains a Yukawa term;
(viii) model D, a self-source quadratic in the first-order curvature: conserved, not zero on two crossing waves,
       and not the first-order Einstein map of any local quadratic field of a 21-term list.

The helper code of (vi) (the ring Eps, the torsion solve and the expansion of the Einstein map) follows the
check of the stored second-order result, built on lib/gtg.py.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise
import gtg

D = 4
S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(D)]
REC = [scal(ETA[i], E[i]) for i in range(D)]
FIRST_ORDER_ID = ("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-"
                  "and-four-constraints")
WEYL_FLAT_ID = ("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-"
                "is-the-trace-free-channel")
R1_ID = "synthesis.null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators"
R2_ID = "synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins"
STRESS_ID = "synthesis.second-order-stress-of-the-first-order-gravitational-field"

# null momenta, each with two unit spacelike vectors orthogonal to it and to each other
NULLS = [((1, 0, 0, 1), ((0, 1, 0, 0), (0, 0, 1, 0))),
         ((5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))),
         ((13, 5, 12, 0), ((0, 0, 0, 1), (0, F(12, 13), F(-5, 13), 0))),
         ((3, 2, 2, 1), ((0, F(2, 3), F(-1, 3), F(-2, 3)), (0, F(1, 3), F(-2, 3), F(2, 3)))),
         ((5, -4, 3, 0), ((0, 0, 0, 1), (0, F(3, 5), F(4, 5), 0))),
         ((-5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))))]
TRANSVERSE = [(2, 3), (F(1, 2), -1), (-3, F(5, 7))]          # components of v on the transverse pair
GENERIC = [[2, 1, 0, 3], [1, 4, -1, 0], [0, -1, 5, 2], [3, 0, 2, 1]]
GENERIC2 = [[1, 0, 2, 0], [0, 2, 0, 1], [2, 0, 3, 0], [0, 1, 0, 5]]
# a reaction p1 + p2 -> p3 + p4 of four bodies of the same mass
MOMENTA = [(5, 0, 0, 3), (5, 0, 0, -3), (5, 3, 0, 0), (5, -3, 0, 0)]
SIGNS = [1, 1, -1, -1]
TIMELIKE = (3, 1, 0, 2)
STATIC = (0, 1, 2, 2)
MU = F(1, 12)                                                # the coefficient of the fourth-order term of model C
MASS_SHELL = [(2, 0, 0, 0), (3, 1, 0, 2), (4, 2, 2, 2)]      # Q(p) = 4 = 1/(3 MU)
OFF_SHELL = [(0, 1, 2, 2), (1, 0, 0, 0), (3, 0, 1, 1)]
POLARISATIONS = [(1, 0), (0, 1), (1, 2), (2, -1), (1, 1), (3, 1)]
X0 = (F(1, 2), F(1, 3), F(-1, 4), F(1, 5))
KAPPA = F(3)                                                 # stands for 8 pi G in the model of (vi)


# ---------------------------------------------------------------------------------------------------------
# vectors and symmetric maps
# ---------------------------------------------------------------------------------------------------------
def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x}


def comps(v):
    return [v.get((i,), F(0)) for i in range(D)]


def dot(a, b):
    return GA.dot(a, b, S)


def mdot(x, y):
    return sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(D))


def Q(k):
    return mdot(k, k)


def g1(x):
    return {b: c for b, c in x.items() if len(b) == 1}


def wedge(a, b):
    return scal(F(1, 2), sub(mul(a, b, S), mul(b, a, S)))


def vdotB(a, B):
    return g1(scal(F(1, 2), sub(mul(a, B, S), mul(B, a, S))))


def bsc(X, Y):
    """the scalar part of the product of two bivectors."""
    return mul(X, Y, S).get((), F(0))


def apply(H, a):
    out = {}
    for m in range(D):
        am = dot(a, E[m])
        if am == 0:
            continue
        for n in range(D):
            if H[m][n]:
                out = add(out, scal(am * H[m][n], E[n]))
    return out


def mat_of(fn):
    H = [[F(0)] * D for _ in range(D)]
    for m in range(D):
        img = fn(REC[m])
        for n in range(D):
            H[m][n] = img.get((n,), F(0))
    return H


def outer(x, y):
    """the symmetric map a -> (a.x) y + (a.y) x."""
    return [[F(x[m]) * F(y[n]) + F(y[m]) * F(x[n]) for n in range(D)] for m in range(D)]


def dyad(x):
    """a -> (a.x) x."""
    return [[F(x[m]) * F(x[n]) for n in range(D)] for m in range(D)]


def idmat():
    return [[F(ETA[m]) if m == n else F(0) for n in range(D)] for m in range(D)]


def madd(A, B, c=1):
    return [[A[m][n] + c * B[m][n] for n in range(D)] for m in range(D)]


def mscal(c, A):
    return [[c * x for x in row] for row in A]


def trace(M):
    return sum(ETA[a] * M[a][a] for a in range(D))


def pair(A, B):
    return sum(ETA[a] * ETA[n] * A[a][n] * B[a][n] for a in range(D) for n in range(D))


def mapvec(M, x):
    return comps(apply(M, vec(x)))


def is_symmetric(M):
    return all(M[m][n] == M[n][m] for m in range(D) for n in range(D))


def flat(M):
    return [M[m][n] for m in range(D) for n in range(D)]


def rank(rows):
    return GA.mat_rank([list(r) for r in rows]) if rows else 0


def sym_basis():
    out = []
    for m in range(D):
        for n in range(m, D):
            H = [[F(0)] * D for _ in range(D)]
            H[m][n] = F(1)
            H[n][m] = F(1)
            out.append(H)
    return out


def unit(j):
    return [1 if i == j else 0 for i in range(D)]


# ---------------------------------------------------------------------------------------------------------
# the stored first-order curvature and its Einstein map, at a momentum
# ---------------------------------------------------------------------------------------------------------
def riem(H, k, B):
    kv = vec(k)
    return scal(F(-1, 2), wedge(kv, apply(H, GA.neg(vdotB(kv, B)))))


def ricci_mat(H, k):
    R = [[F(0)] * D for _ in range(D)]
    for m in range(D):
        img = {}
        for b in range(D):
            img = add(img, vdotB(REC[b], riem(H, k, wedge(E[b], REC[m]))))
        for n in range(D):
            R[m][n] = dot(img, REC[n])
    return R


def einstein(H, k):
    R = ricci_mat(H, k)
    t = trace(R)
    return [[R[m][n] - (F(1, 2) * t * ETA[m] if m == n else 0) for n in range(D)] for m in range(D)]


def scalar_curv(H, k):
    return trace(ricci_mat(H, k))


def einstein_closed(H, p):
    """the same map from the formula of the stored first-order result with the gradient replaced by p:
    1/2 (Q(p) h + tau p p - p h(p) - h(p) p) - 1/2 id (Q(p) tau - p.h(p))."""
    hp = mapvec(H, p)
    tau = trace(H)
    out = madd(mscal(Q(p), H), dyad(p), tau)
    out = madd(out, outer(p, hp), -1)
    out = mscal(F(1, 2), out)
    return madd(out, idmat(), -F(1, 2) * (Q(p) * tau - mdot(p, hp)))


def tt_maps(m1, m2):
    """eps_+(a) = (a.m1) m1 - (a.m2) m2 and eps_x(a) = (a.m1) m2 + (a.m2) m1."""
    return madd(dyad(m1), dyad(m2), -1), outer(m1, m2)


def polarisation(i, a, b):
    k, (m1, m2) = NULLS[i]
    ep, ex = tt_maps(m1, m2)
    return madd(mscal(a, ep), ex, b)


# ---------------------------------------------------------------------------------------------------------
# rotors
# ---------------------------------------------------------------------------------------------------------
def null_rotor(k, v):
    """1 + k v/2, for null k and v orthogonal to k."""
    return add(GA.sc(1), scal(F(1, 2), mul(vec(k), vec(v), S)))


def rotor_on_vector(R, a):
    return g1(mul(mul(R, a, S), GA.reverse(R), S))


def rotor_on_map(R, H):
    """a -> R h(R~ a R) R~."""
    Rt = GA.reverse(R)
    return mat_of(lambda a: rotor_on_vector(R, apply(H, g1(mul(mul(Rt, a, S), R, S)))))


def displacement_vector(e, k, v):
    """xi = eps(v) + 1/2 (v.eps(v)) k."""
    ev = mapvec(e, v)
    return [ev[i] + F(1, 2) * mdot(v, ev) * k[i] for i in range(D)]


def transverse_vector(k, m1, m2, a1, a2, ck):
    return [a1 * m1[i] + a2 * m2[i] + ck * k[i] for i in range(D)]


def soft_factor(kappas, e, k, momenta):
    return sum(SIGNS[n] * kappas[n] * mdot(momenta[n], mapvec(e, momenta[n])) / mdot(momenta[n], k)
               for n in range(len(momenta)))


# ---------------------------------------------------------------------------------------------------------
# a canonical pair on polynomials with coefficients in Cl(1,3): elements sum z^i d^j (x) M_ij
# ---------------------------------------------------------------------------------------------------------
def binom(n, r):
    out = 1
    for i in range(r):
        out = out * (n - i) // (i + 1)
    return out


def falling(n, r):
    out = 1
    for i in range(r):
        out *= n - i
    return out


def pair_mul(X, Y):
    """(z^a d^b)(z^c d^d) = sum_r C(b, r) c!/(c - r)! z^(a + c - r) d^(b + d - r), coefficients multiplied in Cl(1,3)."""
    out = {}
    for (a, b), mx in X.items():
        for (c, d), my in Y.items():
            prod = mul(mx, my, S)
            for r in range(min(b, c) + 1):
                key = (a + c - r, b + d - r)
                out[key] = add(out.get(key, {}), scal(binom(b, r) * falling(c, r), prod))
    return {key: val for key, val in out.items() if not GA.is_zero(val)}


def pair_sub(X, Y):
    out = dict(X)
    for key, val in Y.items():
        out[key] = sub(out.get(key, {}), val)
    return {key: val for key, val in out.items() if not GA.is_zero(val)}


def pair_comm(X, Y):
    return pair_sub(pair_mul(X, Y), pair_mul(Y, X))


def pair_eq(X, Y):
    return not pair_sub(X, Y)


# ---------------------------------------------------------------------------------------------------------
# models A and C
# ---------------------------------------------------------------------------------------------------------
def conserved_part(T, p):
    """P T P with P = id - p p/Q(p): a conserved source at p."""
    P = madd(idmat(), dyad(p), -1 / Q(p))
    return mat_of(lambda a: apply(P, apply(T, apply(P, a))))


def scalar_source(T, p):
    """1/3 tr T (id - p p/Q(p)): the conserved source at p proportional to Q(p) id - p p."""
    return mscal(trace(T) / 3, madd(idmat(), dyad(p), -1 / Q(p)))


def field_of(Ssrc, p):
    """h = 2 (S - 1/2 id tr S)/Q(p): the stored field of a source, in units 8 pi G = 1."""
    return mscal(2 / Q(p), madd(Ssrc, idmat(), -F(1, 2) * trace(Ssrc)))


def bilinear(T1, T2):
    return pair(T1, T2) - F(1, 2) * trace(T1) * trace(T2)


def both_maps(H, p):
    """(G_p[h], G_p[h] + MU (Q(p) id - p p) R_p[h], R_p[h]), R_p the scalar of the stored curvature."""
    R = ricci_mat(H, p)
    sc = trace(R)
    G = [[R[m][n] - (F(1, 2) * sc * ETA[m] if m == n else 0) for n in range(D)] for m in range(D)]
    return G, madd(G, madd(mscal(Q(p), idmat()), dyad(p), -1), MU * sc), sc


def fourth_order_map(H, p):
    return both_maps(H, p)[1]


# ---------------------------------------------------------------------------------------------------------
# model D: the self-source quadratic in the first-order curvature, on two waves, and the local quadratic fields
# ---------------------------------------------------------------------------------------------------------
def crossing_samples(count):
    out, idx = [], 0
    for i in range(len(NULLS)):
        for j in range(len(NULLS)):
            if i == j:
                continue
            a, b = POLARISATIONS[idx % 6]
            c, d = POLARISATIONS[(idx + 2) % 6]
            idx += 1
            out.append((NULLS[i][0], polarisation(i, a, b), NULLS[j][0], polarisation(j, c, d)))
    return out[:count]


def theta_from(P, p):
    """the symmetric map with a . Theta(b) = (p ^ a) . P(p ^ b)."""
    pv = vec(p)
    return [[bsc(wedge(pv, REC[m]), P(wedge(pv, REC[n]))) for n in range(D)] for m in range(D)]


def theta_two_waves(k1, e1, k2, e2):
    """the part of Theta bilinear in two waves: P(B) = R1(R2(B)) + R2(R1(B)), at p = k1 + k2."""
    p = [k1[i] + k2[i] for i in range(D)]
    return theta_from(lambda B: add(riem(e1, k1, riem(e2, k2, B)), riem(e2, k2, riem(e1, k1, B))), p), p


def theta_trace_type(X, p):
    """the same construction for P(a ^ b) = x(a) ^ b + a ^ x(b), an operator of pure trace type."""
    def P(B):
        out = {}
        for i in range(D):
            for j in range(i + 1, D):
                cf = bsc(B, wedge(REC[j], REC[i]))
                if cf:
                    out = add(out, scal(cf, add(wedge(apply(X, E[i]), E[j]), wedge(E[i], apply(X, E[j])))))
        return out
    return theta_from(P, p)


def local_quadratic_fields(k1, e1, k2, e2):
    """the 21 symmetric maps bilinear in the two polarisations, of degree four in the momenta, formed with the
    product from k1, k2, eps1, eps2 and the identity (Q(k_i) = 0, eps_i(k_i) = 0, tr eps_i = 0 used)."""
    s = mdot(k1, k2)
    u1, u2 = mapvec(e1, k2), mapvec(e2, k1)
    w1, w2 = mapvec(e1, u2), mapvec(e2, u1)
    A = pair(e1, e2)
    Bs = mdot(u1, u2)
    C1, C2 = mdot(k2, u1), mdot(k1, u2)
    M = mat_of(lambda a: add(apply(e1, apply(e2, a)), apply(e2, apply(e1, a))))
    kk = [dyad(k1), dyad(k2), outer(k1, k2)]
    out = [mscal(s * s * A, idmat()), mscal(s * Bs, idmat()), mscal(C1 * C2, idmat())]
    out += [mscal(s * A, x) for x in kk] + [mscal(Bs, x) for x in kk]
    out += [mscal(s * C2, e1), mscal(s * C1, e2), mscal(s * s, M)]
    out += [mscal(s, outer(w, k)) for w in (w1, w2) for k in (k1, k2)]
    out += [mscal(C2, outer(u1, k)) for k in (k1, k2)] + [mscal(C1, outer(u2, k)) for k in (k1, k2)]
    out += [mscal(s, outer(u1, u2))]
    return out


def ansatz_ranks(samples, target):
    """ranks of the system sum_i c_i G_p[q_i] = target over the samples, without and with the right side."""
    rows, rhs = [], []
    for smp in samples:
        k1, e1, k2, e2 = smp
        p = [k1[i] + k2[i] for i in range(D)]
        st = local_quadratic_fields(k1, e1, k2, e2)
        Est = [flat(einstein_closed(q, p)) for q in st]
        Th = flat(target(smp, st, p))
        for r in range(D * D):
            rows.append([Est[i][r] for i in range(len(st))])
            rhs.append(Th[r])
    return rank(rows), rank([rows[i] + [rhs[i]] for i in range(len(rhs))]), len(rows[0])


# ---------------------------------------------------------------------------------------------------------
# model B: the field to second order (after the check of the stored second-order result)
# ---------------------------------------------------------------------------------------------------------
class Eps(object):
    """a0 + a1 eps + a2 eps^2 modulo eps^3, exact."""
    __slots__ = ("a",)

    def __init__(self, a):
        self.a = a

    def __add__(self, o):
        x = self.a
        if isinstance(o, Eps):
            y = o.a
            return Eps((x[0] + y[0], x[1] + y[1], x[2] + y[2]))
        return Eps((x[0] + o, x[1], x[2]))

    __radd__ = __add__

    def __neg__(self):
        x = self.a
        return Eps((-x[0], -x[1], -x[2]))

    def __sub__(self, o):
        x = self.a
        if isinstance(o, Eps):
            y = o.a
            return Eps((x[0] - y[0], x[1] - y[1], x[2] - y[2]))
        return Eps((x[0] - o, x[1], x[2]))

    def __rsub__(self, o):
        x = self.a
        return Eps((o - x[0], -x[1], -x[2]))

    def __mul__(self, o):
        x = self.a
        if isinstance(o, Eps):
            y = o.a
            return Eps((x[0] * y[0], x[0] * y[1] + x[1] * y[0], x[0] * y[2] + x[1] * y[1] + x[2] * y[0]))
        return Eps((x[0] * o, x[1] * o, x[2] * o))

    __rmul__ = __mul__

    def inv(self):
        x = self.a
        if not x[0]:
            raise ZeroDivisionError("Eps: not a unit")
        i0 = F(1) / x[0]
        i1 = -x[1] * i0 * i0
        i2 = -(x[1] * i1 + x[2] * i0) * i0
        return Eps((i0, i1, i2))

    def __truediv__(self, o):
        if isinstance(o, Eps):
            return self * o.inv()
        return self * (F(1) / o)

    def __rtruediv__(self, o):
        return self.inv() * o

    def __eq__(self, o):
        if isinstance(o, Eps):
            return self.a == o.a
        return self.a[0] == o and not self.a[1] and not self.a[2]

    def __ne__(self, o):
        return not self.__eq__(o)

    __hash__ = None

    def __bool__(self):
        x = self.a
        return bool(x[0] or x[1] or x[2])


EPS1 = Eps((F(0), F(1), F(0)))


def part(x, j):
    cc = {}
    for e, c in x.c.items():
        v = c.a[j] if isinstance(c, Eps) else (c if j == 0 else 0)
        if v:
            cc[e] = F(v)
    return gtg.Jet(c=cc, nv=x.nv, order=x.order)


def jz():
    return gtg.Jet.const(0, D)


def labels(order):
    return [gtg.Jet.var(i, X0[i], D, order) for i in range(D)]


def omega_from_torsion(TH, HJ):
    """Omega(hb(gamma_a)) from the torsion equation, solved in the frame."""
    z = jz()
    dg = [[[TH[k][nu].d(mu) - TH[k][mu].d(nu) for k in range(D)] for nu in range(D)] for mu in range(D)]
    half = [[[sum((HJ[nu][b] * dg[mu][nu][k] for nu in range(D) if nu != mu), z) for k in range(D)]
             for b in range(D)] for mu in range(D)]
    c = [[[sum((HJ[mu][a] * half[mu][b][k] for mu in range(D)), z) * (-ETA[k]) for k in range(D)]
          for b in range(D)] for a in range(D)]
    om = []
    for a in range(D):
        o = {}
        for b in range(D):
            for k in range(b + 1, D):
                t = (c[a][b][k] - c[b][k][a] + c[k][a][b]) * F(-ETA[b] * ETA[k], 2)
                if t:
                    o[(b, k)] = t
        om.append(o)
    return om


def einstein_orders(H1):
    """the eps and eps^2 coefficients of the Einstein map of hb = id + eps H1 on the physical frame."""
    HJ = [[gtg.Jet.const(1 if m == a else 0, D) + H1[m][a] * EPS1 for a in range(D)] for m in range(D)]
    TH = gtg.mat_inv(HJ)
    fld = gtg.Field(TH, om=omega_from_torsion(TH, HJ), sq=S)
    Rj = fld.curvature_jet()

    def Rop(B):
        out = {}
        for (a, b), co in B.items():
            out = gtg.m_add(out, gtg.m_scal(co, Rj[(a, b)]))
        return out

    Ric = [gtg.ricci(Rop, E[c], S) for c in range(D)]
    sc = jz()
    for c in range(D):
        sc = sc + Ric[c].get((c,), jz())
    Gm = [[Ric[c].get((k,), jz()) - (sc * F(1, 2) if k == c else jz()) for c in range(D)] for k in range(D)]
    flat0 = all(not part(Gm[k][c], 0) for k in range(D) for c in range(D))
    G1 = [[part(Gm[k][c], 1) for c in range(D)] for k in range(D)]
    G2 = [[part(Gm[k][c], 2) for c in range(D)] for k in range(D)]
    return G1, G2, flat0 and fld.torsion_free()


def flat_div(M):
    return [sum((M[k][c].d(k) for k in range(D)), jz()).v for c in range(D)]


def dust_stress(rho0, rho1, v1):
    """the second-order part of rho (a.v) v, rho = eps rho0 + eps^2 rho1, v = e_0 + eps v1."""
    T2 = [[jz() for _ in range(D)] for _ in range(D)]
    for k in range(D):
        for c in range(D):
            v = jz()
            if k == 0 and c == 0:
                v = v + rho1
            if k == 0:
                v = v + rho0 * v1[c] * ETA[c]
            if c == 0:
                v = v + rho0 * v1[k]
            T2[k][c] = v
    return T2


def falling_dust(rho0, phi, strength, w, t, extra):
    """dust of first-order density rho0 falling in the potential strength * phi (Newton's law for its velocity,
    the continuity equation for its second-order density): its second-order stress."""
    v1 = [jz()] + [t * phi.d(k) * F(-1, 2) * strength + w[k] for k in (1, 2, 3)]
    fd = sum(((rho0 * v1[k]).d(k) for k in (1, 2, 3)), jz())
    A = fd.d(0)
    rho1 = -(t * t * A * F(1, 2) + t * (fd - t * A)) + extra
    return dust_stress(rho0, rho1, v1)


def two_dusts(order, c):
    """two dusts A and B in the first-order field h(a) = phi (2 (a.e_0) e_0 - a) whose source is T_A + c T_B."""
    t, x, y, z = labels(order + 2)
    phi = x * x * F(1, 2) + y * y * z * F(1, 3) - x * z * z * z * F(1, 4) + x * y * F(1, 5) + z * z * F(2, 3)
    lap = phi.d(1).d(1) + phi.d(2).d(2) + phi.d(3).d(3)
    rhoB = x * F(1, 2) + y * z * F(1, 3) + F(2, 5)
    rhoA = lap * (F(1) / KAPPA) - rhoB * c
    H1 = [[(phi * F((1 if k == a else 0) - (2 if k == a == 0 else 0), 2)).trunc(order) for a in range(D)]
          for k in range(D)]
    wA = [jz(), y * F(1, 3) + x * z * F(1, 4), z * z * F(1, 5) - x * F(1, 2), x * y * F(1, 6) + y * F(1, 7)]
    wB = [jz(), z * F(1, 2) - x * y * F(1, 3), x * F(1, 4), y * y * F(1, 5)]
    TA2 = falling_dust(rhoA, phi, F(1), wA, t, x * y * F(1, 3) + z * F(1, 4))
    TB2 = falling_dust(rhoB, phi, F(1), wB, t, y * F(1, 2))
    TB2c = falling_dust(rhoB, phi, c, wB, t, y * F(1, 2))
    src = [[(rhoA + rhoB * c) if k == a == 0 else jz() for a in range(D)] for k in range(D)]
    return H1, src, TA2, TB2, TB2c


def sample_dusts(c):
    return two_dusts(3, c)


# ---------------------------------------------------------------------------------------------------------
# the checks
# ---------------------------------------------------------------------------------------------------------
def check_null_rotors_move_the_two_free_directions_by_displacements():
    premise(FIRST_ORDER_ID)
    ok = True
    count = 0
    probe = wedge(vec([1, 2, 0, 1]), vec([0, 1, 3, -2]))
    for k, (m1, m2) in NULLS:
        ok = ok and Q(k) == 0 and mdot(k, m1) == 0 and mdot(k, m2) == 0 and mdot(m1, m2) == 0
        ok = ok and Q(m1) == -1 and Q(m2) == -1
        xis = []
        for e in tt_maps(m1, m2):
            # a free direction of the stored first-order map: in its kernel, transverse and trace-free
            ok = ok and flat(einstein(e, k)) == [0] * 16 and trace(e) == 0 and mapvec(e, k) == [0] * 4
            for (a1, a2) in TRANSVERSE:
                for ck in (0, 2):
                    v = transverse_vector(k, m1, m2, a1, a2, ck)
                    R = null_rotor(k, v)
                    ok = ok and GA.eq(mul(R, GA.reverse(R), S), GA.sc(1))
                    ok = ok and GA.eq(rotor_on_vector(R, vec(k)), vec(k))
                    # the map of the vectors: a + (v.a) k - (k.a) v - 1/2 Q(v) (k.a) k
                    for a in ([1, 2, 3, 4], [3, -1, 2, 5]):
                        want = [a[i] + mdot(v, a) * k[i] - mdot(k, a) * v[i] - F(1, 2) * Q(v) * mdot(k, a) * k[i]
                                for i in range(D)]
                        ok = ok and comps(rotor_on_vector(R, vec(a))) == want
                    xi = displacement_vector(e, k, v)
                    moved = rotor_on_map(R, e)
                    ok = ok and moved == madd(e, outer(k, xi)) and moved != e and mdot(xi, k) == 0
                    # the first-order curvature of the direction is carried into itself
                    ok = ok and GA.eq(riem(moved, k, probe), riem(e, k, probe))
                    ok = ok and not GA.is_zero(riem(e, k, probe))
                    xis.append(xi)
                    count += 1
        # the same for a symmetric map with h(k) = 0 that is neither trace-free nor transverse to k alone
        v = transverse_vector(k, m1, m2, 2, 3, 1)
        hk = madd(madd(outer(m1, m2), dyad(m1), 2), outer(k, [3 * m1[i] - m2[i] + 2 * k[i] for i in range(D)]))
        ok = ok and mapvec(hk, k) == [0] * 4 and trace(hk) == -2
        ok = ok and rotor_on_map(null_rotor(k, v), hk) == madd(hk, outer(k, displacement_vector(hk, k, v)))
        # the displacement vectors fill the vectors orthogonal to k: span(m1, m2, k), of dimension three
        ok = ok and rank(xis) == 3 and rank(xis + [list(m1), list(m2), [F(x) for x in k]]) == 3
    ok = ok and count == 72
    GA.check("(i) for six null momenta k, the rotor 1 + k v/2 (v orthogonal to k) is a rotor fixing k, acts on "
             "vectors by a + (v.a) k - (k.a) v - Q(v)/2 (k.a) k, and carries each of the two transverse "
             "trace-free maps to itself plus the displacement of xi = eps(v) + 1/2 (v.eps(v)) k, with the same "
             "first-order curvature (72 cases); the vectors xi span the three vectors orthogonal to k", ok)
    return ok


def check_coupling_of_the_mode_is_covariant_only_for_a_source_conserved_up_to_the_identity():
    premise(FIRST_ORDER_ID)
    premise(WEYL_FLAT_ID)
    ok = True
    J = [[F(x) for x in row] for row in GENERIC]
    for k, (m1, m2) in NULLS[:3]:
        eps = tt_maps(m1, m2)
        Jk = mapvec(J, k)
        seen = 0
        for e in eps:
            # the mode does not see the identity, nor a -> (a.k) k
            ok = ok and pair(e, idmat()) == 0 and pair(e, dyad(k)) == 0
            for (a1, a2) in TRANSVERSE:
                v = transverse_vector(k, m1, m2, a1, a2, 0)
                xi = displacement_vector(e, k, v)
                change = pair(rotor_on_map(null_rotor(k, v), e), J) - pair(e, J)
                ok = ok and change == 2 * mdot(xi, Jk)
                seen += 1 if change != 0 else 0
                # a source conserved at k up to a multiple of the identity: no change
                w = [3 * m1[i] - m2[i] + 2 * k[i] for i in range(D)]
                Jc = madd(madd(madd(outer(m1, m2), dyad(m1), 2), outer(k, w)), idmat(), 7)
                Jck = mapvec(Jc, k)
                ok = ok and Jck == [7 * x for x in k] and pair(e, Jc) != 0
                ok = ok and pair(rotor_on_map(null_rotor(k, v), e), Jc) == pair(e, Jc)
        ok = ok and seen >= 5 and rank([Jk, [F(x) for x in k]]) == 2
    # the change at the first null momentum, first polarisation, first v, for the generic source
    k, (m1, m2) = NULLS[0]
    v = transverse_vector(k, m1, m2, 2, 3, 0)
    e = tt_maps(m1, m2)[0]
    ok = ok and pair(rotor_on_map(null_rotor(k, v), e), J) - pair(e, J) == 31
    GA.check("(ii) under the rotors of (i) the pairing <eps, J> changes by 2 xi.J(k): for a generic J it changes "
             "(by 31 in the first case), for a J with J(k) = 7 k it does not; the two free "
             "directions pair to zero with the identity and with a -> (a.k) k", ok)
    return ok


def check_soft_factor_is_covariant_for_one_coupling_or_none():
    premise(WEYL_FLAT_ID)
    ok = True
    total = [sum(SIGNS[n] * MOMENTA[n][i] for n in range(4)) for i in range(D)]
    ok = ok and total == [0, 0, 0, 0] and len({Q(p) for p in MOMENTA}) == 1 and Q(MOMENTA[0]) == 16
    k, (m1, m2) = NULLS[1]
    eps = tt_maps(m1, m2)
    values = {}
    for kappas in ([1, 1, 1, 1], [0, 0, 0, 0], [1, 2, 1, 2], [1, 1, 2, 2], [1, 3, 1, 1]):
        changes = []
        for (a1, a2) in TRANSVERSE:
            v = transverse_vector(k, m1, m2, a1, a2, 0)
            R = null_rotor(k, v)
            moved = [comps(rotor_on_vector(R, vec(p))) for p in MOMENTA]
            ok = ok and [sum(SIGNS[n] * moved[n][i] for n in range(4)) for i in range(D)] == [0, 0, 0, 0]
            for e in eps:
                before, after = soft_factor(kappas, e, k, MOMENTA), soft_factor(kappas, e, k, moved)
                weighted = [sum(SIGNS[n] * kappas[n] * MOMENTA[n][i] for n in range(4)) for i in range(D)]
                back = [-x for x in v]
                ok = ok and after - before == 2 * mdot(displacement_vector(e, k, back), weighted)
                changes.append(after - before)
        values[tuple(kappas)] = (soft_factor(kappas, eps[0], k, MOMENTA), changes)
    ok = ok and values[(1, 1, 1, 1)][0] == F(1575, 8177) and not any(values[(1, 1, 1, 1)][1])
    ok = ok and values[(0, 0, 0, 0)][0] == 0 and not any(values[(0, 0, 0, 0)][1])
    ok = ok and values[(1, 2, 1, 2)][1][0] == F(51, 5) and values[(1, 2, 1, 2)][1][1] == F(96, 5)
    ok = ok and values[(1, 1, 2, 2)][1][0] == 250 and values[(1, 3, 1, 1)][1][0] == F(-1742, 5)
    ok = ok and all(any(values[key][1]) for key in ((1, 2, 1, 2), (1, 1, 2, 2), (1, 3, 1, 1)))
    # a body of null momentum couples to the mode: p.eps(p) is not zero, while its stress has no trace
    light = (5, -4, 3, 0)
    ok = ok and Q(light) == 0 and trace(dyad(light)) == 0 and mdot(light, mapvec(eps[0], light)) == F(-31, 25)
    # a source that is a multiple of the identity for each body has no soft factor at all
    ok = ok and all(pair(e, mscal(Q(p), idmat())) == 0 for e in eps for p in MOMENTA)
    GA.check("(iii) for a reaction of four bodies of mass squared 16 and the soft factor "
             "sum s_n kappa_n p_n.eps(p_n)/(p_n.k): carried by the rotors of (i) it changes by 2 xi.(sum s_n "
             "kappa_n p_n), zero for equal couplings (value 1575/8177) and for none, nonzero for three unequal "
             "choices (51/5, 250, -1742/5 in the first case of each); a body of null momentum couples "
             "(-31/25), and a source proportional to the identity does not", ok)
    return ok


def check_what_reads_a_canonical_pair_writes_it():
    premise(WEYL_FLAT_ID)
    premise(R1_ID)
    one = GA.sc(1)
    z, d = {(1, 0): one}, {(0, 1): one}
    ok = pair_eq(pair_comm(d, z), {(0, 0): one})
    # matter elements: tau = tau_plus + I4 tau_cross with two even elements (I4 commutes with them), its
    # conjugate tau_bar = tau_plus - I4 tau_cross, another element m, and the matter's own generator
    I4 = mul(mul(E[0], E[1], S), mul(E[2], E[3], S), S)
    tp_ = add(scal(F(2), mul(E[1], E[2], S)), scal(F(3), mul(E[0], E[3], S)))
    tx_ = add(mul(E[0], E[2], S), scal(F(4), one))
    ok = ok and GA.eq(mul(I4, I4, S), GA.sc(-1)) and GA.commutes(I4, tp_, S) and GA.commutes(I4, tx_, S)
    tau, taubar = add(tp_, mul(I4, tx_, S)), sub(tp_, mul(I4, tx_, S))
    m = add(mul(E[2], E[3], S), scal(F(5), mul(E[0], E[1], S)))
    M0 = add(scal(F(7), mul(E[1], E[3], S)), GA.sc(2))
    g, w = F(3, 2), F(5)
    # the self-adjoint form of (U): H = w z d + M0 + g (z tau + d tau_bar)
    H = {(1, 1): scal(w, one), (0, 0): M0, (1, 0): scal(g, tau), (0, 1): scal(g, taubar)}
    # the matter reads the pair: [H, m] contains g z [tau, m] + g d [tau_bar, m], not zero
    tm, tbm = sub(mul(tau, m, S), mul(m, tau, S)), sub(mul(taubar, m, S), mul(m, taubar, S))
    resp = pair_comm(H, {(0, 0): m})
    ok = ok and not GA.is_zero(tm) and GA.eq(resp.get((1, 0), {}), scal(g, tm)) and GA.eq(resp.get((0, 1), {}), scal(g, tbm))
    # and the pair is written: [a, H] = w a + g tau, [a*, H] = -w a* - g tau_bar
    ok = ok and pair_eq(pair_comm(d, H), {(0, 1): scal(w, one), (0, 0): scal(g, tau)})
    ok = ok and pair_eq(pair_comm(z, H), {(1, 0): scal(-w, one), (0, 0): scal(-g, taubar)})
    # the element in [a, H] has a part without I4 and a part along I4: g tau_plus and g tau_cross, both read off
    src = pair_comm(d, H)[(0, 0)]
    ok = ok and GA.eq(scal(F(1, 2), sub(src, mul(mul(I4, src, S), I4, S))), scal(g, tau)) and not GA.eq(tau, taubar)
    ok = ok and GA.eq(sub(src, scal(g, tp_)), scal(g, mul(I4, tx_, S))) and not GA.is_zero(tx_)
    # the identity alone does not tie the two strengths: with coefficients 3/2 on z and 7 on d, and unrelated
    # elements, each variable is written by the element read through the other, with that element's coefficient
    H2 = {(1, 1): scal(w, one), (0, 0): M0, (1, 0): scal(g, tau), (0, 1): scal(F(7), m)}
    ok = ok and pair_eq(pair_comm(d, H2), {(0, 1): scal(w, one), (0, 0): scal(g, tau)})
    ok = ok and pair_eq(pair_comm(z, H2), {(1, 0): scal(-w, one), (0, 0): scal(F(-7), m)})
    # a term of higher degree: [a, z^2 d (x) tau] = 2 z d (x) tau, again the element read
    ok = ok and pair_eq(pair_comm(d, {(2, 1): tau}), {(1, 1): scal(F(2), tau)})
    # an element with no term read by the matter is not written by it: [a, w z d + M0] = w a
    ok = ok and pair_eq(pair_comm(d, {(1, 1): scal(w, one), (0, 0): M0}), {(0, 1): scal(w, one)})
    GA.check("(iv) on polynomials in z with coefficients in Cl(1,3), a = d/dz, a* = z, tau = tau+ + I4 taux: for "
             "H = 5 z d + M0 + 3/2 (z tau + d tau-bar) the matter element m has [H, m] with 3/2 z [tau, m], not "
             "zero, and [a, H] = 5 a + 3/2 tau, [a*, H] = -5 a* - 3/2 tau-bar; the element in [a, H] gives both "
             "tau+ and taux; with coefficients 3/2 and 7 and unrelated elements each variable is written by the "
             "element read through the other, so equal strengths are the self-adjoint form, not the identity; "
             "[a, z^2 d tau] = 2 z d tau; with no term read, [a, H] = 5 a", ok)
    return ok


def check_scalar_admixture_keeps_the_cone_and_changes_the_static_coupling():
    premise(R1_ID)
    premise(FIRST_ORDER_ID)
    premise(WEYL_FLAT_ID)
    ok = True
    p = TIMELIKE
    T = conserved_part([[F(x) for x in row] for row in GENERIC], p)
    T1 = conserved_part([[F(x) for x in row] for row in GENERIC2], p)
    ok = ok and is_symmetric(T) and mapvec(T, p) == [0] * 4 and trace(T) == -4
    # the stored field of a source solves the stored first-order equation, G_p[h] = S in units 8 pi G = 1
    ok = ok and einstein(field_of(T, p), p) == T and einstein_closed(field_of(T, p), p) == T
    # the formula with the gradient replaced by p is the Einstein map of the stored curvature
    ok = ok and all(einstein(Hb, q) == einstein_closed(Hb, q) for Hb in sym_basis() for q in (p, STATIC, NULLS[1][0]))
    PL = scalar_source(T, p)
    ok = ok and mapvec(PL, p) == [0] * 4 and trace(PL) == trace(T)
    # it is Q(p) id - p p times psi with Q(p) psi = tr T/3, and minus the first-order map of psi id
    psi = trace(T) / (3 * Q(p))
    ok = ok and PL == mscal(psi, madd(mscal(Q(p), idmat()), dyad(p), -1))
    ok = ok and PL == mscal(-psi, einstein(idmat(), p))
    for beta in (F(1), F(-3), F(1, 2)):
        Sb = madd(T, PL, beta)
        hb = field_of(Sb, p)
        ok = ok and einstein(hb, p) == Sb
        ok = ok and F(1, 2) * pair(T1, hb) == (bilinear(T1, T) - beta / 6 * trace(T1) * trace(T)) / Q(p)
    # two bodies at rest: the coupling is multiplied by 1 - beta/3
    A = mscal(7, dyad(unit(0)))
    B = mscal(11, dyad(unit(0)))
    base = F(1, 2) * pair(A, field_of(B, STATIC))
    ok = ok and mapvec(B, STATIC) == [0] * 4 and base == F(-77, 18)
    ratios = [F(1, 2) * pair(A, field_of(madd(B, scalar_source(B, STATIC), beta), STATIC)) / base
              for beta in (F(0), F(1), F(-3), F(1, 2), F(3))]
    ok = ok and ratios == [1, F(2, 3), 2, F(5, 6), 0]
    # with the constant reset so that the static coupling is the stored one, the residue along the free
    # directions (unchanged at a fixed constant) is 1/(1 - beta/3) times the stored one: 3/2, 1/2, 6/5
    ok = ok and [1 / r for r in ratios[1:4]] == [F(3, 2), F(1, 2), F(6, 5)]
    # the added static exchange has the sign opposite to the stored one for beta > 0
    stored_term, added = bilinear(A, B) / Q(STATIC), -F(1, 6) * trace(A) * trace(B) / Q(STATIC)
    ok = ok and stored_term == F(-77, 18) and added == F(77, 54) and stored_term * added < 0
    # on the cone the admixture has no part along the two free directions
    for k, (m1, m2) in NULLS[:3]:
        cone = madd(mscal(Q(k), idmat()), dyad(k), -1)
        ok = ok and all(pair(e, cone) == 0 for e in tt_maps(m1, m2)) and any(flat(cone))
    GA.check("(v) model A: S = T + beta/3 tr T (id - p p/Q(p)) is a conserved source, the stored field of it "
             "solves the stored first-order equation, the exchange between sources gains -beta/6 tr T1 tr T2 "
             "over Q(p), two bodies at rest have their coupling multiplied by 1 - beta/3 (ratios 1, 2/3, 2, "
             "5/6, 0 at beta = 0, 1, -3, 1/2, 3; after resetting the constant the cone is 3/2, 1/2, 6/5 times the "
             "stored one), the added static term has the opposite sign for beta > 0, and Q id - p p has no part "
             "along the two free directions at null momentum", ok)
    return ok


def check_two_dusts_with_unequal_couplings_close_in_the_field_and_fail_under_one_generator():
    premise(STRESS_ID)
    premise(R2_ID)
    ok = True
    c = F(3)
    H1, src, TA2, TB2, TB2c = sample_dusts(c)
    G1, G2, good = einstein_orders(H1)
    ok = ok and good
    # first order: G1[H1] = -kappa (T_A + c T_B)
    ok = ok and all((G1[k][a] + src[k][a] * KAPPA).trunc(1) == jz().trunc(1) for k in range(D) for a in range(D))
    ok = ok and G1[0][0].v != 0
    dA, dB, dBc, dG = flat_div(TA2), flat_div(TB2), flat_div(TB2c), flat_div(G2)
    # each dust falling in the field: neither stress is conserved in the flat sense, and the source
    # T_A + c T_B + G2/kappa is, for c = 3
    ok = ok and dB == [0, F(2321, 30000), F(11, 1200), F(1221, 16000)] and all(dA[1:])
    ok = ok and [a + c * b + g / KAPPA for a, b, g in zip(dA, dB, dG)] == [0, 0, 0, 0]
    # the second dust falling in c times the field (one generator for field and matter): the defect is
    # (c^2 - c) times the flat divergence of its stress, 6 times at c = 3
    defect = [a + c * b + g / KAPPA for a, b, g in zip(dA, dBc, dG)]
    ok = ok and defect == [(c * c - c) * b for b in dB] and defect == [6 * b for b in dB]
    ok = ok and defect[1] == F(2321, 5000) and dBc == [3 * b for b in dB]
    GA.check("(vi) model B: two dusts in the first-order field of source T_A + 3 T_B. Each falling in the "
             "field: grad.((T_A2 + 3 T_B2 + G2/kappa)(C)) = 0 exactly, with neither stress conserved alone. "
             "The second falling in 3 times the field: the same combination is 6 = 3^2 - 3 times the flat "
             "divergence of its stress, (0, 2321/5000, 11/200, 3663/8000)", ok)
    return ok


def check_fourth_order_term_adds_a_massive_mode_and_leaves_the_null_kernel():
    premise(FIRST_ORDER_ID)
    premise(R1_ID)
    ok = True
    sb = sym_basis()
    for p in [k for k, _ in NULLS] + MASS_SHELL + OFF_SHELL:
        triples = [both_maps(Hb, p) for Hb in sb]
        stored, imgs, scalars = [x[0] for x in triples], [x[1] for x in triples], [x[2] for x in triples]
        k0, k1 = 10 - rank([flat(X) for X in stored]), 10 - rank([flat(X) for X in imgs])
        if Q(p) == 0:
            ok = ok and (k0, k1) == (6, 6)
            # the kernel is the kernel of the stored map itself
            ok = ok and 10 - rank([flat(X) + flat(Y) for X, Y in zip(stored, imgs)]) == 6
        elif Q(p) == 1 / (3 * MU):
            ok = ok and (k0, k1) == (4, 5)
        else:
            ok = ok and (k0, k1) == (4, 4)
        # unchanged by displacements, symmetric for the pairing, conserved values
        ok = ok and all(flat(fourth_order_map(outer(p, unit(j)), p)) == [0] * 16 for j in range(D))
        ok = ok and all(pair(sb[i], imgs[j]) == pair(sb[j], imgs[i]) for i in range(10) for j in range(i))
        ok = ok and all(mapvec(X, p) == [0] * 4 for X in imgs)
        # the trace: (3 MU Q(p) - 1) times the scalar of the curvature
        ok = ok and all(trace(imgs[i]) == (3 * MU * Q(p) - 1) * scalars[i] for i in range(10))
        ok = ok and any(scalars)
    # at null momentum the two free directions stay in the kernel
    for k, (m1, m2) in NULLS:
        ok = ok and all(flat(fourth_order_map(e, k)) == [0] * 16 for e in tt_maps(m1, m2))
    # the added direction at Q(p) = 4 is the identity, which the stored map does not annihilate
    for p in MASS_SHELL:
        ok = ok and Q(p) == 4 and flat(fourth_order_map(idmat(), p)) == [0] * 16
        ok = ok and any(flat(einstein(idmat(), p))) and scalar_curv(idmat(), p) == 12
    ok = ok and len(MASS_SHELL) == 3 and len(OFF_SHELL) == 3
    # two bodies at rest: solve the model's equation for the static source and compare the exchange with the
    # stored one; the factor is 1 + 1/3 Q/(Q - 1/(3 MU)), so the Newtonian matching fails at short range
    A = mscal(7, dyad(unit(0)))
    B = mscal(11, dyad(unit(0)))
    factors = []
    for p in [(0, 0, 0, 1), (0, 1, 2, 2), (0, 3, 4, 0)]:
        eff = madd(B, madd(mscal(Q(p), idmat()), dyad(p), -1), -MU * trace(B) / (3 * MU * Q(p) - 1))
        h = field_of(eff, p)
        ok = ok and fourth_order_map(h, p) == B and mapvec(B, p) == [0] * 4
        factors.append(pair(A, h) / pair(A, field_of(B, p)))
        ok = ok and factors[-1] == 1 + F(1, 3) * Q(p) / (Q(p) - 1 / (3 * MU))
    ok = ok and factors == [F(16, 15), F(16, 13), F(112, 87)]
    GA.check("(vii) model C: G_p[h] + 1/12 (Q(p) id - p p) R_p[h] vanishes on displacements, is symmetric for "
             "the pairing and has conserved values; its kernel is that of the stored map at six null momenta "
             "(dimension 6, the two free directions) and at three other momenta (4), and gains the identity "
             "at three momenta with Q(p) = 4 = 1/(3 mu) (dimension 5); its trace is (Q(p)/4 - 1) R_p[h]; the static exchange of two bodies at rest is the "
             "stored one times 16/15, 16/13, 112/87 at Q(p) = -1, -9, -25 (a Yukawa term: (N) fails)", ok)
    return ok


def check_self_source_quadratic_in_the_curvature_is_conserved_and_not_a_reparametrisation():
    premise(STRESS_ID)
    premise(FIRST_ORDER_ID)
    ok = True
    samples = crossing_samples(15)
    nonzero = 0
    for (k1, e1, k2, e2) in samples:
        Th, p = theta_two_waves(k1, e1, k2, e2)
        # two first-order solutions without matter
        ok = ok and flat(einstein(e1, k1)) == [0] * 16 and flat(einstein(e2, k2)) == [0] * 16
        ok = ok and Q(p) != 0 and is_symmetric(Th) and mapvec(Th, p) == [0] * 4
        nonzero += 1 if any(flat(Th)) else 0
    ok = ok and nonzero == 15
    k1, e1, k2, e2 = samples[0]
    Th, p = theta_two_waves(k1, e1, k2, e2)
    ok = ok and Q(p) == 2 and trace(Th) == 1 and Th[0] == [F(-9, 2), F(-3, 2), 0, F(-9, 2)]
    # the closed formula used for the 21 fields agrees with the stored map
    st = local_quadratic_fields(k1, e1, k2, e2)
    ok = ok and len(st) == 21 and all(einstein(q, p) == einstein_closed(q, p) for q in st)
    # Theta is not G_p[q] for any combination q of the 21 local quadratic fields
    r0, r1, n = ansatz_ranks(samples, lambda smp, fields, pp: theta_two_waves(*smp)[0])
    ok = ok and (r0, r1, n) == (12, 13, 21)
    # control: an operator of pure trace type built on a local quadratic field gives a map that is
    rc0, rc1, n = ansatz_ranks(samples[:8], lambda smp, fields, pp: theta_trace_type(madd(fields[11], fields[10], 2), pp))
    ok = ok and (rc0, rc1) == (12, 12)
    GA.check("(viii) model D: for 15 pairs of crossing transverse trace-free waves the map "
             "a.Theta(b) = (p ^ a).P(p ^ b), P = R1 R2 + R2 R1, p = k1 + k2, is symmetric, conserved and not "
             "zero (trace 1 in the first case); the system G_p[sum c_i q_i] = Theta over the 21 local "
             "quadratic fields has rank 12 and augmented rank 13, so Theta is no local reparametrisation, "
             "while the control of pure trace type has ranks 12 and 12", ok)
    return ok


if __name__ == "__main__":
    import sys
    fns = [check_null_rotors_move_the_two_free_directions_by_displacements,
           check_coupling_of_the_mode_is_covariant_only_for_a_source_conserved_up_to_the_identity,
           check_soft_factor_is_covariant_for_one_coupling_or_none,
           check_what_reads_a_canonical_pair_writes_it,
           check_scalar_admixture_keeps_the_cone_and_changes_the_static_coupling,
           check_two_dusts_with_unequal_couplings_close_in_the_field_and_fail_under_one_generator,
           check_fourth_order_term_adds_a_massive_mode_and_leaves_the_null_kernel,
           check_self_source_quadratic_in_the_curvature_is_conserved_and_not_a_reparametrisation]
    sys.exit(0 if all([f() for f in fns]) else 1)
