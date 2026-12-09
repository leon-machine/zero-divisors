"""One-loop gauge-field self-energy at gauge parameter one, the ghost loop and the Slavnov-Taylor logarithms.

Vectors are GA elements; the cubic vertex of three gauge quanta (polarisation, incoming momentum), momenta summing
to zero, is V(1,2,3) = (u1.u2)((k1-k2).u3) + (u2.u3)((k2-k3).u1) + (u3.u1)((k3-k1).u2), the stored one.

(A) Cl(1,3). Line identity: V with u1 = k1 equals (Q(k3) - Q(k2))(u2.u3) + (k2.u2)(k2.u3) - (k3.u2)(k3.u3).
(B) Cl(1,3). Two-point integrand in units of g^2 C, l the loop momentum, q = -(l+k):
      pi(u,w;l) = -1/2 sum V(u,k;e_c,l;e_d,q) V(w,k;e^c,l;e^d,q)/(Q(l)Q(l+k)) + 3 (u.w)/Q(l)
                  + ((l+k).u)(l.w)/(Q(l)Q(l+k)),
    gauge loop, quartic term, ghost loop. Then pi(k,b;l) = h(l+k) - h(l) + w(l) - w(-l-k) exactly, with
    h(l) = (2 l.b - 5/4 k.b)/Q(l), w(l) = Q(k)((2l+k).b)/(8 Q(l)Q(l+k)); without the ghost loop this fails by
    exactly the ghost term. The Dirac loop contracts to a shift difference by the line identity of the Dirac line.
(C) Cl(4,0), the form after the imported Wick rotation. The part of degree -4 in l, averaged over directions
    (exactly, on the 24 roots of D4, a design of strength five): gauge loop with quartic term -19/12, +11/6; ghost
    loop -1/12, -1/6; sum -5/3 (Q(k)(u.w) - (k.u)(k.w)); Dirac loop +4/3 per unit index.
(D) Cl(4,0). Three gauge quanta, su(2) of the stored bivectors: triangle 13/8, quartic-cubic -9/4, ghost -1/24
    of the tree vertex per unit of C, sum -2/3; Dirac triangle +4/3 per unit index. Ghost two-point -1/2, ghost
    vertex 1/8 + 3/8. So V3 - G2 = GhV - Gh2 = 1 (in units of C), and the running coefficient is -11/3 C + 4/3 T.
(E) Cl(9,0). The stored twelve bivectors: -tr(ad ad) = C h and -1/2 tr_W = h/2 with C = 2 on the weak block
    (doublet: even elements of the e0,e1,e2 algebra, left multiplication) and C = 3 on the colour block (triplet:
    the vectors e3..e8 under the commutator), zero on the centre; tr(ad_a ad_b ad_c) = 1/2 f_bc^e tr(ad_a ad_e).
"""
from fractions import Fraction as F
from itertools import permutations

import GA
from tp_premise import premise

FIELD_BRST_ID = "synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent"
YM_TREE_ID = ("synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-"
              "tree-level")
GHOST_QUANTA_ID = ("synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-"
                   "second-order")
GAUGE_CHANGE_ID = "synthesis.gauge-change-of-the-photon-line-dresses-the-dirac-line-and-shifts-closed-loops"
INTEGRALS_ID = "synthesis.imported-one-loop-integrals-and-pauli-villars-regulators"

M4 = GA.sig(1, 3)
E4 = GA.sig(4, 0)
E9 = GA.sig(9, 0)
ZERO = {}


def vec(c):
    return GA.add(*[GA.scal(F(x), GA.gen(i)) for i, x in enumerate(c) if x != 0]) if any(c) else {}


def vd(u, w, sq):
    """Scalar product of two vectors (the scalar part of the symmetrised Clifford product)."""
    return sum((c * w.get(b, 0) * sq[b[0]] for b, c in u.items()), F(0))


def frame(sq):
    e = [GA.gen(i) for i in range(4)]
    return e, [GA.scal(sq[i], e[i]) for i in range(4)]


