"""synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs: exact checks.

Mode algebras Cl_Q(l + m, l + m) on blades; A is the subalgebra of the first l modes, the other m modes are
the partner modes. The dagger sends a blade to its inverse; tau is the scalar part; v_j P0 = 0 for the vacuum
projector P0, w_j = v_j^dagger, n_j = w_j v_j.

(i)   every sampled atom of a mode algebra is y P0 y^dagger / n with y = (atom)(blade).
(ii)  the restriction to A of the state sharp on the atom of y P0 is the mixture of the atoms of the
      components a_T of y P0 along the partner occupations, with weights their squared norms.
(iii) one mode: with one partner the weight t needs t/(1 - t) a square; 1/3 needs two partners and 7/8
      three; the even subalgebra of Cl(3,0) gives the orthogonal complement in four coordinates.
(iv)  the field Q(sqrt 2): the weight sqrt 2 - 1 has negative norm, so it is no ratio of sums of squares.
(v)   a state of one mode has a sharp extension and an extension sharp on no atom.
"""
from fractions import Fraction as F
from itertools import combinations, product as iproduct

import GA
from tp_premise import premise

ONE = GA.sc(F(1))
HALF = F(1, 2)
BORN = "synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional"
CAR = "tower.ladder-pairs-satisfy-car-vectors"
MIX = "synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp"
SQUARES = "synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three"
SEED = [1, 2, 0, -1, 3, 0, 1, 1, -2, 1, 0, 2, 1, -1, 0, 3, 2, 0, 1, 0, 0, 1, 0, -1, 1, 1, 3, 0, 0, -2, 1]


