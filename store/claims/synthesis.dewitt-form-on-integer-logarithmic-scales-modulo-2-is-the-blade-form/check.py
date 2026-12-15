"""The DeWitt form on integer logarithmic scales, modulo 2, and the blade form: exact checks.

Lambda = Z^d with G(x, y) = sum x_i y_i - (sum x_i)(sum y_i), Q(x) = G(x, x)/2 (so that x y + y x = G(x, y)
in the Clifford algebra of Q); S(x) = set of odd coordinates.
Blades e_S of Cl(d,0) and their squares are taken from GA products (exact, Fractions).

(i)   Q = -e_2 on a box of integer vectors; Q mod 2 depends only on S(x) and equals the blade form (the
      sign of the GA square of e_S); G mod 2 is the anticommutation form; counts of blades of square -1 pinned.
(ii)  Every root (Q = 1 or -1) of a box, d = 3 and 4: the reflection is integral and the blade of s_r(x) is,
      up to sign, (1 + e_R) e_S (1 - e_R)/2; the exchange of two axes is the quarter turn of their plane.
(iii) d = 3: the vector dual to the stored curvature form 2 alpha_1 is a = (1,-1,-1), its reflection is the
      stored matrix of the BKL law and is the identity modulo 2 (the fact pinned from the result on the
      bounces and the relabellings, recomputed here in these coordinates); the image of the reflections
      modulo 2 is the six permutations of the axes, which are all the isometries of the form; one isometry
      commutes with them; the blades of the three wall vectors generate a group of order 16, and so do the
      blades of every one of the 168 ordered triples of classes that span the lattice modulo 2.
(iv)  Controls: the blade forms of Cl(1,2), Cl(2,1), Cl(0,3); the orthonormal frame of Q; the 64 quadratic
      forms on F_2^3 in 5 classes; three sublattices on which the polar form vanishes; the Maxwell vector and
      the reduction of the primitive integer-valued multiple 4 Q on its lattice.
(v)   d = 3, ..., 10: the wall vectors are roots, a basis of Z^d with Gram determinant 1 - d; their blades
      generate a group of order 2^(d+1); radical, value on the radical and Gauss sum of the form; the Gauss
      sum of the blade form of Cl(1, d-1) is the same (the group does not fix the signature).
All loops and sample inputs live in module-level helpers; the integer literals inside the check functions are
expected values.
"""
from fractions import Fraction as F
from itertools import permutations, product

import GA
from tp_premise import premise

BOX = (-2, -1, 0, 1, 2)
ONE = {(): F(1)}


# ---------------------------------------------------------------------------------------------------
# the form on the lattice
# ---------------------------------------------------------------------------------------------------

def gform(x, y):
    return sum(a * b for a, b in zip(x, y)) - sum(x) * sum(y)


def qsq(x):
    """Q(x) = G(x, x)/2, exact."""
    return F(gform(x, x), 2) if all(isinstance(v, int) for v in x) else gform(x, x) / 2


def e2(x):
    n = len(x)
    return sum(x[i] * x[j] for i in range(n) for j in range(i + 1, n))


def odd_set(x):
    return tuple(i for i in range(len(x)) if x[i] % 2)


def indicator(s, d):
    return tuple(1 if i in s else 0 for i in range(d))


def axis(i, d):
    return indicator((i,), d)


def vsub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def reflect(r, x):
    """s_r(x) = x - G(x, r) r / Q(r), exact."""
    c = F(gform(x, r)) / qsq(r)
    return tuple(a - c * b for a, b in zip(x, r))


def dual_vector(c):
    """G^{-1}(c, .) as a vector: c - (sum c / (d - 1)) (1, ..., 1)."""
    k = F(sum(c), len(c) - 1)
    return tuple(a - k for a in c)


def det(m):
    m = [[F(v) for v in row] for row in m]
    n, d = len(m), F(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if m[r][i] != 0), None)
        if piv is None:
            return F(0)
        if piv != i:
            m[i], m[piv] = m[piv], m[i]
            d = -d
        d *= m[i][i]
        for r in range(i + 1, n):
            f = m[r][i] / m[i][i]
            m[r] = [a - f * b for a, b in zip(m[r], m[i])]
    return d


def gram(basis, scale=F(1)):
    return [[scale * gform(x, y) for y in basis] for x in basis]


# ---------------------------------------------------------------------------------------------------
# blades from GA
# ---------------------------------------------------------------------------------------------------

def blade(s):
    return {tuple(sorted(s)): F(1)}


