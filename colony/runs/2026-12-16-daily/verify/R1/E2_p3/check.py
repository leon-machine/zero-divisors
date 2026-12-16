"""The Dirac line at one loop in the non-abelian theory at gauge parameter one: exact checks.

Integrands (vectors are GA elements; e_c a frame, e^c its reciprocal; S(q) = (q - m)^{-1} = (q + m)/(Q(q) - m^2)):
    sigma(p; l)       = - sum_c e^c S(p - l) e_c / Q(l)
    lambda(h; p', p; l) = - sum_c e^c S(p' - l) h S(p - l) e_c / Q(l)
    nu(h; p, k; l)    = sum_{c,d} e_d S(p - l) e_c V((h, k), (e^c, -l), (e^d, l - k)) / (Q(l) Q(l - k))
with V the stored cubic vertex, V(1,2,3) = (u1.u2)((k1-k2).u3) + (u2.u3)((k2-k3).u1) + (u3.u1)((k3-k1).u2).
One-loop functions, relative to the tree functions p - m and X_a h and in units of g^2:
    two-point:  - sum_b X_b X_b sigma;      vertex:  sum_b X_b X_a X_b lambda + sum_{b,c} f_abc X_c X_b nu.

(A) Cl(9,0): colour identities on the stored weak doublet and colour triplet.
(B) Cl(4,0), the form after the imported Wick rotation: the average over directions (exactly, on the 24 roots of
    D4) of Q(l)^2 times the part of degree -4: sigma -> p - 4 m, lambda -> -h, nu -> -3 h; the same extraction
    returns the stored ghost two-point value -1/2 and ghost vertex 1/8 + 3/8.
(C) Cl(1,3), exact rational identities with a mass: the Ward pair, and the vertex contracted with its momentum.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

LOOP_ID = ("synthesis.one-loop-gauge-field-self-energy-at-gauge-parameter-one-ghost-loop-and-slavnov-taylor-"
           "logarithms")
TREE_ID = ("synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-"
           "tree-level")

M4 = GA.sig(1, 3)
E4 = GA.sig(4, 0)
E9 = GA.sig(9, 0)
ZERO = {}


def vec(c):
    return GA.add(*[GA.scal(F(x), GA.gen(i)) for i, x in enumerate(c) if x != 0]) if any(c) else {}


def vd(u, w, sq):
    """Scalar product of two vectors."""
    return sum((c * w.get(b, 0) * sq[b[0]] for b, c in u.items()), F(0))


def frame(sq):
    e = [GA.gen(i) for i in range(4)]
    return e, [GA.scal(sq[i], e[i]) for i in range(4)]


def prod(sq, *xs):
    out = xs[0]
    for x in xs[1:]:
        out = GA.mul(out, x, sq)
    return out


def V0(u1, k1, u2, k2, u3, k3, sq):
    """The stored cubic vertex on three legs (polarisation, momentum), momenta summing to zero."""
    return (vd(u1, u2, sq) * vd(GA.sub(k1, k2), u3, sq) + vd(u2, u3, sq) * vd(GA.sub(k2, k3), u1, sq)
            + vd(u3, u1, sq) * vd(GA.sub(k3, k1), u2, sq))


def sandwich(X, sq):
    """sum_c e^c X e_c."""
    e, re = frame(sq)
    return GA.add(*[prod(sq, re[c], X, e[c]) for c in range(4)])


def line(q, m, sq):
    """S(q) = (q + m)/(Q(q) - m^2), the inverse of q - m."""
    return GA.scal(1 / (vd(q, q, sq) - m * m), GA.add(q, GA.sc(m)) if m else q)


def sigma(p, l, m, sq):
    return GA.scal(-1 / vd(l, l, sq), sandwich(line(GA.sub(p, l), m, sq), sq))


def lam(h, p1, p, l, m, sq):
    return GA.scal(-1 / vd(l, l, sq), sandwich(prod(sq, line(GA.sub(p1, l), m, sq), h, line(GA.sub(p, l), m, sq)), sq))


def nu(h, p, k, l, m, sq, cubic=1):
    e, re = frame(sq)
    lk = GA.sub(l, k)
    S = line(GA.sub(p, l), m, sq)
    tot = {}
    for c in range(4):
        for d in range(4):
            v = cubic * V0(h, k, re[c], GA.neg(l), re[d], lk, sq)
            if v:
                tot = GA.add(tot, GA.scal(v, prod(sq, e[d], S, e[c])))
    return GA.scal(1 / (vd(l, l, sq) * vd(lk, lk, sq)), tot)


# ---------------------------------------------------------------- the design of strength five and the average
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


def average(fn):
    """Average over directions of Q(l)^2 fn(l), fn homogeneous of degree -4 with values in the algebra."""
    pts = d4_roots()
    return GA.scal(F(1, len(pts)), GA.add(*[GA.scal(vd(l, l, E4) ** 2, fn(l)) for l in pts]))


def first_order_line(l, p, m):
    """Coefficient of eps in S(eps p - l) with mass eps m, in Cl(4,0): the part of degree -2 in l."""
    q = vd(l, l, E4)
    lead = GA.add(p, GA.sc(m)) if m else p
    return GA.add(GA.scal(1 / q, lead), GA.scal(-2 * vd(l, p, E4) / q ** 2, l))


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
    """Eight traceless bivectors of the e3..e8 block commuting with J = e34 + e56 + e78, orthogonal for <..>_0."""
    Jb = GA.add(_bv(3, 4), _bv(5, 6), _bv(7, 8))
    so6 = [_bv(i, j) for i in range(3, 9) for j in range(i + 1, 9)]
    rows = sorted({b for x in so6 for b in _comm(x, Jb)})
    ker = GA.field_kernel([[_comm(x, Jb).get(r, F(0)) for x in so6] for r in rows])
    out = []
    for v in ker:
        x = GA.add(*[GA.scal(v[i], so6[i]) for i in range(len(so6)) if v[i] != 0])
        y = GA.sub(x, GA.scal(_ip(x, Jb) / _ip(Jb, Jb), Jb))
        for z in out:
            y = GA.sub(y, GA.scal(_ip(y, z) / _ip(z, z), z))
        if not GA.is_zero(y):
            out.append(y)
    return out


def matrix_on(vs, op):
    """Matrix of a linear map on the span of the orthonormal vectors vs (squares +1 in Cl(9,0))."""
    return [[_ip(vs[i], op(vs[j])) for j in range(len(vs))] for i in range(len(vs))]


def mat_lin(*terms):
    n = len(terms[0][1])
    return [[sum((c * m[i][j] for c, m in terms), F(0)) for j in range(n)] for i in range(n)]


def colour_data(gens, rep, norms):
    """For generators with invariant norms h(T_a, T_a) = norms[a] (orthogonal basis) and matrices rep[a]:
    C from -tr(ad ad) = C h, the Casimir sum, sum X_b X_a X_b and sum f_abc X_c X_b as matrices."""
    n = len(gens)

    def f(a, b, c):                                # [T_a, T_b] = sum_c f(a,b,c) T_c / norms-normalised
        return -_ip(_comm(gens[a], gens[b]), gens[c]) / _ip(gens[c], gens[c])
    dim = len(rep[0])
    cas = mat_lin(*[(1 / norms[b], GA.mat_mul(rep[b], rep[b])) for b in range(n)])
    out = []
    for a in (0, n - 1):
        xxx = mat_lin(*[(1 / norms[b], GA.mat_mul(GA.mat_mul(rep[b], rep[a]), rep[b])) for b in range(n)])
        fxx = mat_lin(*[(f(a, b, c) / norms[b], GA.mat_mul(rep[c], rep[b]))
                        for b in range(n) for c in range(n) if f(a, b, c) != 0] + [(F(0), rep[0])])
        killing = sum(f(a, b, c) * f(a, c, b) for b in range(n) for c in range(n))
        out.append((cas, xxx, fxx, -killing / norms[a], rep[a]))
    return out, dim


def scalar_multiple(Mx, base):
    """c with Mx = c base, or None."""
    c = None
    for r, s in zip(Mx, base):
        for x, y in zip(r, s):
            if y != 0:
                c = x / y
                break
        if c is not None:
            break
    if c is None:
        return None
    return c if all(x == c * y for r, s in zip(Mx, base) for x, y in zip(r, s)) else None


# ================================================================ checks
def check_colour_identities_on_the_stored_doublet_and_triplet():
    """sum X_b X_b = -C_F, sum X_b X_a X_b = -(C_F - C/2) X_a, sum f_abc X_c X_b = -(C/2) X_a, with
    (C, C_F) = (2, 3/4) on the weak doublet and (3, 4/3) on the colour triplet of the stored bivectors."""
    premise(LOOP_ID)
    weak = weak_bivectors()
    even = [GA.sc(1), _bv(1, 2), _bv(2, 0), _bv(0, 1)]
    # the even elements 1, e12, e20, e01 are orthonormal for <x~ y>_0; that form gives the matrix entries
    rep_w = [[[GA.mul(GA.reverse(even[i]), GA.mul(t, even[j], E9), E9).get((), F(0)) for j in range(4)]
              for i in range(4)] for t in weak]
    col = colour_bivectors()
    vs = [GA.gen(i) for i in range(3, 9)]
    rep_c = [matrix_on(vs, lambda x, t=t: _comm(t, x)) for t in col]
    # invariant norms: h = 4 kappa on the weak block and 8 kappa on the colour block, kappa = -<T T>_0
    found = []
    ok = len(col) == 8
    for gens, rep, scale in ((weak, rep_w, 4), (col, rep_c, 8)):
        norms = [-scale * _ip(t, t) for t in gens]
        data, dim = colour_data(gens, rep, norms)
        ident = [[F(int(i == j)) for j in range(dim)] for i in range(dim)]
        for (cas, xxx, fxx, C, xa) in data:
            CF = -scalar_multiple(cas, ident)
            ok = ok and scalar_multiple(xxx, xa) == -(CF - C / 2) and scalar_multiple(fxx, xa) == -C / 2
            found.append((C, CF))
    ok = ok and found == [(F(2), F(3, 4))] * 2 + [(F(3), F(4, 3))] * 2
    GA.check("colour identities; (C, C_F) = %s" % sorted(set(found)), ok)
    return ok


def check_the_same_average_returns_the_stored_ghost_two_point_and_ghost_vertex_values():
    """The design, and the stored ghost functions by this file's average: -1/2 and 1/8 + 3/8."""
    premise(LOOP_ID)
    pts = d4_roots()
    x4 = sum((p.get((0,), F(0)) ** 4 for p in pts), F(0)) / (4 * len(pts))
    x2y2 = sum((p.get((0,), F(0)) ** 2 * p.get((1,), F(0)) ** 2 for p in pts), F(0)) / (4 * len(pts))
    design = len(pts) == 24 and x4 == F(1, 8) and x2y2 == F(1, 24)
    p, al = vec((1, 3, 2, -1)), vec((2, 1, 0, 1))
    e, re = frame(E4)

    def gh2(l):                                   # eps^2 coefficient of -(p.l)/(Q(l)Q(l - eps p)): -2 (p.l)^2/Q^3
        return GA.sc(-2 * vd(p, l, E4) ** 2 / vd(l, l, E4) ** 3)

    def va(l):
        return GA.sc(F(1, 2) * vd(p, l, E4) * vd(l, al, E4) / vd(l, l, E4) ** 3)

    def vb(l):
        s = sum(vd(p, e[m], E4) * vd(l, e[n], E4) * V0(al, ZERO, e[m], l, e[n], GA.neg(l), E4)
                for m in range(4) for n in range(4))
        return GA.sc(-F(1, 2) * s / vd(l, l, E4) ** 3)
    Gh2 = average(gh2).get((), F(0)) / vd(p, p, E4)
    GhVa = average(va).get((), F(0)) / vd(p, al, E4)
    GhVb = average(vb).get((), F(0)) / vd(p, al, E4)
    ok = design and Gh2 == F(-1, 2) and (GhVa, GhVb) == (F(1, 8), F(3, 8)) and GhVa + GhVb - Gh2 == 1
    GA.check("the average on the D4 roots returns ghost two-point %s and ghost vertex %s + %s" % (Gh2, GhVa, GhVb),
             ok)
    return ok