def dsign(b, sq):
    g = len(b)
    s = (-1) ** (g * (g - 1) // 2)
    for i in b:
        s *= sq[i]
    return s


def dagger(x, sq):
    return {b: c * dsign(b, sq) for b, c in x.items()}


def prod(sq, *xs):
    r = ONE
    for x in xs:
        r = GA.mul(r, x, sq)
    return r


def lin(*terms):
    r = {}
    for c, x in terms:
        r = GA.add(r, GA.scal(F(c), x))
    return r


def tau(x):
    return x.get((), F(0))


def blade(b):
    return {tuple(b): F(1)}


def vec(x, blades):
    return [x.get(b, F(0)) for b in blades]


def corner(sq, P):
    blades = GA.all_blades(len(sq))
    full, sym = [], []
    for b in blades:
        y = prod(sq, P, blade(b), P)
        full.append(vec(y, blades))
        sym.append(vec(GA.add(y, dagger(y, sq)), blades))
    return GA.rank_of_vectors(full), GA.rank_of_vectors(sym)


def is_projector(sq, P):
    return P != {} and dagger(P, sq) == P and prod(sq, P, P) == P


def is_atom(sq, P):
    return is_projector(sq, P) and corner(sq, P)[1] == 1


def modes(m):
    sq = tuple(s for _ in range(m) for s in (1, -1))
    e = [GA.gen(2 * k) for k in range(m)]
    f = [GA.gen(2 * k + 1) for k in range(m)]
    v = [lin((HALF, e[k]), (HALF, f[k])) for k in range(m)]
    w = [lin((HALF, e[k]), (-HALF, f[k])) for k in range(m)]
    p = [prod(sq, f[k], e[k]) for k in range(m)]
    n = [prod(sq, w[k], v[k]) for k in range(m)]
    P0 = ONE
    for k in range(m):
        P0 = prod(sq, P0, lin((HALF, ONE), (HALF, p[k])))
    return sq, e, f, v, w, p, n, P0


def orbit_atom(sq, P, y):
    lam = tau(prod(sq, P, dagger(y, sq), y)) / tau(P)
    return GA.scal(F(1) / lam, prod(sq, y, P, dagger(y, sq)))


def density(A):
    return GA.scal(F(1) / tau(A), A)


def element(sq, shift, even_only=False):
    x = {}
    for i, b in enumerate(GA.all_blades(len(sq))):
        c = SEED[(i * 7 + shift) % len(SEED)]
        if c != 0 and not (even_only and len(b) % 2):
            x[b] = F(c)
    return x


def subsets(idx):
    return [list(c) for r in range(len(idx) + 1) for c in combinations(idx, r)]


def wprod(sq, w, S):
    return prod(sq, *[w[j] for j in S]) if S else ONE


def restricted_density(x, l):
    """Density on A (first l modes) of the restriction of tau(x .): the blades of x inside A."""
    return {b: c for b, c in x.items() if all(i < 2 * l for i in b)}


def components(sq, w, P0, y, l, m):
    """a_T in A P0^A with y P0 = sum_T a_T w_T P0^partner; returned as elements a_T w_T P0 of B and norms."""
    out = []
    for T in subsets(list(range(l, l + m))):
        aT, norm = {}, F(0)
        for S in subsets(list(range(l))):
            basis = prod(sq, wprod(sq, w, S), wprod(sq, w, T), P0)
            c = tau(prod(sq, dagger(basis, sq), y, P0)) / tau(P0)
            aT = GA.add(aT, GA.scal(c, prod(sq, wprod(sq, w, S))))
            norm += c * c
        out.append((T, aT, norm))
    return out


def is_rational_square(x):
    x = F(x)
    a, b = x.numerator, x.denominator
    ra = next((r for r in range(a + 1) if r * r >= a), 0)
    rb = next((r for r in range(b + 1) if r * r >= b), 0)
    return a >= 0 and ra * ra == a and rb * rb == b


def check_atoms_of_a_mode_algebra_are_in_the_orbit_of_the_vacuum():
    premise(BORN)
    premise(CAR)
    ok = True
    for m in (1, 2):
        sq, e, f, v, w, p, n, P0 = modes(m)
        ok = ok and corner(sq, P0) == (1, 1) and all(prod(sq, v[j], P0) == {} for j in range(m))
        blades = GA.all_blades(2 * m)
        samples = [orbit_atom(sq, P0, element(sq, 3 + m)), orbit_atom(sq, P0, element(sq, 8))]
        P = ONE
        for j in range(m):
            P = prod(sq, P, lin((HALF, ONE), (HALF * (-1) ** j, e[j] if j == 0 else prod(sq, e[0], f[0], e[j]))))
        samples.append(P)
        for A in samples:
            ok = ok and is_atom(sq, A) and corner(sq, A) == (1, 1) and tau(A) == tau(P0)
            g = next(b for b in blades if prod(sq, A, blade(b), P0) != {})
            ok = ok and orbit_atom(sq, P0, prod(sq, A, blade(g))) == A
        # the blade atoms of the parities are conjugates of the vacuum by blades and sum to 1
        total = {}
        for S in subsets(list(range(m))):
            g = prod(sq, *[e[j] for j in S]) if S else ONE
            total = GA.add(total, prod(sq, g, P0, dagger(g, sq)))
        ok = ok and total == ONE
    GA.check("one and two modes: the vacuum projector has corner k P0; sampled atoms (orbit atoms and a product "
             "of two commuting blade idempotents not built from the parities) have corner of dimension one and "
             "equal (A g) P0 (A g)^dagger / n for a blade g; the conjugates of P0 by products of the e_j sum to 1",
             ok)
    return ok


def check_restriction_of_a_sharp_state_is_the_mixture_of_its_partner_components():
    premise(BORN)
    premise(CAR)
    ok = True
    counts = []
    for l, m, shift, even in [(1, 1, 2, False), (1, 2, 5, False), (2, 1, 9, False), (1, 2, 4, True)]:
        sq, e, f, v, w, p, n, P0 = modes(l + m)
        y = element(sq, shift, even)
        A = orbit_atom(sq, P0, y)
        comps = components(sq, w, P0, y, l, m)
        # y P0 is the sum of its components
        ok = ok and GA.add(*[prod(sq, aT, wprod(sq, w, T), P0) for T, aT, nm in comps]) == prod(sq, y, P0)
        total = sum(nm for T, aT, nm in comps)
        sqA, eA, fA, vA, wA, pA, nA, P0A = modes(l)
        mix = {}
        for T, aT, nm in comps:
            if nm != 0:
                mix = GA.add(mix, GA.scal(nm / total, density(orbit_atom(sqA, P0A, aT))))
        ok = ok and restricted_density(density(A), l) == mix and tau(mix) == 1
        counts.append(sum(1 for T, aT, nm in comps if nm != 0))
        # values of all blades of A agree
        for b in GA.all_blades(2 * l):
            ok = ok and tau(prod(sq, density(A), blade(b))) == tau(prod(sqA, mix, blade(b)))
    ok = ok and counts == [2, 4, 2, 4]
    GA.check("l + m = 1 + 1, 1 + 2, 2 + 1 and an even element at 1 + 2: the restriction to the first l modes of "
             "the state sharp on the atom of y P0 equals, on every blade, the mixture of the atoms of the 2^m "
             "components a_T with weights their squared norms over the total", ok)
    return ok


def check_one_mode_with_one_partner_the_weight_ratio_is_a_square():
    premise(BORN)
    premise(CAR)
    sq, e, f, v, w, p, n, P0 = modes(2)
    ok = True
    got = []
    for q in (F(1, 2), F(2, 3), F(3)):
        y = lin((1, ONE), (q, prod(sq, w[0], w[1])))
        A = orbit_atom(sq, P0, y)
        t = tau(prod(sq, A, n[0])) / tau(A)
        got.append(t)
        ok = ok and t == q * q / (1 + q * q) and t / (1 - t) == q * q
        ok = ok and tau(prod(sq, A, n[1])) / tau(A) == t                     # the partner has the same weight
        ok = ok and restricted_density(density(A), 1) == lin((2 * t, n[0]), (2 * (1 - t), GA.sub(ONE, n[0])))
        ok = ok and all(c == 0 for b, c in A.items() if len(b) % 2)          # the atom is even
    ok = ok and got == [F(1, 5), F(4, 13), F(9, 10)]
    # a general state of one mode, density 1 + alpha e0 + beta p0 with 1 - alpha^2 - beta^2 = d^2:
    # the atom of ((1 + beta) + alpha w0 + d w0 w1) P0 restricts to it
    for alpha, beta, d in [(F(3, 5), F(0), F(4, 5)), (F(2, 7), F(3, 7), F(6, 7)), (F(0), F(-3, 5), F(4, 5))]:
        ok = ok and 1 - alpha * alpha - beta * beta == d * d
        y = lin((1 + beta, ONE), (alpha, w[0]), (d, prod(sq, w[0], w[1])))
        A = orbit_atom(sq, P0, y)
        ok = ok and restricted_density(density(A), 1) == lin((1, ONE), (alpha, e[0]), (beta, p[0]))
    ok = ok and not is_rational_square(1 - HALF * HALF)          # density 1 + e0/2: 3/4 is not a square
    # two coordinates: the vectors orthogonal to (a, b) are the multiples of (-b, a), of the same square
    for a, b in [(1, 2), (3, -1), (2, 5)]:
        sols = [(c, d) for c in range(-6, 7) for d in range(-6, 7) if a * c + b * d == 0]
        ok = ok and all(c * a == -d * b for c, d in sols) and len(sols) >= 3
        ok = ok and all(is_rational_square(F(c * c + d * d, a * a + b * b)) for c, d in sols)
    ok = ok and not is_rational_square(F(1, 2)) and not is_rational_square(F(7)) and is_rational_square(F(4, 9))
    # exhaustive small search: no pair of orthogonal rows with squares in the ratio 1 : 2 or 1 : 7
    rng = range(-4, 5)
    for num in (2, 7):
        hits = [1 for a in rng for b in rng for c in rng for d in rng
                if (a, b) != (0, 0) and a * c + b * d == 0 and c * c + d * d == num * (a * a + b * b)]
        ok = ok and hits == []
    GA.check("two modes: the atom of (1 + q w0 w1) P0 is even and restricts to mode 0 as the occupation state of "
             "weight q^2/(1 + q^2) (1/5, 4/13, 9/10 for q = 1/2, 2/3, 3), the same on the partner; in two "
             "coordinates orthogonal vectors have squares in a square ratio; 1/2, 3/4 and 7 are not squares; "
             "densities 1 + alpha e0 + beta p0 with 1 - alpha^2 - beta^2 a square are restrictions of the atom "
             "of ((1 + beta) + alpha w0 + d w0 w1) P0", ok)
    return ok


def check_weight_one_third_needs_two_partners_and_seven_eighths_three():
    premise(BORN)
    premise(CAR)
    premise(SQUARES)
    ok = True
    # 1/3: ratio 1/2 = (1/2)^2 + (1/2)^2, two partners
    sq, e, f, v, w, p, n, P0 = modes(3)
    y = lin((1, ONE), (HALF, prod(sq, w[0], w[1])), (HALF, prod(sq, w[0], w[2])))
    A = orbit_atom(sq, P0, y)
    ok = ok and tau(prod(sq, A, n[0])) / tau(A) == F(1, 3)
    ok = ok and restricted_density(density(A), 1) == lin((F(2, 3), n[0]), (F(4, 3), GA.sub(ONE, n[0])))
    # 7/8: ratio 7 = 4 + 1 + 1 + 1, three partners
    sq4, e4, f4, v4, w4, p4, n4, P04 = modes(4)
    y4 = lin((1, ONE), (2, prod(sq4, w4[0], w4[1])), (1, prod(sq4, w4[0], w4[2])), (1, prod(sq4, w4[0], w4[3])),
             (1, prod(sq4, w4[0], w4[1], w4[2], w4[3])))
    yP = prod(sq4, y4, P04)
    norm = tau(prod(sq4, dagger(yP, sq4), yP))
    ok = ok and tau(prod(sq4, dagger(yP, sq4), n4[0], yP)) / norm == F(7, 8)
    for x in (e4[0], f4[0]):
        ok = ok and tau(prod(sq4, dagger(yP, sq4), x, yP)) == 0
    # four coordinates as the even subalgebra of Cl(3,0): the complement of x is x times the bivectors
    sq3 = GA.sig(3, 0)
    B = [prod(sq3, GA.gen(2), GA.gen(1)), prod(sq3, GA.gen(0), GA.gen(2)), prod(sq3, GA.gen(1), GA.gen(0))]

    def coords(x):
        return [x.get((), F(0))] + [-tau(prod(sq3, x, Bi)) for Bi in B]

    def dot(x, z):
        return sum(a * b for a, b in zip(coords(x), coords(z)))

    for c in [(1, 2, 0, -1), (3, 1, 1, 2), (0, 2, -1, 1)]:
        x = lin((c[0], ONE), (c[1], B[0]), (c[2], B[1]), (c[3], B[2]))
        nx = dot(x, x)
        ok = ok and prod(sq3, x, GA.reverse(x)) == GA.sc(nx)
        for qc in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (2, -1, 3)]:
            qv = lin((qc[0], B[0]), (qc[1], B[1]), (qc[2], B[2]))
            z = prod(sq3, x, qv)
            ok = ok and dot(x, z) == 0 and dot(z, z) == nx * sum(a * a for a in qc)
        ok = ok and GA.rank_of_vectors([coords(x)] + [coords(prod(sq3, x, Bi)) for Bi in B]) == 4
    # 7 d^2 is not a sum of three squares (the stored theorem; a bounded sample here), 1/2 is, with two terms
    rng = range(0, 12)
    ok = ok and [1 for a in rng for b in rng for c in rng for d in range(1, 5)
                 if a * a + b * b + c * c == 7 * d * d] == []
    ok = ok and F(1, 4) + F(1, 4) == F(1, 2) and 4 + 1 + 1 + 1 == 7
    # exhaustive small search with two partners: orthogonal rows of four coordinates
    small = list(iproduct(range(-1, 2), repeat=4))
    hit7 = any(sum(a * b for a, b in zip(x, z)) == 0 and sum(b * b for b in z) == 7 * sum(a * a for a in x)
               for x in small if any(x) for z in iproduct(range(-2, 3), repeat=4))
    hit2 = any(sum(a * b for a, b in zip(x, z)) == 0 and 2 * sum(b * b for b in z) == sum(a * a for a in x)
               for x in small if any(x) for z in small)
    ok = ok and not hit7 and hit2
    GA.check("the atom of (1 + w0 w1/2 + w0 w2/2) P0 on three modes restricts to mode 0 with weight 1/3; the atom "
             "of (1 + 2 w0 w1 + w0 w2 + w0 w3 + w0 w1 w2 w3) P0 on four modes with weight 7/8; in the even "
             "subalgebra of Cl(3,0) the complement of x is x times the bivectors with squares N(x) N(q); no "
             "small orthogonal rows of four coordinates have squares in the ratio 1 : 7", ok)
    return ok


