"""A wave of the two free directions crossing a plane-fronted first-order field: exact checks.

Cl(1,3), signature (+,-,-,-).  k = e_0 + e_3 and l = omega (e_0 - e_3) are null, m_1 = e_1, m_2 = e_2,
q = q_1 e_1 + q_2 e_2, k_1 = q + lambda k, p = l + k_1, Q(p) = Q(q) + 2 lambda (k.l).  A linear map M of the
vectors is a 4 x 4 matrix with M(e_a) = sum_c M[c][a] e_c.  The Einstein map of hb = id + eps H_1 is expanded
with lib/gtg.py, eps carried as a truncated polynomial (arithmetic modulo eps^3) and Omega solved from the
torsion equation; a formal exponential M e^{k.x} is held as its 2-jet at the origin.  Fractions only.

(i)    the first-order part of the Einstein map at a momentum is the symbol E_p of h = -(H + H^T), on a basis
       of maps and enough momenta for a quadratic form; E_p is symmetric for the pairing and multiplies the
       outgoing free directions by Q(p)/2;
(ii)   Einstein's cross term paired with n_+, n_x, the symmetrised m_j k and P_k, on ten points that fix a
       polynomial of degree two; paired with the outgoing free directions it is -(k.l)^2 times the identity;
(iii)  the cross term of the curvature-squared self-source on such a grid;
(iv)   displacements and rotation parts of either leg change nothing; conservation; two inputs off the free
       directions do not return the identity;
(v)    the equation along the front, its solution with a pole part and a part on the front, and the
       logarithmic profile.
"""
from fractions import Fraction as F

import GA
from GA import add, mul, scal, sub
import gtg

D = 4
S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [GA.gen(i) for i in range(D)]
REC = [scal(ETA[i], E[i]) for i in range(D)]
H = F(1, 2)
K = [F(1), F(0), F(0), F(1)]
M1 = [F(0), F(1), F(0), F(0)]
M2 = [F(0), F(0), F(1), F(0)]
LAMBDAS = [F(0), F(1), F(-2)]            # three values fix a polynomial of degree two in lambda
Q_GRID_D = [-3, -2, -1, 0, 1, 2, 3]      # seven values fix a polynomial of degree six in each q_j


class Eps(object):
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
EPS2 = Eps((F(0), F(0), F(1)))


def part(x, j):
    cc = {}
    for e, c in x.c.items():
        v = c.a[j] if isinstance(c, Eps) else (c if j == 0 else 0)
        if v:
            cc[e] = F(v)
    return gtg.Jet(c=cc, nv=x.nv, order=x.order)


def jz():
    return gtg.Jet.const(0, D)


def omega_from_torsion(TH, HJ):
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


def einstein_orders(H1, H2=None):
    HJ = [[gtg.Jet.const(1 if m == a else 0, D) + H1[m][a] * EPS1 + (H2[m][a] * EPS2 if H2 is not None else 0)
           for a in range(D)] for m in range(D)]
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
    G1 = [[part(Gm[k][c], 1).v for c in range(D)] for k in range(D)]
    G2 = [[part(Gm[k][c], 2).v for c in range(D)] for k in range(D)]
    return G1, G2



# ---------------------------------------------------------------------------------------------------------
# vectors and maps
# ---------------------------------------------------------------------------------------------------------

def low(v):
    return [v[i] * ETA[i] for i in range(D)]


def vdot(u, v):
    return sum(u[i] * v[i] * ETA[i] for i in range(D))


def outer_map(u, v):
    """a -> (a.v) u"""
    vl = low(v)
    return [[F(u[c]) * vl[a] for a in range(D)] for c in range(D)]


def madd(A, B, c=1):
    return [[A[m][a] + B[m][a] * c for a in range(D)] for m in range(D)]


def mscal(c, A):
    return [[A[m][a] * c for a in range(D)] for m in range(D)]


def transpose(A):
    return [[A[a][m] * (ETA[m] * ETA[a]) for a in range(D)] for m in range(D)]


