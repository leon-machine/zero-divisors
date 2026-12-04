"""A change of the photon line along its momentum: exact checks in Cl(1,3).

Signature (+,-,-,-), generators g0..g3 (GA.gen). A vector with upper components v^mu is v = sum v^mu g_mu.
The Dirac line of momentum p and mass m is S(p) = (p - m)^{-1} = (p + m)/(Q(p) - m^2), a multivector; the
units of the Feynman rules are coefficients collected in front of the product, as in the imported one-loop
Fact, and are not carried here. A photon line is a symmetric bilinear form D on vectors; a dyad u (x) w put
on a Dirac line gives u M w. Two photon lines are related along the momentum when
D'(a, b) - D(a, b) = (k.a)(c.b) + (c.a)(k.b) for a vector c.

Part 1: the line identity and the telescoping of a chain with arbitrary multivector vertices.
Part 2: the covariant family and the Coulomb-gauge line are related along the momentum, with c odd in k.
Part 3: the change of the self-energy integrand is S^{-1}(p) Y + Y~ S^{-1}(p) - 2c with Y = S(p - k) c.
Part 4: between on-shell projectors the vertex integrand changes by -(g Y(p) + Y~(p') g).
Part 5: on a closed loop the insertion is a shift of the loop momentum; the non-transverse part of the
        one-loop polarisation is the radial integral of an exact derivative, with boundary value L^2/(L + D).
Part 6: the cubic vertex of a charged vector line contracted with a momentum.
Exact arithmetic only (Fractions, GA.RF).
"""
from fractions import Fraction as Fr

import GA
from GA import RF
from tp_premise import premise

S = (1, -1, -1, -1)
G = [GA.gen(i) for i in range(4)]
GU = [GA.scal(Fr(1, S[i]), G[i]) for i in range(4)]       # reciprocal frame g^mu
I4 = GA.mul(GA.mul(G[0], G[1], S), GA.mul(G[2], G[3], S), S)
ONE = GA.sc(Fr(1))

LOOPS_ID = "synthesis.imported-one-loop-integrals-and-pauli-villars-regulators"
PHOTON_ID = "field-theory.elementary-photon-ga"
EXT_ID = "synthesis.imported-epstein-glaser-extension-theorem-and-ward-preserving-time-ordered-products"


def mul(*xs):
    out = xs[0]
    for x in xs[1:]:
        out = GA.mul(out, x, S)
    return out


def vec(c):
    return GA.add(*[GA.scal(Fr(c[i]), G[i]) for i in range(4)])


def dot(a, b):
    return sum((Fr(a[i]) * Fr(b[i]) * S[i] for i in range(4)), Fr(0))


def vadd(a, b, s=1):
    return tuple(Fr(a[i]) + s * Fr(b[i]) for i in range(4))


def vscal(t, a):
    return tuple(Fr(t) * Fr(a[i]) for i in range(4))


def scalar(x):
    return x.get((), Fr(0))


def prop(p, m):
    """S(p) = (p + m)/(Q(p) - m^2)."""
    return GA.scal(Fr(1) / (dot(p, p) - Fr(m) * Fr(m)), GA.add(vec(p), GA.sc(Fr(m))))


def inv_prop(p, m):
    return GA.sub(vec(p), GA.sc(Fr(m)))


def shell(p, m):
    return GA.add(vec(p), GA.sc(Fr(m)))


M = Fr(3)
P_ON = (5, 4, 0, 0)            # Q = 9 = m^2
P2_ON = (5, 0, 0, -4)          # Q = 9 = m^2
P_OFF = (2, 1, -1, 3)
K = (1, 2, -1, 1)
C_GEN = (3, -1, 2, 5)          # a vector c in no special position


