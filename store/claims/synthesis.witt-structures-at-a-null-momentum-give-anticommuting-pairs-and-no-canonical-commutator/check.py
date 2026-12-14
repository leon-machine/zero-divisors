"""The photon line as the annihilators of one anticommuting pair of the even algebra. Exact checks.

Cl(1,3), signature (+,-,-,-), I4 = e0 e1 e2 e3. For a null k: partner k* = e0 k e0 / (4 k0^2), B = k k* - k* k,
m1, m2 unit spacelike orthogonal to k and e0, f_j = k m_j in the photon line P_k, g_j = k* m_j in P_{k*}.
(A|B) = <AB>_0 + <AB>_4 for bivectors.

(ii)  A B + B A = 2 (A|B) for all bivectors; f_1, g_1 are a pair with anticommutator 1 and commutator B,
      g_1 f_1 = k* k, f_1 g_1 = k k* (the stored projector); the bivectors are P_k + P_{k*} + span{B, I4 B} with
      [B, f] = 2f, [B, g] = -2g;
(iii) for the maps w = (f|.) f and w* = (g|.) g of the bivectors neither bracket is a multiple of the identity;
(iv)  scope of the cited statement: on even elements a commutator has no scalar and no pseudoscalar part, while
      [e0, e1 e2 e3] = 2 I4 for odd elements;
(v)   normalisation of the cited reciprocal: with n_0 . n_inf = 1, e_+ (n_0 + k) e_+ = n_inf/2 - k, the ideal point
      [k + n_inf/2] of the normalisation n_0 . n_inf = -1.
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
PSEUDO = (0, 1, 2, 3)                # the blade of I4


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


def check_even_algebra_is_one_pair_with_the_photon_line_as_its_annihilators():
    premise("singularity.pseudo-inverse-identities-hyperbolic-atom")
    premise("field-theory.second-quantisation")
    premise("field-theory.fock-space-maxwell-modes")
    premise("one-relation.two-presentations")
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    ok = all(mdot(c, c) == 0 for c, _, _ in NULLS)
    # the anticommutator of two bivectors is twice the stored pairing
    pairs = 0
    for a in BIV:
        for b in BIV:
            A, Bb = {a: F(1)}, {b: F(1)}
            ok = ok and GA.eq(acomm(A, Bb), cmul(tuple(2 * x for x in cpair(A, Bb)), ONE))
            pairs += acomm(A, Bb) != {}
    ok = ok and pairs == 12
    sig = []
    for c, m1c, m2c in NULLS:
        k, ks, m1, m2 = vec(c), partner(c), vec(m1c), vec(m2c)
        B = comm(k, ks)
        ok = ok and GA.eq(acomm(k, ks), ONE) and grades(B) == [2] and GA.eq(m(B, B), ONE)
        ok = ok and GA.eq(m(k, ks), scal(F(1) / (2 * F(c[0])), m(k, G0)))
        f1, f2, g1, g2 = m(k, m1), m(k, m2), m(ks, m1), m(ks, m2)
        ok = ok and all(grades(x) == [2] for x in (f1, f2, g1, g2))
        ok = ok and all(m(k, x) == {} for x in (f1, f2)) and all(m(ks, x) == {} for x in (g1, g2))
        ok = ok and all(m(x, y) == {} for x in (f1, f2) for y in (f1, f2))
        ok = ok and all(m(x, y) == {} for x in (g1, g2) for y in (g1, g2))
        ok = ok and GA.eq(acomm(f1, g1), ONE) and GA.eq(comm(f1, g1), B)
        ok = ok and GA.eq(m(g1, f1), m(ks, k)) and GA.eq(m(f1, g1), m(k, ks))
        ok = ok and cpair(f1, g1) == (HALF, 0) and cpair(f1, f1) == (0, 0) and cpair(g1, g1) == (0, 0)
        s = [x for x in (1, -1) if GA.eq(f2, scal(x, m(I4, f1)))]
        sig.append(s)
        ok = ok and len(s) == 1 and GA.eq(acomm(f2, g1), scal(s[0], I4))
        # the decomposition of the bivectors under [B, .]
        ok = ok and rank([comp(x) for x in (f1, f2, g1, g2, B, m(I4, B))]) == 6
        ok = ok and all(GA.eq(comm(B, x), scal(2, x)) for x in (f1, f2))
        ok = ok and all(GA.eq(comm(B, x), scal(-2, x)) for x in (g1, g2))
        # 1, f1, g1, B span the even algebra over span{1, I4}
        ok = ok and rank([comp(y) for x in (ONE, f1, g1, B) for y in (x, m(I4, x))]) == 8
    ok = ok and sig == [[-1], [1], [-1], [1]]
    GA.check("A B + B A = 2 (A|B) on all 36 pairs of blades (12 of them nonzero); at four null momenta f = k m1 and "
             "g = k* m1 are bivectors with k f = 0, f^2 = g^2 = 0, f g + g f = 1, [f, g] = B with B^2 = 1, g f = k* k, "
             "f g = k k* the stored projector, k m2 = sigma I4 k m1; the bivectors are P_k + P_k* + span{B, I4 B} "
             "with weights 2, -2, 0, and 1, f, g, B span the even algebra over span{1, I4}", ok)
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
        for x, a, cc in ((f, F(1, 4), F(1, 4)), (g, F(1, 4), F(-1, 4)), (B, 0, 0), (m(I4, B), 0, 0)):
            ok = ok and GA.eq(mapply(AC, x), scal(a, x)) and GA.eq(mapply(CM, x), scal(cc, x))
    ok = ok and traces == [(1, 0, 4, 4)] * 4
    GA.check("for w = (f|.) f and w* = (g|.) g on the bivectors: w w = 0; w w* + w* w is 1/4 on span{f, g} and 0 on "
             "span{B, I4 B}; [w, w*] is 1/4 on f and -1/4 on g; traces 1 and 0, ranks 4: neither is a number", ok)
    return ok


def check_scope_of_the_statement_that_no_commutator_is_a_number():
    premise("field-theory.no-canonical-commutation-relations-tower")
    even = [b for b in BL if len(b) % 2 == 0]
    scalar_pairs = pseudo_pairs = 0
    ok = True
    for a in even:
        for b in even:
            p, q = m({a: F(1)}, {b: F(1)}), m({b: F(1)}, {a: F(1)})
            scalar_pairs += p.get((), F(0)) != 0
            pseudo_pairs += p.get(PSEUDO, F(0)) != 0
            d = sub(p, q)
            ok = ok and () not in d and PSEUDO not in d
    ok = ok and (len(even), scalar_pairs, pseudo_pairs) == (8, 8, 8)
    # for odd elements the commutator can be a nonzero multiple of I4
    tri = m(E[1], E[2], E[3])
    ok = ok and GA.eq(comm(E[0], tri), scal(2, I4)) and GA.eq(m(E[0], tri), I4)
    GA.check("on the 64 pairs of even blades of Cl(1,3) the commutator has no scalar and no pseudoscalar part (8 "
             "pairs have a product with a scalar part, 8 with a pseudoscalar part); [e0, e1 e2 e3] = 2 I4", ok)
    return ok


def check_normalisation_of_the_reciprocal_of_a_null_momentum():
    premise("transport.totality")
    ninf_first_paper = scal(-1, NINF)
    ok = m6(N0, N0) == {} and m6(NINF, NINF) == {}
    ok = ok and GA.dot(N0, NINF, S6) == 1 and GA.dot(N0, ninf_first_paper, S6) == -1
    values = []
    for c, _, _ in NULLS:
        k = vec(c)
        X = add(N0, k)
        Y = m6(E6[4], X, E6[4])
        ok = ok and m6(X, X) == {} and m6(Y, Y) == {} and GA.eq(Y, sub(scal(HALF, NINF), k))
        ok = ok and GA.eq(Y, scal(-1, add(k, scal(HALF, ninf_first_paper))))
        values.append(add(m6(X, Y), m6(Y, X)).get((), F(0)))
    ok = ok and values == [1, 1, 1, 1]
    GA.check("with n_0 . n_inf = 1: e_+ (n_0 + k) e_+ = n_inf/2 - k at four null momenta, null, with anticommutator 1 "
             "against n_0 + k; it is minus k + n'_inf/2 for n'_inf = -n_inf, the normalisation n_0 . n'_inf = -1", ok)
    return ok


if __name__ == "__main__":
    check_even_algebra_is_one_pair_with_the_photon_line_as_its_annihilators()
    check_helicity_two_maps_have_no_scalar_bracket()
    check_scope_of_the_statement_that_no_commutator_is_a_number()
    check_normalisation_of_the_reciprocal_of_a_null_momentum()