def mtrace(A):
    return sum(A[m][m] for m in range(D))


def mapply(A, v):
    return [sum(A[c][a] * v[a] for a in range(D)) for c in range(D)]


def pairm(A, B):
    """<A, B> = sum_a A(e_a) . B(e^a)."""
    return sum(A[c][a] * B[c][a] * (ETA[c] * ETA[a]) for c in range(D) for a in range(D))


def tt_maps(m1, m2):
    return (madd(outer_map(m1, m1), outer_map(m2, m2), -1), madd(outer_map(m1, m2), outer_map(m2, m1)))


def exp_field(M, k):
    """the 2-jet at the origin of M e^{k.x}."""
    X = [gtg.Jet.var(i, 0, D, 2) for i in range(D)]
    kl = low(k)
    phi = sum((X[i] * kl[i] for i in range(D)), jz())
    e = gtg.Jet.const(1, D) + phi + phi * phi * H
    return [[e * M[m][a] for a in range(D)] for m in range(D)]


def first_order(M, k):
    """the eps coefficient of the Einstein map of hb = id + eps M e^{k.x}, at the origin."""
    return einstein_orders(exp_field(M, k))[0]


def second_order(M, k):
    return einstein_orders(exp_field(M, k))[1]


def cross(Ms, ks, Mw, kw, front=None, alone=None):
    """the part of the eps^2 coefficient bilinear in Ms e^{ks.x} and Mw e^{kw.x}, at the origin."""
    Hs, Hw = exp_field(Ms, ks), exp_field(Mw, kw)
    a = einstein_orders(madd(Hs, Hw))[1]
    b = front if front is not None else einstein_orders(Hs)[1]
    c = alone if alone is not None else einstein_orders(Hw)[1]
    return [[a[i][j] - b[i][j] - c[i][j] for j in range(D)] for i in range(D)]


def symbol_E(h, p):
    """E_p[h](a) = 1/2 (Q(p) h(a) + (a.p) p tau - (a.p) d - p (a.d)) - 1/2 a (Q(p) tau - p.d), d = h(p)."""
    qp, tau, d = vdot(p, p), mtrace(h), mapply(h, p)
    pl, dl = low(p), low(d)
    pd = vdot(p, d)
    out = [[None] * D for _ in range(D)]
    for c in range(D):
        for a in range(D):
            t = qp * h[c][a] + pl[a] * p[c] * tau - pl[a] * d[c] - p[c] * dl[a]
            if c == a:
                t = t - (qp * tau - pd)
            out[c][a] = t * H
    return out


def kinematics(omega, q1, q2, lam):
    """l, q, k_1, p, k.l, and the outgoing directions built on m_j' = m_j - (m_j.q / k.l) k."""
    l = [F(omega), F(0), F(0), F(-omega)]
    q = [F(0), F(q1), F(q2), F(0)]
    kl = vdot(K, l)
    k1 = [q[i] + lam * K[i] for i in range(D)]
    p = [l[i] + k1[i] for i in range(D)]
    m1p = [M1[i] - vdot(M1, q) / kl * K[i] for i in range(D)]
    m2p = [M2[i] - vdot(M2, q) / kl * K[i] for i in range(D)]
    return l, q, k1, p, kl, tt_maps(m1p, m2p)


INS = tt_maps(M1, M2)
P_K = outer_map(K, K)


def einstein_matrix(omega, q1, q2, lam, shock=None, wave_of=None, cache=None):
    l, q, k1, p, kl, outs = kinematics(omega, q1, q2, lam)
    Hs = mscal(-H, P_K) if shock is None else shock(k1)
    front = second_order(Hs, k1)
    cols = []
    for j, ei in enumerate(INS):
        Hw = mscal(-H, ei) if wave_of is None else wave_of(ei, l)
        if cache is not None and (omega, j) in cache:
            alone = cache[(omega, j)]
        else:
            alone = second_order(Hw, l)
            if cache is not None:
                cache[(omega, j)] = alone
        cols.append(cross(Hs, k1, Hw, l, front, alone))
    return [[pairm(eo, cols[j]) for j in range(2)] for eo in outs], kl