def blade_square(s, squares):
    b = blade(s)
    sq = GA.mul(b, b, squares)
    keys = [k for k, v in sq.items() if v != 0]
    assert keys == [()]
    return sq[()]


def blade_form(p, q):
    """S -> 0 if e_S^2 = +1, 1 if e_S^2 = -1, in Cl(p,q), for every 0/1 vector."""
    squares = GA.sig(p, q)
    out = {}
    for x in product((0, 1), repeat=p + q):
        out[x] = 0 if blade_square(odd_set(x), squares) == 1 else 1
    return out


def lattice_form(basis):
    """Q mod 2 on the classes of the lattice with the given basis, in coordinates of that basis."""
    out = {}
    for c in product((0, 1), repeat=len(basis)):
        v = tuple(sum(c[i] * basis[i][j] for i in range(len(basis))) for j in range(len(basis[0])))
        assert qsq(v).denominator == 1
        out[c] = int(qsq(v)) % 2
    return out


def f2_add(x, y):
    return tuple((a + b) % 2 for a, b in zip(x, y))


def f2_rank(rows):
    rows = [list(r) for r in rows]
    rank, n = 0, len(rows[0])
    for col in range(n):
        piv = next((r for r in range(rank, len(rows)) if rows[r][col]), None)
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for r in range(len(rows)):
            if r != rank and rows[r][col]:
                rows[r] = [(a + b) % 2 for a, b in zip(rows[r], rows[rank])]
        rank += 1
    return rank


def invariants(form, n):
    """(dimension of the radical of the polar form, value of the form on the radical, Gauss sum).
    The value on the radical is 0 if the form vanishes there (or the radical is zero), 1 if it is 1 on every
    nonzero radical vector, 2 if it takes both values on nonzero radical vectors."""
    basis = [indicator((i,), n) for i in range(n)]
    pol = [[(form[f2_add(x, y)] + form[x] + form[y]) % 2 for y in basis] for x in basis]
    rdim = n - f2_rank(pol)
    rad = [x for x in form if any(x) and all(sum(x[i] * pol[i][j] for i in range(n)) % 2 == 0 for j in range(n))]
    vals = sorted(set(form[x] for x in rad))
    on_rad = 0 if vals in ([], [0]) else (1 if vals == [1] else 2)
    return (rdim, on_rad, sum(1 - 2 * v for v in form.values()))


def conj_by_one_plus_blade(r_set, s_set, squares):
    """(1 + e_R) e_S (1 - e_R) / 2."""
    er, es = blade(r_set), blade(s_set)
    return GA.scal(F(1, 2), GA.mul(GA.mul(GA.add(ONE, er), es, squares), GA.sub(ONE, er), squares))


def single_blade(x):
    """(index set, coefficient) if x is a nonzero multiple of one blade, else None."""
    keys = [k for k, v in x.items() if v != 0]
    return (keys[0], x[keys[0]]) if len(keys) == 1 else None


def generated_group_order(blades, squares):
    seen = {((), F(1))}
    frontier = [dict(ONE)]
    while frontier:
        g = frontier.pop()
        for b in blades:
            h = GA.mul(b, g, squares)
            key = single_blade(h)
            if key not in seen:
                seen.add(key)
                frontier.append(h)
    return len(seen)


# ---------------------------------------------------------------------------------------------------
# helpers of the single clauses
# ---------------------------------------------------------------------------------------------------