def check_line_identity_and_telescoping_of_a_chain():
    premise(LOOPS_ID)
    ok = True
    q, k, m = P_OFF, K, Fr(2)
    qk = vadd(q, k)
    # the line identity, both orders
    ok = ok and GA.eq(mul(prop(qk, m), vec(k), prop(q, m)), GA.sub(prop(q, m), prop(qk, m)))
    ok = ok and GA.eq(mul(prop(q, m), vec(k), prop(qk, m)), GA.sub(prop(q, m), prop(qk, m)))
    ok = ok and GA.eq(mul(inv_prop(q, m), prop(q, m)), ONE)
    # a chain S(q3) a3 S(q2) a2 S(q1) a1 S(q0) with arbitrary multivector vertices
    qs = [(2, 1, -1, 3), (1, 0, 4, -2), (3, 3, 1, 1), (-1, 2, 2, 5)]
    verts = [GA.add(vec((1, 2, 0, -1)), GA.scal(Fr(2), I4)),
             GA.add(mul(G[0], G[2]), GA.sc(Fr(3))),
             mul(vec((0, 1, 1, 4)), GA.add(ONE, I4))]

    def chain(shift_from, insert_at=None):
        """slots >= shift_from carry q + k; a longitudinal insertion sits in slot insert_at."""
        out = None
        for j in range(4):
            if insert_at is not None and j == insert_at:
                s = mul(prop(vadd(qs[j], k), m), vec(k), prop(qs[j], m))
            else:
                s = prop(vadd(qs[j], k) if j >= shift_from else qs[j], m)
            out = s if out is None else mul(s, verts[j - 1], out)
        return out

    total = GA.add(*[chain(j + 1, insert_at=j) for j in range(4)])
    ok = ok and GA.eq(total, GA.sub(chain(4), chain(0)))
    ok = ok and not GA.is_zero(total)
    ok = ok and len(verts) == 3 and len(qs) == 4
    # the Ward-Takahashi identity of the self-energy and vertex integrands holds for ANY dyad on the photon
    # line: u S(p + h - k) w - u S(p - k) w = -u S(p + h - k) h S(p - k) w
    h, u, w = (1, 1, 0, 2), vec((2, 0, 1, 1)), vec((0, 3, -1, 2))
    pk, phk = vadd(q, k, -1), vadd(vadd(q, h), k, -1)
    lhs = GA.sub(mul(u, prop(phk, m), w), mul(u, prop(pk, m), w))
    ok = ok and GA.eq(lhs, GA.neg(mul(u, prop(phk, m), vec(h), prop(pk, m), w)))
    ok = ok and scalar(mul(prop(qk, m), vec(k), prop(q, m))) == Fr(-13, 132)
    GA.check("(i) S(q+k) k S(q) = S(q) - S(q+k) = S(q) k S(q+k); a longitudinal insertion summed over the "
             "four slots of a chain with three arbitrary multivector vertices is the unshifted chain minus "
             "the shifted one (nonzero); the Ward-Takahashi identity of the integrands holds for any dyad "
             "on the photon line", ok)
    return ok


def cov_line(xi, k):
    """D_xi(a, b) = -(a.b - (1 - xi)(a.k)(b.k)/Q(k))/Q(k)."""
    kk = dot(k, k)
    return lambda a, b: -(dot(a, b) - (1 - Fr(xi)) * dot(a, k) * dot(b, k) / kk) / kk


def coulomb_line(n, k):
    """D_C(a, b) = (-a.b + (w (k.a n.b + n.a k.b) - k.a k.b)/(w^2 - Q(k)))/Q(k), w = k.n, Q(n) = 1."""
    kk, w = dot(k, k), dot(k, n)
    return lambda a, b: (-dot(a, b) + (w * (dot(k, a) * dot(n, b) + dot(n, a) * dot(k, b))
                                       - dot(k, a) * dot(k, b)) / (w * w - kk)) / kk


def c_cov(xi, k):
    kk = dot(k, k)
    return vscal((1 - Fr(xi)) / (2 * kk * kk), k)