# ---------------------------------------------------------------------------------------------------------
# the curvature-squared self-source, with GA.py
# ---------------------------------------------------------------------------------------------------------

def gvec(c):
    return add(*[scal(F(x), E[i]) for i, x in enumerate(c)] + [{}])


def grade(x, r):
    return {b: v for b, v in x.items() if len(b) == r and v != 0}


def gwedge(a, b):
    return grade(scal(H, sub(mul(a, b, S), mul(b, a, S))), 2)


def bdotv(B, a):
    return grade(scal(H, sub(mul(B, a, S), mul(a, B, S))), 1)


def sprod(A, B):
    return mul(A, B, S).get((), F(0))


def mapv(M, a):
    comp = [a.get((i,), F(0)) for i in range(D)]
    return gvec([sum(M[c][j] * comp[j] for j in range(D)) for c in range(D)])


def curvature_symbol(k, M):
    """R_k[h](B) = -1/2 k ^ h(B . k)."""
    kk = gvec(k)
    return lambda B: scal(-H, gwedge(kk, mapv(M, bdotv(B, kk))))


def theta_symbol(p, R1, R2):
    """a . Theta_p(b) = (p ^ a) . (R1 R2 + R2 R1)(p ^ b), as a matrix."""
    pp = gvec(p)
    out = [[None] * D for _ in range(D)]
    for a in range(D):
        pb = gwedge(pp, E[a])
        v = add(R1(R2(pb)), R2(R1(pb)))
        for c in range(D):
            out[c][a] = sprod(gwedge(pp, REC[c]), v)
    return out


def model_matrix(omega, q1, q2, lam):
    l, q, k1, p, kl, outs = kinematics(omega, q1, q2, lam)
    Rs = curvature_symbol(k1, P_K)
    th = [theta_symbol(p, Rs, curvature_symbol(l, ei)) for ei in INS]
    return [[pairm(eo, th[j]) for j in range(2)] for eo in outs], kl, q, p, th


def model_formula(kl, q, p):
    """-(1/2)(k.l)^2 [ n_a(q,q) n_b(q,q) - (1/2) Q(q)^2 delta ] - (1/4)(k.l)^2 Q(q) Q(p) delta."""
    nq = [vdot(q, mapply(n, q)) for n in INS]
    qq, qp = vdot(q, q), vdot(p, p)
    return [[-H * kl ** 2 * (nq[a] * nq[b] - (H * qq ** 2 if a == b else 0))
             - (F(1, 4) * kl ** 2 * qq * qp if a == b else 0) for b in range(2)] for a in range(2)]


def antisymmetric_map(B):
    """a -> a . B for B = sum B[(i, j)] e_i e_j."""
    out = [[F(0)] * D for _ in range(D)]
    for (i, j), c in B.items():
        out[j][i] += c * ETA[i]
        out[i][j] -= c * ETA[j]
    return out


def other_identification():
    """1/2 <n_a'', n_b'> for the pair m_j'' at p_0 carried by the rotation that fixes t = e_0 + e_2/2 and
    carries l to p_0, at k.l = 2, q = m_1 + m_2 on the cone, against the pair m_j' of the rotor that fixes k."""
    l, q, k1, p0, kl, outs = kinematics(1, 1, 1, F(1, 2))
    t = [F(1), F(0), F(1, 2), F(0)]
    qt = vdot(t, t)
    a = [l[i] - vdot(l, t) / qt * t[i] for i in range(D)]
    b = [p0[i] - vdot(p0, t) / qt * t[i] for i in range(D)]
    rotor = add({(): vdot(a, a)}, mul(gvec(b), gvec(a), S))
    norm = mul(rotor, GA.reverse(rotor), S).get((), F(0))

    def rot(v):
        x = mul(mul(rotor, gvec(v), S), GA.reverse(rotor), S)
        return [x.get((i,), F(0)) / norm for i in range(D)]

    carried = [rot([m[i] - vdot(m, t) / vdot(l, t) * l[i] for i in range(D)]) for m in (M1, M2)]
    ok = (vdot(p0, p0) == 0 and vdot(t, l) == vdot(t, p0) and rot(t) == t and rot(l) == p0
          and all(vdot(c, p0) == 0 for c in carried))
    second = tt_maps(*carried)
    return ok, [[pairm(second[x], outs[y]) / 2 for y in range(2)] for x in range(2)]