# ---------------------------------------------------------------- jets: v0 + eps v1 for vectors, lists for scalars
def J(v0, v1=ZERO):
    return (v0, v1)


def jv_add(*us):
    return (GA.add(*[u[0] for u in us]), GA.add(*[u[1] for u in us]))


def jv_neg(u):
    return (GA.neg(u[0]), GA.neg(u[1]))


def jv_sub(u, w):
    return jv_add(u, jv_neg(w))


def jd(u, w, sq, N):
    c = [vd(u[0], w[0], sq), vd(u[0], w[1], sq) + vd(u[1], w[0], sq), vd(u[1], w[1], sq)]
    return c[:N + 1]


def s_add(*xs):
    return [sum(c) for c in zip(*xs)]


def s_sc(c, x):
    return [F(c) * y for y in x]


def s_mul(N, *xs):
    r = xs[0]
    for x in xs[1:]:
        r = GA.ps_mul(r, x, N)
    return r


def s_inv(x, N):
    return GA.ps_inv(x, N)


def jV(l1, l2, l3, sq, N):
    """The cubic vertex on three legs (polarisation jet, momentum jet)."""
    (u1, k1), (u2, k2), (u3, k3) = l1, l2, l3
    return s_add(s_mul(N, jd(u1, u2, sq, N), jd(jv_sub(k1, k2), u3, sq, N)),
                 s_mul(N, jd(u2, u3, sq, N), jd(jv_sub(k2, k3), u1, sq, N)),
                 s_mul(N, jd(u3, u1, sq, N), jd(jv_sub(k3, k1), u2, sq, N)))


def V0(u1, k1, u2, k2, u3, k3, sq):
    return jV((J(u1), J(k1)), (J(u2), J(k2)), (J(u3), J(k3)), sq, 0)[0]


# ---------------------------------------------------------------- two-point integrand, units g^2 C
def two_point(u, w, l, k, sq, N, gauge=1, quartic=3, ghost=1, half=F(1, 2)):
    """pi(u, w; l) as a jet; l, k momentum jets, u, w vectors."""
    e, re = frame(sq)
    lk = jv_add(l, k)
    q = jv_neg(lk)
    il = s_inv(jd(l, l, sq, N), N)
    ilk = s_inv(jd(lk, lk, sq, N), N)
    tot = [F(0)] * (N + 1)
    if gauge:
        s = [F(0)] * (N + 1)
        for c in range(4):
            for d in range(4):
                s = s_add(s, s_mul(N, jV((J(u), k), (J(e[c]), l), (J(e[d]), q), sq, N),
                                   jV((J(w), k), (J(re[c]), l), (J(re[d]), q), sq, N)))
        tot = s_add(tot, s_sc(-half * gauge, s_mul(N, s, il, ilk)))
    if quartic:
        tot = s_add(tot, s_sc(quartic * vd(u, w, sq), il))
    if ghost:
        tot = s_add(tot, s_sc(ghost, s_mul(N, jd(lk, J(u), sq, N), jd(l, J(w), sq, N), il, ilk)))
    return tot


def dirac_two_point(u, w, l, k, sq, N):
    """4 <l w (l+k) u>_0 / (Q(l)Q(l+k)), per unit index: the massless Dirac loop."""
    lk = jv_add(l, k)

    def s0(a, b, c, d):
        return GA.mul(GA.mul(a, b, sq), GA.mul(c, d, sq), sq).get((), F(0))
    num = [s0(l[0], w, lk[0], u), s0(l[1], w, lk[0], u) + s0(l[0], w, lk[1], u), s0(l[1], w, lk[1], u)][:N + 1]
    return s_sc(4, s_mul(N, num, s_inv(jd(l, l, sq, N), N), s_inv(jd(lk, lk, sq, N), N)))