def check_dirac_line_logarithms_and_the_third_form_of_the_relation():
    """Averages: sigma -> p - 4 m (two routings, two masses), lambda -> -h, nu -> -3 h. So F_2 = C_F,
    FV = (C_F - C/2) + (3/2) C, FV - F_2 = C for (C, C_F) = (2, 3/4) and (3, 4/3), and the running coefficient
    read from the Dirac vertex is -11/3 C + 4/3 T with the stored G_2 = -5/3 C + 4/3 T."""
    premise(LOOP_ID)
    premise(TREE_ID)
    p, h = vec((1, 2, -1, 3)), vec((2, 0, 1, 1))
    ok = True
    for m in (F(0), F(3)):
        def s1(l):                                # eps^1 of sigma(eps p; l), mass eps m
            return GA.scal(-1 / vd(l, l, E4), sandwich(first_order_line(GA.neg(l), p, m), E4))

        def s1b(l):                               # the loop momentum on the Dirac line: -sum e S(l) e / Q(eps p - l)
            q = vd(l, l, E4)
            mass = GA.scal(1 / q, GA.sc(m)) if m else {}
            return GA.scal(-1, GA.add(GA.scal(2 * vd(l, p, E4) / q ** 2, sandwich(GA.scal(1 / q, l), E4)),
                                      GA.scal(1 / q, sandwich(mass, E4)) if mass else {}))
        want = GA.sub(p, GA.sc(4 * m)) if m else p
        ok = ok and GA.eq(average(s1), want) and GA.eq(average(s1b), want)
    a_lam = average(lambda l: lam(h, ZERO, ZERO, l, F(0), E4))
    a_nu = average(lambda l: nu(h, ZERO, ZERO, l, F(0), E4))
    ok = ok and GA.eq(a_lam, GA.neg(h)) and GA.eq(a_nu, GA.scal(-3, h))
    sig_p, lam_h, nu_h = F(1), F(-1), F(-3)       # the three averages as multiples of p, h, h
    rows = []
    for (C, CF, T) in ((F(2), F(3, 4), F(1, 2)), (F(3), F(4, 3), F(1, 2))):
        F2 = -(-CF) * sig_p                       # two-point: - sum X_b X_b sigma
        FVa = -(CF - C / 2) * lam_h               # sum X_b X_a X_b lambda
        FVb = -(C / 2) * nu_h                     # sum f_abc X_c X_b nu
        G2 = F(-5, 3) * C + F(4, 3) * T           # stored
        b = -2 * (FVa + FVb - F2 - G2 / 2)
        rows.append((F2, FVa, FVb, FVa + FVb - F2, b))
        ok = ok and F2 == CF and FVa + FVb == CF + C and FVa + FVb - F2 == C
        ok = ok and b == F(-11, 3) * C + F(4, 3) * T
    ok = ok and rows == [(F(3, 4), F(-1, 4), F(3), F(2), F(-20, 3)), (F(4, 3), F(-1, 6), F(9, 2), F(3), F(-31, 3))]
    GA.check("Dirac line: F_2, abelian-type part, three-quantum part, difference, running coefficient = %s" % rows,
             ok)
    return ok


