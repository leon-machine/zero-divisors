"""synthesis.totally-singular-codes-of-blades-atoms-corners-and-the-clock-over-the-dyadic-ring: exact checks.

Blades e_S of Cl(p,q) are indexed by subsets S of the n directions, stored as bitmasks (the positive
directions first).  q(S) = 1 iff e_S^2 = -1 and b(S,T) = 1 iff e_S, e_T anticommute; a code is a linear
subspace of F_2^n and it is totally singular when q vanishes on it.  Everything is exact: integers for the
forms over F_2, Fractions (GA.py) for the algebra, integers modulo 5 for the one example over Z/5.
(1) Codes: for every subspace of F_2^n in the 14 signatures with n <= 4, "q vanishes" is "all blades square
    to 1", and then the blades commute; the products of the (1 + chi_i b_i)/2 are orthogonal idempotents of
    sum 1 with all coefficients +-2^-m.
(2) The coset lemma and the table: for all 44 signatures with n <= 8 the Gauss sum is the stored value, the sum
    over C^perp equals it for every totally singular code (all of them for n <= 6), and every maximal code has
    the dimension m and the kernel dimension d forced by the Gauss sum, with an anisotropic quotient.
(3) Corners and matrix units: in the 20 signatures with n <= 5 the corner of an atom of a maximal code has
    the multiplication table of Cl(0,d); the elements g c g'^-1 are 2^n elements with dyadic coefficients and
    a determinant that is a power of two, and they multiply as matrix units.
(4) Primitivity and scalar parts: Cl(0,1) and Cl(0,2) have no idempotent but 0, 1 on a grid of quarter
    integers, Cl(0,1) over Z/5 has one, and over Z/3 Cl(0,1) has none while Cl(0,2) has twelve; every idempotent of Cl(1,1), Cl(2,0), Cl(1,0) on the grid has scalar
    part 0, 1/2 or 1; conjugated sums of r atoms of Cl(2,2) have scalar part r/4.
(5) Even codes: the maximal dimension of a totally singular code of even sets, for all 44 signatures, with
    half dimension exactly when p - q = 0 mod 8; the thirty doubly-even self-dual codes of length eight among
    the 270 maximal codes of Cl(8,0); the sixteen atoms of one of them in Cl(8,0).
"""
from fractions import Fraction as F
from itertools import product

import GA
from tp_premise import premise

BASE = "synthesis.signed-directions-and-the-integer-clifford-algebra"


# --- F_2 side -------------------------------------------------------------------------------
def popcount(x):
    return bin(x).count("1")


def signatures(nmax):
    return [(p, n - p) for n in range(1, nmax + 1) for p in range(n, -1, -1)]