# ---------------------------------------------------------------- the design of strength five
def d4_roots():
    pts = []
    for i in range(4):
        for j in range(i + 1, 4):
            for si in (1, -1):
                for sj in (1, -1):
                    c = [0, 0, 0, 0]
                    c[i], c[j] = si, sj
                    pts.append(vec(c))
    return pts


def sphere_average(fn, order):
    """Average over directions of |l|^4 times the eps^order coefficient of fn(l) (homogeneous of degree -4)."""
    pts = d4_roots()
    return sum((fn(J(l))[order] * vd(l, l, E4) ** 2 for l in pts), F(0)) / len(pts)


def two_coefficients(fn):
    """c1, c2 with average = c1 Q(k)(u.w) + c2 (k.u)(k.w), from two pairs; a third pair must agree."""
    k = vec((1, 2, -1, 3))
    pairs = [(vec((2, 0, 1, 1)), vec((1, -1, 3, 2))), (vec((0, 1, 1, -2)), vec((3, 1, 0, 1))),
             (vec((1, 1, 0, 2)), vec((-1, 2, 2, 1)))]
    rows, vals = [], []
    for (u, w) in pairs:
        rows.append((vd(k, k, E4) * vd(u, w, E4), vd(k, u, E4) * vd(k, w, E4)))
        vals.append(sphere_average(lambda l: fn(u, w, l, J(ZERO, k)), 2))
    det = rows[0][0] * rows[1][1] - rows[0][1] * rows[1][0]
    c1 = (vals[0] * rows[1][1] - rows[0][1] * vals[1]) / det
    c2 = (rows[0][0] * vals[1] - rows[1][0] * vals[0]) / det
    return c1, c2, c1 * rows[2][0] + c2 * rows[2][1] == vals[2]


# ---------------------------------------------------------------- colour: the stored bivectors
def _bv(i, j):
    return GA.mul(GA.gen(i), GA.gen(j), E9)


def _comm(x, y):
    return GA.sub(GA.mul(x, y, E9), GA.mul(y, x, E9))


def _ip(x, y):
    return GA.mul(x, y, E9).get((), F(0))


def weak_bivectors():
    return [GA.scal(F(1, 2), _bv(1, 2)), GA.scal(F(1, 2), _bv(2, 0)), GA.scal(F(1, 2), _bv(0, 1))]


def colour_bivectors():
    """The eight traceless bivectors of the e3..e8 block commuting with J = e34 + e56 + e78."""
    Jb = GA.add(_bv(3, 4), _bv(5, 6), _bv(7, 8))
    so6 = [_bv(i, j) for i in range(3, 9) for j in range(i + 1, 9)]
    rows = sorted({b for x in so6 for b in _comm(x, Jb)})
    ker = GA.field_kernel([[_comm(x, Jb).get(r, F(0)) for x in so6] for r in rows])
    out = []
    for v in ker:
        x = GA.add(*[GA.scal(v[i], so6[i]) for i in range(len(so6)) if v[i] != 0])
        y = GA.sub(x, GA.scal(_ip(x, Jb) / _ip(Jb, Jb), Jb))
        if not GA.is_zero(y):
            keys = sorted({b for z in out + [y] for b in z})
            if GA.field_rank([[z.get(kk, F(0)) for kk in keys] for z in out + [y]]) == len(out) + 1:
                out.append(y)
    return out, GA.scal(F(1, 2), Jb)


def adjoint_matrices(gens):
    """ad_a as matrices on the span of gens: [T_a, T_b] = sum_c ad_a[c][b] T_c (coordinates by the Gram matrix)."""
    n = len(gens)
    gram = [[_ip(x, y) for y in gens] for x in gens]
    ads = []
    for a in range(n):
        cols = []
        for b in range(n):
            cm = _comm(gens[a], gens[b])
            cols.append(GA.field_solve(gram, [_ip(g, cm) for g in gens]))
        ads.append([[cols[b][c] for b in range(n)] for c in range(n)])
    return ads


def mtr(*ms):
    r = ms[0]
    for m in ms[1:]:
        r = GA.mat_mul(r, m)
    return sum((r[i][i] for i in range(len(r))), F(0))