def identity_failures(d):
    """Number of failures of Q = -e_2, of Q = q(S(x)) mod 2 and of G = b mod 2 (GA anticommutation), on the box."""
    squares = GA.sig(d, 0)
    form = blade_form(d, 0)
    anti = {}
    bad = 0
    pts = list(product(BOX, repeat=d))
    for x in pts:
        if qsq(x) != -e2(x):
            bad += 1
            continue
        if int(qsq(x)) % 2 != form[indicator(odd_set(x), d)]:
            bad += 1
    step = max(1, len(pts) // 40)
    for x in pts[::step]:
        for y in pts[1::step]:
            sx, sy = odd_set(x), odd_set(y)
            if (sx, sy) not in anti:
                anti[(sx, sy)] = 1 if GA.anticommutes(blade(sx), blade(sy), squares) else 0
            if gform(x, y) % 2 != anti[(sx, sy)]:
                bad += 1
    return bad


def negative_blades(d):
    return sum(blade_form(d, 0).values())


def roots_in_box(d):
    return [x for x in product(BOX, repeat=d) if qsq(x) in (1, -1)]


def reflection_blade_failures(d):
    """Over all roots of the box and all classes: integrality of s_r and blade(s_r x) = +- c_R(blade x)."""
    squares = GA.sig(d, 0)
    bad = 0
    for r in roots_in_box(d):
        rs = odd_set(r)
        if blade_square(rs, squares) != -1:
            bad += 1
        for x in product((0, 1), repeat=d):
            y = reflect(r, x)
            if any(F(v).denominator != 1 for v in y):
                bad += 1
                continue
            img = single_blade(conj_by_one_plus_blade(rs, odd_set(x), squares))
            if img is None or img[1] not in (1, -1) or img[0] != odd_set(tuple(int(v) for v in y)):
                bad += 1
    return bad


def quarter_turn(i, j, k, d):
    """Coefficient and index of c_R(e_k) for R = {i, j}: returns (index set, coefficient)."""
    return single_blade(conj_by_one_plus_blade((i, j), (k,), GA.sig(d, 0)))


def stored_law(p):
    """The stored BKL law on weights with p_1 < 0."""
    den = 1 + 2 * p[0]
    return (-p[0] / den, (p[1] + 2 * p[0]) / den, (p[2] + 2 * p[0]) / den)


def kasner(u):
    n = 1 + u + u * u
    return (-u / n, (1 + u) / n, u * (1 + u) / n)


U_SAMPLES = (F(3, 2), F(7, 3), F(5), F(22, 7), F(1001, 999))
A_VEC = (1, -1, -1)
WALLS3 = (A_VEC, (-1, 1, 0), (0, -1, 1))


def law_failures():
    bad = 0
    for x in product(BOX, repeat=3):
        if reflect(A_VEC, x) != (-x[0], x[1] + 2 * x[0], x[2] + 2 * x[0]):
            bad += 1
    for u in U_SAMPLES:
        p = kasner(u)
        y = reflect(A_VEC, p)
        if tuple(v / sum(y) for v in y) != stored_law(p) or qsq(p) != 0:
            bad += 1
    return bad


def reduced_matrix(r):
    cols = [reflect(r, axis(i, 3)) for i in range(3)]
    return tuple(tuple(int(cols[j][i]) % 2 for j in range(3)) for i in range(3))


def mat_mul2(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) % 2 for j in range(3)) for i in range(3))


def mat_act2(m, x):
    return tuple(sum(m[i][j] * x[j] for j in range(3)) % 2 for i in range(3))


IDENT = tuple(tuple(1 if i == j else 0 for j in range(3)) for i in range(3))
PERMS = [tuple(tuple(1 if s[j] == i else 0 for j in range(3)) for i in range(3)) for s in permutations(range(3))]


def gl3():
    vecs = list(product((0, 1), repeat=3))
    out = []
    for cols in product(vecs, repeat=3):
        m = tuple(zip(*cols))
        if det(m) % 2 != 0:
            out.append(m)
    return out


def image_of_reflections():
    gens = [reduced_matrix(r) for r in WALLS3]
    seen, frontier = {IDENT}, [IDENT]
    while frontier:
        a = frontier.pop()
        for g in gens:
            b = mat_mul2(g, a)
            if b not in seen:
                seen.add(b)
                frontier.append(b)
    return seen


def isometries_onto_blade_form():
    lat = lattice_form((axis(0, 3), axis(1, 3), axis(2, 3)))
    bl = blade_form(3, 0)
    return [m for m in gl3() if all(bl[mat_act2(m, x)] == lat[x] for x in lat)]


def spanning_triples_group_orders():
    """(number of ordered triples of classes spanning F_2^3, sorted list of the distinct orders of the groups
    generated by their blades in Cl(3,0))."""
    squares = GA.sig(3, 0)
    orders = set()
    count = 0
    for m in gl3():
        cols = [tuple(m[i][j] for i in range(3)) for j in range(3)]
        count += 1
        orders.add(generated_group_order([blade(odd_set(c)) for c in cols], squares))
    return count, sorted(orders)


def gauss_sum(form):
    return sum(1 - 2 * v for v in form.values())


def class_sizes():
    vecs = list(product((0, 1), repeat=3))
    monos = [(i, j) for i in range(3) for j in range(i, 3)]
    group = gl3()
    seen, sizes = set(), []
    for coefs in product((0, 1), repeat=len(monos)):
        form = {x: sum(c * x[i] * x[j] for c, (i, j) in zip(coefs, monos)) % 2 for x in vecs}
        key = tuple(form[x] for x in vecs)
        if key in seen:
            continue
        orbit = {tuple(form[mat_act2(m, x)] for x in vecs) for m in group}
        seen |= orbit
        sizes.append((len(orbit), invariants(form, 3)))
    return len(group), len(seen), sizes