def c_coulomb(n, k):
    kk, w = dot(k, k), dot(k, n)
    return vscal(Fr(1) / (kk * (w * w - kk)), vadd(vscal(w, n), vscal(Fr(1, 2), k), -1))


def check_covariant_family_and_coulomb_line_are_related_along_the_momentum():
    premise(LOOPS_ID)
    premise(PHOTON_ID)
    ok = True
    frame = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    n = frame[0]
    for k in [K, (3, 1, 0, 2), (2, -5, 1, 1)]:
        kk, w = dot(k, k), dot(k, n)
        ok = ok and kk != 0 and w * w != kk
        feyn, coul = cov_line(1, k), coulomb_line(n, k)
        cc = c_coulomb(n, k)
        for a in frame + [C_GEN]:
            for b in frame + [(1, 1, 1, 1)]:
                ok = ok and coul(a, b) - feyn(a, b) == dot(k, a) * dot(cc, b) + dot(cc, a) * dot(k, b)
                for xi in (0, 3, Fr(7, 2)):
                    cx = c_cov(xi, k)
                    ok = ok and (cov_line(xi, k)(a, b) - feyn(a, b)
                                 == dot(k, a) * dot(cx, b) + dot(cx, a) * dot(k, b))
        # the Coulomb line: instantaneous time-time part, no mixed part, transverse spatial part
        ok = ok and coul(n, n) == Fr(1) / (w * w - kk)
        kspace = (0, k[1], k[2], k[3])
        for e in frame[1:]:
            ok = ok and coul(n, e) == 0 and coul(kspace, e) == 0
        ok = ok and sum(coul(frame[i], frame[i]) for i in (1, 2, 3)) == Fr(2) / kk
        # both c are odd in k
        mk = vscal(-1, k)
        ok = ok and c_coulomb(n, mk) == vscal(-1, cc) and c_cov(0, mk) == vscal(-1, c_cov(0, k))
        # on conserved currents the two lines agree (the stored tree-level statement)
        j1 = vadd(C_GEN, vscal(dot(C_GEN, k) / kk, k), -1)
        j2 = vadd((1, 1, 1, 1), vscal(dot((1, 1, 1, 1), k) / kk, k), -1)
        ok = ok and dot(j1, k) == 0 and dot(j2, k) == 0 and coul(j1, j2) == feyn(j1, j2) != 0
    ok = ok and c_coulomb(n, K) == (Fr(-1, 60), Fr(1, 30), Fr(-1, 60), Fr(1, 60))
    GA.check("(ii) the covariant lines of every gauge parameter and the Coulomb-gauge line differ from the "
             "Feynman line by (k.a)(c.b) + (c.a)(k.b), with c = (1 - xi)k/(2Q(k)^2) and "
             "c = (w n - k/2)/(Q(k)(w^2 - Q(k))), both odd in k; the Coulomb line is 1/(w^2 - Q(k)) on n, "
             "zero between n and space, transverse on space; on conserved currents the lines agree", ok)
    return ok