def su2_f():
    """f(a,b,c) with [T_a, T_b] = f(a,b,c) T_c for the stored weak bivectors (orthonormal for 4 kappa)."""
    T = weak_bivectors()
    return lambda a, b, c: -4 * _ip(_comm(T[a], T[b]), T[c])


# ---------------------------------------------------------------- three-point logarithms (su(2), Cl(4,0))
def three_point_parts(us, ks, cols):
    """Coefficients of eps (degree -4 in l), averaged, of the triangle, quartic-cubic and ghost terms."""
    f = su2_f()
    e, re = frame(E4)
    N = 1
    Fm = [[[F(f(a, c, d)) for c in range(3)] for d in range(3)] for a in range(3)]       # [a][d][c]
    Mg = [[[F(f(d, a, c)) for c in range(3)] for d in range(3)] for a in range(3)]       # ghost colour [a][d][c]
    ctr3 = {s: mtr(Fm[cols[s[2]]], Fm[cols[s[1]]], Fm[cols[s[0]]]) for s in permutations(range(3))}
    gtr3 = {s: mtr(Mg[cols[s[2]]], Mg[cols[s[1]]], Mg[cols[s[0]]]) for s in permutations(range(3))}

    def ff(a, b, c, d):
        return sum(f(a, b, x) * f(c, d, x) for x in range(3))

    def vmat(i, lin):
        lout = jv_add(lin, J(ZERO, ks[i]))
        return [[jV((J(us[i]), J(ZERO, ks[i])), (J(e[g]), lin), (J(e[dl]), jv_neg(lout)), E4, N) for g in range(4)]
                for dl in range(4)], lout

    def jmm(A, B):
        return [[s_add(*[s_mul(N, A[i][t], B[t][j]) for t in range(4)]) for j in range(4)] for i in range(4)]

    def jtr(A):
        return s_add(*[A[i][i] for i in range(4)])

    def G(l):
        return s_inv(jd(l, l, E4, N), N)

    def tri(l):
        r = [F(0)] * (N + 1)
        for s in permutations(range(3)):
            V1, l1 = vmat(s[0], l)
            V2, l2 = vmat(s[1], l1)
            V3, _ = vmat(s[2], l2)
            r = s_add(r, s_sc(-F(1, 6) * ctr3[s], s_mul(N, jtr(jmm(jmm(V3, V2), V1)), G(l), G(l1), G(l2))))
        return r

    def gho(l):
        r = [F(0)] * (N + 1)
        for s in permutations(range(3)):
            l1 = jv_add(l, J(ZERO, ks[s[0]]))
            l2 = jv_add(l1, J(ZERO, ks[s[1]]))
            num = s_mul(N, jd(l1, J(us[s[0]]), E4, N), jd(l2, J(us[s[1]]), E4, N), jd(l, J(us[s[2]]), E4, N))
            r = s_add(r, s_sc(F(1, 3) * gtr3[s], s_mul(N, num, G(l), G(l1), G(l2))))
        return r

    def swo(l):
        r = [F(0)] * (N + 1)
        for i in range(3):
            j, m = [x for x in range(3) if x != i]
            V1, l1 = vmat(i, l)                                   # [out delta][in gamma], colour f(a_i, c, d)
            uj, um, ujm = us[j], us[m], vd(us[j], us[m], E4)
            lor = [F(0)] * 3
            # K2[(d,dl),(c,g)] = sum_s col_s[d][c] L_s[dl][g]; trace with c3[(c,g),(d,dl)] = f(a_i,d,c) V1[g][dl]
            tot = [F(0)] * (N + 1)
            cs = [sum(ff(cols[j], cols[m], c, d) * f(cols[i], d, c) for c in range(3) for d in range(3)),
                  sum(ff(cols[j], c, cols[m], d) * f(cols[i], d, c) for c in range(3) for d in range(3)),
                  sum(ff(cols[j], d, cols[m], c) * f(cols[i], d, c) for c in range(3) for d in range(3))]
            for g in range(4):
                for dl in range(4):
                    a_g, a_d = vd(uj, e[g], E4), vd(uj, e[dl], E4)
                    b_g, b_d = vd(um, e[g], E4), vd(um, e[dl], E4)
                    gd = vd(e[g], e[dl], E4)
                    L = cs[0] * (a_g * b_d - a_d * b_g) + cs[1] * (ujm * gd - a_d * b_g) + cs[2] * (ujm * gd - a_g * b_d)
                    if L:
                        tot = s_add(tot, s_sc(L, V1[g][dl]))
            r = s_add(r, s_sc(-F(1, 1), s_mul(N, tot, G(l), G(l1))))
        return r

    return sphere_average(tri, 1), sphere_average(swo, 1), sphere_average(gho, 1)