def check_ward_pair_and_the_vertex_contracted_with_its_momentum():
    """Cl(1,3), mass 4, exact: lambda(k; p - k, p; l) = sigma(p - k; l) - sigma(p; l);
    nu(k; p, k; l) = sigma(p - k; l - k) - sigma(p; l)
                     + [S^-1(p) S(p-l) S^-1(p) - S^-1(p') S(p-l) S^-1(p') - 2k] / (Q(l) Q(l-k)),  p' = p - k;
    between the projectors (p' + m) and (p + m) of an on-shell line the terms with S^-1 vanish. With the cubic
    vertex removed or doubled the second identity fails."""
    premise(LOOP_ID)
    premise(TREE_ID)
    m = F(4)
    ok = True
    pins = []
    bad_half, bad_double = 0, 0
    data = [((2, 1, 0, 3), (1, -1, 2, 1), (3, 2, 1, -1)), ((3, 1, -2, 1), (1, 2, 0, -1), (1, -2, 4, 2)),
            ((7, 2, 1, -1), (2, -1, 1, 3), (4, 1, 2, -1))]
    for (p, k, l) in data:
        p, k, l = vec(p), vec(k), vec(l)
        p1, lk = GA.sub(p, k), GA.sub(l, k)
        S = line(GA.sub(p, l), m, M4)
        ok = ok and GA.eq(lam(k, p1, p, l, m, M4), GA.sub(sigma(p1, l, m, M4), sigma(p, l, m, M4)))
        inv_p, inv_p1 = GA.sub(p, GA.sc(m)), GA.sub(p1, GA.sc(m))
        ok = ok and GA.eq(prod(M4, inv_p, line(p, m, M4)), GA.sc(1)) if vd(p, p, M4) != m * m else ok
        eom = GA.sub(prod(M4, inv_p, S, inv_p), prod(M4, inv_p1, S, inv_p1))
        den = vd(l, l, M4) * vd(lk, lk, M4)
        rhs = GA.add(GA.sub(sigma(p1, lk, m, M4), sigma(p, l, m, M4)), GA.scal(1 / den, GA.sub(eom, GA.scal(2, k))))
        lhs = nu(k, p, k, l, m, M4)
        ok = ok and GA.eq(lhs, rhs)
        bad_half += not GA.eq(nu(k, p, k, l, m, M4, cubic=0), rhs)
        bad_double += not GA.eq(nu(k, p, k, l, m, M4, cubic=2), rhs)
        pins.append(lhs.get((), F(0)))
    # on-shell line: p and p' = p - k of square m^2; the terms with S^-1 vanish between the projectors
    p, k, l = vec((5, 1, 2, 2)), vec((0, 2, 0, 0)), vec((2, 1, 0, 3))
    p1 = GA.sub(p, k)
    on_shell = vd(p, p, M4) == m * m and vd(p1, p1, M4) == m * m
    S = line(GA.sub(p, l), m, M4)
    inv_p, inv_p1 = GA.sub(p, GA.sc(m)), GA.sub(p1, GA.sc(m))
    left, right = GA.add(p1, GA.sc(m)), GA.add(p, GA.sc(m))
    t1 = prod(M4, left, inv_p, S, inv_p, right)
    t2 = prod(M4, left, inv_p1, S, inv_p1, right)
    tree = prod(M4, left, k, right)
    ok = ok and on_shell and GA.is_zero(t1) and GA.is_zero(t2) and GA.is_zero(tree)
    # the scalar product of two lines: its average is one, the logarithm C of the difference of the two functions
    bubble = average(lambda x: GA.sc(1 / vd(x, x, E4) ** 2))
    ok = ok and bubble == GA.sc(1)
    GA.check("Ward pair and contracted vertex with a mass; scalar parts %s; without the cubic vertex or with it"
             " doubled the identity fails at %d and %d of 3 instances" % (pins, bad_half, bad_double),
             ok and bad_half == 3 and bad_double == 3
             and pins == [F(-26, 165), F(108, 27347), F(-18, 85)])
    return ok