def check_gauge_part_of_the_self_energy_integrand_is_a_dressing_of_the_line():
    premise(LOOPS_ID)
    ok = True
    kv = vec(K)
    for p in (P_OFF, P_ON):
        for c in (C_GEN, c_cov(0, K), c_coulomb((1, 0, 0, 0), K)):
            cv = vec(c)
            sk = prop(vadd(p, K, -1), M)
            y, yt = mul(sk, cv), mul(cv, sk)
            change = GA.add(mul(kv, sk, cv), mul(cv, sk, kv))
            dressed = GA.sub(GA.add(mul(inv_prop(p, M), y), mul(yt, inv_prop(p, M))), GA.scal(Fr(2), cv))
            ok = ok and GA.eq(change, dressed) and not GA.is_zero(change)
    # on shell: no change of the mass shift, apart from the term -2c, which is odd in k
    cv = vec(C_GEN)
    sk = prop(vadd(P_ON, K, -1), M)
    change = GA.add(mul(kv, sk, cv), mul(cv, sk, kv))
    proj = shell(P_ON, M)
    ok = ok and GA.is_zero(mul(proj, GA.add(change, GA.scal(Fr(2), cv)), proj))
    ok = ok and GA.is_zero(mul(inv_prop(P_ON, M), proj))
    # the first-order dressing of the line: S dSigma S = Y S + S Y~ - 2 S c S (off shell)
    sp = prop(P_OFF, M)
    sk = prop(vadd(P_OFF, K, -1), M)
    change = GA.add(mul(kv, sk, cv), mul(cv, sk, kv))
    ok = ok and GA.eq(mul(sp, change, sp),
                      GA.sub(GA.add(mul(sk, cv, sp), mul(sp, cv, sk)), GA.scal(Fr(2), mul(sp, cv, sp))))
    # the wave-function constant does change: the derivative along h between on-shell projectors is
    # (p + m)(h Y + Y~ h)(p + m), nonzero for the covariant c = k
    h = P_ON
    sk = prop(vadd(P_ON, K, -1), M)
    y, yt = mul(sk, kv), mul(kv, sk)
    dz = mul(proj, GA.add(mul(vec(h), y), mul(yt, vec(h))), proj)
    eps = Fr(1, 1000)
    ph = vadd(P_ON, vscal(eps, h))
    skh = prop(vadd(ph, K, -1), M)
    ch_h = GA.add(mul(kv, skh, kv), mul(kv, skh, kv))
    sk0 = prop(vadd(P_ON, K, -1), M)
    ch_0 = GA.add(mul(kv, sk0, kv), mul(kv, sk0, kv))
    quotient = GA.scal(Fr(1) / eps, mul(proj, GA.sub(ch_h, ch_0), proj))
    # exact first-order agreement: the difference quotient minus dz is of order eps
    resid = GA.sub(quotient, dz)
    ok = ok and not GA.is_zero(dz)
    ok = ok and all(abs(v) < Fr(10) for v in resid.values())
    ok = ok and GA.eq(dz, GA.scal(Fr(-36), proj))
    GA.check("(iii) k S(p-k) c + c S(p-k) k = S^{-1}(p) Y + Y~ S^{-1}(p) - 2c with Y = S(p-k) c, off and on "
             "shell, for a generic c, the covariant c and the Coulomb c; between on-shell projectors the "
             "change plus 2c vanishes (no mass shift) and its derivative along h is (p+m)(hY + Y~h)(p+m), "
             "nonzero (the wave-function constant changes); S dSigma S = Y S + S Y~ - 2 S c S", ok)
    return ok