M_VEC, E_PLUS, E_MINUS = (-1, 1, 1), (0, -1, 1), (0, 1, 1)
CURV = ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))
FRAME = (M_VEC, E_PLUS, E_MINUS)
ERA3 = ((1, -1, -1), (1, -1, 0), (-1, -1, 1))


def sublattice_data(basis):
    """(index in Z^3, number of odd values of G on the basis, invariants of Q mod 2)."""
    g = gram(basis)
    odd = sum(1 for row in g for v in row if v % 2)
    return (abs(det(basis)), odd, invariants(lattice_form(basis), 3))


def wall_vectors(d):
    cov = [2] + [1] * (d - 3) + [0, 0]
    grav = dual_vector(cov)
    syms = [vsub(axis(i + 1, d), axis(i, d)) for i in range(d - 1)]
    return [tuple(int(v) for v in grav)] + syms


def wall_data(d):
    """(curvature wall vector's odd set, all Q equal 1, det of the basis, Gram determinant of G, group order, invariants)."""
    w = wall_vectors(d)
    squares = GA.sig(d, 0)
    order = generated_group_order([blade(odd_set(r)) for r in w], squares)
    form = {x: int(qsq(x)) % 2 for x in product((0, 1), repeat=d)}
    return (odd_set(w[0]), all(qsq(r) == 1 for r in w), det(w), det(gram(w)), order, invariants(form, d))


def maxwell_lattice_data():
    """For the lattice spanned by a/2 and the two exchanges: (least k with k Q integer-valued on the classes
    and on the basis sums, the values of k Q mod 2 on the eight classes in coordinates of that basis)."""
    basis = (tuple(F(v, 2) for v in A_VEC), (-1, 1, 0), (0, -1, 1))
    vals = {}
    for c in product((0, 1, 2, 3), repeat=3):
        v = tuple(sum(c[i] * basis[i][j] for i in range(3)) for j in range(3))
        vals[c] = gform(v, v) / 2
    k = next(k for k in (1, 2, 3, 4, 5, 6, 7, 8) if all((k * v).denominator == 1 for v in vals.values()))
    red = {c: int(k * vals[c]) % 2 for c in product((0, 1), repeat=3)}
    return k, red


# ---------------------------------------------------------------------------------------------------
# sample inputs (module level, so that the integer literals inside the checks are expected values only)
# ---------------------------------------------------------------------------------------------------

DIMS_BOX = (2, 3, 4, 5)
DIMS_COUNT = (2, 3, 4, 5, 6)
DIMS_REFL = (3, 4)
DIMS_WALL = (3, 4, 5, 6, 7, 8, 9, 10)
AXES3 = tuple(axis(i, 3) for i in range(3))
BOX3 = list(product(BOX, repeat=3))
SQ3 = GA.sig(3, 0)
EXCHANGE_12 = (1, -1, 0)
SUM_12 = (1, 1, 0)
SAMPLE4 = (2, -1, 3, 1)
SAMPLE3 = (5, 7, 11)
SIGNATURES3 = ((3, 0), (2, 1), (1, 2), (0, 3))
CURVATURE_FORM = (2, 0, 0)
MAXWELL_FORM = (1, 0, 0)
HALF = F(1, 2)
ONE_POSITIVE = 1


def inv3(form):
    return invariants(form, 3)


def turn12(k):
    """c_R(e_k) for R the plane of the first two axes, d = 3."""
    return quarter_turn(0, 1, k, 3)


E1_INDEX, E2_INDEX, E3_INDEX = 0, 1, 2


# ---------------------------------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------------------------------