def closed_forms(p, q):
    """The stored forms: q(S) = C(|S|,2) + |S cap N|, b(S,T) = |S||T| + |S cap T| (mod 2)."""
    n = p + q
    neg = sum(1 << i for i in range(p, n))
    qv = [(popcount(s) * (popcount(s) - 1) // 2 + popcount(s & neg)) % 2 for s in range(2 ** n)]

    def bf(s, t):
        return (popcount(s) * popcount(t) + popcount(s & t)) % 2
    return qv, bf


def span(gens):
    out = [0]
    for g in gens:
        if g not in out:
            out = out + [x ^ g for x in out]
    return out


def all_subspaces(n):
    """Every linear subspace of F_2^n, as frozensets, by dimension."""
    levels = [{frozenset([0])}]
    for _ in range(n):
        nxt = set()
        for C in levels[-1]:
            for s in range(1, 2 ** n):
                if s not in C:
                    nxt.add(frozenset(C | {x ^ s for x in C}))
        levels.append(nxt)
    return [C for L in levels for C in L]


def singular_codes(vectors, qv, bf):
    """Every totally singular code inside the given set of vectors (a subspace), by dimension."""
    sing = [s for s in vectors if s and qv[s] == 0]
    levels = [{frozenset([0])}]
    while True:
        nxt = set()
        for C in levels[-1]:
            for s in sing:
                if s not in C and all(bf(s, c) == 0 for c in C):
                    nxt.add(frozenset(C | {x ^ s for x in C}))
        if not nxt:
            return levels
        levels.append(nxt)


def greedy_codes(vectors, qv, bf):
    """Maximal totally singular codes grown from every singular starting vector, in two orders."""
    sing = [s for s in vectors if s and qv[s] == 0]
    out = set()
    for order in (sing, sing[::-1]):
        for first in [None] + order:
            C = [0]
            for s in ([first] if first else []) + order:
                if s not in C and all(bf(s, c) == 0 for c in C):
                    C = C + [x ^ s for x in C]
            out.add(frozenset(C))
    return out


def is_maximal(C, vectors, qv, bf):
    return not any(s not in C and qv[s] == 0 and all(bf(s, c) == 0 for c in C) for s in vectors)


def perp(C, vectors, bf):
    return [t for t in vectors if all(bf(t, c) == 0 for c in C)]


def dim(C):
    return len(C).bit_length() - 1


def basis_of(C):
    out, sp = [], [0]
    for s in sorted(C):
        if s not in sp:
            out.append(s)
            sp = sp + [x ^ s for x in sp]
    return out


# --- algebra side ---------------------------------------------------------------------------
def blade(mask, n):
    return {tuple(i for i in range(n) if mask >> i & 1): F(1)}


def mask_of(b):
    return sum(1 << i for i in b)


def ga_forms(p, q):
    """q and b read from the GA products of the blades."""
    n = p + q
    S = GA.sig(p, q)
    bl = [blade(s, n) for s in range(2 ** n)]
    qv = []
    for s in range(2 ** n):
        sq = GA.mul(bl[s], bl[s], S)
        assert list(sq) == [()] and sq[()] in (1, -1)
        qv.append(0 if sq[()] == 1 else 1)
    bt = [[0 if GA.commutes(bl[s], bl[t], S) else 1 for t in range(2 ** n)] for s in range(2 ** n)]
    return qv, bt


def atoms_of(basis, n, S, half):
    """chi (a bitmask of the minus signs) -> the product of the half (1 + chi_i b_i)."""
    out = {}
    for chi in range(2 ** len(basis)):
        P = GA.sc(1)
        for i, s in enumerate(basis):
            sign = -1 if chi >> i & 1 else 1
            P = GA.mul(P, GA.scal(half, GA.add(GA.sc(1), GA.scal(sign, blade(s, n)))), S)
        out[chi] = P
    return out


def blade_inverse(mask, n, S):
    b = blade(mask, n)
    return GA.scal(1 / GA.mul(b, b, S)[()], b)


def det_exact(M):
    M = [row[:] for row in M]
    size, d = len(M), F(1)
    for c in range(size):
        piv = next((r for r in range(c, size) if M[r][c] != 0), None)
        if piv is None:
            return F(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, size):
            if M[r][c] != 0:
                f = M[r][c] / M[c][c]
                for k in range(c, size):
                    M[r][k] -= f * M[c][k]
    return d


def is_power_of_two(x):
    x = abs(F(x))
    a, b = x.numerator, x.denominator
    return a > 0 and a & (a - 1) == 0 and b & (b - 1) == 0


def is_dyadic(x):
    return all(c.denominator & (c.denominator - 1) == 0 for c in x.values())


def grid_elements(n, grid):
    blades = GA.all_blades(n)
    for coeffs in product(grid, repeat=len(blades)):
        yield {b: c for b, c in zip(blades, coeffs) if c != 0}


SIGS4 = signatures(4)
SIGS5 = signatures(5)
SIGS8 = signatures(8)
QUARTERS = [F(k, 4) for k in range(-4, 5)]


def check_totally_singular_codes_are_the_commuting_square_one_blades_and_give_idempotents():
    premise(BASE)
    codes = atoms = 0
    for p, q in SIGS4:
        n, S = p + q, GA.sig(p, q)
        qv, bt = ga_forms(p, q)
        cq, cb = closed_forms(p, q)
        assert qv == cq and all(bt[s][t] == cb(s, t) for s in range(2 ** n) for t in range(2 ** n))
        for C in all_subspaces(n):
            singular = all(qv[s] == 0 for s in C)
            square_one = all(GA.mul(blade(s, n), blade(s, n), S) == GA.sc(1) for s in C)
            assert singular == square_one
            if not singular:
                continue
            # q = 0 on a subspace forces b = 0 on it: the blades commute
            assert all(GA.commutes(blade(s, n), blade(t, n), S) for s in C for t in C)
            basis = basis_of(C)
            m = len(basis)
            A = atoms_of(basis, n, S, F(1, 2))
            assert len(A) == 2 ** m
            for chi, P in A.items():
                assert GA.eq(GA.mul(P, P, S), P)
                assert set(mask_of(b) for b in P) == set(C)
                assert all(abs(c) * 2 ** m == 1 for c in P.values())
                assert all(GA.is_zero(GA.mul(P, A[other], S)) for other in A if other != chi)
            assert GA.eq(GA.add(*A.values()), GA.sc(1))
            codes += 1
            atoms += 2 ** m
    assert len(SIGS4) == 14 and codes == 78 and atoms == 170
    return True


def check_gauss_sum_over_the_quotient_fixes_dimension_and_kernel_for_all_signatures_to_eight():
    premise(BASE)
    seen = lemma_cases = 0
    for p, q in SIGS8:
        n = p + q
        qv, bf = closed_forms(p, q)
        V = list(range(2 ** n))
        G = sum(1 - 2 * x for x in qv)
        r = (p - q) % 8
        # the stored values of the Gauss sum, and the table they force
        if r in (0, 2):
            stored, m, d, in_radical = 2 ** (n // 2), n // 2, 0, 0
        elif r in (4, 6):
            stored, m, d, in_radical = -2 ** (n // 2), n // 2 - 1, 2, 0
        elif r == 1:
            stored, m, d, in_radical = 2 ** ((n + 1) // 2), (n + 1) // 2, 0, 1
        elif r == 5:
            stored, m, d, in_radical = -2 ** ((n + 1) // 2), (n - 1) // 2, 2, 1
        else:
            stored, m, d, in_radical = 0, (n - 1) // 2, 1, 0
        assert G == stored
        if n <= 6:
            levels = singular_codes(V, qv, bf)
            every = [C for L in levels for C in L]
            for C in every:                      # the coset lemma, for every totally singular code
                Cp = perp(C, V, bf)
                assert all(qv[t ^ c] == qv[t] for t in Cp for c in C)
                assert G == sum(1 - 2 * qv[t] for t in Cp)
                lemma_cases += 1
            maximal = [C for C in every if is_maximal(C, V, qv, bf)]
            assert set(maximal) == levels[-1]
        else:
            maximal = greedy_codes(V, qv, bf)
            assert all(is_maximal(C, V, qv, bf) for C in maximal)
        full = 2 ** n - 1
        for C in maximal:
            Cp = perp(C, V, bf)
            assert dim(C) == m and len(Cp) == len(C) * 2 ** d
            assert all(qv[t] == 1 for t in Cp if t not in C)          # the quotient is anisotropic
            gbar = (1, 0, -2)[d]
            assert G == len(C) * gbar
            assert (n % 2 == 1 and full in C) == (in_radical == 1)
            assert n == 2 * m + d - in_radical
        seen += 1
    assert seen == 44 and lemma_cases == 1069
    return True


def check_corner_of_an_atom_is_cl_zero_d_and_matrix_units_form_a_dyadic_basis():
    premise(BASE)
    rows = {}
    for p, q in SIGS5 + [(3, 3), (2, 4)]:
        n, S = p + q, GA.sig(p, q)
        qv, bf = closed_forms(p, q)
        V = list(range(2 ** n))
        C = sorted(greedy_codes(V, qv, bf), key=sorted)[0]
        basis = basis_of(C)
        m = len(basis)
        A = atoms_of(basis, n, S, F(1, 2))
        P0 = A[0]
        Cp = perp(C, V, bf)
        for t in V:                               # the corner: Pi e_T Pi = e_T Pi on C^perp, else 0
            z = GA.mul(GA.mul(P0, blade(t, n), S), P0, S)
            assert GA.eq(z, GA.mul(blade(t, n), P0, S)) if t in Cp else GA.is_zero(z)
        reps, covered = [], set()
        for t in Cp:
            if t not in covered:
                reps.append(t)
                covered |= {t ^ c for c in C}
        d = len(reps).bit_length() - 1
        assert len(reps) == 2 ** d and d in (0, 1, 2)
        rows[(p, q)] = (m, len(reps))
        # the corner has the multiplication table of Cl(0,d): generators of square -Pi that anticommute
        gens = [GA.mul(blade(t, n), P0, S) for t in reps[1:d + 1]]
        Sd = GA.sig(0, d)
        corner = {}
        for mask in range(2 ** d):
            x = P0
            for i in range(d):
                if mask >> i & 1:
                    x = GA.mul(x, gens[i], S)
            corner[mask] = x
        vectors = [[x.get(b, F(0)) for b in GA.all_blades(n)] for x in corner.values()]
        assert GA.rank_of_vectors(vectors) == 2 ** d
        for a in range(2 ** d):
            for b in range(2 ** d):
                (bl, sign), = GA.mul(blade(a, d), blade(b, d), Sd).items()
                assert GA.eq(GA.mul(corner[a], corner[b], S), GA.scal(sign, corner[mask_of(bl)]))
        if n > 5:
            continue
        # conjugation by blades permutes the atoms: one orbit, or two when the pseudoscalar is in C
        def character(t):
            return sum(bf(t, s) << i for i, s in enumerate(basis))
        for t in V:
            moved = GA.mul(GA.mul(blade(t, n), P0, S), blade_inverse(t, n, S), S)
            assert GA.eq(moved, A[character(t)])
        g = {}
        for t in V:
            if character(t) not in g:
                g[character(t)] = t
        orbit = sorted(g)
        blocks = 2 if (2 ** n - 1) in C else 1
        assert len(orbit) * blocks == 2 ** m
        starts = [0] if blocks == 1 else [0, min(set(A) - set(orbit))]
        units = []
        for start in starts:                      # the corner of each block, on the atom A[start]
            block = {}
            for c in range(2 ** d):
                x = A[start]
                for i in range(d):
                    if c >> i & 1:
                        x = GA.mul(x, GA.mul(blade(reps[i + 1], n), A[start], S), S)
                block[c] = x
            for s in orbit:
                for s2 in orbit:
                    for c in range(2 ** d):
                        el = GA.mul(GA.mul(blade(g[s], n), block[c], S), blade_inverse(g[s2], n, S), S)
                        units.append(((start, s, s2, c), el))
        assert len(units) == 2 ** n and all(is_dyadic(el) for _, el in units)
        det = det_exact([[el.get(b, F(0)) for b in GA.all_blades(n)] for _, el in units])
        assert det != 0 and is_power_of_two(det)
        if n <= 4:
            table = dict(units)
            for (b1, s, s2, c1), e1 in units:
                for (b2, r, r2, c2), e2 in units:
                    prod = GA.mul(e1, e2, S)
                    if b1 != b2 or s2 != r:
                        assert GA.is_zero(prod)
                    else:
                        (bl, sign), = GA.mul(blade(c1, d), blade(c2, d), Sd).items()
                        assert GA.eq(prod, GA.scal(sign, table[(b1, s, r2, mask_of(bl))]))
    # the table of the stored theorem on weights (its clause (i)): m and the corner's dimension
    stored = [((1, 1), (1, 1)), ((2, 0), (1, 1)), ((2, 2), (2, 1)), ((3, 3), (3, 1)),
              ((3, 0), (1, 2)), ((0, 2), (0, 4)), ((1, 3), (1, 4)), ((2, 4), (2, 4))]
    assert all(rows[sig] == val for sig, val in stored)
    assert len(rows) == 22
    return True


def check_primitive_needs_an_ordered_field_and_scalar_parts_are_multiples_of_the_atom_weight():
    premise(BASE)
    # Cl(0,1) and Cl(0,2) on the grid of quarter integers: no idempotent but 0 and 1
    for d in (1, 2):
        Sd = GA.sig(0, d)
        found = [x for x in grid_elements(d, QUARTERS) if GA.eq(GA.mul(x, x, Sd), x)]
        assert sorted(found, key=len) == [{}, GA.sc(1)]
    # over Z/5, where 2^2 = -1, Cl(0,1) has the idempotent 3 + e_1 = (1 + 2 e_1)/2
    x = {(): F(3), (0,): F(1)}
    sq = GA.mul(x, x, GA.sig(0, 1))
    assert all((sq.get(b, F(0)) - x[b]) % 5 == 0 for b in x) and set(sq) == set(x)
    assert (2 * 2 + 1) % 5 == 0 and (2 * 3 - 1) % 5 == 0
    # over Z/3, where -1 is not a square, Cl(0,1) has no idempotent but 0, 1 and Cl(0,2) has twelve others
    assert all((a * a + 1) % 3 != 0 for a in range(3))
    mod3 = []
    for d in (1, 2):
        Sd = GA.sig(0, d)
        found = 0
        for x in grid_elements(d, [F(0), F(1), F(2)]):
            sq = GA.mul(x, x, Sd)
            found += all((sq.get(b, F(0)) - x.get(b, F(0))) % 3 == 0 for b in GA.all_blades(d))
        mod3.append(found)
    assert mod3 == [2, 14]
    x = {(): F(2), (0,): F(2), (1,): F(2)}
    sq = GA.mul(x, x, GA.sig(0, 2))
    assert all((sq.get(b, F(0)) - x.get(b, F(0))) % 3 == 0 for b in GA.all_blades(2))
    # scalar parts on the grid: m = 1 in Cl(1,1), Cl(2,0), Cl(1,0)
    counts = []
    for p, q in ((1, 1), (2, 0), (1, 0)):
        S = GA.sig(p, q)
        idem = [x for x in grid_elements(p + q, QUARTERS) if GA.eq(GA.mul(x, x, S), x)]
        proper = [x for x in idem if x != {} and x != GA.sc(1)]
        assert all(x.get((), F(0)) * 2 == 1 for x in proper)
        counts.append(len(proper))
    assert counts == [60, 60, 2]
    # a boosted idempotent of Cl(1,1), not of code form
    S = GA.sig(1, 1)
    E = {(): F(1, 2), (0,): F(5, 8), (1,): F(3, 8)}
    assert GA.eq(GA.mul(E, E, S), E) and E[()] * 2 == 1
    # sums of r atoms of the maximal code of Cl(2,2), conjugated by an invertible element: scalar part r/4
    S = GA.sig(2, 2)
    qv, bf = closed_forms(2, 2)
    C = sorted(greedy_codes(list(range(16)), qv, bf), key=sorted)[0]
    A = atoms_of(basis_of(C), 4, S, F(1, 2))
    y, yinv = GA.sc(1), GA.sc(1)
    for a, b, mask in ((F(1), F(1, 2), 1), (F(2), F(1, 3), 6), (F(1), F(3), 11)):
        B = blade(mask, 4)
        factor = GA.add(GA.sc(a), GA.scal(b, B))
        norm = a * a - b * b * GA.mul(B, B, S)[()]
        y = GA.mul(y, factor, S)
        yinv = GA.mul(GA.scal(1 / norm, GA.add(GA.sc(a), GA.scal(-b, B))), yinv, S)
    assert GA.eq(GA.mul(y, yinv, S), GA.sc(1)) and len(y) == 8
    for r in range(5):
        E = GA.add(*[A[chi] for chi in range(r)]) if r else {}
        E = GA.mul(GA.mul(y, E, S), yinv, S)
        assert GA.eq(GA.mul(E, E, S), E) and E.get((), F(0)) * 4 == r
        assert r != 1 or any(abs(c) * 4 != 1 for c in E.values())      # not an atom of a code
    return True


def check_even_codes_of_half_dimension_exist_exactly_at_clock_position_zero_and_the_length_eight_code():
    premise(BASE)
    half = []
    for p, q in SIGS8:
        n = p + q
        qv, bf = closed_forms(p, q)
        qopp, _ = closed_forms(q, p)
        E = [s for s in range(2 ** n) if popcount(s) % 2 == 0]
        GE = sum(1 - 2 * qv[s] for s in E)
        assert 2 * GE == sum(1 - 2 * x for x in qv) + sum(1 - 2 * x for x in qopp)
        r = (p - q) % 8
        if n % 2 == 0:
            m = {0: n // 2, 4: n // 2 - 1, 2: (n - 2) // 2, 6: (n - 2) // 2}[r]
            stored = {0: 2 ** (n // 2), 4: -2 ** (n // 2), 2: 0, 6: 0}[r]
        else:
            m = (n - 1) // 2 if r in (1, 7) else (n - 3) // 2
            stored = 2 ** ((n - 1) // 2) if r in (1, 7) else -2 ** ((n - 1) // 2)
        assert GE == stored
        maximal = singular_codes(E, qv, bf)[-1] if n <= 6 else greedy_codes(E, qv, bf)
        assert all(is_maximal(C, E, qv, bf) and dim(C) == m for C in maximal)
        if 2 * m == n:
            half.append((p, q))
    assert half == [(p, q) for p, q in SIGS8 if (p - q) % 8 == 0]
    assert half == [(1, 1), (2, 2), (3, 3), (8, 0), (4, 4), (0, 8)]
    # length eight, definite signature: the doubly-even self-dual codes
    qv, bf = closed_forms(8, 0)
    E = [s for s in range(256) if popcount(s) % 2 == 0]
    assert all(qv[s] == (popcount(s) // 2) % 2 for s in E)
    top = singular_codes(E, qv, bf)[-1]
    every = singular_codes(list(range(256)), qv, bf)[-1]
    assert len(top) == 30 and len(every) == 270 and top == {C for C in every if C <= set(E)}
    for C in top:
        weights = sorted(popcount(s) for s in C)
        assert weights == [0] + [4] * 14 + [8]
        assert all(popcount(s & t) % 2 == 0 for s in C for t in C)          # self-orthogonal, dimension n/2
    hamming = frozenset(span([0b00001111, 0b00110011, 0b01010101, 0b11111111]))
    assert hamming in top
    # its sixteen atoms in Cl(8,0)
    S = GA.sig(8, 0)
    A = atoms_of(basis_of(hamming), 8, S, F(1, 2))
    assert len(A) == 16
    plus = 0
    for chi, P in A.items():
        assert GA.eq(GA.mul(P, P, S), P)
        assert len(P) == 16 and all(abs(c) * 16 == 1 for c in P.values())
        assert all(GA.is_zero(GA.mul(P, A[other], S)) for other in A if other > chi)
        w = GA.mul(blade(255, 8), P, S)
        assert GA.eq(w, P) or GA.eq(w, GA.neg(P))
        plus += GA.eq(w, P)
    assert plus == 8 and GA.eq(GA.add(*A.values()), GA.sc(1))
    P0 = A[0]
    nonzero = 0
    for t in range(256):                          # the corner is spanned by the atom itself
        z = GA.mul(GA.mul(P0, blade(t, 8), S), P0, S)
        if not GA.is_zero(z):
            assert GA.eq(z, P0) or GA.eq(z, GA.neg(P0))
            nonzero += 1
    assert nonzero == 16
    # the same sixteen sets are a code in (0,8) and in (4,4), where the last four directions are negative
    for p, q in ((0, 8), (4, 4)):
        q2, _ = closed_forms(p, q)
        assert all(q2[s] == 0 for s in hamming)
    return True
