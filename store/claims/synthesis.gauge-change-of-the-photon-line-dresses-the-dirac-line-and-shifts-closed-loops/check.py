"""A change of the photon line along its momentum: exact checks in Cl(1,3).

Signature (+,-,-,-), generators g0..g3 (GA.gen). A vector with upper components v^mu is v = sum v^mu g_mu.
The Dirac line of momentum p and mass m is S(p) = (p - m)^{-1} = (p + m)/(Q(p) - m^2), a multivector; the
units of the Feynman rules are coefficients collected in front of the product, as in the imported one-loop
Fact, and are not carried here. A photon line is a symmetric bilinear form D on vectors; a dyad u (x) w put
on a Dirac line gives u M w. Two photon lines are related along the momentum when
D'(a, b) - D(a, b) = (k.a)(c.b) + (c.a)(k.b) for a vector c.

(i)   the line identity and the telescoping of a chain with arbitrary multivector vertices; the
      Ward-Takahashi identity of the integrands for any photon line.
(ii)  the covariant family and the Coulomb-gauge line are related along the momentum, with c odd in k.
(iii) the change of the self-energy integrand is S^{-1}(p) Y + Y~ S^{-1}(p) - 2c with Y = S(p - k) c.
(iv)  between on-shell projectors the vertex integrand changes by -(g Y(p) + Y~(p') g).
(v)   the one-loop three-point function changes by a dressing of its two legs plus terms with one pole.
(vi)  on a closed loop the insertion is a shift of the loop momentum; the non-transverse part of the one-loop
      polarisation is the radial integral of an exact derivative, with boundary value L^2/(L + D).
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

TREE_ID = "field-theory.coupled-system-tree-level"
LOOPS_ID = "synthesis.imported-one-loop-integrals-and-pauli-villars-regulators"
PHOTON_ID = "field-theory.elementary-photon-ga"
LSZ_ID = "synthesis.imported-lsz-reduction-ward-identity-and-the-second-qed-beta-coefficient"
DIMREG_ID = "synthesis.imported-dimensional-regularisation-and-the-bmhv-gamma5"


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
P2_OFF = (1, 2, 2, -1)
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
    ok = ok and scalar(total) == Fr(44585, 10296594) and total.get((0, 1, 2, 3)) == Fr(880907, 4412826)
    # the Ward-Takahashi identity of the self-energy and vertex integrands holds for ANY dyad on the photon
    # line: u S(p + h - k) w - u S(p - k) w = -u S(p + h - k) h S(p - k) w
    h, u, w = (1, 1, 0, 2), vec((2, 0, 1, 1)), vec((0, 3, -1, 2))
    pk, phk = vadd(q, k, -1), vadd(vadd(q, h), k, -1)
    lhs = GA.sub(mul(u, prop(phk, m), w), mul(u, prop(pk, m), w))
    ok = ok and GA.eq(lhs, GA.neg(mul(u, prop(phk, m), vec(h), prop(pk, m), w)))
    ok = ok and scalar(lhs) == Fr(-1, 8)
    ok = ok and scalar(mul(prop(qk, m), vec(k), prop(q, m))) == Fr(-2, 11) + Fr(1, 12)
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
    premise(TREE_ID)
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
        ok = ok and sum(S[i] * coul(frame[i], frame[i]) for i in (1, 2, 3)) == Fr(-2) / kk
        # both c are odd in k
        mk = vscal(-1, k)
        ok = ok and c_coulomb(n, mk) == vscal(-1, cc) and c_cov(0, mk) == vscal(-1, c_cov(0, k))
        # on conserved currents the two lines agree (the stored tree-level statement)
        j1 = vadd(C_GEN, vscal(dot(C_GEN, k) / kk, k), -1)
        j2 = vadd((1, 1, 1, 1), vscal(dot((1, 1, 1, 1), k) / kk, k), -1)
        ok = ok and dot(j1, k) == 0 and dot(j2, k) == 0 and coul(j1, j2) == feyn(j1, j2) != 0
    # the two time orderings of a transverse quantum of energy E = |k| give the covariant denominator:
    # (1/(2E))(1/(k0 - E) - 1/(k0 + E)) = 1/Q(k), here k = 2g0 + 3g2 + 4g3, E = 5, Q(k) = -21
    k5 = (2, 0, 3, 4)
    e5 = Fr(5)
    ok = ok and e5 * e5 == k5[1] * k5[1] + k5[2] * k5[2] + k5[3] * k5[3]
    ok = ok and (Fr(1) / (k5[0] - e5) - Fr(1) / (k5[0] + e5)) / (2 * e5) == Fr(1) / dot(k5, k5) == Fr(-1, 21)
    # (IR) for the covariant family: with a Stueckelberg photon mass lam, D_xi = -(a.b - (1 - xi)(a.k)(b.k)/
    # (Q(k) - xi lam^2))/(Q(k) - lam^2) differs from D_1 along the momentum with
    # c = (1 - xi)k/(2(Q(k) - lam^2)(Q(k) - xi lam^2)), odd in k
    lam2 = Fr(2)
    for k in [K, (3, 1, 0, 2)]:
        kk = dot(k, k)
        for xi in (Fr(0), Fr(3)):
            cs = vscal((1 - xi) / (2 * (kk - lam2) * (kk - xi * lam2)), k)
            for a in frame + [C_GEN]:
                for b in frame + [(1, 1, 1, 1)]:
                    dxi = -(dot(a, b) - (1 - xi) * dot(a, k) * dot(b, k) / (kk - xi * lam2)) / (kk - lam2)
                    d1 = -dot(a, b) / (kk - lam2)
                    ok = ok and dxi - d1 == dot(k, a) * dot(cs, b) + dot(cs, a) * dot(k, b)
    ok = ok and vscal((1 - Fr(3)) / (2 * (dot(K, K) - lam2) * (dot(K, K) - 3 * lam2)), K)[0] == Fr(-1, 77)
    ok = ok and c_coulomb(n, K) == vscal(Fr(-1, 30), vadd((1, 0, 0, 0), vscal(Fr(1, 2), K), -1))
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
            ok = ok and GA.eq(yt, GA.reverse(y))
    # on shell: no change of the mass shift, apart from the term -2c, which is odd in k
    cv = vec(C_GEN)
    sk = prop(vadd(P_ON, K, -1), M)
    change = GA.add(mul(kv, sk, cv), mul(cv, sk, kv))
    proj = shell(P_ON, M)
    ok = ok and GA.is_zero(mul(proj, GA.add(change, GA.scal(Fr(2), cv)), proj))
    ok = ok and GA.is_zero(mul(inv_prop(P_ON, M), proj)) and GA.is_zero(mul(proj, inv_prop(P_ON, M)))
    # the first-order dressing of the line: S dSigma S = Y S + S Y~ - 2 S c S (off shell)
    sp = prop(P_OFF, M)
    sk = prop(vadd(P_OFF, K, -1), M)
    change = GA.add(mul(kv, sk, cv), mul(cv, sk, kv))
    ok = ok and GA.eq(mul(sp, change, sp),
                      GA.sub(GA.add(mul(sk, cv, sp), mul(sp, cv, sk)), GA.scal(Fr(2), mul(sp, cv, sp))))
    # the wave-function constant does change: the derivative along h of the change between on-shell
    # projectors is (p + m)(h Y + Y~ h)(p + m), nonzero for the covariant c = k. Exact: with p = P_ON + t h
    # the change times D = Q(P_ON - k) - m^2, with the numerator of S(p - k) kept, is a quadratic polynomial
    # N(t) between the projectors with N(0) = 0, so the derivative at t = 0 is (4N(1) - N(2))/(2D).
    h = (1, 0, 0, 0)

    def numer(t):
        pt = vadd(P_ON, vscal(t, h))
        num_s = shell(vadd(pt, K, -1), M)
        body = GA.add(mul(inv_prop(pt, M), num_s, kv), mul(kv, num_s, inv_prop(pt, M)))
        return mul(proj, body, proj)

    n0, n1, n2 = numer(0), numer(1), numer(2)
    ok = ok and GA.is_zero(n0)
    d0 = dot(vadd(P_ON, K, -1), vadd(P_ON, K, -1)) - M * M
    # the denominator of S(p - k) also moves with t; its derivative multiplies N(0) = 0 and drops
    deriv = GA.scal(Fr(1) / (2 * d0), GA.sub(GA.scal(Fr(4), n1), n2))
    sk = prop(vadd(P_ON, K, -1), M)
    y, yt = mul(sk, kv), mul(kv, sk)
    dz = mul(proj, GA.add(mul(vec(h), y), mul(yt, vec(h))), proj)
    ok = ok and GA.eq(deriv, dz) and not GA.is_zero(dz)
    ok = ok and scalar(dz) == Fr(-60)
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
    s1, s2, cv = prop(vadd(P_ON, K, -1), M), prop(vadd(P2_ON, K, -1), M), vec(C_GEN)
    sample = mul(left, GA.add(mul(kv, s2, GU[0], s1, cv), mul(cv, s2, GU[0], s1, kv)), right)
    ok = ok and scalar(sample) == Fr(-888)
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


def check_three_point_function_changes_by_a_dressing_of_its_legs():
    premise(LOOPS_ID)
    premise(LSZ_ID)
    ok = True
    kv = vec(K)
    count = 0
    for (p, p2) in ((P_OFF, P2_OFF), ((3, 1, 2, 0), (2, -1, 0, 1))):
        sp, sp2 = prop(p, M), prop(p2, M)
        for c in (C_GEN, c_cov(0, K), c_coulomb((1, 0, 0, 0), K)):
            cv = vec(c)
            for g in (GU[0], GU[2], GA.add(GU[1], GU[3])):
                spk, sp2k = prop(vadd(p, K, -1), M), prop(vadd(p2, K, -1), M)
                d_vertex = GA.add(mul(kv, sp2k, g, spk, cv), mul(cv, sp2k, g, spk, kv))

                def d_self(q):
                    sqk = prop(vadd(q, K, -1), M)
                    return GA.add(mul(kv, sqk, cv), mul(cv, sqk, kv))

                g3 = mul(sp2, g, sp)
                d_g3 = GA.add(mul(sp2, d_vertex, sp), mul(sp2, d_self(p2), sp2, g, sp),
                              mul(sp2, g, sp, d_self(p), sp))
                y_out, yt_in = mul(sp2k, cv), mul(cv, spk)
                u_, v_ = mul(sp2k, g, spk, cv), mul(cv, sp2k, g, spk)
                odd = GA.add(mul(sp2, cv, sp2, g, sp), mul(sp2, g, sp, cv, sp))
                rhs = GA.sub(GA.add(mul(y_out, g3), mul(g3, yt_in), mul(u_, sp), mul(sp2, v_)),
                             GA.scal(Fr(2), odd))
                ok = ok and GA.eq(d_g3, rhs) and not GA.is_zero(d_g3)
                count += 1
    # the terms U S(p) and S(p') V have one pole each: U and V are finite at on-shell p and p' (the
    # denominators of S(p - k), S(p' - k) are nonzero there), while the tree keeps its double pole
    cv = vec(C_GEN)
    g = GU[1]
    spk, sp2k = prop(vadd(P_ON, K, -1), M), prop(vadd(P2_ON, K, -1), M)
    u_, v_ = mul(sp2k, g, spk, cv), mul(cv, sp2k, g, spk)
    ok = ok and dot(vadd(P_ON, K, -1), vadd(P_ON, K, -1)) != M * M
    ok = ok and dot(vadd(P2_ON, K, -1), vadd(P2_ON, K, -1)) != M * M
    res_tree = mul(shell(P2_ON, M), g, shell(P_ON, M))
    ok = ok and not GA.is_zero(res_tree)
    # the two-point residue is dressed by the same factors: (p + m) -> (1 + Y)(p + m)(1 + Y~) to first order
    y_in = mul(spk, cv)
    res2 = GA.add(mul(y_in, shell(P_ON, M)), mul(shell(P_ON, M), GA.reverse(y_in)))
    ok = ok and not GA.is_zero(res2)
    ok = ok and count == 18
    GA.check("(v) at fixed loop momentum the change of the one-loop three-point function "
             "S(p')dLambda S(p) + S(p')dSigma(p')S(p')gS(p) + S(p')gS(p)dSigma(p)S(p) equals "
             "Y(p') G3 + G3 Y~(p) + U S(p) + S(p') V - 2(odd in k), exactly, off shell, for a generic, the "
             "covariant and the Coulomb c and three vertices (18 cases); U S(p) and S(p')V have one pole", ok)
    return ok


def check_closed_loop_insertion_is_a_shift_and_the_polarisation_remainder_is_a_boundary_term():
    premise(LOOPS_ID)
    premise(DIMREG_ID)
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
    GA.check("(vi) 4<a S(l) k S(l+k)>_0 = 4(a.l/(Q(l)-m^2) - a.(l+k)/(Q(l+k)-m^2)); on a loop with three "
             "vertices the insertion summed over the slots is F(l) - F(l+k), nonzero; the radial integrand "
             "of the non-transverse part of the polarisation is 2 d/dt[t^2/(t+D)], with boundary value "
             "L^2/(L+D): it grows like L with no regulator, tends to -sum c_i M_i^2 = 2 under the first "
             "weight condition alone and to zero under both", ok)
    return ok
