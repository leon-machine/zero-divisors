"""The eigenbundle of the position vector on modules of Cl(m,0), m = 1..13: exact instances.

A module is a real space with symmetric anticommuting maps E_1..E_m of square one; g(x) = sum x_i E_i,
g(x)^2 = Q(x). The modules used are the left ideals Cl(m,0) p, p a product of idempotents (1 + s b)/2 over
commuting blades b of square one, in the orthogonal basis e_A p (A a representative of each coset of the
group the blades generate); in that basis the generators are signed permutation matrices, built with
GA.blade_mul. Everything is integer or rational arithmetic.

(a) Dimensions: the ideals have dimensions 1, 2, 4, 8, 8, 16, 16, 16, 16, 32, 64, 128, 128 for m = 1..13,
    the least dimensions d_m of the stored table (d_{m+8} = 16 d_m), and the generators are symmetric,
    anticommuting, of square one.
(b) One more generator: on the ideal of Cl(m+1,0) of dimension d_m (m = 4, 6, 7, 8, 12) the map
    R(x) = 1 + g(x) E_{m+1} satisfies R E_{m+1} = g(x) R and R^T R = 2 exactly on the unit sphere, so
    R(x)/sqrt 2 carries the fixed eigenspace of E_{m+1} onto the positive eigenspace of g(x).
(c) The symmetric maps anticommuting with every generator of the least ideal form a space of dimension
    0, 0, 0, 1, 0, 3, 2, 1, 0, 0, 0, 1, 0 for m = 1..13: none for m = 1, 2, 3, 5, 9, 10, 11, 13 (an exact
    solve: the generators are signed permutations, so each condition ties one entry to plus or minus another).
(d) Even m: the pseudoscalar anticommutes with the generators; for m = 4, 8, 12 it is symmetric of square
    one; for m = 2, 6, 10 it is antisymmetric of square minus one and (psi, phi) -> (-I phi, I psi) is
    symmetric of square one on two copies and anticommutes with the generators.
(e) Clutching: with the pole e_m, P_+ its +1 eigenspace, the frames pi(x) v (v in P_+) and pi(x) E_1 v have
    Gram matrices (1 + x_m)/2 and (1 - x_m)/2 times that of v, and on the equator pi(u) E_1 v =
    pi(u) (g(u) E_1 v) with g(u) E_1 orthogonal and commuting with E_m. For m = 3 the matrix of g(u) E_1 on
    P_+ is the stored full turn; for m = 2 it is -1 at the point -e_1.
(f) Top power: with omega(a) = E_1 g(u) g(a) E_1 for a orthogonal to u, the alternating sum of the products
    omega(a_s1) ... omega(a_sn), n = m - 2, equals (-1)^{(m-1)/2} Q(u)^{(n-1)/2} n! det(u, a_1, .., a_n)
    E_1...E_{m-1} for m odd; in Cl(m,0) itself at the standard frame for m = 3, 5, 7, 9, 11, 13 and on the
    modules at integer frames for m = 3, 5, 7, 9. Its trace over P_+ is 24 for m = 5 and 40320 for m = 9 at
    the standard frame on the module with I = +1, the opposite on the module with I = -1, zero for m = 3, 7.
(g) The pseudoscalar for m odd: central; for m = 5, 9, 13 symmetric of square one, with trace d_m on the
    ideal with I = +1, -d_m on the other and 0 on the ideal of Cl(m+1,0); its trace over P_+ is half its
    trace; for m = 3, 7, 11 it has square minus one and trace zero.
(h) The algebra behind the invariance: for matrix-valued alternating products, the trace of an even
    alternating product vanishes, the trace of the alternating product with a commutator [A, B] in the first
    place vanishes for an odd number of factors, and the n places of the variation contribute equally.
"""
from fractions import Fraction as F
from itertools import permutations

import GA
from tp_premise import premise

# commuting blades of square one whose idempotents cut out a left ideal of least dimension in Cl(n,0)
IDEM = {1: [(0,)], 2: [(0,)], 3: [(2,)], 4: [(0, 1, 2, 3)], 5: [(0, 1, 2, 3), (4,)], 6: [(0, 1, 2, 3), (4,)],
        7: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6)],
        8: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7)],
        9: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (8,)],
        10: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (8,)],
        11: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (10,)],
        12: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (8, 9, 10, 11)],
        13: [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 4, 6), (0, 1, 2, 3, 4, 5, 6, 7), (8, 9, 10, 11), (12,)]}