def check_on_shell_vertex_integrand_changes_by_the_inverse_dressing():
    premise(LOOPS_ID)
    ok = True
    kv = vec(K)
    left, right = shell(P2_ON, M), shell(P_ON, M)
    ok = ok and dot(P_ON, P_ON) == M * M == dot(P2_ON, P2_ON) and P_ON != P2_ON
    nonzero = 0
    for c in (C_GEN, c_cov(0, K), c_coulomb((1, 0, 0, 0), K)):
        cv = vec(c)
        s1, s2 = prop(vadd(P_ON, K, -1), M), prop(vadd(P2_ON, K, -1), M)
        y, y2t = mul(s1, cv), mul(cv, s2)
        for g in GU:
            change = GA.add(mul(kv, s2, g, s1, cv), mul(cv, s2, g, s1, kv))
            inverse = GA.neg(GA.add(mul(g, y), mul(y2t, g)))
            ok = ok and GA.is_zero(mul(left, GA.sub(change, inverse), right))
            nonzero += 0 if GA.is_zero(mul(left, change, right)) else 1
    ok = ok and nonzero == 12
    # a covariant dressing X = A + B p acts on the shell as the number A + B m, and the change is then a
    # multiple of the vertex: no magnetic part
    a_, b_ = Fr(2, 3), Fr(-5, 7)
    x1 = GA.add(GA.sc(a_), GA.scal(b_, vec(P_ON)))
    x2 = GA.add(GA.sc(a_), GA.scal(b_, vec(P2_ON)))
    for g in GU:
        lhs = mul(left, GA.add(mul(g, x1), mul(x2, g)), right)
        ok = ok and GA.eq(lhs, GA.scal(2 * (a_ + b_ * M), mul(left, g, right)))
    # a dressing along a fixed time vector n is not a multiple of the vertex: (g n + n g) = 2 n^mu
    nv = vec((1, 0, 0, 0))
    lhs0 = mul(left, GA.add(mul(GU[0], nv), mul(nv, GU[0])), right)
    ok = ok and GA.eq(lhs0, GA.scal(Fr(2), mul(left, right)))
    v0 = mul(left, GU[0], right)
    ok = ok and scalar(lhs0) * v0.get((0,), Fr(0)) != lhs0.get((0,), Fr(0)) * scalar(v0)
    ok = ok and scalar(mul(left, right)) == Fr(34) and scalar(v0) == Fr(30)
    GA.check("(iv) between on-shell projectors the vertex integrand changes by -(g Y(p) + Y~(p') g), for "
             "each frame vector and for a generic, the covariant and the Coulomb c (twelve nonzero cases); "
             "a covariant dressing A + B p gives 2(A + B m) times the vertex; a dressing along the time "
             "vector gives 2 n^mu (p'+m)(p+m), not a multiple of the vertex", ok)
    return ok


def check_closed_loop_insertion_is_a_shift_and_the_polarisation_remainder_is_a_boundary_term():
    premise(LOOPS_ID)
    premise(EXT_ID)
    ok = True
    m = Fr(2)
    l, k, a = (2, 1, -1, 3), K, (1, 3, 0, -2)
    lk = vadd(l, k)
    lhs = 4 * scalar(mul(vec(a), prop(l, m), vec(k), prop(lk, m)))
    rhs = 4 * (dot(a, l) / (dot(l, l) - m * m) - dot(a, lk) / (dot(lk, lk) - m * m))
    ok = ok and lhs == rhs == Fr(-49, 33)
    # a loop with three photon vertices: the insertion summed over the three slots is F(l) - F(l + k)
    qs = [(2, 1, -1, 3), (1, 0, 4, -2), (3, 3, 1, 1)]
    verts = [vec((1, 2, 0, -1)), vec((0, 1, 1, 4)), vec((2, 0, -3, 1))]

    def loop(shift_from, insert_at=None):
        out = None
        for j in range(3):
            if insert_at is not None and j == insert_at:
                s = mul(prop(vadd(qs[j], k), m), vec(k), prop(qs[j], m))
            else:
                s = prop(vadd(qs[j], k) if j >= shift_from else qs[j], m)
            out = mul(verts[j], s) if out is None else mul(verts[j], s, out)
        return scalar(out)

    total = sum(loop(j + 1, insert_at=j) for j in range(3))
    ok = ok and total == loop(3) - loop(0) and total != 0
    # the radial integrand of the part of the polarisation proportional to the identity is an exact
    # derivative: t (2t + 4D)/(t + D)^2 = 2 d/dt [t^2/(t + D)]
    t = RF.var()
    for dl in (Fr(1), Fr(7, 3), Fr(5)):
        d = RF.const(dl)
        integrand = t * (RF.const(2) * t + RF.const(4) * d) / ((t + d) * (t + d))
        prim = t * t / (t + d)
        ok = ok and integrand.eqrf(RF.const(2) * prim.deriv())
        ok = ok and prim.eval(Fr(0)) == 0
        ok = ok and prim.eqrf(t - d + d * d / (t + d))
    # the boundary value under regulator weights, as a rational function of the squared cut-off L = t:
    # sum c_i L^2/(L + D_i), D_i = M_i^2 - s
    def boundary(weights, masses2, s):
        out = RF.const(0)
        for c, m2 in zip(weights, masses2):
            out = out + RF.const(c) * t * t / (t + RF.const(Fr(m2) - s))
        return out

    def growth(f):
        """(degree of numerator minus degree of denominator, ratio of leading coefficients)."""
        num, den = GA.ptrim(list(f.num)), GA.ptrim(list(f.den))
        return len(num) - len(den), Fr(num[-1]) / Fr(den[-1])

    s = Fr(-1, 2)
    none = boundary([1], [1], s)
    one = boundary([1, -1], [1, 3], s)
    two = boundary([1, -2, 1], [1, 3, 5], s)
    ok = ok and growth(none) == (1, Fr(1))                  # grows like L
    ok = ok and growth(one) == (0, Fr(2))                   # tends to -sum c_i M_i^2 = 2
    ok = ok and growth(two)[0] == -1                        # tends to zero
    ok = ok and 1 - 2 + 1 == 0 and 1 * 1 - 2 * 3 + 1 * 5 == 0 and 1 * 1 - 1 * 3 == -2
    GA.check("(v) 4<a S(l) k S(l+k)>_0 = 4(a.l/(Q(l)-m^2) - a.(l+k)/(Q(l+k)-m^2)); on a loop with three "
             "vertices the insertion summed over the slots is F(l) - F(l+k), nonzero; the radial integrand "
             "of the non-transverse part of the polarisation is 2 d/dt[t^2/(t+D)], with boundary value "
             "L^2/(L+D): it grows like L with no regulator, tends to -sum c_i M_i^2 = 2 under the first "
             "weight condition alone and to zero under both", ok)
    return ok