def dirac_triangle(us, ks, cols):
    """1/3 sum over orderings of 4 <l u_m l2 u_j l1 u_i>_0 tr(X_m X_j X_i) / (Q Q Q), on the weak doublet."""
    T = weak_bivectors()
    N = 1

    def ctr(a, b, c):                                              # complex trace on the doublet = 2 <T T T>_0
        return 2 * GA.mul(GA.mul(T[a], T[b], E9), T[c], E9).get((), F(0))

    def s0(*xs):
        r = xs[0]
        for x in xs[1:]:
            r = GA.mul(r, x, E4)
        return r.get((), F(0))

    def fn(l):
        r = [F(0)] * (N + 1)
        for s in permutations(range(3)):
            i, j, m = s
            l1 = jv_add(l, J(ZERO, ks[i]))
            l2 = jv_add(l1, J(ZERO, ks[j]))
            num = [s0(l[0], us[m], l2[0], us[j], l1[0], us[i]),
                   s0(l[0], us[m], l2[1], us[j], l1[0], us[i]) + s0(l[0], us[m], l2[0], us[j], l1[1], us[i])]
            den = s_mul(N, s_inv(jd(l, l, E4, N), N), s_inv(jd(l1, l1, E4, N), N), s_inv(jd(l2, l2, E4, N), N))
            r = s_add(r, s_sc(F(4, 3) * ctr(cols[m], cols[j], cols[i]), s_mul(N, num, den)))
        return r
    return sphere_average(fn, 1)


# ================================================================ checks
def check_line_identity_of_the_cubic_vertex_and_its_longitudinal_defect():
    premise(YM_TREE_ID)
    ok = True
    data = [((3, 1, -2, 1), (1, 2, 0, -1), (2, 1, 1, 0), (1, 0, 3, 2)),
            ((5, 3, 4, 0), (2, -1, 1, 3), (0, 1, 2, -1), (4, 1, 0, 1)),
            ((1, 1, 1, 2), (7, 2, -3, 1), (1, 3, 0, 2), (2, 2, 5, -1))]
    pins = []
    for (p, q, b, c) in data:
        p, q, b, c = vec(p), vec(q), vec(b), vec(c)
        k = GA.neg(GA.add(p, q))
        lhs = V0(k, k, b, p, c, q, M4)
        defect = vd(p, b, M4) * vd(p, c, M4) - vd(q, b, M4) * vd(q, c, M4)
        ok = ok and lhs == (vd(q, q, M4) - vd(p, p, M4)) * vd(b, c, M4) + defect
        ok = ok and vd(p, b, M4) == GA.dot(p, b, M4)
        pins.append((lhs, defect))
    # on null legs with transverse polarisations the right side is zero: the tree-level statement
    p, q = vec((5, 3, 4, 0)), vec((13, 5, 0, 12))
    b, c = vec((0, 4, -3, 2)), vec((0, 12, 7, -5))
    k = GA.neg(GA.add(p, q))
    tree = (vd(p, p, M4), vd(q, q, M4), vd(p, b, M4), vd(q, c, M4), V0(k, k, b, p, c, q, M4))
    GA.check("k-contracted cubic vertex = (Q(q) - Q(p)) b.c + (p.b)(p.c) - (q.b)(q.c); values %s; zero on null"
             " transverse legs" % pins,
             ok and pins == [(F(56), F(49)), (F(-199), F(-199)), (F(-36), F(44))] and tree == (0, 0, 0, 0, 0))
    return ok