ALL_M = list(range(1, 14))
DENSE_M = list(range(1, 11))             # generator relations checked on dense matrices up to m = 10
EXTENDING_M = [4, 6, 7, 8, 12]           # d_{m+1} = d_m
EXTRA_M = list(range(1, 14))             # linear system for one more generator
EVEN_M = [2, 4, 6, 8, 10, 12]
CLUTCH_M = [3, 4, 5, 6, 8, 9]
ODD_M = [3, 5, 7, 9, 11, 13]
# seeds of rational points of a unit sphere (stereographic projection), padded or cut to the dimension
SEEDS = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
         [F(1, 2), -3, 0, 2, 0, 0, F(1, 3), 0, 0, 1, 0, 0], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
         [F(-2, 5), 4, F(1, 7), 0, -1, 0, 0, 2, 0, 0, 0, 0]]
OFF_SPHERE = [F(1, 2), F(1, 3), 2]
FEW_SEEDS = SEEDS[:3]
CIRCLE_SEEDS = [(1, 0), (2, 1), (1, 1), (1, 2), (0, 1), (-1, 2), (-2, 1), (3, -2)]
# integer frames (u; a_1..a_n), a_i orthogonal to u, not orthonormal, in the equatorial space R^{m-1}
FRAMES = {
    3: [((3, 4), [(4, -3)]), ((1, 0), [(0, 1)]), ((5, -12), [(24, 10)])],
    5: [((1, 0, 0, 0), [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]),
        ((1, 2, 2, 4), [(2, -1, 0, 0), (0, 1, -1, 0), (0, 0, 2, -1)]),
        ((2, 3, 6, 0), [(3, -2, 0, 0), (0, 2, -1, 0), (0, 0, 0, 5)])],
    7: [((1, 0, 0, 0, 0, 0), [(0, 1, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 1, 0),
                              (0, 0, 0, 0, 0, 1)]),
        ((1, 2, 2, 0, 0, 0), [(2, -1, 0, 0, 0, 0), (0, 1, -1, 0, 0, 0), (0, 0, 0, 1, 1, 0), (0, 0, 0, 1, -1, 2),
                              (0, 0, 0, 0, 0, 3)])],
    9: [((1, 0, 0, 0, 0, 0, 0, 0), [(0, 1, 0, 0, 0, 0, 0, 0), (0, 0, 1, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0, 0, 0),
                                    (0, 0, 0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 0, 0, 1, 0),
                                    (0, 0, 0, 0, 0, 0, 0, 1)]),
        ((1, 2, 2, 4, 0, 0, 0, 0), [(2, -1, 0, 0, 0, 0, 0, 0), (0, 1, -1, 0, 0, 0, 0, 0), (0, 0, 2, -1, 0, 0, 0, 0),
                                    (0, 0, 0, 0, 1, 1, 0, 0), (0, 0, 0, 0, 1, -1, 0, 3), (0, 0, 0, 0, 0, 0, 2, 0),
                                    (0, 0, 0, 0, 0, 0, 1, 1)])],
}
# rational matrices for the identities of (h)
SAMPLE_A = [[[1, 2, 0], [F(1, 2), -1, 3], [0, 4, 1]], [[0, 1, 1], [2, 0, F(-1, 3)], [1, 1, 5]],
            [[2, 0, -1], [1, 3, 0], [F(2, 5), 0, 1]], [[1, 1, 0], [0, -2, 1], [3, 0, F(1, 4)]],
            [[0, 0, 2], [1, F(3, 2), 0], [-1, 1, 1]]]
SAMPLE_B = [[1, -1, 2], [0, 3, F(1, 2)], [4, 0, -2]]
SAMPLE_C = [[[1, 0, 2], [0, 1, -1], [3, 1, 0]], [[0, 2, 1], [F(1, 2), 0, 0], [1, -1, 2]],
            [[1, 1, 1], [0, 0, 3], [-2, 1, 0]]]
FAMILIES_ODD = [SAMPLE_A[:3], SAMPLE_A[:5]]
FAMILIES_EVEN = [SAMPLE_A[:2], SAMPLE_A[:4]]
TRIPLE = SAMPLE_A[:3]
PAIR = SAMPLE_A[:2]
IN_FRONT, AFTER_FIRST = 0, 1
_CACHE = {}


# --- exact linear algebra on lists of lists (integers or Fractions) -----------------------------------------
def mm(a, b):
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(r, c) if x and y) for c in bt] for r in a]


def madd(a, b):
    return [[x + y for x, y in zip(r, s)] for r, s in zip(a, b)]


def msub(a, b):
    return [[x - y for x, y in zip(r, s)] for r, s in zip(a, b)]


def mscal(c, a):
    return [[c * x for x in r] for r in a]


def ident(d):
    return [[int(i == j) for j in range(d)] for i in range(d)]


def zero(d):
    return [[0] * d for _ in range(d)]


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def transpose(a):
    return [list(r) for r in zip(*a)]


def prod(ms):
    out = ms[0]
    for m in ms[1:]:
        out = mm(out, m)
    return out