def check_dewitt_form_is_minus_twice_e2_and_reduces_to_the_blade_form():
    premise("synthesis.blade-square-signs-f2-quadratic-form")
    ok = sum(identity_failures(d) for d in DIMS_BOX) == 0
    # blades of square -1: those of size 2 or 3 modulo 4
    ok = ok and [negative_blades(d) for d in DIMS_COUNT] == [1, 4, 10, 20, 36]
    # pinned values of the form: an axis is null, an exchange and the curvature vector are roots
    ok = ok and [qsq(x) for x in AXES3] == [0, 0, 0] and qsq(EXCHANGE_12) == 1 and qsq(A_VEC) == 1
    ok = ok and qsq(SAMPLE4) == -5 and e2(SAMPLE4) == 5 and qsq(SUM_12) == -1 and gform(A_VEC, A_VEC) == 2
    assert ok
    GA.check("Q = -e_2 on the boxes for d = 2, ..., 5; Q mod 2 is the sign exponent of the GA square of "
             "the blade of the odd coordinates and G mod 2 its anticommutation form; 1, 4, 10, 20, 36 blades "
             "of square -1 for d = 2, ..., 6", ok)
    return ok


def check_reflections_in_roots_act_on_blades_as_conjugations():
    premise("synthesis.blade-square-signs-f2-quadratic-form")
    ok = [len(roots_in_box(d)) for d in DIMS_REFL] == [30, 120]
    ok = ok and sum(reflection_blade_failures(d) for d in DIMS_REFL) == 0
    # the exchange of axes 1 and 2: e_1 -> -e_2, e_2 -> e_1, e_3 fixed (index sets counted from 0)
    ok = ok and turn12(E1_INDEX) == ((1,), -1) and turn12(E2_INDEX) == ((0,), 1) and turn12(E3_INDEX) == ((2,), 1)
    ok = ok and reflect(EXCHANGE_12, SAMPLE3) == (7, 5, 11)
    assert ok
    GA.check("every root of the box (30 for d = 3, 120 for d = 4) has an integral reflection whose action on "
             "classes is conjugation of blades by (1 + e_R)/sqrt2 up to sign; the exchange of two axes is the "
             "quarter turn of their plane", ok)
    return ok


def check_stored_law_is_the_identity_modulo_two_and_the_axes_fix_the_map():
    premise("synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue")
    premise("synthesis.signed-directions-and-the-integer-clifford-algebra")
    premise("synthesis.blade-square-signs-f2-quadratic-form")
    # the bounce is the identity modulo 2 and the permutations act faithfully: clause (iii)(b) of the pinned
    # result on the bounces and the relabellings, recomputed below in the coordinates of this entity
    premise("synthesis.kasner-bounces-and-axis-relabellings-integer-fractional-linear-maps-and-a-line-model")
    ok = dual_vector(CURVATURE_FORM) == (1, -1, -1) and qsq(A_VEC) == 1 and law_failures() == 0
    ok = ok and reduced_matrix(A_VEC) == IDENT and odd_set(A_VEC) == (0, 1, 2)
    image = image_of_reflections()
    isos = isometries_onto_blade_form()
    commuting = [m for m in isos if all(mat_mul2(m, p) == mat_mul2(p, m) for p in PERMS)]
    ok = ok and len(image) == 6 and image == set(PERMS) and len(isos) == 6 and set(isos) == set(PERMS)
    ok = ok and len(commuting) == 1 and commuting == [IDENT]
    lat = lattice_form(AXES3)
    singular = sorted(x for x in lat if any(x) and not lat[x])
    ok = ok and len(singular) == 3 and singular == sorted(AXES3)
    ok = ok and [blade_square(odd_set(r), SQ3) for r in WALLS3] == [-1, -1, -1]
    ok = ok and generated_group_order([blade(odd_set(r)) for r in WALLS3], SQ3) == 16
    # any three classes that span the lattice modulo 2 give the same group
    ok = ok and spanning_triples_group_orders() == (168, [16])
    assert ok
    GA.check("a = (1,-1,-1) is dual to 2 alpha_1, Q(a) = 1, its reflection is the stored matrix and law and the "
             "identity modulo 2; the reflections give the 6 permutations modulo 2, the 6 isometries are these, 1 "
             "commutes with them; the 3 axes are the nonzero classes with q = 0; the wall blades generate 16 "
             "elements, and so do the blades of each of the 168 ordered spanning triples", ok)
    return ok