def check_contracted_two_point_integrand_is_null_exactly_with_the_ghost_loop():
    premise(YM_TREE_ID)
    premise(GHOST_QUANTA_ID)
    premise(GAUGE_CHANGE_ID)
    ok = True
    bad_noghost = 0
    bad_double = 0
    data = [((2, 1, 0, 3), (1, 2, -1, 1), (3, 1, 2, 2)), ((1, -2, 4, 1), (3, 1, 1, -2), (0, 2, 1, 1)),
            ((4, 1, 2, -1), (1, 0, 3, 2), (2, -1, 1, 5))]
    pin = None
    for (l, k, b) in data:
        l, k, b = vec(l), vec(k), vec(b)

        def h(x):
            return (2 * vd(x, b, M4) - F(5, 4) * vd(k, b, M4)) / vd(x, x, M4)

        def w(x):
            xk = GA.add(x, k)
            return vd(k, k, M4) * (2 * vd(x, b, M4) + vd(k, b, M4)) / (8 * vd(x, x, M4) * vd(xk, xk, M4))
        lk = GA.add(l, k)
        null = h(lk) - h(l) + w(l) - w(GA.neg(lk))
        full = two_point(k, b, J(l), J(k), M4, 0)[0]
        nogh = two_point(k, b, J(l), J(k), M4, 0, ghost=0)[0]
        dbl = two_point(k, b, J(l), J(k), M4, 0, ghost=2)[0]
        ghost = vd(lk, k, M4) * vd(l, b, M4) / (vd(l, l, M4) * vd(lk, lk, M4))
        ok = ok and full == null and nogh == null - ghost and ghost != 0
        bad_noghost += nogh != null
        bad_double += dbl != null
        # the other slot: pi(b, k; l) = pi(k, b; -l-k) + 3 (b.k)(1/Q(l) - 1/Q(l+k)), null as well
        ok = ok and (two_point(b, k, J(l), J(k), M4, 0)[0] == two_point(k, b, J(GA.neg(lk)), J(k), M4, 0)[0]
                     + 3 * vd(b, k, M4) * (1 / vd(l, l, M4) - 1 / vd(lk, lk, M4)) and vd(b, k, M4) != 0)
        pin = pin or full
        # Dirac loop, mass m: 4 <b S(l+k) k S(l)>_0 = 4 <b S(l)>_0 - 4 <b S(l+k)>_0, S(p) = (p + m)/(Q(p) - m^2)
        m = F(3)

        def S(x):
            return GA.scal(1 / (vd(x, x, M4) - m * m), GA.add(x, GA.sc(m)))
        lhs = GA.mul(GA.mul(b, S(lk), M4), GA.mul(k, S(l), M4), M4).get((), F(0))
        ok = ok and lhs == GA.mul(b, S(l), M4).get((), F(0)) - GA.mul(b, S(lk), M4).get((), F(0))
    GA.check("k.pi(l) = h(l+k) - h(l) + w(l) - w(-l-k) with the ghost loop; without it, or doubled, it fails at"
             " %d and %d of 3 instances; first value %s; the Dirac loop is a shift difference"
             % (bad_noghost, bad_double, pin),
             ok and bad_noghost == 3 and bad_double == 3 and pin == F(-31, 68))
    return ok