def check_weight_in_a_field_with_two_orderings_has_negative_norm():
    premise(BORN)
    # Q(sqrt 2) as pairs (a, b) = a + b sqrt 2
    def mul2(x, z):
        return (x[0] * z[0] + 2 * x[1] * z[1], x[0] * z[1] + x[1] * z[0])

    def conj(x):
        return (x[0], -x[1])

    def norm(x):
        return mul2(x, conj(x))[0]

    def positive(x):
        """Sign in the ordering with sqrt 2 > 0, by rational comparisons only."""
        a, b = x
        if b == 0:
            return a > 0
        if a == 0:
            return b > 0
        if a > 0 and b > 0:
            return True
        if a < 0 and b < 0:
            return False
        return (a * a > 2 * b * b) if a > 0 else (2 * b * b > a * a)

    t = (F(2), F(-1))
    one_minus_t = (F(-1), F(1))  # RS: t = 2 - sqrt2
    ok = positive(t) and positive(one_minus_t) and norm(t) == -1 and mul2(t, conj(t)) == (F(-1), F(0))
    ok = ok and not positive(conj(t))
    # squares have squares as conjugates: both positive in the ordering, so a sum of squares has a
    # positive conjugate; t does not
    for a, b in [(1, 1), (3, -2), (F(1, 2), 5), (-7, 5)]:
        s = mul2((F(a), F(b)), (F(a), F(b)))
        ok = ok and conj(s) == mul2(conj((F(a), F(b))), conj((F(a), F(b))))
        ok = ok and positive(s) and positive(conj(s)) and norm(s) > 0
    # the one-mode state with weight t over this field: a mixture of the two occupation atoms, weights > 0
    sq, e, f, v, w, p, n, P0 = modes(1)
    ok = ok and GA.add(P0, n[0]) == ONE and is_atom(sq, P0) and is_atom(sq, n[0])
    ok = ok and (t[0] + one_minus_t[0], t[1] + one_minus_t[1]) == (F(1), F(0))
    GA.check("in Q(sqrt 2) ordered with sqrt 2 > 0 the weight t = sqrt 2 - 1 lies strictly between 0 and 1 and "
             "has norm -1, so its conjugate is negative; sampled squares have positive conjugates", ok)
    return ok