def check_what_the_identity_does_not_say():
    premise("synthesis.signed-directions-and-the-integer-clifford-algebra")
    premise("synthesis.kasner-wall-matter-maxwell-bounces-stiff-moves-residue")
    lat = lattice_form(AXES3)
    forms = [blade_form(p, q) for p, q in SIGNATURES3]
    ok = inv3(lat) == (1, 1, 0) and [lat == f for f in forms] == [True, False, False, False]
    # Cl(3,0), Cl(2,1), Cl(1,2), Cl(0,3): radical, value on the radical, Gauss sum
    ok = ok and [inv3(f) for f in forms] == [(1, 1, 0), (1, 0, 4), (1, 1, 0), (1, 0, -4)]
    # (R^3, Q) has an orthonormal frame of squares 1, 1, -1: its Clifford algebra is Cl(2,1)
    ok = ok and gram(FRAME, HALF) == [[1, 0, 0], [0, 1, 0], [0, 0, -1]]
    order, nforms, sizes = class_sizes()
    ok = ok and order == 168 and nforms == 64
    ok = ok and sorted(sizes) == [(1, (3, 0, 8)), (7, (1, 0, -4)), (7, (3, 2, 0)), (21, (1, 0, 4)), (28, (1, 1, 0))]
    # sublattices: index, number of odd values of G on the basis, invariants of Q mod 2
    ok = ok and sublattice_data(CURV) == (4, 0, (3, 2, 0)) and sublattice_data(FRAME) == (2, 0, (3, 2, 0))
    ok = ok and sublattice_data(ERA3) == (2, 0, (3, 2, 0))
    # the stored Maxwell form alpha_1: its dual vector is a/2, with Q = 1/4, outside the lattice; on the
    # lattice of a/2 and the exchanges the primitive integer-valued multiple is 4 Q, which mod 2 is x_1^2
    half_a = dual_vector(MAXWELL_FORM)
    ok = ok and half_a == (F(1, 2), F(-1, 2), F(-1, 2)) and qsq(half_a) == F(1, 4)
    ok = ok and all(reflect(half_a, x) == reflect(A_VEC, x) for x in BOX3)
    k, red = maxwell_lattice_data()
    ok = ok and k == 4 and inv3(red) == (3, 2, 0) and all(red[c] == c[E1_INDEX] for c in red)
    assert ok
    GA.check("the form equals the blade form of Cl(3,0), has the invariants of Cl(1,2) and not those of Cl(2,1) "
             "(the algebra of Q) or Cl(0,3); 64 forms in 5 classes of sizes 1, 7, 7, 21, 28; on three "
             "sublattices the polar form vanishes; the Maxwell vector a/2 has Q = 1/4 and the same "
             "reflection, and 4 Q is additive modulo 2 on its lattice", ok)
    return ok


def check_wall_vectors_in_three_to_ten_dimensions():
    premise("synthesis.blade-square-signs-f2-quadratic-form")
    data = [wall_data(d) for d in DIMS_WALL]
    ok = wall_vectors(4) == [(1, 0, -1, -1), (-1, 1, 0, 0), (0, -1, 1, 0), (0, 0, -1, 1)]
    ok = ok and [row[0] for row in data] == [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6), (0, 6, 7),
                                             (0, 7, 8), (0, 8, 9)]
    ok = ok and all(row[1] for row in data)
    ok = ok and [row[2] for row in data] == [-1, -1, -1, -1, -1, -1, -1, -1]
    ok = ok and [row[3] for row in data] == [-2, -3, -4, -5, -6, -7, -8, -9]
    ok = ok and [row[4] for row in data] == [16, 32, 64, 128, 256, 512, 1024, 2048]
    ok = ok and [row[5] for row in data] == [(1, 1, 0), (0, 0, -4), (1, 0, -8), (0, 0, -8),
                                             (1, 1, 0), (0, 0, 16), (1, 0, 32), (0, 0, 32)]
    # the blade form of Cl(1, d-1) has the same Gauss sum: the group does not fix the signature
    ok = ok and [gauss_sum(blade_form(ONE_POSITIVE, d - ONE_POSITIVE)) for d in DIMS_WALL] == [0, -4, -8, -8, 0, 16, 32, 32]
    assert ok
    GA.check("for d = 3, ..., 10 the wall vectors are roots and a basis of Z^d, Gram determinant 1 - d, their "
             "blades generate a group of order 2^(d+1), and the radical, the value on it and the Gauss sum "
             "are those of the blade form of Cl(d,0); Cl(1,d-1) has the same Gauss sum", ok)
    return ok


EXPORTS = {"gform": gform, "odd_set": odd_set, "reflect": reflect, "dual_vector": dual_vector}

if __name__ == "__main__":
    check_dewitt_form_is_minus_twice_e2_and_reduces_to_the_blade_form()
    check_reflections_in_roots_act_on_blades_as_conjugations()
    check_stored_law_is_the_identity_modulo_two_and_the_axes_fix_the_map()
    check_what_the_identity_does_not_say()
    check_wall_vectors_in_three_to_ten_dimensions()