def check_logarithmic_coefficients_of_the_two_point_function():
    premise(INTEGRALS_ID)
    premise(YM_TREE_ID)
    premise(GHOST_QUANTA_ID)
    pts = d4_roots()
    x4 = sum((p.get((0,), F(0)) ** 4 for p in pts), F(0)) / (4 * len(pts))
    x2y2 = sum((p.get((0,), F(0)) ** 2 * p.get((1,), F(0)) ** 2 for p in pts), F(0)) / (4 * len(pts))
    design = len(pts) == 24 and x4 == F(1, 8) and x2y2 == F(1, 24) and all(vd(p, p, E4) == 2 for p in pts)
    gl = two_coefficients(lambda u, w, l, k: two_point(u, w, l, k, E4, 2, ghost=0))
    gh = two_coefficients(lambda u, w, l, k: two_point(u, w, l, k, E4, 2, gauge=0, quartic=0))
    tot = two_coefficients(lambda u, w, l, k: two_point(u, w, l, k, E4, 2))
    di = two_coefficients(lambda u, w, l, k: dirac_two_point(u, w, l, k, E4, 2))
    ok = (design and gl == (F(-19, 12), F(11, 6), True) and gh == (F(-1, 12), F(-1, 6), True)
          and tot == (F(-5, 3), F(5, 3), True) and di == (F(4, 3), F(-4, 3), True))
    GA.check("degree -4 averages: gauge loop with quartic term %s, ghost loop %s, sum %s (transverse), Dirac loop %s"
             % (gl[:2], gh[:2], tot[:2], di[:2]), ok)
    return ok


def check_three_point_logarithms_and_the_slavnov_taylor_relation():
    premise(INTEGRALS_ID)
    premise(YM_TREE_ID)
    premise(GHOST_QUANTA_ID)
    premise(FIELD_BRST_ID)
    f = su2_f()
    C = -sum(f(0, c, d) * f(0, d, c) for c in range(3) for d in range(3))
    ks = [vec((1, 2, -1, 3)), vec((2, -1, 1, 1))]
    ks.append(GA.neg(GA.add(*ks)))
    us = [vec((2, 0, 1, 1)), vec((1, -1, 3, 2)), vec((0, 1, 1, -2))]
    cols = (0, 1, 2)
    tree = f(0, 1, 2) * V0(us[0], ks[0], us[1], ks[1], us[2], ks[2], E4)
    tri, swo, gho = [x / (tree * C) for x in three_point_parts(us, ks, cols)]
    dir3 = dirac_triangle(us, ks, cols) / tree                     # doublet, index 1/2
    V3 = tri + swo + gho
    # ghost two-point: -(p.l)/(Q(l)Q(l-p)), order two; ghost vertex: two terms at zero external momenta
    p, al = vec((1, 3, 2, -1)), vec((2, 1, 0, 1))
    Gh2 = sphere_average(lambda l: s_sc(-1, s_mul(2, jd(J(ZERO, p), l, E4, 2),
                                                  s_inv(jd(l, l, E4, 2), 2),
                                                  s_inv(jd(jv_sub(l, J(ZERO, p)), jv_sub(l, J(ZERO, p)), E4, 2), 2))),
                         2) / vd(p, p, E4)
    e, re = frame(E4)

    def va(l):                                                     # (1/2)(p.l)(l.al)/Q(l)^3
        l0 = l[0]
        return [F(1, 2) * vd(p, l0, E4) * vd(l0, al, E4) / vd(l0, l0, E4) ** 3]

    def vb(l):                                                     # -(1/2) p^mu l^nu V(al,0; e_mu,l; e_nu,-l)/Q(l)^3
        l0 = l[0]
        s = sum(vd(p, e[m], E4) * vd(l0, e[n], E4) * V0(al, ZERO, e[m], l0, e[n], GA.neg(l0), E4)
                for m in range(4) for n in range(4))
        return [-F(1, 2) * s / vd(l0, l0, E4) ** 3]
    GhVa = sphere_average(va, 0) / vd(p, al, E4)
    GhVb = sphere_average(vb, 0) / vd(p, al, E4)
    # colour factors of the two ghost-vertex terms, in units of (C/2) f(a,b,c): minus one and plus one
    ca = sum(f(0, d, x) * f(x, 1, g) * f(g, d, 2) for d in range(3) for x in range(3) for g in range(3))
    cb = sum(f(0, d, x) * f(x, g, 2) * f(1, d, g) for d in range(3) for x in range(3) for g in range(3))
    colour = (C == 2 and ca == -F(C, 2) * f(0, 1, 2) and cb == F(C, 2) * f(0, 1, 2))
    G2 = F(-5, 3)
    GhV = GhVa + GhVb
    st = V3 - G2 == GhV - Gh2
    b_gauge = -2 * (GhV - Gh2 - G2 / 2)                             # per unit of C
    b_dirac = -2 * (-F(1, 2) * F(4, 3))                             # per unit index
    ok = (colour and (tri, swo, gho) == (F(13, 8), F(-9, 4), F(-1, 24)) and V3 == F(-2, 3)
          and dir3 == F(4, 3) * F(1, 2) and Gh2 == F(-1, 2) and (GhVa, GhVb) == (F(1, 8), F(3, 8)) and st
          and b_gauge == F(-11, 3) and b_dirac == F(4, 3))
    GA.check("three quanta: triangle %s, quartic-cubic %s, ghost %s, sum %s; Dirac triangle %s at index 1/2; ghost"
             " two-point %s, ghost vertex %s + %s; V3 - G2 = GhV - Gh2 = %s; running %s C + %s T"
             % (tri, swo, gho, V3, dir3, Gh2, GhVa, GhVb, GhV - Gh2, b_gauge, b_dirac), ok)
    return ok


