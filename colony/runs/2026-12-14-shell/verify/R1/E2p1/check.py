"""Witt structures at a null momentum: anticommutators, and no canonical commutator. Exact checks.

Cl(1,3), signature (+,-,-,-), I4 = e0 e1 e2 e3. For a null k: partner k* = e0 k e0 / (4 k0^2), B = k k* - k* k,
m1, m2 unit spacelike orthogonal to k and e0, f_j = k m_j in the photon line P_k, g_j = k* m_j in P_{k*}.
(A|B) = <AB>_0 + <AB>_4 for bivectors.

(i)   k k* + k* k = 1, [k, k*] = B, k k* is the stored projector; {k, k'} = 2 k . k' for two null momenta;
(ii)  A B + B A = 2 (A|B) for all bivectors; f_1, g_1 are a pair with anticommutator 1 and commutator B,
      g_1 f_1 = k* k, f_1 g_1 = k k*; the bivectors are P_k + P_{k*} + span{B, I4 B} with [B, f] = 2f, [B, g] = -2g;
(iii) for the maps w = (f|.) f and w* = (g|.) g of the bivectors neither bracket is a multiple of the identity;
(iv)  the scalar part of a product is symmetric, so a commutator is never a nonzero number;
(v)   in Cl(2,4) the plane gives the pair n_0, n_inf / 2 and, for null k, X(k) with its reciprocal e_+ X(k) e_+;
(vi)  a pair mode summed over N blocks of tower planes has commutator N minus the number operator.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(4)]
I4 = {(0, 1, 2, 3): F(1)}
BL = GA.all_blades(4)
BIV = [b for b in BL if len(b) == 2]
ONE = GA.sc(1)
HALF = F(1, 2)
G0 = E[0]

# null momenta, each with unit spacelike m1, m2 orthogonal to k, to e0 and to each other
NULLS = [((1, 0, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)),
         ((3, 2, 2, 1), (0, F(1, 3), F(-2, 3), F(2, 3)), (0, F(-2, 3), F(1, 3), F(2, 3))),
         ((-5, 3, 0, 4), (0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))),
         ((5, 3, 0, 4), (0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))]
# twice the inner products k_i . k_j of the four momenta: the anticommutators {k_i, k_j}
GRAM2 = [[0, 4, -18, 2], [4, 0, -50, 10], [-18, -50, 0, -100], [2, 10, -100, 0]]
ROT_HALF = (F(4, 5), F(3, 5))        # cosine and sine of half a rotation angle, in the plane e1 e3
BLOCKS = 2                           # blocks of two tower planes in the pair-mode model


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S)
    return out


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


def mdot(a, b):
    return sum(ETA[i] * F(a[i]) * F(b[i]) for i in range(4))


def grades(x):
    return sorted({len(b) for b in x})


def comp(x, blades=BL):
    return [x.get(b, F(0)) for b in blades]


def rank(rows):
    rows = [list(r) for r in rows if any(v != 0 for v in r)]
    return GA.mat_rank(rows) if rows else 0


def rev(x):
    return GA.reverse(x)


def comm(a, b):
    return sub(m(a, b), m(b, a))


def acomm(a, b):
    return add(m(a, b), m(b, a))


def cpair(x, y):
    """(x|y) = <xy>_0 + <xy>_4 as the pair (scalar part, coefficient of I4)."""
    z = m(x, y)
    return z.get((), F(0)), z.get((0, 1, 2, 3), F(0))


def cmul(z, x):
    return add(scal(z[0], x), scal(z[1], m(I4, x)))


def partner(c):
    return scal(F(1) / (4 * F(c[0]) ** 2), m(G0, vec(c), G0))


def bmat(fn):
    """matrix on the six blades of a real-linear map of the bivectors."""
    cols = [comp(fn({b: F(1)}), BIV) for b in BIV]
    return [[cols[j][i] for j in range(6)] for i in range(6)]


def mmul(A, B):
    return [[sum(A[i][l] * B[l][j] for l in range(6)) for j in range(6)] for i in range(6)]


def madd(A, B, c=1):
    return [[A[i][j] + c * B[i][j] for j in range(6)] for i in range(6)]


def mapply(M, x):
    c = comp(x, BIV)
    return {b: v for b, v in zip(BIV, [sum(M[i][j] * c[j] for j in range(6)) for i in range(6)]) if v != 0}


def is_scalar(M):
    return all(M[i][j] == (M[0][0] if i == j else 0) for i in range(6) for j in range(6))


# Cl(2,4): e0 (+), e1 e2 e3 (-), e4 = e_plus (+), e5 = e_minus (-)
S6 = (1, -1, -1, -1, 1, -1)
E6 = [gen(i) for i in range(6)]
N0 = scal(HALF, add(E6[4], E6[5]))
NINF = sub(E6[4], E6[5])


def m6(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S6)
    return out


def scalar_part_symmetric(squares):
    """(number of ordered pairs of blades whose product has a scalar part, whether <ab>_0 = <ba>_0 on all pairs)."""
    blades = GA.all_blades(len(squares))
    count, ok = 0, True
    for a in blades:
        for b in blades:
            s1 = mul({a: F(1)}, {b: F(1)}, squares).get((), F(0))
            s2 = mul({b: F(1)}, {a: F(1)}, squares).get((), F(0))
            ok = ok and s1 == s2
            count += s1 != 0
    return count, ok


# the pair-mode model: 2 BLOCKS tower planes in Cl(2 BLOCKS, 2 BLOCKS); plane j is spanned by generators j (square
# +1) and 2 BLOCKS + j (square -1); a_j = (e_j + f_j)/2 annihilates, a_j^* = (e_j - f_j)/2 creates
NM = 2 * BLOCKS
SM = GA.sig(NM, NM)


def mm(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, SM)
    return out


def lower(j):
    return scal(HALF, add(gen(j), gen(NM + j)))


def raise_(j):
    return scal(HALF, sub(gen(j), gen(NM + j)))


def check_witt_pair_is_the_projector_pair_and_the_even_algebra_is_one_fermion_mode():
    premise("singularity.pseudo-inverse-identities-hyperbolic-atom")
    premise("field-theory.second-quantisation")
    premise("field-theory.fock-space-maxwell-modes")
    premise("one-relation.two-presentations")
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    ok = all(mdot(c, c) == 0 for c, _, _ in NULLS)
    # (i) the Witt pair and the stored projector; distinct null momenta do not anticommute
    gram = [[acomm(vec(a), vec(b)).get((), F(0)) for b, _, _ in NULLS] for a, _, _ in NULLS]
    ok = ok and gram == GRAM2
    ok = ok and all(GA.eq(acomm(vec(a), vec(b)), GA.sc(2 * mdot(a, b))) for a, _, _ in NULLS for b, _, _ in NULLS)
    # (ii) the anticommutator of two bivectors is twice the stored pairing
    for a in BIV:
        for b in BIV:
            A, Bb = {a: F(1)}, {b: F(1)}
            ok = ok and GA.eq(acomm(A, Bb), cmul(tuple(2 * x for x in cpair(A, Bb)), ONE))
    sig = []
    for c, m1c, m2c in NULLS:
        k, ks, m1, m2 = vec(c), partner(c), vec(m1c), vec(m2c)
        B = comm(k, ks)
        ok = ok and GA.eq(acomm(k, ks), ONE) and grades(B) == [2] and GA.eq(m(B, B), ONE)
        ok = ok and GA.eq(m(k, ks), scal(F(1) / (2 * F(c[0])), m(k, G0)))
        f1, f2, g1, g2 = m(k, m1), m(k, m2), m(ks, m1), m(ks, m2)
        ok = ok and all(grades(x) == [2] for x in (f1, f2, g1, g2))
        ok = ok and all(m(x, y) == {} for x in (f1, f2) for y in (f1, f2))
        ok = ok and all(m(x, y) == {} for x in (g1, g2) for y in (g1, g2))
        ok = ok and GA.eq(acomm(f1, g1), ONE) and GA.eq(comm(f1, g1), B)
        ok = ok and GA.eq(m(g1, f1), m(ks, k)) and GA.eq(m(f1, g1), m(k, ks))
        ok = ok and cpair(f1, g1) == (HALF, 0) and cpair(f1, f1) == (0, 0) and cpair(g1, g1) == (0, 0)
        s = [x for x in (1, -1) if GA.eq(f2, scal(x, m(I4, f1)))]
        sig.append(s)
        ok = ok and len(s) == 1 and GA.eq(acomm(f2, g1), scal(s[0], I4))
        # the root decomposition of the bivectors
        ok = ok and rank([comp(x) for x in (f1, f2, g1, g2, B, m(I4, B))]) == 6
        ok = ok and all(GA.eq(comm(B, x), scal(2, x)) for x in (f1, f2))
        ok = ok and all(GA.eq(comm(B, x), scal(-2, x)) for x in (g1, g2))
    ok = ok and sig == [[-1], [1], [-1], [1]]
    GA.check("at four null momenta: k k* + k* k = 1, [k, k*] = B with B^2 = 1, k k* the stored projector; the "
             "anticommutators of the four momenta are twice their inner products (4, -18, 2, -50, 10, -100); "
             "A B + B A = 2 (A|B) on all 36 pairs of blades; f = k m1 and g = k* m1 have f^2 = g^2 = 0, "
             "f g + g f = 1, [f, g] = B, g f = k* k; the bivectors are P_k + P_k* + span{B, I4 B} with weights 2, -2, 0", ok)
    return ok


def check_helicity_two_maps_have_no_scalar_bracket():
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    ok = True
    traces = []
    for c, m1c, _ in NULLS:
        k, ks, m1 = vec(c), partner(c), vec(m1c)
        f, g = m(k, m1), m(ks, m1)
        B = comm(k, ks)
        W = bmat(lambda X, f=f: cmul(cpair(f, X), f))
        Ws = bmat(lambda X, g=g: cmul(cpair(g, X), g))
        AC, CM = madd(mmul(W, Ws), mmul(Ws, W)), madd(mmul(W, Ws), mmul(Ws, W), -1)
        traces.append((sum(AC[i][i] for i in range(6)), sum(CM[i][i] for i in range(6)), rank(AC), rank(CM)))
        ok = ok and not is_scalar(AC) and not is_scalar(CM)
        ok = ok and mmul(W, W) == [[0] * 6 for _ in range(6)]
        # {w, w*} = 1/4 on span{f, g} and 0 on span{B, I4 B}; [w, w*] = +1/4 on f, -1/4 on g
        for x, a, cc in ((f, F(1, 4), F(-1, 4)), (g, F(1, 4), F(-1, 4)), (B, 0, 0), (m(I4, B), 0, 0)):
            ok = ok and GA.eq(mapply(AC, x), scal(a, x)) and GA.eq(mapply(CM, x), scal(cc, x))
    ok = ok and traces == [(1, 0, 4, 4)] * 4
    GA.check("for w = (f|.) f and w* = (g|.) g on the bivectors: w w = 0; w w* + w* w is 1/4 on span{f, g} and 0 on "
             "span{B, I4 B}; [w, w*] is 1/4 on f and -1/4 on g; traces 1 and 0, ranks 4: neither is a number", ok)
    return ok


def check_scalar_part_of_a_product_is_symmetric_in_every_algebra_used():
    premise("field-theory.no-canonical-commutation-relations-tower")
    c13, ok13 = scalar_part_symmetric(S)
    c14, ok14 = scalar_part_symmetric((1, -1, -1, -1, -1))
    c24, ok24 = scalar_part_symmetric(S6)
    ok = ok13 and ok14 and ok24 and (c13, c14, c24) == (16, 32, 64)
    # so a commutator has no scalar part: sample of two elements with a nonzero product scalar
    A = add(E6[0], scal(2, m6(E6[1], E6[4])), scal(-3, m6(E6[2], E6[3], E6[5])))
    Bb = add(scal(5, E6[0]), m6(E6[1], E6[4]), m6(E6[2], E6[3], E6[5]), E6[5])
    ok = ok and m6(A, Bb).get((), F(0)) == 4 and sub(m6(A, Bb), m6(Bb, A)).get((), F(0)) == 0
    GA.check("the scalar part of a product of blades is symmetric in Cl(1,3), Cl(1,4), Cl(2,4) (16, 32, 64 pairs "
             "with a scalar part, all diagonal), so no commutator in them is a nonzero number", ok)
    return ok


def check_completion_supplies_anticommuting_pairs_only():
    premise("transport.totality")
    ca, sa = ROT_HALF
    R = add(GA.sc(ca), scal(sa, m6(E6[1], E6[3])))
    ok = m6(N0, N0) == {} and m6(NINF, NINF) == {}
    ok = ok and GA.eq(add(m6(N0, scal(HALF, NINF)), m6(scal(HALF, NINF), N0)), ONE)
    ok = ok and GA.eq(m6(R, GA.reverse(R)), ONE)
    pts = []
    for c, _, _ in NULLS:
        k = vec(c)
        X = add(N0, k)
        Y = m6(E6[4], X, E6[4])
        ok = ok and m6(X, X) == {} and m6(Y, Y) == {} and GA.eq(Y, sub(scal(HALF, NINF), k))
        ok = ok and GA.eq(add(m6(X, Y), m6(Y, X)), ONE)
        # the pair is carried along by a rotor of spacetime
        kr = m6(R, k, GA.reverse(R))
        ok = ok and not GA.eq(kr, k) and GA.eq(m6(R, X, GA.reverse(R)), add(N0, kr))
        ok = ok and GA.eq(m6(R, Y, GA.reverse(R)), m6(E6[4], add(N0, kr), E6[4]))
        pts.append(X)
    gram = [[add(m6(a, b), m6(b, a)).get((), F(0)) for b in pts] for a in pts]
    ok = ok and gram == GRAM2
    GA.check("in Cl(2,4): n_0 and n_inf/2 anticommute to 1; for four null momenta X(k) = n_0 + k and its reciprocal "
             "e_+ X(k) e_+ = n_inf/2 - k are null, anticommute to 1 and are carried along by a rotor; the points of "
             "two null momenta anticommute to twice their inner product, as the momenta do", ok)
    return ok


def check_pair_mode_over_blocks_of_tower_planes_is_a_quasi_spin():
    premise("synthesis.fluctuation-forms-of-the-tower-and-density-wave-bosons-of-the-null-vacuum")
    premise("synthesis.helicity-one-pair-modes-on-a-null-generator-are-quasi-spins")
    one = GA.sc(1)
    low, up = [lower(j) for j in range(NM)], [raise_(j) for j in range(NM)]
    ok = all(mm(x, x) == {} for x in low + up)
    ok = ok and all(GA.eq(add(mm(low[i], up[j]), mm(up[j], low[i])), GA.sc(1 if i == j else 0))
                    for i in range(NM) for j in range(NM))
    ok = ok and all(add(mm(low[i], low[j]), mm(low[j], low[i])) == {} for i in range(NM) for j in range(NM))
    num = [mm(up[j], low[j]) for j in range(NM)]
    # one block: c = a_0 a_1 has [c, c^*] = 1 - n_0 - n_1
    c0, c0s = mm(low[0], low[1]), mm(up[1], up[0])
    ok = ok and GA.eq(sub(mm(c0, c0s), mm(c0s, c0)), sub(one, add(num[0], num[1])))
    # the pair mode over the blocks: A = sum_j a_{2j} a_{2j+1}; [A, A^*] = BLOCKS - N
    A = add(*[mm(low[2 * j], low[2 * j + 1]) for j in range(BLOCKS)])
    As = add(*[mm(up[2 * j + 1], up[2 * j]) for j in range(BLOCKS)])
    comm_ = sub(mm(A, As), mm(As, A))
    ok = ok and GA.eq(comm_, sub(GA.sc(BLOCKS), add(*num)))
    # on the vacuum projector: values BLOCKS - 2p on p quanta, and no more than BLOCKS quanta
    vac = one
    for j in range(NM):
        vac = mm(vac, low[j], up[j])
    ok = ok and GA.eq(mm(vac, vac), vac) and all(mm(x, vac) == {} for x in low)
    vals, state = [], vac
    for p in range(BLOCKS + 1):
        img = mm(comm_, state)
        v = [x for x in range(-NM, NM + 1) if GA.eq(img, scal(x, state))]
        vals.append(v)
        state = mm(As, state)
    ok = ok and state == {} and vals == [[2], [0], [-2]]
    GA.check("four tower planes in Cl(4,4) satisfy the anticommutation relations; one block has [c, c*] = 1 - n_0 - "
             "n_1; the pair mode over two blocks has [A, A*] = 2 - N, with values 2, 0, -2 on 0, 1, 2 quanta and no "
             "third quantum: a quasi-spin, not a number", ok)
    return ok


if __name__ == "__main__":
    check_witt_pair_is_the_projector_pair_and_the_even_algebra_is_one_fermion_mode()
    check_helicity_two_maps_have_no_scalar_bracket()
    check_scalar_part_of_a_product_is_symmetric_in_every_algebra_used()
    check_completion_supplies_anticommuting_pairs_only()
    check_pair_mode_over_blocks_of_tower_planes_is_a_quasi_spin()
