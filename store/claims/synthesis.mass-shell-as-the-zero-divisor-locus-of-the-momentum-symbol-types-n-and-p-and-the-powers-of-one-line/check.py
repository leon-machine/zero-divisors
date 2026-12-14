"""The mass shell as the zero-divisor locus of the momentum symbol: exact checks.

Cl(1,3), signature (+,-,-,-), I4 = e0 e1 e2 e3, sigma_j = e_j e0, q = (1 + sigma_3)/2, w = (1 + e0) q.
The symbol of a first-order free equation at momentum k is left multiplication by k (mass 0) or by k - m.

(i)   the four stored equations at momentum k are "the symbol annihilates the amplitude": the massless spinor on
      Cl^+, the Dirac field on the left ideal Cl(1,3) q (reached from the even form by psi -> psi w), the Maxwell
      bivector, and the first-order curvature, for which k R_k[h](B) = -Ric(B . k) at every k;
(ii)  the symbol is invertible off the shell, with inverse (k + m)/(Q(k) - m^2), and a zero divisor on it;
(iii) type N at m = 0 (partner k*, idempotent k* k, stored projector k k*), type P at m > 0 (idempotent
      (1 + k/m)/2), not type N there; type C in none of Cl(1,3), Cl(2,3), Cl(2,4), and in Cl(1,4);
(iv)  pseudo-inverses: equivariant on the massive shell, sheared by the null rotations on the massless one;
(v)   k Cl k = span{k} + photon line + span{I4 k}; the photon line is the bilinear square of the spinor line;
      weights 1/2, 1, 2; polarisation sums as sandwiches by k;
(vi)  in Cl(2,4): a vacuum on the incidence line of the origin is the spinor line of one null momentum;
(vii) massive momentum as a Witt pair, the bracket identity, the null vector one generator up.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
REC = [scal(ETA[i], E[i]) for i in range(4)]
I4 = {(0, 1, 2, 3): F(1)}
BL = GA.all_blades(4)
EVEN = [b for b in BL if len(b) % 2 == 0]
ODD = [b for b in BL if len(b) % 2 == 1]
BIV = [b for b in BL if len(b) == 2]
ONE = GA.sc(1)
HALF = F(1, 2)

# null momenta, each with unit spacelike m1, m2 orthogonal to k, to e0 and to each other
NULLS = [((1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)),
         ((3, 2, 2, 1), (0, F(1, 3), F(-2, 3), F(2, 3)), (0, F(-2, 3), F(1, 3), F(2, 3))),
         ((-5, 3, 0, 4), (0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))),
         ((5, 3, 0, 4), (0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))]
# massive momenta on the shell Q(k) = m^2, m > 0
MASSIVE = [((5, 3, 0, 0), 4), ((7, 2, 3, 0), 6), ((3, 2, 2, 0), 1), ((-5, 0, 0, 3), 4)]
# momenta off the shell: (k, m) with Q(k) != m^2
OFF = [((5, 3, 0, 0), 3), ((0, 1, 1, 3), 2), ((2, 0, 0, 0), 0), ((1, 2, 0, 0), 0)]
NONNULL = [(2, 0, 0, 0), (3, 1, 0, 2), (1, 2, 0, 0), (0, 1, 1, 3)]
MAXWELL_K = (3, 1, 0, 2)
MAXWELL_J = (2, 0, 3, 3)             # conserved at MAXWELL_K
MAXWELL_J_BAD = (1, 2, -1, 3)        # not conserved
ROT_HALF = (F(4, 5), F(3, 5))        # cosine and sine of half the rotation angle
NULL_ROT = ((1, 0), (0, 1), (2, -3))  # v = c1 m1 + c2 m2 for the rotors 1 + k v / 2
SPINORS = [((1, 0, 0, 0), (0, 0, 1, 0)), ((1, 2, 0, -1), (0, 1, 3, 1)), ((2, -1, 1, 1), (1, 1, 0, 2)),
           ((1, 0, 0, 0), (3, 0, 0, 0)), ((1, 1, 1, 1), (2, 0, -1, 3))]
SPLITS = [((5, 3, 0, 0), 4, (1, -1, 0, 0)), ((-5, 0, 0, 3), 4, (-1, 1, 0, 0)), ((3, 2, 2, 0), 1, (1, 0, 1, 0))]
# coefficient vectors on the computed basis of L_0, and the null rays (normalised to e0-component 1) they give
VACUA = [(1, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0), (1, -1, 0, 0), (1, 0, 1, 0), (1, 2, 0, -1)]
QUARTIC = [1, 25, 256, 256]     # sum over the curvature line of <A w(A)>_0^2 at A = e0 e1, per null momentum
RAYS = [(1, 1, 0, 0), (1, -1, 0, 0), (1, 0, 1, 0), (1, 0, -1, 0), (1, 0, 0, 1), (1, F(-1, 3), F(2, 3), F(-2, 3))]
POINTS = [(1, 0, 0, 1), (3, 2, 2, 1), (-5, 3, 0, 4), (7, 2, 3, 6), (2, 0, 0, 0), (1, 2, 0, 0), (5, 3, 0, 0)]


# ---------------------------------------------------------------------------------------------------------
# helpers, Cl(1,3)
# ---------------------------------------------------------------------------------------------------------
def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S)
    return out


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


def qf(c):
    return sum(ETA[i] * F(c[i]) ** 2 for i in range(4))


def mdot(a, b):
    return sum(ETA[i] * F(a[i]) * F(b[i]) for i in range(4))


def grade(x, g):
    return {b: c for b, c in x.items() if len(b) == g}


def grades(x):
    return sorted({len(b) for b in x})


def comp(x, blades=BL):
    return [x.get(b, F(0)) for b in blades]


def rank(rows):
    rows = [list(r) for r in rows if any(v != 0 for v in r)]
    return GA.mat_rank(rows) if rows else 0


def span_rank(els):
    return rank([comp(x) for x in els])


def same_span(a, b):
    return span_rank(a) == span_rank(b) == span_rank(list(a) + list(b))


def kernel_of(fn, dom):
    """kernel of the linear map fn on the span of the elements dom (a list of independent elements)."""
    cols = [comp(fn(x)) for x in dom]
    rows = [[cols[j][i] for j in range(len(dom))] for i in range(len(BL))]
    rows = [r for r in rows if any(r)]
    if not rows:
        return list(dom)
    return [add(*[scal(v[j], dom[j]) for j in range(len(dom)) if v[j] != 0]) for v in GA.field_kernel(rows)]


def blades(bl):
    return [{b: F(1)} for b in bl]


def independent(els):
    out = []
    for x in els:
        if x and span_rank(out + [x]) > len(out):
            out.append(x)
    return out


def rev(x):
    return GA.reverse(x)


def wedge(a, b):
    return scal(HALF, sub(m(a, b), m(b, a)))


def bdotv(B, a):
    return grade(scal(HALF, sub(m(B, a), m(a, B))), 1)


def vdotb(a, B):
    return grade(scal(HALF, sub(m(a, B), m(B, a))), 1)


def sp(x, y):
    return m(x, y).get((), F(0))


def cpair(x, y):
    """(x|y) = <xy>_0 + <xy>_4 as the pair (scalar part, coefficient of I4)."""
    z = m(x, y)
    return z.get((), F(0)), z.get((0, 1, 2, 3), F(0))


def cmul(z, x):
    return add(scal(z[0], x), scal(z[1], m(I4, x)))


def comm(a, b):
    return sub(m(a, b), m(b, a))


def acomm(a, b):
    return add(m(a, b), m(b, a))


G0 = E[0]
S1 = m(E[1], E[0])
S3 = m(E[3], E[0])
IS3 = m(I4, S3)
QP = scal(HALF, add(ONE, S3))
QM = scal(HALF, sub(ONE, S3))
W = m(add(ONE, G0), QP)
IDEAL = independent([m(x, QP) for x in blades(BL)])          # the left ideal Cl(1,3) q, real dimension 8
WEYL = independent([m(x, QP) for x in blades(EVEN)])         # Cl^+(1,3) q, real dimension 4


def partner(c):
    """k* = e0 k e0 / (4 k0^2): null, with k k* + k* k = 1."""
    return scal(F(1) / (4 * F(c[0]) ** 2), m(G0, vec(c), G0))


def projector(c):
    """the stored Lambda(k) = k e0 / (2 k0)."""
    return scal(F(1) / (2 * F(c[0])), m(vec(c), G0))


def spinor_line(c):
    return kernel_of(lambda x: m(vec(c), x), blades(EVEN))


def photon_line(c):
    return kernel_of(lambda x: m(vec(c), x), blades(BIV))


def sym_basis():
    out = []
    for a in range(4):
        for b in range(a, 4):
            H = [[F(0)] * 4 for _ in range(4)]
            H[a][b] += ETA[a]
            if a != b:
                H[b][a] += ETA[b]
            out.append(H)
    return out


SYM = sym_basis()            # the ten symmetric maps, H[a][b] the e_a component of h(e_b)
IDMAP = [[F(1) if a == b else F(0) for b in range(4)] for a in range(4)]


def h_apply(H, v):
    c = [v.get((i,), F(0)) for i in range(4)]
    return {(a,): val for a in range(4) for val in [sum(H[a][b] * c[b] for b in range(4))] if val != 0}


def riem(H, k, B):
    """the stored first-order curvature R_k[h](B) = -1/2 k ^ h(B . k)."""
    return scal(-HALF, wedge(k, h_apply(H, bdotv(B, k))))


def ricci(H, k, b):
    """the stored Ricci map: sum_a e^a . R_k[h](e_a ^ b)."""
    out = {}
    for a in range(4):
        out = add(out, vdotb(REC[a], riem(H, k, wedge(E[a], b))))
    return out


def centre_blades(squares):
    n = len(squares)
    gens = [gen(i) for i in range(n)]
    return [b for b in GA.all_blades(n) if all(GA.commutes({b: F(1)}, g, squares) for g in gens)]


# ---------------------------------------------------------------------------------------------------------
# helpers, Cl(2,4): e0 (+), e1 e2 e3 (-), e4 = e_plus (+), e5 = e_minus (-)
# ---------------------------------------------------------------------------------------------------------
S6 = (1, -1, -1, -1, 1, -1)
BL6 = GA.all_blades(6)
E6 = [gen(i) for i in range(6)]


def m6(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S6)
    return out


def comp6(x):
    return [x.get(b, F(0)) for b in BL6]


def rank6(els):
    return rank([comp6(x) for x in els])


def ker6(basis, ops):
    """common kernel of the left multiplications by ops on the span of basis."""
    rows = []
    for op in ops:
        cols = [comp6(m6(op, x)) for x in basis]
        rows += [[cols[j][i] for j in range(len(basis))] for i in range(len(BL6))]
    rows = [r for r in rows if any(r)]
    if not rows:
        return list(basis)
    return [add(*[scal(v[j], basis[j]) for j in range(len(basis)) if v[j] != 0]) for v in GA.field_kernel(rows)]


N0 = scal(HALF, add(E6[4], E6[5]))
NINF = sub(E6[4], E6[5])
EE = m6(E6[4], E6[5])
I4_6 = m6(E6[0], E6[1], E6[2], E6[3])
I6 = m6(I4_6, EE)
PRIM = scal(F(1, 4), m6(add(ONE, EE), add(ONE, m6(E6[0], E6[1]))))


def conformal_spinors():
    out = []
    for b in BL6:
        if len(b) % 2:
            continue
        x = m6({b: F(1)}, PRIM)
        if x and rank6(out + [x]) > len(out):
            out.append(x)
    return out


def point(c):
    """X(k) = n_0 + k - 1/2 Q(k) n_inf, in the normalisation n_0 . n_inf = 1."""
    return add(N0, vec(c), scal(-HALF * qf(c), NINF))


# ---------------------------------------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------------------------------------
def check_symbols_of_the_four_stored_free_equations():
    premise("synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share")
    premise("field-theory.second-quantisation")
    premise("field-theory.fock-space-maxwell-modes")
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    ok = all(qf(c) == 0 for c, _, _ in NULLS) and all(qf(c) != 0 for c in NONNULL)
    ok = ok and all(qf(c) == mm * mm for c, mm in MASSIVE) and all(qf(c) != mm * mm for c, mm in OFF)
    # (a) the massless spinor: psi in Cl^+, k psi = 0; the kernel is the range of the stored projector
    ok = ok and [len(spinor_line(c)) for c, _, _ in NULLS] == [4, 4, 4, 4]
    ok = ok and [len(spinor_line(c)) for c in NONNULL] == [0, 0, 0, 0]
    for c, _, _ in NULLS:
        ok = ok and same_span(spinor_line(c), independent([m(projector(c), x) for x in blades(EVEN)]))
    # (b) the Dirac field: the even form k psi = m psi e0 goes to (k - m)(psi w) = 0 on the left ideal Cl(1,3) q
    image = [m(x, W) for x in blades(EVEN)]
    ok = ok and len(IDEAL) == 8 and span_rank(image) == 8 and span_rank(IDEAL + image) == 8
    ok = ok and all(GA.eq(m(x, IS3, W), m(x, W, I4)) and GA.eq(m(x, G0, W), m(x, W)) for x in blades(EVEN))
    dims = []
    for c, mm in MASSIVE + OFF:
        k = vec(c)
        amp = kernel_of(lambda x: sub(m(k, x), scal(mm, m(x, G0))), blades(EVEN))
        ker = kernel_of(lambda x: m(sub(k, GA.sc(mm)), x), IDEAL)
        dims.append((len(amp), len(ker)))
        ok = ok and (not amp or same_span([m(x, W) for x in amp], ker))
    ok = ok and dims == [(4, 4)] * 4 + [(0, 0)] * 4
    # (c) the Maxwell bivector: k F = J; off the shell F = k J / Q(k), a bivector exactly when k . J = 0
    k, J = vec(MAXWELL_K), vec(MAXWELL_J)
    Fv = scal(F(1) / qf(MAXWELL_K), m(k, J))
    ok = ok and qf(MAXWELL_K) == 4 and mdot(MAXWELL_K, MAXWELL_J) == 0 and grades(Fv) == [2] and GA.eq(m(k, Fv), J)
    ok = ok and Fv == {(0, 1): F(-1, 2), (0, 2): F(9, 4), (0, 3): F(5, 4), (1, 2): F(3, 4), (1, 3): F(3, 4),
                       (2, 3): F(-3, 2)}
    bad = scal(F(1) / qf(MAXWELL_K), m(k, vec(MAXWELL_J_BAD)))
    ok = ok and grades(bad) == [0, 2] and bad[()] == F(-5, 4)
    ok = ok and [len(photon_line(c)) for c, _, _ in NULLS] == [2, 2, 2, 2]
    ok = ok and [len(photon_line(c)) for c in NONNULL] == [0, 0, 0, 0]
    # (d) the first-order curvature: k R_k[h](B) = -Ric(B . k) at every k; off the shell R = -k Ric(B . k) / Q(k)
    cur_rank, src_rank = [], []
    for c in [x[0] for x in NULLS] + NONNULL:
        k = vec(c)
        rows_c, rows_s = [], []
        for H in SYM:
            rc, rs = [], []
            for B in blades(BIV):
                R = riem(H, k, B)
                lhs = m(k, R)
                rhs = scal(-1, ricci(H, k, bdotv(B, k)))
                ok = ok and GA.eq(lhs, rhs)
                if qf(c) != 0:
                    ok = ok and GA.eq(R, scal(F(1) / qf(c), m(k, rhs)))
                rc += comp(R)
                rs += comp(lhs)
            rows_c.append(rc)
            rows_s.append(rs)
        cur_rank.append(rank(rows_c))
        src_rank.append(rank(rows_s))
    ok = ok and cur_rank == [6] * 8 and src_rank == [3] * 4 + [6] * 4
    # on the cone the kernel of h -> k R_k[h] is one dimension larger than the stored kernel of the Einstein map:
    # the identity map has nonzero curvature annihilated by k, and Ricci map b -> (b . k) k
    for c, _, _ in NULLS:
        k = vec(c)
        ok = ok and any(riem(IDMAP, k, B) for B in blades(BIV))
        ok = ok and all(m(k, riem(IDMAP, k, B)) == {} for B in blades(BIV))
        ok = ok and all(GA.eq(ricci(IDMAP, k, E[a]), scal(GA.dot(E[a], k, S), k)) for a in range(4))
    GA.check("the four stored free equations at momentum k: spinor kernel of dimension 4 on the cone and 0 off it, "
             "equal to the range of the stored projector; the even-form Dirac amplitudes map onto the kernel of "
             "k - m on the ideal Cl(1,3) q (4 on the shell, 0 off it); F = k J / Q(k) is a bivector for a conserved "
             "J; k R_k[h](B) = -Ric(B . k) for the ten symmetric maps at eight momenta, with source of rank 3 on "
             "the cone and 6 off it", ok)
    return ok


def check_shell_is_the_zero_divisor_locus_of_type_n_and_type_p():
    premise("transport.exhaustiveness-every-zero-divisor-annihilated-idempotent")
    premise("transport.no-go-level-elements")
    premise("rungs.fact-null-momenta-invite-one-rung")
    premise("transport.type-p-self-repairing")
    premise("singularity.pseudo-inverse-identities-hyperbolic-atom")
    premise("field-theory.second-quantisation")
    full = blades(BL)
    ok = True
    # off the shell: the inverse is the reciprocal (k + m)/(Q(k) - m^2)
    for c, mm in OFF:
        a = sub(vec(c), GA.sc(mm))
        inv = scal(F(1) / (qf(c) - mm * mm), add(vec(c), GA.sc(mm)))
        ok = ok and GA.eq(m(a, inv), ONE) and GA.eq(m(inv, a), ONE)
        ok = ok and len(kernel_of(lambda x: m(a, x), full)) == 0
    # the massless shell: type N
    dims = []
    for c, m1, m2 in NULLS:
        k, ks = vec(c), partner(c)
        e = m(ks, k)
        KL = kernel_of(lambda x: m(k, x), full)
        pure = [len(kernel_of(lambda x: m(k, x), blades([b for b in BL if len(b) == g]))) for g in range(5)]
        dims.append((len(KL), pure))
        ok = ok and same_span(KL, independent([m(k, x) for x in full]))
        ok = ok and m(ks, ks) == {} and GA.eq(acomm(k, ks), ONE) and GA.eq(m(k, ks, k), k)
        ok = ok and GA.eq(m(e, e), e) and m(k, sub(ONE, e)) == {}
        ok = ok and GA.eq(projector(c), sub(ONE, e)) and GA.eq(projector(c), m(k, ks))
        # null rotations fix k and the two lines and shear the partner
        for c1, c2 in NULL_ROT:
            v = add(scal(c1, vec(m1)), scal(c2, vec(m2)))
            R = add(ONE, scal(HALF, m(k, v)))
            moved = m(R, ks, rev(R))
            ok = ok and GA.eq(m(R, rev(R)), ONE) and GA.eq(m(R, k, rev(R)), k)
            ok = ok and GA.eq(sub(moved, ks), sub(scal(-HALF, v), scal(F(1, 4) * sp(v, v), k)))
            ok = ok and not GA.eq(moved, ks) and GA.eq(m(k, moved, k), k)
            ok = ok and all(GA.eq(m(R, x), x) for x in spinor_line(c))
            ok = ok and all(GA.eq(m(R, x, rev(R)), add(x, scal(sp(v, x), k))) for x in (k, vec(m1), vec(m2)))
            ok = ok and all(GA.eq(m(R, f, rev(R)), f) for f in photon_line(c))
    ok = ok and dims == [(8, [0, 1, 2, 1, 0])] * 4
    # the massive shell: type P, and not type N
    ca, sa = ROT_HALF
    R = add(GA.sc(ca), scal(sa, m(E[1], E[3])))
    mdims = []
    for c, mm in MASSIVE:
        k = vec(c)
        a = sub(k, GA.sc(mm))
        e = scal(HALF, add(ONE, scal(F(1, mm), k)))
        KL = kernel_of(lambda x: m(a, x), full)
        mdims.append((len(KL), len(kernel_of(lambda x: m(a, x), blades(EVEN))),
                      len(kernel_of(lambda x: m(a, x), blades(ODD)))))
        ok = ok and GA.eq(m(e, e), e) and m(a, e) == {} and GA.eq(a, scal(-2 * mm, sub(ONE, e)))
        ok = ok and not all(GA.commutes(e, g, S) for g in E)
        ok = ok and same_span(KL, independent([m(e, x) for x in full]))
        pinv = scal(F(1, 4 * mm * mm), a)
        ok = ok and GA.eq(m(a, pinv, a), a) and GA.eq(m(pinv, a, pinv), pinv)
        kR = m(R, k, rev(R))
        ok = ok and not GA.eq(kR, k) and GA.eq(scal(F(1, 4 * mm * mm), sub(kR, GA.sc(mm))), m(R, pinv, rev(R)))
    ok = ok and mdims == [(8, 0, 0)] * 4
    # type C: the centre is the scalars in Cl(1,3) and Cl(2,4); Cl(2,3) has a central unit of square -1;
    # Cl(1,4) has one of square +1, hence central idempotents
    s23, s14 = (1, -1, -1, -1, 1), (1, -1, -1, -1, -1)
    c23, c14 = centre_blades(s23), centre_blades(s14)
    ok = ok and centre_blades(S) == [()] and centre_blades(S6) == [()]
    ok = ok and c23 == [(), (0, 1, 2, 3, 4)] and c14 == [(), (0, 1, 2, 3, 4)]
    i5 = {(0, 1, 2, 3, 4): F(1)}
    ok = ok and mul(i5, i5, s23) == {(): F(-1)} and mul(i5, i5, s14) == {(): F(1)}
    # in the complexified even algebra Cl^+(1,3) + Cl^+(1,3) I_5 inside Cl(2,3), u = I_4 I_5 is central of square 1,
    # and a vector k exchanges the two idempotents (1 +- u)/2
    u = mul(I4, i5, s23)
    even23 = blades(EVEN) + [mul(x, i5, s23) for x in blades(EVEN)]
    ok = ok and mul(u, u, s23) == {(): F(1)} and all(GA.commutes(u, x, s23) for x in even23)
    kk = vec(NULLS[1][0])
    ok = ok and GA.eq(mul(kk, add(ONE, u), s23), mul(sub(ONE, u), kk, s23))
    GA.check("off the shell (k - m)(k + m)/(Q(k) - m^2) = 1; on the massless shell the kernel of k has dimension 8, "
             "pure-grade parts 0, 1, 2, 1, 0, partner k* with k k* + k* k = 1, idempotent k* k, stored projector "
             "k k*, and the null rotations move the partner by -v/2 - Q(v) k/4 while fixing both lines; on the "
             "massive shell k - m = -2m(1 - e), e = (1 + k/m)/2 not central, kernel e Cl of dimension 8 with no "
             "even and no odd element, equivariant pseudo-inverse (k - m)/4m^2; no central idempotent in Cl(1,3), "
             "Cl(2,3), Cl(2,4); one central unit of square +1 in Cl(1,4)", ok)
    return ok


def check_two_sided_annihilator_and_the_powers_of_the_spinor_line():
    premise("field-theory.fock-space-maxwell-modes")
    premise("synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality")
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    premise("synthesis.locality-of-the-attached-free-fields-fixes-their-statistics")
    premise("synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy")
    premise("synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share")
    full = blades(BL)
    ca, sa = ROT_HALF
    ct, st = ca * ca - sa * sa, 2 * ca * sa
    c2, s2 = ct * ct - st * st, 2 * ct * st
    ok = (ct, st) == (F(7, 25), F(24, 25)) and (c2, s2) == (F(-527, 625), F(336, 625))
    two_sided, squares, norms, signs, quartic = [], [], [], [], []
    for c, m1c, m2c in NULLS:
        k, m1, m2 = vec(c), vec(m1c), vec(m2c)
        Sk, Pk = spinor_line(c), photon_line(c)
        # the two-sided annihilator is k Cl k = span{k} + P_k + span{I4 k}
        both = kernel_of(lambda x: m(x, k), kernel_of(lambda y: m(k, y), full))
        sandwich = independent([m(k, x, k) for x in full])
        two_sided.append((len(both), len(sandwich), [span_rank([grade(x, g) for x in both]) for g in range(5)]))
        ok = ok and same_span(both, sandwich) and same_span(both, [k, m(I4, k)] + Pk)
        ok = ok and all(GA.eq(m(k, {b: F(1)}, k), scal(2, wedge(k, bdotv({b: F(1)}, k)))) for b in BIV)
        # powers: S_k X rev(S_k) is the photon line for even X and span{k, I4 k} for odd X
        ev = [m(a, x, rev(b)) for a in Sk for b in Sk for x in blades(EVEN)]
        od = [m(a, x, rev(b)) for a in Sk for b in Sk for x in blades(ODD)]
        squares.append((span_rank(ev), span_rank(od)))
        ok = ok and same_span(ev, Pk) and same_span(od, [k, m(I4, k)])
        # the two Weyl lines, their units, and the bilinear map (psi, phi) -> psi sigma_1 rev(phi)
        for q, sgn in ((QP, 1), (QM, -1)):
            ell = independent([m(a, q) for a in Sk])
            ok = ok and len(ell) == 2 and all(GA.eq(m(I4, x), scal(sgn, m(x, IS3))) for x in ell)
            ok = ok and all(m(a, rev(b)) == {} for a in ell for b in ell)
            vals = [m(a, S1, rev(b)) for a in ell for b in ell]
            ok = ok and same_span(vals, Pk)
            ok = ok and all(GA.eq(m(a, S1, rev(b)), m(b, S1, rev(a))) for a in ell for b in ell)
            ok = ok and all(GA.eq(m(m(I4, a), S1, rev(b)), m(I4, m(a, S1, rev(b)))) for a in ell for b in ell)
            ok = ok and all(GA.eq(m(a, S1, rev(m(I4, b))), m(I4, m(a, S1, rev(b)))) for a in ell for b in ell)
            for a in ell:
                f = m(a, S1, rev(a))
                kv = m(a, G0, rev(a))
                n2 = sp(m(G0, rev(a), G0), a)
                norms.append(sp(m(G0, rev(f), G0), f) == 2 * n2 * n2 and n2 > 0)
                ok = ok and grades(kv) == [1] and span_rank([kv, k]) == 1 and GA.dot(kv, G0, S) == n2
        # stabiliser: the rotation about the spatial direction has weights 1/2, 1, 2; null rotations act trivially
        om = F(c[0])
        n = scal(F(1) / om, sub(k, scal(om, G0)))
        D = m(I4, G0, n)
        R = add(GA.sc(ca), scal(sa, D))
        ok = ok and GA.eq(m(R, rev(R)), ONE) and GA.eq(m(R, k, rev(R)), k)
        f1 = wedge(k, m1)
        w = lambda B, f=f1: cmul(cpair(f, B), f)
        half = [s for s in (1, -1) if all(GA.eq(m(R, a), cmul((ca, s * sa), a)) for a in Sk)]
        one = [s for s in (1, -1) if all(GA.eq(m(R, f, rev(R)), cmul((ct, s * st), f)) for f in Pk)]
        two = [s for s in (1, -1) if all(GA.eq(m(R, w(m(rev(R), B, R)), rev(R)), cmul((c2, s * s2), w(B)))
                                         for B in blades(BIV))]
        signs.append((half, one, two))
        ok = ok and m(k, f1) == {} and cpair(f1, f1) == (0, 0)
        # polarisation sums: the stored quadratic is -1/2 <A k B k>_0 on the cone, and the quartic factorises
        for A in blades(BIV):
            for B in blades(BIV):
                stored = -sp(A, wedge(k, E[0])) * sp(B, wedge(k, E[0])) \
                    + sum(sp(A, wedge(k, E[i])) * sp(B, wedge(k, E[i])) for i in (1, 2, 3))
                trans = sum(sp(A, wedge(k, e)) * sp(B, wedge(k, e)) for e in (m1, m2))
                ok = ok and stored == trans == -HALF * sp(A, m(k, B, k))
        # the quartic sum of the stored curvature line factorises into two photon sums
        w2 = lambda B: m(I4, w(B))
        psum = lambda A, B, k=k: -HALF * sp(A, m(k, B, k))
        bl = blades(BIV)
        for A in bl[:3]:
            for C in bl[2:5]:
                for B in bl:
                    for D in bl:
                        lhs = sp(A, w(B)) * sp(C, w(D)) + sp(A, w2(B)) * sp(C, w2(D))
                        ok = ok and lhs == psum(A, C) * psum(B, D) - psum(m(I4, A), C) * psum(m(I4, B), D)
        quartic.append(sp(bl[0], w(bl[0])) ** 2 + sp(bl[0], w2(bl[0])) ** 2)
        # gauge direction: on k-perp the map eps -> k eps has kernel span{k} and image the photon line
        perp = [k, m1, m2]
        ok = ok and kernel_of(lambda x: m(k, x), perp) == [k] and same_span([m(k, x) for x in perp], Pk)
    ok = ok and two_sided == [(4, 4, [0, 1, 2, 1, 0])] * 4 and squares == [(2, 2)] * 4
    ok = ok and len(norms) == 16 and all(norms)
    ok = ok and signs == [([-1], [-1], [-1])] * 4
    ok = ok and quartic == QUARTIC
    GA.check("at four null momenta: k Cl k is the two-sided annihilator, of dimension 4, equal to span{k} + photon "
             "line + span{I4 k}; S_k X rev(S_k) spans the photon line for even X and span{k, I4 k} for odd X; on "
             "each Weyl line psi sigma_1 rev(phi) is symmetric, I4-bilinear and onto, with |psi sigma_1 rev(psi)|^2 "
             "= 2 |psi|^4, and psi e0 rev(psi) is a multiple of k; left I4 is +R(I sigma_3) on Cl^+ q_+ and "
             "-R(I sigma_3) on Cl^+ q_-; the rotation phases are exp(-I4 theta/2), exp(-I4 theta), exp(-2 I4 theta); "
             "the stored photon sum is -1/2 <A k B k>_0 on all 36 pairs; eps -> k eps on k-perp has kernel span{k}", ok)
    return ok


def check_vacuum_on_the_incidence_line_is_the_spinor_line_of_a_null_momentum():
    premise("one-relation.spacetime-manifold-vacuum-lines")
    CS = conformal_spinors()
    L0, LINF = ker6(CS, [N0]), ker6(CS, [NINF])
    ok = m6(N0, N0) == {} and m6(NINF, NINF) == {} and GA.dot(N0, NINF, S6) == 1 and GA.eq(m6(PRIM, PRIM), PRIM)
    ok = ok and (len(CS), len(L0), len(LINF), rank6(L0 + LINF)) == (8, 4, 4, 8)
    # the conformal unit is right multiplication by I_6 = I_4 E; on L_0 it is minus left I_4, on L_inf plus
    ok = ok and all(GA.eq(m6(x, I6), m6(I6, x)) for x in CS)
    ok = ok and all(GA.eq(m6(x, I6), scal(-1, m6(I4_6, x))) for x in L0)
    ok = ok and all(GA.eq(m6(x, I6), m6(I4_6, x)) for x in LINF)
    # every point of the completed momentum space is null and has an incidence line of dimension 4; the line of
    # the origin meets it in the kernel of k, of dimension 2, exactly when k is null
    dims = []
    for c in POINTS:
        X = point(c)
        both = ker6(CS, [X, N0])
        kk = ker6(L0, [vec(c)])
        dims.append((len(ker6(CS, [X])), len(both), len(kk)))
        ok = ok and m6(X, X) == {} and rank6(both + kk) == len(kk)
    ok = ok and dims == [(4, 2, 2)] * 4 + [(4, 0, 0)] * 3
    # each vacuum on L_0 is annihilated by exactly one ray of real spacetime vectors, and it is null;
    # with n_0 it spans the real part of the isotropic system of the vacuum
    rays = []
    for co in VACUA:
        u = add(*[scal(x, b) for x, b in zip(co, L0) if x != 0])
        cols = [comp6(m6(E6[i], u)) for i in range(6)]
        rows = [r for r in ([cols[j][i] for j in range(6)] for i in range(len(BL6))) if any(r)]
        ker = [list(v) for v in GA.field_kernel(rows)]
        ok = ok and len(ker) == 2 and rank(ker + [[0, 0, 0, 0, 1, 1]]) == 2
        sp4 = [v[:4] for v in ker if any(v[:4])]
        ok = ok and rank(sp4) == 1 and qf(sp4[0]) == 0
        rays.append(tuple(x / sp4[0][0] for x in sp4[0]))
    ok = ok and rank([list(r) for r in rays]) == 4
    ok = ok and rays == RAYS
    # the square of the vacuum: grade-three parts of u X rev(u') on the line of k span n_0 ^ (photon line)
    c, m1c, m2c = NULLS[1]
    k = vec(c)
    ell = ker6(L0, [k])
    prods = [m6(a, {b: F(1)}, GA.reverse(bb)) for a in ell for bb in ell for b in BL6]
    g3 = [x for x in ({b: v for b, v in p.items() if len(b) == 3} for p in prods) if x]
    target = [m6(N0, k, vec(m1c)), m6(N0, k, vec(m2c))]
    ok = ok and len(ell) == 2 and rank6(prods) == 4 and rank6(g3) == 2 and rank6(g3 + target) == 2
    GA.check("in Cl(2,4) on the conformal spinors Cl^+(2,4)P: L_0 and L_inf of dimension 4, right I_6 = -I_4 on "
             "L_0 and +I_4 on L_inf; every momentum point X(k) null with incidence line of dimension 4; L_0 meets "
             "L_k in the kernel of k, of dimension 2 at four null momenta and 0 at three non-null ones; each of "
             "six vacua on L_0 is annihilated by one real null ray of spacetime; the grade-three squares of a "
             "vacuum span n_0 ^ (photon line)", ok)
    return ok


def check_massive_shell_as_a_witt_pair_the_bracket_and_the_null_vector_one_generator_up():
    premise("mass.mass-symplectic-area-two-twistor-formula")
    premise("one-relation.two-presentations")
    premise("transport.exhaustiveness-every-zero-divisor-annihilated-idempotent")
    ok = True
    # k = k1 + k2 with null k1, k2: a = k1/m, a* = k2/m is a Witt pair and e = (1 + a + a*)/2
    for c, mm, ray in SPLITS:
        t = F(mm * mm, 2) / mdot(c, ray)
        k, k1 = vec(c), scal(t, vec(ray))
        k2 = sub(k, k1)
        a, ast = scal(F(1, mm), k1), scal(F(1, mm), k2)
        ok = ok and qf(ray) == 0 and m(k2, k2) == {} and GA.eq(acomm(a, ast), ONE)
        ok = ok and GA.eq(scal(HALF, add(ONE, a, ast)), scal(HALF, add(ONE, scal(F(1, mm), k))))
        ok = ok and GA.eq(m(comm(a, ast), comm(a, ast)), ONE)
    # two Weyl spinors: k_i = psi_i e0 rev(psi_i) null, rev(psi_1) psi_2 = z sigma_1 q with z in span{1, I4},
    # antisymmetric, and Q(k_1 + k_2) = 2 k_1 . k_2 = |z|^2
    base = m(S1, QP)
    found = []
    for c1, c2 in SPINORS:
        p1 = add(*[scal(x, b) for x, b in zip(c1, WEYL) if x != 0])
        p2 = add(*[scal(x, b) for x, b in zip(c2, WEYL) if x != 0])
        k1, k2 = m(p1, G0, rev(p1)), m(p2, G0, rev(p2))
        br = m(rev(p1), p2)
        z = [(x, y) for x in range(-6, 7) for y in range(-6, 7) if GA.eq(br, cmul((x, y), base))]
        ok = ok and len(z) == 1 and grades(k1) == [1] and m(k1, k1) == {} and m(k1, p1) == {} and m(k2, p2) == {}
        ok = ok and GA.eq(m(rev(p2), p1), scal(-1, br))
        ok = ok and GA.eq(m(G0, rev(p1), G0, p1), scal(2 * sp(m(G0, rev(p1), G0), p1), QP))
        ks = add(k1, k2)
        found.append((z[0], sp(ks, ks), 2 * GA.dot(k1, k2, S)))
        ok = ok and sp(ks, ks) == z[0][0] ** 2 + z[0][1] ** 2
    ok = ok and found == [((0, -1), 1, 1), ((2, -6), 40, 40), ((-1, 4), 17, 17), ((0, 0), 0, 0), ((6, 0), 36, 36)]
    # one generator up, Cl(1,4) with e4^2 = -1: K = k + m e4 is null exactly on the shell; there
    # v = K/2m, w = (k - m e4)/2m is a hyperbolic pair with vw = (1 + e4 k/m)/2, and the central idempotents
    # (1 +- I_5)/2 turn e4 into -+ I_4
    s14 = (1, -1, -1, -1, -1)
    e4 = gen(4)
    i5 = mul(I4, e4, s14)
    ok = ok and mul(i5, i5, s14) == ONE and all(GA.commutes(i5, gen(i), s14) for i in range(5))
    ok = ok and all(GA.eq(mul(add(ONE, scal(s, i5)), e4, s14), scal(-s, mul(add(ONE, scal(s, i5)), I4, s14)))
                    for s in (1, -1))
    squares = []
    for c, mm in MASSIVE + OFF[:2]:
        k = vec(c)
        K = add(k, scal(mm, e4))
        squares.append(mul(K, K, s14).get((), F(0)))
        if qf(c) == mm * mm:
            v, w = scal(F(1, 2 * mm), K), scal(F(1, 2 * mm), sub(k, scal(mm, e4)))
            u = scal(F(1, mm), mul(e4, k, s14))
            ok = ok and mul(v, v, s14) == {} and mul(w, w, s14) == {}
            ok = ok and GA.eq(add(mul(v, w, s14), mul(w, v, s14)), ONE) and mul(u, u, s14) == ONE
            ok = ok and GA.eq(mul(v, w, s14), scal(HALF, add(ONE, u)))
            # in the ideal of (1 - I_5)/2 the null vector K acts as k + m I_4, and (1 - I_4)(k - m) = (k + m I_4)(1 + I_4)
            ok = ok and GA.eq(mul(sub(ONE, i5), K, s14), mul(sub(ONE, i5), add(k, scal(mm, I4)), s14))
            ok = ok and GA.eq(m(sub(ONE, I4), sub(k, GA.sc(mm))), m(add(k, scal(mm, I4)), add(ONE, I4)))
            ok = ok and m(add(k, scal(mm, I4)), add(k, scal(mm, I4))) == {}
    ok = ok and squares == [0, 0, 0, 0, 7, -15]
    GA.check("a massive momentum is m (a + a*) for a Witt pair of null momenta, with (1 + k/m)/2 = (1 + a + a*)/2; "
             "for five pairs of Weyl spinors Q(k_1 + k_2) = 2 k_1 . k_2 = |z|^2 with z the antisymmetric bracket "
             "(1, 40, 17, 0, 36); K = k + m e_- is null in Cl(1,4) exactly on the shell, with hyperbolic pair "
             "K/2m, (k - m e_-)/2m, and reduces to the square-zero element k + m I_4 in one simple ideal", ok)
    return ok


if __name__ == "__main__":
    check_symbols_of_the_four_stored_free_equations()
    check_shell_is_the_zero_divisor_locus_of_type_n_and_type_p()
    check_two_sided_annihilator_and_the_powers_of_the_spinor_line()
    check_vacuum_on_the_incidence_line_is_the_spinor_line_of_a_null_momentum()
    check_massive_shell_as_a_witt_pair_the_bracket_and_the_null_vector_one_generator_up()