def check_colour_invariants_of_the_stored_gauge_bivectors():
    premise(FIELD_BRST_ID)
    weak = weak_bivectors()
    col, centre = colour_bivectors()
    gens = weak + col + [centre]
    ads = adjoint_matrices(gens)
    n = len(gens)
    kill = [[mtr(ads[a], ads[b]) for b in range(n)] for a in range(n)]
    kap = [[-_ip(x, y) for y in gens] for x in gens]
    # doublet: left multiplication on the even elements of the e0,e1,e2 algebra, real trace 4 <T T>_0
    # triplet: the vectors e3..e8 under x -> [T, x]
    vs = [GA.gen(i) for i in range(3, 9)]

    def vec_trace(x, y):
        return sum((GA.mul(_comm(x, _comm(y, v)), v, E9).get((), F(0)) for v in vs), F(0))
    ok = n == 12 and len(col) == 8
    for a in range(n):
        for b in range(n):
            if a < 3 and b < 3:
                h = 4 * kap[a][b]
                TW = -F(1, 2) * 4 * _ip(weak[a], weak[b])
                ok = ok and -kill[a][b] == 2 * h and TW == h / 2
            elif 3 <= a < 11 and 3 <= b < 11:
                TW = -F(1, 2) * vec_trace(gens[a], gens[b])
                ok = ok and -kill[a][b] == 3 * (2 * TW) and TW == 4 * kap[a][b]
            else:
                ok = ok and kill[a][b] == 0
    ok = ok and any(kill[a][a] != 0 for a in range(3, 11))
    # cubic trace: tr(ad_a ad_b ad_c) = 1/2 sum_e f_bc^e tr(ad_a ad_e), f_bc^e = ads[b][e][c]
    cubic = True
    nz = 0
    for a in range(n):
        for b in range(n):
            for c in range(b + 1, n):
                lhs = mtr(ads[a], ads[b], ads[c])
                rhs = F(1, 2) * sum(ads[b][x][c] * kill[a][x] for x in range(n))
                cubic = cubic and lhs == rhs
                nz += lhs != 0
    GA.check("stored bivectors: -tr(ad ad) = 2h, 3h, 0 on the weak block, the colour block, the centre, with index"
             " h/2 of the doublet and the triplet (ratios 4 and 6); cubic trace identity, %d nonzero" % nz,
             ok and cubic and nz == 27)
    return ok and cubic


if __name__ == "__main__":
    for name in sorted(n for n in dir() if n.startswith("check_")):
        print(name, globals()[name]())