def check_a_state_of_one_mode_has_a_sharp_extension_and_one_sharp_on_no_atom():
    premise(BORN)
    premise(CAR)
    premise(MIX)
    ok = True
    # density 1 + e0/2 on mode 0: weights 3/4, 1/4 on the atoms (1 +- e0)/2; ratio 3 = 1 + 1 + 1
    sq, e, f, v, w, p, n, P0 = modes(3)
    target = lin((1, ONE), (HALF, e[0]))
    up = lin((1, ONE), (1, w[0]))
    dn = lin((1, ONE), (-1, w[0]))
    sq1, e1, f1, v1, w1, p1, n1, P01 = modes(1)
    ok = ok and orbit_atom(sq1, P01, lin((1, ONE), (1, w1[0]))) == lin((HALF, ONE), (HALF, e1[0]))
    ok = ok and orbit_atom(sq1, P01, lin((1, ONE), (-1, w1[0]))) == lin((HALF, ONE), (-HALF, e1[0]))
    y = GA.add(up, prod(sq, up, w[1]), prod(sq, up, w[2]), prod(sq, dn, w[1], w[2]))
    A = orbit_atom(sq, P0, y)
    ok = ok and is_projector(sq, A) and tau(A) == F(1, 8)
    ok = ok and restricted_density(density(A), 1) == target
    ok = ok and tau(prod(sq, density(A), e[0])) == HALF
    # the extension by the density itself: a state on three modes, sharp on no atom
    ext = target
    ok = ok and tau(ext) == 1 and restricted_density(ext, 1) == target
    r2 = prod(sq, ext, ext)
    ok = ok and GA.sub(r2, GA.scal(tau(r2), ext)) != {}                 # not a multiple of a projector
    for k in range(4):
        z = element(sq, 2 * k + 1)
        ok = ok and tau(prod(sq, ext, z, dagger(z, sq))) >= 0
    # the two extensions differ on an element outside mode 0 and agree on mode 0
    ok = ok and tau(prod(sq, density(A), n[1])) == tau(prod(sq, ext, n[1])) == HALF
    ok = ok and tau(prod(sq, ext, e[1])) == 0 and tau(prod(sq, density(A), e[1])) == HALF
    GA.check("the state of mode 0 with density 1 + e0/2 (weights 3/4, 1/4) is the restriction of the state sharp "
             "on an atom of three modes built from three copies of (1 + w0) and one of (1 - w0), and also of the "
             "state with the same density on three modes, which is sharp on no atom; the two differ on e1 "
             "(1/2 against 0)", ok)
    return ok