def lin(coeffs, mats):
    out = zero(len(mats[0]))
    for c, m in zip(coeffs, mats):
        if c:
            out = madd(out, mscal(c, m))
    return out


def blocks(a, b, c, e):
    return [ra + rb for ra, rb in zip(a, b)] + [rc + re for rc, re in zip(c, e)]


def det(rows):
    m = [[F(x) for x in r] for r in rows]
    n, d = len(m), F(1)
    for c in range(n):
        p = next((i for i in range(c, n) if m[i][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for i in range(c + 1, n):
            f = m[i][c] / m[c][c]
            if f:
                m[i] = [x - f * y for x, y in zip(m[i], m[c])]
    return d


def factorial(n):
    out = 1
    for j in range(2, n + 1):
        out *= j
    return out


def alt_product(bs, one):
    """sum over permutations s of sgn(s) bs[s1] ... bs[sn], by removing the first factor from each subset.
    Works for matrices (one = identity matrix) with mm."""
    memo = {(): one}

    def rec(s):
        if s not in memo:
            out = None
            for pos, i in enumerate(s):
                term = mm(bs[i], rec(s[:pos] + s[pos + 1:]))
                if out is None:
                    out = term
                else:
                    out = madd(out, term) if pos % 2 == 0 else msub(out, term)
            memo[s] = out
        return memo[s]

    return rec(tuple(range(len(bs))))


def alt_product_ga(bs, squares):
    """The same alternating sum for multivectors of GA.py."""
    memo = {(): GA.sc(1)}

    def rec(s):
        if s not in memo:
            out = {}
            for pos, i in enumerate(s):
                term = GA.mul(bs[i], rec(s[:pos] + s[pos + 1:]), squares)
                out = GA.add(out, term) if pos % 2 == 0 else GA.sub(out, term)
            memo[s] = out
        return memo[s]

    return rec(tuple(range(len(bs))))


# --- the modules ---------------------------------------------------------------------------------------------
def ideal(n, signs=None):
    """Left multiplications of e_0..e_{n-1} on Cl(n,0) p, p = prod_j (1 + s_j b_j)/2 over IDEM[n], in the basis
    e_A p. The group generated by the b_j fixes p up to a sign chi; e_A p and e_{A'} p agree up to sign exactly
    when A' = A g for g in the group. Returns (dimension, integer matrices)."""
    key = (n, tuple(signs) if signs else None)
    if key in _CACHE:
        return _CACHE[key]
    sq = GA.sig(n, 0)
    idem = IDEM[n]
    signs = list(signs) if signs else [1] * len(idem)
    group = {(): 1}
    for b, s in zip(idem, signs):
        c2, b2 = GA.blade_mul(b, b, sq)
        if b2 != () or c2 != 1:
            raise ValueError("blade of square other than one")
        new = {}
        for g, chi in group.items():
            c, gb = GA.blade_mul(g, b, sq)
            c_rev, bg = GA.blade_mul(b, g, sq)
            if c != c_rev or gb != bg:
                raise ValueError("blades do not commute")
            new[gb] = chi * s * int(c)
        group.update(new)
    if len(group) != 2 ** len(idem):
        raise ValueError("dependent blades")
    rep, reps = {}, []
    for a in GA.all_blades(n):
        if a in rep:
            continue
        idx = len(reps)
        reps.append(a)
        for g, chi in group.items():
            c, ag = GA.blade_mul(a, g, sq)        # e_A g = c e_{Ag}, so e_{Ag} p = c chi e_A p
            rep[ag] = (idx, int(c) * chi)
    d = len(reps)
    mats = []
    for i in range(n):
        m = [[0] * d for _ in range(d)]
        for col, a in enumerate(reps):
            c, b = GA.blade_mul((i,), a, sq)
            row, s = rep[b]
            m[row][col] = int(c) * s
        mats.append(m)
    _CACHE[key] = (d, mats)
    return d, mats


def signed_perm(m):
    """A signed permutation matrix as the list of (row, sign) by column, or None."""
    out = []
    for col in range(len(m)):
        nz = [(row, m[row][col]) for row in range(len(m)) if m[row][col]]
        if len(nz) != 1 or nz[0][1] not in (1, -1):
            return None
        out.append(nz[0])
    return out if sorted(r for r, _ in out) == list(range(len(m))) else None


def sp_mul(a, b):
    """Composition a after b of signed permutations."""
    return [(a[r][0], a[r][1] * s) for (r, s) in b]


def relations_hold_sparse(mats):
    """E_i symmetric of square one and pairwise anticommuting, for signed permutation matrices."""
    sps = [signed_perm(m) for m in mats]
    if any(s is None for s in sps):
        return False
    d = len(sps[0])
    one = [(j, 1) for j in range(d)]
    for i, a in enumerate(sps):
        if sp_mul(a, a) != one:
            return False
        if any(a[a[col][0]] != (col, a[col][1]) for col in range(d)):     # symmetric
            return False
        for b in sps[:i]:
            ab, ba = sp_mul(a, b), sp_mul(b, a)
            if any(x[0] != y[0] or x[1] != -y[1] for x, y in zip(ab, ba)):
                return False
    return True


def relations_hold_dense(mats):
    d = len(mats[0])
    one, nul = ident(d), zero(d)
    for i, a in enumerate(mats):
        if transpose(a) != a or mm(a, a) != one:
            return False
        for b in mats[:i]:
            if madd(mm(a, b), mm(b, a)) != nul:
                return False
    return True


def pole(mats, m):
    return mats[m - 1]


def reference(mats):
    return mats[0]


def pseudoscalar(mats, m):
    return prod(mats[:m])


def sphere_point(seed, n):
    """Rational unit vector of R^n from the first n - 1 entries of the seed."""
    s = [F(x) for x in seed[:n - 1]]
    q = sum(x * x for x in s)
    return [(x + x) / (q + 1) for x in s] + [(q - 1) / (q + 1)]


def equator_point(seed, m):
    """Rational unit vector orthogonal to the pole e_m (m - 1 coordinates)."""
    return sphere_point(seed, m - 1)


def circle_point(a, b):
    a, b = F(a), F(b)
    q = a * a + b * b
    return (a * a - b * b) / q, (a * b + a * b) / q


def count_extra_generators(mats):
    """Dimension of the space of symmetric maps X with E X + X E = 0 for every generator E, the generators
    being signed permutation matrices. Each condition equates one entry of X to plus or minus another, so the
    system is solved exactly by a union-find with signs: an entry tied to its own negative is zero, and the
    dimension is the number of classes of entries not forced to zero."""
    d = len(mats[0])
    parent = {(a, b): ((a, b), 1) for a in range(d) for b in range(d)}
    dead = set()

    def find(v):
        path, sign = [], 1
        while parent[v][0] != v:
            path.append(v)
            sign *= parent[v][1]
            v = parent[v][0]
        acc = sign
        for w in path:                               # compress: each node points at the root with its sign
            step = parent[w][1]
            parent[w] = (v, acc)
            acc *= step
        return v, sign

    def relate(v, w, eps):                           # x_v = eps x_w
        rv, sv = find(v)
        rw, sw = find(w)
        if rv == rw:
            if sv != eps * sw:
                dead.add(rv)
            return
        parent[rv] = (rw, sv * eps * sw)
        if rv in dead:
            dead.discard(rv)
            dead.add(rw)

    for a in range(d):
        for b in range(a + 1, d):
            relate((a, b), (b, a), 1)
    for e in mats:
        sp = signed_perm(e)
        row_of = {col: (row, s) for col, (row, s) in enumerate(sp)}        # E[row, col] = s
        col_of = {row: (col, s) for col, (row, s) in enumerate(sp)}
        for a in range(d):
            c0, s0 = col_of[a]                       # (E X)[a, b] = s0 X[c0, b]
            for b in range(d):
                c1, s1 = row_of[b]                   # (X E)[a, b] = X[a, c1] s1
                relate((c0, b), (a, c1), -s0 * s1)
    roots = {}
    for v in parent:
        r, _ = find(v)
        roots[r] = True
    return sum(1 for r in roots if r not in dead)


def twice_trace_on_pole_space(x, mats, m):
    """tr((1 + E_m) x) = 2 tr of x over P_+ when x commutes with E_m."""
    return tr(madd(x, mm(pole(mats, m), x)))


def standard_frame_values(m):
    """omega(e_{i+1}) at u = e_1 in Cl(m,0): e_1 e_1 e_{i+1} e_1, for i = 1..m-2 (0-based generators 1..m-2)."""
    sq = GA.sig(m, 0)
    e1 = GA.gen(0)
    return [GA.mul(GA.mul(e1, e1, sq), GA.mul(GA.gen(i), e1, sq), sq) for i in range(1, m - 1)]


def alt_standard(m):
    """The alternating product of the values of omega at the standard frame, in Cl(m,0)."""
    return alt_product_ga(standard_frame_values(m), GA.sig(m, 0))


def equatorial_pseudoscalar(m):
    """e_1 e_2 ... e_{m-1} in Cl(m,0)."""
    return {tuple(range(m - 1)): F(1)}


def top_power(mats, u, tang):
    """Alternating sum of the products omega(a_s1)..omega(a_sn), omega(a) = E_1 g(u) g(a) E_1."""
    e1 = reference(mats)
    gu = lin(u, mats)
    bs = [prod([e1, gu, lin(a, mats), e1]) for a in tang]
    return alt_product(bs, ident(len(e1)))


def sp_negate(a):
    return [(row, -sgn) for (row, sgn) in a]


def sp_trace(a):
    return sum(sgn for col, (row, sgn) in enumerate(a) if row == col)


def perm_sign(perm):
    sgn = 1
    for i in range(len(perm)):
        for j in range(i + 1, len(perm)):
            if perm[i] > perm[j]:
                sgn = -sgn
    return sgn


def alt_insert(fam, bs, k):
    """sum over permutations s of sgn(s) A_s1 .. A_sk B A_s(k+1) .. A_sn (B = bs[0] after the first k factors)."""
    out = zero(len(bs[0]))
    for perm in permutations(range(len(fam))):
        term = prod([fam[i] for i in perm[:k]] + [bs[0]] + [fam[i] for i in perm[k:]])
        out = madd(out, term) if perm_sign(perm) == 1 else msub(out, term)
    return out


def alt_slot(vals, cs, place):
    """sum over permutations s of sgn(s) X_1 .. X_n with X_j = cs[s_j] for j = place and vals[s_j] otherwise:
    the value on n vectors of the product of n - 1 copies of a one-form (values vals) with a second one-form
    (values cs) in the given place."""
    n = len(cs)
    out = zero(len(cs[0]))
    for perm in permutations(range(n)):
        term = prod([cs[perm[j]] if j == place else vals[perm[j]] for j in range(n)])
        out = madd(out, term) if perm_sign(perm) == 1 else msub(out, term)
    return out


# --- checks --------------------------------------------------------------------------------------------------
def check_least_ideals_have_the_dimensions_of_the_stored_table():
    premise("std-algebra.periodicity")
    expected = [1, 2, 4, 8, 8, 16, 16, 16, 16, 32, 64, 128, 128]
    ok = len(expected) == len(ALL_M)
    for m, dim in zip(ALL_M, expected):
        d, mats = ideal(m)
        ok = ok and d == dim and len(mats) == m
        ok = ok and relations_hold_sparse(mats)
        if m in DENSE_M:
            ok = ok and relations_hold_dense(mats)
    # the period: d_{m+8} = 16 d_m
    period = 8
    for m, dim in zip(ALL_M, expected):
        if m + period in ALL_M:
            ok = ok and ideal(m + period)[0] == 16 * dim
    # g(x)^2 = Q(x)
    for m in DENSE_M:
        d, mats = ideal(m)
        for seed in SEEDS:
            x = seed[:m]
            g = lin(x, mats)
            ok = ok and mm(g, g) == mscal(sum(F(c) * F(c) for c in x), ident(d))
    GA.check("left ideals of Cl(m,0), m = 1..13, of dimensions 1, 2, 4, 8, 8, 16, 16, 16, 16, 32, 64, 128, 128 "
             "(sixteen times the dimension eight places before); generators symmetric, anticommuting, of square "
             "one; g(x)^2 = Q(x)", ok)
    return ok


def check_one_more_generator_gives_a_global_frame():
    premise("synthesis.strict-completions-exist-exactly-when-the-signature-does-not-jump")
    premise("std-algebra.periodicity")
    ok = True
    for m in EXTENDING_M:
        d, mats = ideal(m + 1)
        ok = ok and d == ideal(m)[0]                       # a module of Cl(m,0) of least dimension
        if m not in DENSE_M:
            continue
        e = pole(mats, m + 1)
        for seed in SEEDS:
            x = sphere_point(seed, m)
            ok = ok and sum(c * c for c in x) == 1
            g = lin(x, mats)
            r = madd(ident(d), mm(g, e))                    # sqrt 2 times R(x)
            ok = ok and mm(r, e) == mm(g, r)                # R E_{m+1} = g(x) R
            ok = ok and mm(transpose(r), r) == mscal(2, ident(d))
            # the frame: R(x) (1 + E_{m+1}) has its columns in the +1 eigenspace of g(x), and rank d/2
            fr = mm(r, madd(ident(d), e))
            ok = ok and mm(g, fr) == fr
            ok = ok and 2 * GA.rank_of_vectors([[F(c) for c in row] for row in transpose(fr)]) == d
        for t in OFF_SPHERE:                                # not off the unit sphere
            g = mscal(t, reference(mats))
            r = madd(ident(d), mm(g, e))
            ok = ok and mm(r, e) != mm(g, r)
    GA.check("the ideal of Cl(m+1,0) has dimension d_m for m = 4, 6, 7, 8, 12; on it, for m = 4, 6, 7, 8: "
             "(1 + g(x)E_{m+1}) E_{m+1} = g(x) (1 + g(x)E_{m+1}) and R^T R = 2 at rational unit x, not off the "
             "sphere; R(x) carries the eigenspace of E_{m+1} onto that of g(x), of rank d/2", ok)
    return ok


def check_symmetric_anticommuting_maps_on_the_least_ideals():
    premise("synthesis.strict-completions-exist-exactly-when-the-signature-does-not-jump")
    expected = [0, 0, 0, 1, 0, 3, 2, 1, 0, 0, 0, 1, 0]
    ok = len(expected) == len(EXTRA_M)
    for m, count in zip(EXTRA_M, expected):
        d, mats = ideal(m)
        ok = ok and count_extra_generators(mats) == count
    GA.check("the symmetric maps anticommuting with every generator of the least ideal of Cl(m,0) form a space "
             "of dimension 0, 0, 0, 1, 0, 3, 2, 1, 0, 0, 0, 1, 0 for m = 1..13", ok)
    return ok


def check_pseudoscalar_repairs_in_even_codimension():
    premise("std-algebra.pseudoscalar-commutation")
    ok = True
    for m in EVEN_M:
        d, mats = ideal(m)
        sps = [signed_perm(e) for e in mats]
        one = [(j, 1) for j in range(d)]
        ps = one
        for s in reversed(sps):
            ps = sp_mul(s, ps)                                   # E_1 ... E_m
        ok = ok and all(sp_mul(ps, s) == sp_negate(sp_mul(s, ps)) for s in sps)      # anticommutes
        symmetric = all(ps[ps[col][0]] == (col, ps[col][1]) for col in range(d))
        antisymmetric = all(ps[ps[col][0]] == (col, -ps[col][1]) for col in range(d))
        if m % 4 == 0:
            ok = ok and symmetric and not antisymmetric and sp_mul(ps, ps) == one
        else:
            ok = ok and antisymmetric and not symmetric and sp_mul(ps, ps) == sp_negate(one)
        if m % 4 == 0 or m not in DENSE_M:
            continue
        # m = 2, 6, 10 on dense matrices: (psi, phi) -> (-I phi, I psi) on two copies
        psd = pseudoscalar(mats, m)
        nul = zero(d)
        ej = blocks(nul, mscal(-1, psd), psd, nul)
        ok = ok and transpose(ej) == ej and mm(ej, ej) == ident(d + d)
        for e in mats:
            e2 = blocks(e, nul, nul, e)
            ok = ok and madd(mm(ej, e2), mm(e2, ej)) == zero(d + d)
        # I carries the +1 eigenspace of g(x) to the -1 eigenspace
        for seed in FEW_SEEDS:
            g = lin(sphere_point(seed, m), mats)
            image = mm(psd, madd(ident(d), g))
            ok = ok and mm(g, image) == mscal(-1, image)
    GA.check("m even: the pseudoscalar anticommutes with the generators; m = 4, 8, 12: symmetric of square one; "
             "m = 2, 6, 10: antisymmetric of square -1, and (psi, phi) -> (-I phi, I psi) is symmetric of square "
             "one on two copies and anticommutes with the generators", ok)
    return ok


def check_clutching_function_is_the_equator_vector_times_the_reference_vector():
    premise("synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two")
    ok = True
    for m in CLUTCH_M:
        d, mats = ideal(m)
        em, e1 = pole(mats, m), reference(mats)
        proj = madd(ident(d), em)                               # twice the projection on P_+
        ok = ok and mm(e1, proj) == mm(msub(ident(d), em), e1)  # E_1 exchanges P_+ and P_-
        for seed in SEEDS:
            x = sphere_point(seed, m)
            g = lin(x, mats)
            pi = madd(ident(d), g)                              # twice pi(x)
            north, south = mm(pi, proj), mm(pi, mm(e1, proj))
            ok = ok and mm(g, north) == north and mm(g, south) == south
            xm = x[m - 1]
            ok = ok and mm(transpose(north), north) == mscal(4 * (1 + xm), proj)
            ok = ok and mm(transpose(south), south) == mscal(4 * (1 - xm), proj)
            u = equator_point(seed, m)
            gu = lin(u, mats)
            gamma = mm(gu, e1)
            ok = ok and mm(gamma, em) == mm(em, gamma) and mm(transpose(gamma), gamma) == ident(d)
            piu = madd(ident(d), gu)
            ok = ok and mm(piu, mm(e1, proj)) == mm(piu, mm(gamma, proj))
    # m = 3: the stored full turn. P_+ of the ideal Cl(3,0)(1 + e3)/2 is spanned by p and e1e2 p.
    d, mats = ideal(3)
    plus = [i for i in range(d) if pole(mats, 3)[i][i] == 1]
    ok = ok and len(plus) == 2
    for (a, b) in CIRCLE_SEEDS:
        c, s = circle_point(a, b)
        gamma = mm(lin([c, s], mats), reference(mats))
        ok = ok and [[gamma[i][j] for j in plus] for i in plus] == [[c, s], [-s, c]]
    # m = 2: the equator is the two points e_1 and -e_1, and the clutching function is 1 and -1
    # and P_+ is a line, so on k copies its determinant at -e_1 is (-1)^k
    d, mats = ideal(2)
    gamma = mm(lin([-1], mats), reference(mats))
    ok = ok and d == 2 and gamma == mscal(-1, ident(d)) and tr(madd(ident(d), pole(mats, d))) == 2
    GA.check("m = 3, 4, 5, 6, 8, 9: frames pi(x)v and pi(x)E_1 v with Gram (1 + x_m)/2 and (1 - x_m)/2; on the "
             "equator the second is the first after g(u)E_1, orthogonal and commuting with E_m; for m = 3 it is "
             "the stored turn [[c, s], [-s, c]]; for m = 2 it is -1 at -e_1", ok)
    return ok


def check_top_power_of_the_maurer_cartan_form():
    premise("std-algebra.pseudoscalar-commutation")
    ok = True
    # in the algebra, at the standard frame u = e_1, a_i = e_{i+1}: omega(a_i) = e_1 e_1 e_{i+1} e_1
    for m in ODD_M:
        n = m - 2
        sign = 1 if m % 4 == 1 else -1
        ok = ok and len(standard_frame_values(m)) == n
        ok = ok and GA.eq(alt_standard(m), GA.scal(sign * factorial(n), equatorial_pseudoscalar(m)))
    # on the modules, at integer frames
    for m in sorted(FRAMES):
        d, mats = ideal(m)
        n = m - 2
        equator = prod(mats[:m - 1])
        sign = 1 if m % 4 == 1 else -1
        for (u, tang) in FRAMES[m]:
            ok = ok and all(sum(x * y for x, y in zip(u, a)) == 0 for a in tang)
            q = sum(x * x for x in u)
            dt = det([list(u)] + [list(a) for a in tang])
            ok = ok and dt != 0
            om = top_power(mats, u, tang)
            coeff = sign * q ** ((n - 1) // 2) * factorial(n) * dt
            ok = ok and om == mscal(coeff, equator)
    # the pinned traces over P_+ at the standard frame
    values = {}
    for m in sorted(FRAMES):
        d, mats = ideal(m)
        u, tang = FRAMES[m][0]
        values[m] = F(twice_trace_on_pole_space(top_power(mats, u, tang), mats, m), 2)
    ok = ok and values == {3: 0, 5: 24, 7: 0, 9: 40320}
    # the other least module (the last idempotent reversed, so I = -1): the opposite numbers
    for m, value in ((5, -24), (9, -40320)):
        d, mats = ideal(m, [1] * (len(IDEM[m]) - 1) + [-1])
        u, tang = FRAMES[m][0]
        ok = ok and twice_trace_on_pole_space(top_power(mats, u, tang), mats, m) == 2 * value
    # at the second frame of m = 5 and of m = 9: Q(u) = 25, determinants -25 and 100
    d, mats = ideal(5)
    u, tang = FRAMES[5][1]
    ok = ok and twice_trace_on_pole_space(top_power(mats, u, tang), mats, 5) == 2 * (-15000)
    d, mats = ideal(9)
    u, tang = FRAMES[9][1]
    ok = ok and twice_trace_on_pole_space(top_power(mats, u, tang), mats, 9) == 2 * 63000000000
    GA.check("alternating product of the Maurer-Cartan values E_1 g(u) g(a_i) E_1 = (-1)^{(m-1)/2} Q(u)^{(m-3)/2} "
             "(m-2)! det(u, a) E_1..E_{m-1}, in Cl(m,0) for m = 3..13 odd and on modules at integer frames; its "
             "trace over P_+ at the standard frame is 0, 24, 0, 40320 for m = 3, 5, 7, 9, and -24, -40320 on the "
             "modules with I = -1", ok)
    return ok


def check_pseudoscalar_trace_in_odd_codimension():
    premise("std-algebra.pseudoscalar-commutation")
    premise("primer.centre")
    premise("synthesis.fixed-form-completion-over-a-ball-exists-iff-the-eigenbundle-is-stably-trivial")
    premise("primer.classification-real-clifford-algebras")
    ok = True
    for m in ODD_M:
        d, mats = ideal(m)
        sps = [signed_perm(e) for e in mats]
        ok = ok and all(s is not None for s in sps)
        one = [(j, 1) for j in range(d)]
        ps = one
        for s in reversed(sps):
            ps = sp_mul(s, ps)                                   # E_1 ... E_m
        ok = ok and all(sp_mul(ps, s) == sp_mul(s, ps) for s in sps)             # central
        square = sp_mul(ps, ps)
        trace = sp_trace(ps)
        twice_trace_plus = trace + sp_trace(sp_mul(pole(sps, m), ps))            # tr((1 + E_m) I)
        if m % 4 == 1:
            ok = ok and square == one and trace == d and twice_trace_plus == d
        else:
            ok = ok and square == [(j, -1) for j in range(d)] and trace == 0 and twice_trace_plus == 0
    # m = 5, 9: the module with I = -1, sums, and the restriction of the ideal of Cl(m+1,0)
    for m, dim in ((5, 8), (9, 16)):
        d, mats = ideal(m)
        ok = ok and d == dim
        ps = pseudoscalar(mats, m)
        ok = ok and transpose(ps) == ps and ps == ident(d)
        ok = ok and twice_trace_on_pole_space(ps, mats, m) == dim
        d2, mats2 = ideal(m, [1] * (len(IDEM[m]) - 1) + [-1])
        ps2 = pseudoscalar(mats2, m)
        ok = ok and d2 == dim and ps2 == mscal(-1, ident(d2))
        ok = ok and twice_trace_on_pole_space(ps2, mats2, m) == -dim
        # reversing every vector exchanges the two: the pseudoscalar of the reversed module is minus one
        ok = ok and pseudoscalar([mscal(-1, e) for e in mats], m) == mscal(-1, ident(d))
        # the ideal of Cl(m+1,0), of dimension 2 d_m: the pseudoscalar of Cl(m,0) has trace zero on it and on P_+,
        # and E_{m+1} anticommutes with it
        d3, mats3 = ideal(m + 1)
        ps3 = pseudoscalar(mats3, m)
        ok = ok and d3 == dim + dim and tr(ps3) == 0 and twice_trace_on_pole_space(ps3, mats3, m) == 0
        ok = ok and madd(mm(ps3, mats3[m]), mm(mats3[m], ps3)) == zero(d3)
        ok = ok and count_extra_generators(mats) == 0
    # m = 1: the two modules are e_1 = 1 and e_1 = -1 on a line
    d, mats = ideal(1)
    d2, mats2 = ideal(1, [-1])
    ok = ok and reference(mats) == [[1]] and reference(mats2) == [[-1]]
    GA.check("m odd: the pseudoscalar is central; m = 5, 9, 13: of square one, trace d_m, trace d_m/2 over P_+; "
             "m = 3, 7, 11: of square -1 and trace 0; for m = 5, 9 the second ideal has I = -1 and the ideal of "
             "Cl(m+1,0), of dimension 2 d_m, has trace 0", ok)
    return ok


def check_trace_identities_behind_the_homotopy_invariance():
    ok = True
    one = ident(len(SAMPLE_B))
    # (i) the trace of an alternating product of an even number of matrices vanishes; of an odd number it need not
    for fam in FAMILIES_EVEN:
        ok = ok and tr(alt_product(fam, one)) == 0
    ok = ok and [tr(alt_product(fam, one)) for fam in FAMILIES_ODD] == [F(-87, 5), F(-11371, 16)]
    # (ii) B after the first factor against B in front: equal traces for an odd number of factors (so the
    # commutator [omega, eta] contributes nothing), opposite for an even number
    for fam in FAMILIES_ODD:
        ok = ok and tr(alt_insert(fam, [SAMPLE_B] * len(fam), AFTER_FIRST)) \
            == tr(alt_insert(fam, [SAMPLE_B] * len(fam), IN_FRONT))
    for fam in FAMILIES_EVEN:
        ok = ok and tr(alt_insert(fam, [SAMPLE_B] * len(fam), AFTER_FIRST)) \
            == -tr(alt_insert(fam, [SAMPLE_B] * len(fam), IN_FRONT))
    # (iii) a second one-form (values SAMPLE_C) in each of the three places of a product of three one-forms:
    # the three traces agree, so the derivative of the trace of the cube is three times one of them
    traces = [tr(alt_slot(TRIPLE, SAMPLE_C, place)) for place in range(len(SAMPLE_C))]
    ok = ok and traces == [F(-299, 15), F(-299, 15), F(-299, 15)]
    # for two one-forms the two places differ by the sign
    ok = ok and [tr(alt_slot(PAIR, SAMPLE_C[:len(PAIR)], place)) for place in range(len(PAIR))] == [F(8, 3), F(-8, 3)]
    ok = ok and tr(alt_insert(TRIPLE, [SAMPLE_B], IN_FRONT)) == -58
    GA.check("rational matrices: an even alternating product has trace zero; B after the first factor or in "
             "front of an odd alternating product gives the same trace (opposite for an even one); a second "
             "one-form in any of the three places of a triple product gives the same trace", ok)
    return ok