# ---------------------------------------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------------------------------------

def check_first_order_symbol_is_symmetric_and_scales_the_outgoing_free_directions():
    momenta = []
    for i in range(D):
        momenta.append([F(1) if c == i else F(0) for c in range(D)])
        for j in range(i + 1, D):
            momenta.append([F(1) if c in (i, j) else F(0) for c in range(D)])
    bad, count = 0, 0
    for p in momenta:
        for c in range(D):
            for a in range(D):
                M = [[F(1) if (x, y) == (c, a) else F(0) for y in range(D)] for x in range(D)]
                h = mscal(-1, madd(M, transpose(M)))
                count += 1
                if first_order(M, p) != symbol_E(h, p):
                    bad += 1
    A = [[F((3 * i + 5 * j * j + i * j) % 7 - 3) for j in range(D)] for i in range(D)]
    B = [[F((2 * i * i + j + 3 * i * j) % 5 - 2) for j in range(D)] for i in range(D)]
    A, B = madd(A, transpose(A)), madd(B, transpose(B))
    scaled, sym, dust = 0, 0, 0
    vw = [F(2), F(1), F(-3), F(5)]
    for omega, q1, q2, lam in ((1, 2, 1, F(1)), (3, 1, -2, F(1, 3)), (1, 3, 4, F(-25, 4)), (2, 1, 1, F(0))):
        l, q, k1, p, kl, outs = kinematics(omega, q1, q2, lam)
        if vdot(p, p) != vdot(q, q) + 2 * lam * kl:
            bad += 1
        for n in outs:
            if (mtrace(n) == 0 and mapply(n, p) == [0, 0, 0, 0] and mapply(n, K) == [0, 0, 0, 0]
                    and symbol_E(n, p) == mscal(H * vdot(p, p), n) and pairm(n, n) == 2):
                scaled += 1
            # the bilinear stress of null dust along k, rho_1 ((a.v_w) k + (a.k) v_w) + rho_2 (a.k) k
            if (pairm(n, madd(outer_map(K, vw), outer_map(vw, K))) == 0 and pairm(n, P_K) == 0
                    and pairm(n, madd(outer_map(l, vw), outer_map(vw, l))) == 2 * vdot(vw, mapply(n, l))):
                dust += 1
        if pairm(A, symbol_E(B, p)) == pairm(symbol_E(A, p), B) and pairm(outs[0], outs[1]) == 0:
            sym += 1
    along_l = pairm(kinematics(1, 2, 1, F(1))[5][0], madd(outer_map([F(1), F(0), F(0), F(-1)], vw),
                                                         outer_map(vw, [F(1), F(0), F(0), F(-1)])))
    frames_ok, other = other_identification()
    ok = (bad == 0 and count == 160 and len(momenta) == 10 and scaled == 8 and sym == 4 and dust == 8
          and along_l == -19 and frames_ok and other == [[F(7, 25), F(24, 25)], [F(-24, 25), F(7, 25)]])
    GA.check("(i) on the 16 unit maps M and 10 momenta p (enough for a quadratic form in p) the eps coefficient "
             "of the Einstein map of id + eps M e^{p.x} is E_p[-(M + M^T)]; at four momenta p = l + q + lambda k, "
             "three of them off the cone, the maps n_+', n_x' are trace-free, annihilate p and k, have "
             "<n', n'> = 2 and <n_+', n_x'> = 0, and E_p[n'] = (Q(p)/2) n'; <A, E_p[B]> = <E_p[A], B> for two "
             "symmetric maps; Q(p) = Q(q) + 2 lambda k.l; the bilinear stress of null dust along k, the symmetrised "
             "v_w k and P_k, pairs to zero with n' for v_w = (2, 1, -3, 5) at the four momenta (the symmetrised "
             "v_w l does not: -19 at the first); with the pair at p_0 carried by the rotation that fixes "
             "e_0 + e_2/2 in place of the rotor that fixes k, at q = (1, 1), the change of pair is the rotation "
             "[[7/25, 24/25], [-24/25, 7/25]]", ok)
    return ok