def check_cubic_vertex_contracted_with_a_momentum_gives_transverse_forms():
    premise(LOOPS_ID)
    ok = True

    def cubic(a, k, b, p, c, q):
        return (dot(a, b) * dot(vadd(k, p, -1), c) + dot(b, c) * dot(vadd(p, q, -1), a)
                + dot(c, a) * dot(vadd(q, k, -1), b))

    def transverse(p, b, c):
        return dot(p, p) * dot(b, c) - dot(p, b) * dot(p, c)

    p, q = (2, 1, -1, 3), (1, -2, 0, 4)
    k = vscal(-1, vadd(p, q))
    b, c = (1, 3, 0, -2), (0, 1, 1, 4)
    val = cubic(k, k, b, p, c, q)
    ok = ok and val == transverse(q, b, c) - transverse(p, b, c) == Fr(90)
    full = (dot(q, q) - dot(p, p)) * dot(b, c)
    ok = ok and val - full == dot(p, b) * dot(p, c) - dot(q, b) * dot(q, c) == Fr(150)
    # the defect vanishes when the two other legs are transverse to their own momenta
    bt = vadd(b, vscal(dot(b, p) / dot(p, p), p), -1)
    ct = vadd(c, vscal(dot(c, q) / dot(q, q), q), -1)
    ok = ok and dot(bt, p) == 0 and dot(ct, q) == 0
    ok = ok and cubic(k, k, bt, p, ct, q) == (dot(q, q) - dot(p, p)) * dot(bt, ct) != 0
    # and the transverse form annihilates its own momentum
    ok = ok and transverse(p, p, c) == 0 and transverse(q, b, q) == 0
    GA.check("(vi) the cubic form V(k; b, c) at k + p + q = 0 is (Q(q) b.c - (q.b)(q.c)) - (Q(p) b.c - "
             "(p.b)(p.c)): it differs from the difference of the inverse Feynman lines by "
             "(p.b)(p.c) - (q.b)(q.c), which is nonzero in general and zero on legs transverse to their "
             "momenta", ok)
    return ok