def check_einstein_cross_term_is_minus_the_square_of_k_dot_l_times_the_identity():
    fixed = list(INS) + [madd(outer_map(m, K), outer_map(K, m)) for m in (M1, M2)] + [P_K]
    points = [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1),
              (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    # the ten points that fix a polynomial of total degree two: the origin, +-e_i, e_i + e_j
    marks = sorted((x + 3 * y + 9 * z + 1) ** 2 for x, y, z in points)
    unisolvent = marks == [0, 1, 4, 4, 16, 25, 64, 100, 121, 169]
    cache, bad, count = {}, 0, 0
    Hs = mscal(-H, P_K)
    for q1, q2, lam in points:
        l, q, k1, p, kl, outs = kinematics(1, q1, q2, F(lam))
        front = second_order(Hs, k1)
        for b, n in enumerate(INS):
            if b not in cache:
                cache[b] = second_order(mscal(-H, n), l)
            C = cross(Hs, k1, mscal(-H, n), l, front, cache[b])
            count += 1
            want = [-kl ** 2 if a == b else 0 for a in range(2)] + [0, 0, 0]
            if [pairm(fx, C) for fx in fixed] != want or kl != 2:
                bad += 1
    extra = []
    for omega, q1, q2, shift in ((2, 1, 1, F(0)), (3, 1, -2, F(1, 3)), (1, 3, 4, F(0))):
        kl = 2 * omega
        lam = F(q1 * q1 + q2 * q2) / (2 * kl) + shift
        m, kl2 = einstein_matrix(omega, q1, q2, lam)
        p = kinematics(omega, q1, q2, lam)[3]
        extra.append((m, kl2, vdot(p, p), lam))
    ok = (bad == 0 and count == 20 and unisolvent
          and extra == [([[-16, 0], [0, -16]], 4, 0, F(1, 4)), ([[-36, 0], [0, -36]], 6, 4, F(3, 4)),
                        ([[-4, 0], [0, -4]], 2, 0, F(25, 4))])
    GA.check("(ii) for h_s = P_k at k_1 = q + lambda k and the wave n_b e^{l.x}, H_1 = -h/2, at k.l = 2: the "
             "part of the eps^2 coefficient of the Einstein map bilinear in the two pairs with n_a to "
             "-(k.l)^2 delta_ab and with the symmetrised m_1 k, the symmetrised m_2 k and P_k to zero, at the "
             "ten points (q_1, q_2, lambda) = 0, +-e_i, e_i + e_j that fix a polynomial of degree two; paired "
             "with n_+', n_x' it is -(k.l)^2 times the identity at three further momenta with k.l = 4, 6, 2, "
             "two on the cone and one off it", ok)
    return ok


def check_curvature_squared_cross_term_is_trace_free_on_the_cone_plus_a_front_term():
    bad, count, conserved = 0, 0, 0
    for q1 in Q_GRID_D:
        for q2 in Q_GRID_D:
            for lam in LAMBDAS:
                m, kl, q, p, th = model_matrix(1, q1, q2, lam)
                count += 1
                if m != model_formula(kl, q, p):
                    bad += 1
                if all(mapply(t, p) == [0, 0, 0, 0] and t == transpose(t) for t in th):
                    conserved += 1
    on = []
    for omega, q1, q2 in ((1, 2, 1), (3, 1, -2), (1, 3, 4)):
        kl = 2 * omega
        lam0 = F(q1 * q1 + q2 * q2) / (2 * kl)
        m, kl2, q, p, th = model_matrix(omega, q1, q2, lam0)
        on.append((vdot(p, p), [[x / kl ** 2 for x in r] for r in m], m == model_formula(kl, q, p)))
    off = model_matrix(1, 2, 1, F(5, 4) + 1)[0]
    ok = (bad == 0 and count == 147 and conserved == 147
          and on[0] == (0, [[F(7, 4), F(-6)], [F(-6), F(-7, 4)]], True)
          and on[1] == (0, [[F(7, 4), F(-6)], [F(-6), F(-7, 4)]], True)
          and on[2] == (0, [[F(527, 4), F(84)], [F(84), F(-527, 4)]], True)
          and off == [[F(27), F(-24)], [F(-24), F(13)]])
    GA.check("(iii) (p ^ a).(R_s R_w + R_w R_s)(p ^ b) for h_s = P_k, h_w = n, paired with n_+', n_x', equals "
             "-(1/2)(k.l)^2 (n_a(q,q) n_b(q,q) - Q(q)^2 delta/2) - (1/4)(k.l)^2 Q(q) Q(p) delta at the 147 points "
             "q_1, q_2 in {-3..3}, lambda in {0, 1, -2}; it is symmetric and annihilates p at each; on the cone "
             "at q = (2, 1), (1, -2), (3, 4) it is (k.l)^2 times [[7/4, -6], [-6, -7/4]] twice and "
             "[[527/4, 84], [84, -527/4]], trace-free; one step off the cone at q = (2, 1) it is "
             "[[27, -24], [-24, 13]]", ok)
    return ok


XI = ([F(0), F(1), F(0), F(0)], [F(1), F(2), F(-1), F(3)])
BIV = {(0, 1): F(1), (1, 2): F(2), (0, 3): F(-1), (2, 3): F(3), (0, 2): F(1, 2), (1, 3): F(-2)}


def changed_legs():
    """two changes of the plane-fronted leg and two of the wave leg: a displacement and a rotation part."""
    B = antisymmetric_map(BIV)
    shocks = [lambda k1: madd(mscal(-H, P_K), outer_map(XI[0], k1), -1), lambda k1: madd(mscal(-H, P_K), B)]
    waves = [lambda e, l: madd(mscal(-H, e), outer_map(XI[1], l), -1), lambda e, l: madd(mscal(-H, e), B)]
    return shocks, waves


def check_on_the_cone_displacements_and_rotation_parts_of_either_leg_change_nothing():
    shocks, waves = changed_legs()
    omega, q1, q2, lam = 3, 1, -2, F(5, 12)
    kl = 2 * omega
    same = sum(1 for sh in shocks if einstein_matrix(omega, q1, q2, lam, shock=sh)[0]
               == [[-kl ** 2, 0], [0, -kl ** 2]])
    same += sum(1 for w in waves if einstein_matrix(omega, q1, q2, lam, wave_of=w)[0]
                == [[-kl ** 2, 0], [0, -kl ** 2]])
    l, q, k1, p, kl2, outs = kinematics(omega, q1, q2, lam)
    disp = madd(outer_map(XI[1], k1), outer_map(k1, XI[1]))
    Rd = curvature_symbol(k1, disp)
    flat = all(not Rd(gwedge(E[a], E[b])) for a in range(D) for b in range(a + 1, D))
    lbar = [F(1), F(0), F(0), F(-1)]
    others = (outer_map(M1, M1), madd(outer_map(M1, lbar), outer_map(lbar, M1)))
    ctrl = [[pairm(eo, cross(mscal(-H, P_K), k1, mscal(-H, w), l)) / kl ** 2 for w in others] for eo in outs]
    ok = same == 4 and vdot(p, p) == 0 and kl2 == 6 and flat and ctrl == [[-H, 0], [0, 0]]
    GA.check("(iv) on the cone, at q = (1, -2), k.l = 6: Einstein's paired cross term stays -(k.l)^2 id when "
             "the plane-fronted leg is changed by the displacement of e_1 at k_1 (H -> H - xi (a.k_1)) or by a "
             "generic antisymmetric part, and when the wave leg is changed by the displacement of a generic "
             "vector at l or by that antisymmetric part; the curvature symbol of a displacement at k_1 "
             "vanishes; with the wave leg replaced by P_{m_1} and by the symmetrised m_1 (e_0 - e_3) the same "
             "pairing gives (k.l)^2 [[-1/2, 0], [0, 0]], not the identity", ok)
    return ok


def check_off_the_cone_the_plane_fronted_leg_changes_the_pairing_by_a_multiple_of_the_square_of_p():
    shocks, waves = changed_legs()
    ratios, wave_same = [], 0
    for lam in (F(1), F(2)):
        qp = F(-5) + 4 * lam
        l, q, k1, p, kl, outs = kinematics(1, 2, 1, lam)
        if vdot(p, p) != qp or kl != 2:
            return False
        ratios.append([[[(x + (4 if a == b else 0)) / qp for b, x in enumerate(row)] for a, row in
                        enumerate(einstein_matrix(1, 2, 1, lam, shock=sh)[0])] for sh in shocks])
        if lam == 1:
            wave_same = sum(1 for w in waves[:1] if einstein_matrix(1, 2, 1, lam, wave_of=w)[0] == [[-4, 0], [0, -4]])
            C = cross(mscal(-H, P_K), k1, mscal(-H, INS[0]), l)
            conserved = mapply(C, p) == [0, 0, 0, 0]
    ok = (ratios[0] == ratios[1] and ratios[0][0] == [[F(-1), -H], [H, F(-1)]]
          and any(any(r) for r in ratios[0][1]) and wave_same == 1 and conserved)
    GA.check("(iv) off the cone, at q = (2, 1), k.l = 2, lambda = 1 and 2 (Q(p) = -1 and 3): a displacement of "
             "the plane-fronted leg by e_1 changes Einstein's paired cross term by Q(p) times "
             "[[-1, -1/2], [1/2, -1]] at both, and the antisymmetric part by Q(p) times one nonzero matrix at "
             "both; a displacement of the wave leg changes nothing at lambda = 1; the bilinear Einstein term "
             "annihilates p there", ok)
    return ok


def check_equation_along_the_front_pole_part_and_the_logarithmic_profile():
    Jet = gtg.Jet
    u = Jet.var(0, 0, 1, 9)
    X0 = u * u * F(3) + u * u * u * F(-2) + u * u * u * u * u * F(1, 2)     # any primitive data
    good = 0
    for omega, q1, q2 in ((1, 2, 1), (3, 1, -2), (1, 3, 4)):
        kl = F(2 * omega)
        qq = -F(q1 * q1 + q2 * q2)
        lam0 = -qq / (2 * kl)
        chi = X0.d(0) - X0 * lam0
        m0 = model_matrix(omega, q1, q2, lam0)[0]
        m_at = [model_matrix(omega, q1, q2, lam0 + s)[0] for s in (1, 2)]
        for a in range(2):
            for b in range(2):
                # M(lambda) = m0 + (lambda - lambda_0) m1 exactly (linear in lambda)
                m1 = m_at[0][a][b] - m0[a][b]
                linear = m_at[1][a][b] - m0[a][b] == 2 * m1
                expect = -H * kl ** 3 * qq if a == b else 0
                A = (X0 * m0[a][b] + chi * m1) * (-1 / kl)
                lhs = (A.d(0) - A * lam0) * kl
                rhs = (chi * (m0[a][b] - lam0 * m1) + chi.d(0) * m1) * -1
                if linear and m1 == expect and lhs.trunc(7) == rhs.trunc(7) and bool(lhs.trunc(7)):
                    good += 1
    # the logarithmic profile f = -log(y_1^2 + y_2^2): S(d) f = 2 x (trace-free part of D^4 f) = 2 D^4 f
    pts, vals = [(F(2), F(1)), (F(1), F(1)), (F(3), F(-2))], []
    for b1, b2 in pts:
        y1, y2 = Jet.var(0, b1, 2, 3), Jet.var(1, b2, 2, 3)
        r2 = y1 * y1 + y2 * y2
        f1, f2 = (y1 * -2) / r2, (y2 * -2) / r2
        d1111, d1112 = f1.d(0).d(0).d(0).v, f1.d(0).d(0).d(1).v
        d1122, d1222, d2222 = f1.d(0).d(1).d(1).v, f1.d(1).d(1).d(1).v, f2.d(1).d(1).d(1).v
        pp, pc, cc = d1111 - 2 * d1122 + d2222, 2 * (d1112 - d1222), 4 * d1122
        size = (b1 * b1 + b2 * b2) ** 2
        # trace-free part of the translation map, per unit X/2 and ell^4: (1/2) D^4 f, eigenvalues +-24/|b|^4
        half = (pp * H, pc * H)
        # the closed form: d_++ = 48 <z^-4>_0, d_+x = 48 <B_P z^-4>_0, z = b_1 + B_P b_2, B_P = e_1 e_2
        bp = mul(E[1], E[2], S)
        zinv = scal(1 / (b1 * b1 + b2 * b2), sub({(): b1}, scal(b2, bp)))
        z4 = mul(mul(zinv, zinv, S), mul(zinv, zinv, S), S)
        closed = (48 * z4.get((), F(0)), 48 * mul(bp, z4, S).get((), F(0)))
        vals.append((pp + cc == 0, (half[0] ** 2 + half[1] ** 2) * size ** 2 == 24 ** 2, half,
                     closed == (pp, pc) and mul(bp, bp, S).get((), F(0)) == -1))
    ok = (good == 12 and all(v[0] and v[1] and v[3] for v in vals) and vals[1][2] == (F(-6), F(0))
          and vals[0][2] == (F(-168, 625), F(576, 625)) and vals[2][2][1] == F(-2880, 28561))
    GA.check("(v) at three momenta, with X_0 a polynomial and chi = X_0' - lambda_0 X_0: the curvature-squared "
             "pairing is M_0 + (lambda - lambda_0) M_1 with M_1 = -(1/2)(k.l)^3 Q(q) times the identity, and "
             "A = -(M_0 X_0 + M_1 chi)/(k.l) satisfies (k.l)(d/du - lambda_0) A = -M(d/du) chi entry by entry; "
             "for f = -log(y_1^2 + y_2^2) at b = (2, 1), (1, 1), (3, -2) the fourth-derivative map is "
             "trace-free and half of it has entries with sum of squares (24/|b|^4)^2: (-168/625, 576/625) at "
             "(2, 1) and (-6, 0) at (1, 1); both entries equal 48 <z^-4>_0 and 48 <B_P z^-4>_0 with "
             "z = b_1 + B_P b_2 at the three points (cross entry -5760/28561 at (3, -2))", ok)
    return ok


if __name__ == "__main__":
    check_first_order_symbol_is_symmetric_and_scales_the_outgoing_free_directions()
    check_einstein_cross_term_is_minus_the_square_of_k_dot_l_times_the_identity()
    check_curvature_squared_cross_term_is_trace_free_on_the_cone_plus_a_front_term()
    check_on_the_cone_displacements_and_rotation_parts_of_either_leg_change_nothing()
    check_off_the_cone_the_plane_fronted_leg_changes_the_pairing_by_a_multiple_of_the_square_of_p()
    check_equation_along_the_front_pole_part_and_the_logarithmic_profile()
    print("failures:", GA.FAILURES)
