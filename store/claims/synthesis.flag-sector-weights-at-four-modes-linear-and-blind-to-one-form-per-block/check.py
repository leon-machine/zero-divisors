"""Flag-sector weights at four modes: exact checks.

Cl_Q(l,l) of l modes with e_j (square +1) at index j and f_j (square -1) at index l + j; the dagger sends a
blade to its inverse; v_j = (e_j + f_j)/2 creates and w_j = (e_j - f_j)/2 annihilates; P_0 is the product of
the w_j v_j and s_I = v_I P_0.  A mode is a pair (u, u') with u in V_+ = span(e_j), u' in V_- = span(f_j),
Q(u) = -Q(u') = c; its bivector is u u'/c.  A flag is l pairwise orthogonal modes; its atoms are the products
of the (1 +- u u'/c)/2.  Fraction arithmetic only.

(i), (ii)  the atoms are balanced (as many e as f in every blade) and span 20 of 20 at three modes and 70 of
           72 at four; the two unseen self-adjoint even elements are B_+ = e1e2e3e4 and B_- = f1f2f3f4;
(iii)      the functionals <(1 + c B_-) x>_0 have the flag-sector weights of the trace and are not positive
           for |c| > 1;
(iv)       the geometry used by the gluing (the stored statement for three modes is applied on the flags
           through each mode): a mode cuts a block into two four-spaces that are null for the form of B_-,
           two orthogonal modes cut out a plane, every plane of the reference four-space is cut out by a
           null vector (a finite identity), and the complement of a mode is similar to three modes;
(v)        the incidence lemma on a finite family.
"""
from fractions import Fraction as F
from itertools import combinations, product

import GA
from tp_premise import premise

ONE = GA.sc(F(1))
HALF = F(1, 2)

# ---------------------------------------------------------------------------------------------------------
# sample data (module level)
# ---------------------------------------------------------------------------------------------------------
# reflections of the standard frame of V_-; the frame of V_+ stays standard
REFLECTIONS3 = [[], [(1, 1, 0)], [(1, 1, 1)], [(1, 2, 3)]]
REFLECTIONS4 = [[], [(1, 1, 0, 0)], [(1, 1, 1, 0)], [(1, 2, 3, 0)], [(1, 1, 1, 1)], [(1, 2, 0, 1)], [(0, 0, 1, 2)],
                [(1, 0, 2, 0), (1, 1, 1, 1)], [(1, 0, 0, 2), (0, 2, 1, 0)]]
# a flag whose modes have Q(u) = 2, not a square
SKEW_FRAME = [(1, 1, 0, 0), (1, -1, 0, 0), (0, 0, 1, 1), (0, 0, 1, -1)]
# modes (u, u') of four modes with Q(u) = -Q(u')
MODES4 = [((1, 0, 0, 0), (1, 0, 0, 0)), ((1, 1, 0, 0), (1, 0, 1, 0)), ((1, 2, 2, 0), (0, 0, 0, 3)),
          ((1, 1, 1, 1), (2, 0, 0, 0)), ((3, 4, 0, 0), (0, 5, 0, 0)), ((1, 2, 0, 2), (2, 2, 1, 0))]
ORTHOGONAL_PAIRS = [(((1, 0, 0, 0), (1, 0, 0, 0)), ((0, 1, 0, 0), (0, 0, 1, 0))),
                    (((1, 1, 0, 0), (1, 0, 1, 0)), ((1, -1, 0, 0), (1, 0, -1, 0))),
                    (((1, 2, 2, 0), (0, 0, 0, 3)), ((2, -1, 0, 0), (1, 2, 0, 0)))]
# planes of the reference four-space L = span(s_{}, s_12, s_13, s_23), by two coordinate vectors
PLANES = [((1, 0, 0, 0), (0, 1, 0, 0)), ((1, 1, 0, 0), (0, 1, 2, 0)), ((1, 2, 3, 4), (0, 1, -1, 2)),
          ((1, 0, 1, 0), (0, 1, 0, 3)), ((2, 1, 0, 1), (1, 0, 0, -1))]
# the null vector that cuts out the plane of two basis vectors of L: (kind, mode, sign), kind 0 for the
# annihilator w_mode and 1 for the creator v_mode (modes counted from 0)
KLEIN = {(0, 1): (0, 2, 1), (0, 2): (0, 1, -1), (0, 3): (0, 0, 1), (1, 2): (1, 0, -1), (1, 3): (1, 1, -1),
         (2, 3): (1, 2, -1)}
QUATERNION_SAMPLES = [(1, 1, 0, 0), (1, 2, 0, 2), (3, 4, 0, 0), (1, 1, 1, 1), (2, 0, 1, 5)]
PURE = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (0, 1, 2, -1)]


# ---------------------------------------------------------------------------------------------------------
# the algebra
# ---------------------------------------------------------------------------------------------------------
def prod(sq, *xs):
    out = ONE
    for x in xs:
        out = GA.mul(out, x, sq)
    return out


def dagger(x, sq):
    out = {}
    for b, c in x.items():
        g = len(b)
        s = F(-1) ** (g * (g - 1) // 2)
        for k in b:
            s *= sq[k]
        out[b] = s * c
    return out


def vector(coeffs, offset):
    out = {}
    for i, c in enumerate(coeffs):
        if c:
            out = GA.add(out, GA.scal(F(c), GA.gen(offset + i)))
    return out


def norm2(c):
    return sum(F(x) * F(x) for x in c)


def reflect(x, a):
    xa = sum(F(p) * F(q) for p, q in zip(x, a))
    return [F(p) - 2 * xa / norm2(a) * F(q) for p, q in zip(x, a)]


def frame(count, reflections):
    fr = [[F(int(i == j)) for j in range(count)] for i in range(count)]
    for a in reflections:
        fr = [reflect(x, a) for x in fr]
    return fr


def mode_bivector(count, u, up):
    """u u'/c for a mode; raises if Q(u) != -Q(u')."""
    sq = GA.sig(count, count)
    c = norm2(u)
    if c == 0 or norm2(up) != c:
        raise ValueError("not a mode")
    return GA.scal(1 / c, GA.mul(vector(u, 0), vector(up, count), sq))


def flag_atoms(count, us, ups):
    """the 2^count atoms of the flag with modes (us[i], ups[i]), and whether its bivectors are self-adjoint,
    square to 1 and commute (so that the atoms are pairwise orthogonal self-adjoint idempotents)."""
    sq = GA.sig(count, count)
    for i, j in combinations(range(count), 2):
        if sum(F(a) * F(b) for a, b in zip(us[i], us[j])) != 0:
            raise ValueError("modes not orthogonal")
        if sum(F(a) * F(b) for a, b in zip(ups[i], ups[j])) != 0:
            raise ValueError("modes not orthogonal")
    bs = [mode_bivector(count, u, up) for u, up in zip(us, ups)]
    good = all(GA.eq(GA.mul(b, b, sq), ONE) and GA.eq(dagger(b, sq), b) for b in bs)
    good = good and all(GA.commutes(bs[i], bs[j], sq) for i, j in combinations(range(count), 2))
    prods = {}
    for k in range(count + 1):
        for t in combinations(range(count), k):
            prods[t] = prod(sq, *[bs[i] for i in t])
    atoms = []
    for signs in product((1, -1), repeat=count):
        a = {}
        for t, p in prods.items():
            s = 1
            for i in t:
                s *= signs[i]
            a = GA.add(a, GA.scal(F(s, 2 ** count), p))
        atoms.append({b: c for b, c in a.items() if c != 0})
    return atoms, good


def flags(count):
    refl = REFLECTIONS3 if count == len(REFLECTIONS3[1][0]) else REFLECTIONS4
    out = [(frame(count, []), frame(count, r)) for r in refl]
    if count == len(SKEW_FRAME):
        out.append((SKEW_FRAME, SKEW_FRAME))
    return out


def bidegree(blade, count):
    k = sum(1 for i in blade if i < count)
    return k, len(blade) - k


def sparse_rank(vectors):
    """rank of a list of sparse vectors (dicts from keys to Fractions)."""
    pivots, rank = {}, 0
    for v in vectors:
        v = dict(v)
        while v:
            c = min(v)
            if c in pivots:
                r = pivots[c]
                fac = v[c] / r[c]
                for k, x in r.items():
                    nv = v.get(k, 0) - fac * x
                    if nv == 0:
                        v.pop(k, None)
                    else:
                        v[k] = nv
            else:
                pivots[c] = v
                rank += 1
                break
    return rank


def span_data(count):
    """numbers describing the span of the atoms of the sample flags of `count` modes."""
    sq = GA.sig(count, count)
    blades = GA.all_blades(2 * count)
    selfadjoint_even = sum(1 for b in blades if len(b) % 2 == 0 and dagger({b: F(1)}, sq)[b] == 1)
    balanced = sum(1 for b in blades if bidegree(b, count)[0] == bidegree(b, count)[1])
    b_plus = {tuple(range(count)): F(1)}
    b_minus = {tuple(range(count, 2 * count)): F(1)}
    atoms, unbalanced, seen, bad_flags = [], 0, 0, 0
    for us, ups in flags(count):
        fa, good = flag_atoms(count, us, ups)
        good = good and GA.eq(GA.add(*fa), ONE)
        for a in fa:
            unbalanced += sum(1 for b in a if bidegree(b, count)[0] != bidegree(b, count)[1])
            for big in (b_plus, b_minus):
                if GA.mul(big, a, sq).get((), 0) != 0:
                    seen += 1
        bad_flags += 0 if good else 1
        atoms += fa
    return {"flags": len(flags(count)), "atoms": len(atoms), "rank": sparse_rank(atoms),
            "selfadjoint_even": selfadjoint_even, "balanced": balanced, "unbalanced": unbalanced, "seen": seen,
            "bad_flags": bad_flags}


# ---------------------------------------------------------------------------------------------------------
# the left ideal of four modes
# ---------------------------------------------------------------------------------------------------------
def ideal(count):
    sq = GA.sig(count, count)
    v = [GA.scal(HALF, GA.add(GA.gen(j), GA.gen(count + j))) for j in range(count)]
    w = [GA.scal(HALF, GA.sub(GA.gen(j), GA.gen(count + j))) for j in range(count)]
    p0 = ONE
    for j in range(count):
        p0 = prod(sq, p0, w[j], v[j])
    subsets = [s for k in range(count + 1) for s in combinations(range(count), k)]
    subsets = [s for s in subsets if len(s) % 2 == 0] + [s for s in subsets if len(s) % 2 == 1]
    s = [prod(sq, *([v[j] for j in sub] + [p0])) for sub in subsets]
    return sq, v, w, p0, subsets, s


def coords(y, s, scale):
    """coordinates of an element of the ideal on the s_I: scale * <s_I^dagger y>_0, the dagger being the
    blade inverse, so the scalar part is the sum of products of coefficients."""
    return [scale * sum(c * y.get(b, 0) for b, c in sI.items()) for sI in s]


def action(x, sq, s, scale):
    """matrix of left multiplication by x on the s_I (columns are images)."""
    cols = [coords(GA.mul(x, sJ, sq), s, scale) for sJ in s]
    return [[cols[j][i] for j in range(len(s))] for i in range(len(s))]


def apply(m, x):
    return [sum(a * b for a, b in zip(row, x) if a and b) for row in m]


def kernel_in_block(m, block):
    """kernel of the matrix m restricted to the coordinates in `block`, as full coordinate vectors."""
    sub = [[row[j] for j in block] for row in m]
    out = []
    for k in GA.field_kernel(sub):
        vec = [F(0)] * len(m[0])
        for j, c in zip(block, k):
            vec[j] = c
        out.append(vec)
    return out


def form(g, x, y):
    return sum(a * b for a, b in zip(x, apply(g, y)))


class Four:
    """the ideal of four modes with the matrices of the generators and of B_-."""

    def __init__(self):
        count = len(SKEW_FRAME)
        self.count = count
        self.sq, self.v, self.w, self.p0, self.subsets, self.s = ideal(count)
        self.scale = 1 / self.p0[()]
        self.gens = [action(GA.gen(i), self.sq, self.s, self.scale) for i in range(2 * count)]
        self.even = [i for i, sub in enumerate(self.subsets) if len(sub) % 2 == 0]
        self.odd = [i for i, sub in enumerate(self.subsets) if len(sub) % 2 == 1]
        self.b_minus = {tuple(range(count, 2 * count)): F(1)}
        self.b_plus = {tuple(range(count)): F(1)}
        self.beta = action(self.b_minus, self.sq, self.s, self.scale)
        self.last = count - 1
        # the reference mode is the last one: L = ker(w_last), L' = ker(v_last), in the even block
        self.L = [i for i in self.even if self.last not in self.subsets[i]]
        self.Lp = [i for i in self.even if self.last in self.subsets[i]]

    def vec_matrix(self, plus, minus):
        m = [[F(0)] * len(self.s) for _ in self.s]
        for i, c in enumerate(list(plus) + list(minus)):
            if c:
                m = [[a + F(c) * b for a, b in zip(ra, rb)] for ra, rb in zip(m, self.gens[i])]
        return m

    def annihilator(self, u, up):
        return self.vec_matrix([HALF * F(c) for c in u], [-HALF * F(c) for c in up])

    def creator(self, u, up):
        return self.vec_matrix([HALF * F(c) for c in u], [HALF * F(c) for c in up])

    def basis_vector(self, i):
        e = [F(0)] * len(self.s)
        e[i] = F(1)
        return e

    def klein(self, a1, a2):
        """the vector y(a1 ^ a2), as coefficients (plus part, minus part), for a1, a2 in L by coordinates."""
        plus, minus = [F(0)] * self.count, [F(0)] * self.count
        for (i, j), (kind, mode, sign) in KLEIN.items():
            pl = F(a1[i]) * F(a2[j]) - F(a1[j]) * F(a2[i])
            plus[mode] += HALF * sign * pl
            minus[mode] += (HALF if kind else -HALF) * sign * pl
        return plus, minus

    def in_L(self, a):
        vec = [F(0)] * len(self.s)
        for i, c in zip(self.L, a):
            vec[i] = F(c)
        return vec


def mode_data(four):
    """for the sample modes: dimensions of the two four-spaces, nullity for the form of B_-, orthogonality."""
    dims, null, orth = [], 0, 0
    for u, up in MODES4:
        ker = kernel_in_block(four.annihilator(u, up), four.even)
        cok = kernel_in_block(four.creator(u, up), four.even)
        dims.append((len(ker), len(cok)))
        null += sum(1 for x in ker for y in ker if form(four.beta, x, y) != 0)
        null += sum(1 for x in cok for y in cok if form(four.beta, x, y) != 0)
        orth += sum(1 for x in ker for y in cok if sum(a * b for a, b in zip(x, y)) != 0)
    return dims, null, orth


def pair_dimensions(four):
    out = []
    for (u1, up1), (u2, up2) in ORTHOGONAL_PAIRS:
        m1, m2 = four.annihilator(u1, up1), four.annihilator(u2, up2)
        stacked = m1 + m2
        out.append(len(kernel_in_block(stacked, four.even)))
    return out


def klein_identity_failures(four):
    """y(s_I ^ s_J) s_K + y(s_I ^ s_K) s_J over all triples of basis vectors of L, and y(s_I ^ s_J) s_I."""
    n = len(four.L)
    unit = [[int(i == j) for j in range(n)] for i in range(n)]
    bad = 0
    for i in range(n):
        for j in range(n):
            for k in range(n):
                yij = four.vec_matrix(*four.klein(unit[i], unit[j]))
                yik = four.vec_matrix(*four.klein(unit[i], unit[k]))
                total = [a + b for a, b in zip(apply(yij, four.in_L(unit[k])), apply(yik, four.in_L(unit[j])))]
                bad += 1 if any(total) else 0
    return bad


def klein_rank(four):
    n = len(four.L)
    unit = [[int(i == j) for j in range(n)] for i in range(n)]
    rows = []
    for i, j in combinations(range(n), 2):
        plus, minus = four.klein(unit[i], unit[j])
        rows.append(plus + minus)
    return GA.rank_of_vectors(rows)


def plane_data(four):
    """for the sample planes P of L: Q of the cutting vector, whether it kills P, and whether its kernel in
    L' is the annihilator of P for the form of B_-."""
    squares, kills, matches = [], 0, 0
    for a1, a2 in PLANES:
        plus, minus = four.klein(a1, a2)
        squares.append(norm2(plus) - norm2(minus))
        y = four.vec_matrix(plus, minus)
        x1, x2 = four.in_L(a1), four.in_L(a2)
        kills += 1 if not any(apply(y, x1)) and not any(apply(y, x2)) and any(plus) else 0
        ker = kernel_in_block(y, four.Lp)
        dual = len(ker) == len(a1) // 2 and all(form(four.beta, x, b) == 0 for x in (x1, x2) for b in ker)
        matches += 1 if dual else 0
    return squares, kills, matches


# ---------------------------------------------------------------------------------------------------------
# the incidence lemma on a finite family
# ---------------------------------------------------------------------------------------------------------
def sign_normal(vec):
    for x in vec:
        if x:
            return (vec, 1) if x > 0 else (tuple(-y for y in vec), -1)
    return None, 0


def incidence_data(dim):
    """points of Q^dim with coordinates in {-1, 0, 1} up to sign; incident pairs (a, b) with a.b = 0; the
    relations c(a, b1 +- b2) = c(a, b1) +- c(a, b2) and the same in the first argument, for an odd function c
    on the incident pairs; the rank of the relations and of the restrictions of the bilinear monomials."""
    pts = [p for p in product((-1, 0, 1), repeat=dim) if sign_normal(p)[1] == 1]
    ptset = set(pts)

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b))

    pairs = [(a, b) for a in pts for b in pts if dot(a, b) == 0]
    index = {p: i for i, p in enumerate(pairs)}

    def term(a, b):
        na, sa = sign_normal(a)
        nb, sb = sign_normal(b)
        return index[(na, nb)], sa * sb

    rows = set()
    for a in pts:
        bs = [b for b in pts if dot(a, b) == 0]
        for i, b1 in enumerate(bs):
            for b2 in bs[i + 1:]:
                for s in (1, -1):
                    b3 = tuple(x + s * y for x, y in zip(b1, b2))
                    n3 = sign_normal(b3)[0]
                    if n3 is None or n3 not in ptset:
                        continue
                    for swap in (False, True):
                        row = {}
                        for (p, q), coef in (((a, b3), 1), ((a, b1), -1), ((a, b2), -s)):
                            idx, sg = term(q, p) if swap else term(p, q)
                            row[idx] = row.get(idx, 0) + sg * coef
                        rows.add(tuple(sorted((k, c) for k, c in row.items() if c)))
    relations = [{k: F(c) for k, c in r} for r in sorted(rows)]
    rank = sparse_rank(relations)
    monomials = []
    for i in range(dim):
        for j in range(dim):
            monomials.append({index[(a, b)]: F(a[i] * b[j]) for a, b in pairs if a[i] * b[j]})
    obey = all(sum(c * m.get(k, 0) for k, c in r.items()) == 0 for m in monomials for r in relations)
    return {"points": len(pts), "pairs": len(pairs), "relations": len(relations), "rank": rank,
            "bilinear": sparse_rank(monomials), "obey": obey}


# ---------------------------------------------------------------------------------------------------------
# the similarity
# ---------------------------------------------------------------------------------------------------------
def qmul(x, y):
    """product of the even subalgebra of Cl(3,0) on components (scalar, B1, B2, B3)."""
    a0, a1, a2, a3 = [F(c) for c in x]
    b0, b1, b2, b3 = [F(c) for c in y]
    return (a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3, a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
            a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1, a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0)


def similarity_failures():
    bad = 0
    for u in QUATERNION_SAMPLES:
        for x in PURE:
            y = qmul(x, u)
            bad += 0 if norm2(y) == norm2(x) * norm2(u) else 1
            bad += 0 if sum(a * F(b) for a, b in zip(y, u)) == 0 else 1
    return bad


def transported_flag(u, up):
    """the flag of four modes made of (u, u') and the images of the three standard modes of three modes."""
    us = [u] + [qmul(x, u) for x in PURE[:len(u) - 1]]
    ups = [up] + [qmul(x, up) for x in PURE[:len(u) - 1]]
    return us, ups


# ---------------------------------------------------------------------------------------------------------
# the checks
# ---------------------------------------------------------------------------------------------------------
def check_atoms_of_flags_of_three_modes_span_all_twenty_self_adjoint_even_elements():
    premise("synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on")
    premise("synthesis.signed-directions-and-the-integer-clifford-algebra")
    d = span_data(3)
    ok = (d["flags"] == 4 and d["atoms"] == 32 and d["bad_flags"] == 0 and d["unbalanced"] == 0
          and d["rank"] == 20 and d["selfadjoint_even"] == 20 and d["balanced"] == 20)
    GA.check("(i), (ii) three modes: the 32 atoms of four rational flags are balanced (their bivectors are self-adjoint, commute and square "
             "to 1) and have rank 20, the dimension of the self-adjoint even elements and of the balanced part", ok)
    return ok


def check_atoms_of_flags_of_four_modes_are_balanced_and_span_seventy_of_seventy_two():
    premise("synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four")
    premise("synthesis.signed-directions-and-the-integer-clifford-algebra")
    d = span_data(4)
    ok = (d["flags"] == 10 and d["atoms"] == 160 and d["bad_flags"] == 0 and d["unbalanced"] == 0
          and d["seen"] == 0 and d["rank"] == 70 and d["selfadjoint_even"] == 72 and d["balanced"] == 70)
    GA.check("(i), (ii) four modes: the 160 atoms of ten rational flags (one with Q(u) = 2) are balanced, "
             "have zero scalar part against e1e2e3e4 and f1f2f3f4, and have rank 70 of the 72 dimensions of "
             "the self-adjoint even elements", ok)
    return ok


def check_two_functionals_with_the_weights_of_the_trace_and_one_of_them_not_positive():
    premise("synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four")
    four = Four()
    sq = four.sq
    bm, bp = four.b_minus, four.b_plus
    gamma = prod(sq, *[GA.mul(GA.gen(j), GA.gen(four.count + j), sq) for j in range(four.count)])
    ok = GA.eq(GA.mul(bm, bm, sq), ONE) and GA.eq(GA.mul(bp, bp, sq), ONE)
    ok = ok and GA.eq(dagger(bm, sq), bm) and GA.eq(dagger(bp, sq), bp)
    ok = ok and GA.eq(GA.mul(bp, bm, sq), gamma)
    empty = four.s[four.subsets.index(())]
    full = four.s[four.subsets.index(tuple(range(four.count)))]
    values = []
    for sign in (1, -1):
        y = GA.add(empty, GA.scal(F(sign), full))
        proj = GA.scal(HALF, GA.mul(y, dagger(y, sq), sq))
        ok = ok and GA.eq(GA.mul(proj, proj, sq), proj) and all(len(b) % 2 == 0 for b in proj)
        values.append((proj[()], GA.mul(bm, proj, sq).get((), F(0))))
    # the functional <(1 + c B_-) x>_0 on the two projectors, for c = 2 and c = 1/2
    tau2 = [a + 2 * b for a, b in values]
    tau_half = [a + HALF * b for a, b in values]
    ok = ok and tau2 == [F(3, 16), F(-1, 16)] and tau_half == [F(3, 32), F(1, 32)]
    us, ups = flags(four.count)[-1]
    ok = ok and all(GA.mul(GA.add(ONE, GA.scal(F(2), bm)), a, sq).get((), F(0)) == F(1, 16)
                    for a in flag_atoms(four.count, us, ups)[0])
    GA.check("(iii) B_+ and B_- are self-adjoint with square 1 and product the pseudoscalar; the functional "
             "<(1 + 2 B_-) x>_0 has the value 1/16 on the atoms of a flag and 3/16 and -1/16 on the even projectors "
             "of rank one of s_{} + s_{1234} and s_{} - s_{1234}; with 1/2 in place of 2 the values are 3/32 and 1/32",
             ok)
    return ok


def check_a_mode_cuts_a_block_into_two_null_four_spaces_and_two_orthogonal_modes_cut_out_a_plane():
    premise("synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four")
    premise("synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    four = Four()
    block = [[four.beta[i][j] for j in four.even] for i in four.even]
    other = [[four.beta[i][j] for j in four.odd] for i in four.odd]
    symmetric = all(four.beta[i][j] == four.beta[j][i] for i in range(len(four.s)) for j in range(len(four.s)))
    mixes = sum(1 for i in four.even for j in four.odd if four.beta[i][j] != 0)
    dims, null, orth = mode_data(four)
    ok = symmetric and mixes == 0 and GA.congruence_signature(block) == (4, 4, 0)
    ok = ok and GA.congruence_signature(other) == (4, 4, 0)
    ok = ok and dims == [(4, 4)] * 6 and null == 0 and orth == 0 and pair_dimensions(four) == [2, 2, 2]
    GA.check("(iii), (iv) the form of B_- is symmetric, of signature (4,4) on each block; in the even block, for six modes the kernel "
             "of the annihilator and of the creator have dimension 4, are null for it and orthogonal to each "
             "other; for three pairs of orthogonal modes the common kernel has dimension 2", ok)
    return ok


def check_every_plane_of_the_reference_four_space_is_cut_out_by_a_null_vector():
    premise("synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    four = Four()
    squares, kills, matches = plane_data(four)
    ok = klein_identity_failures(four) == 0 and klein_rank(four) == 6
    ok = ok and squares == [0, 0, 0, 0, 0] and kills == 5 and matches == 5
    GA.check("(iv) the map y from pairs of vectors of L to vectors of the other three modes: "
             "y(a1 ^ a2) a3 is antisymmetric on all 64 triples of basis vectors, the six images are "
             "independent; for five planes the vector is null, kills the plane, and its kernel in L' is the "
             "annihilator of the plane for the form of B_-", ok)
    return ok


def check_the_complement_of_a_mode_is_similar_to_three_modes():
    premise("synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three")
    premise("synthesis.flag-sector-frequencies-at-three-modes-are-linear-on-the-even-subalgebra")
    premise("synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on")
    bad = similarity_failures()
    count = len(SKEW_FRAME)
    good = 0
    for u, up in MODES4:
        us, ups = transported_flag(u, up)
        atoms, fine = flag_atoms(count, us, ups)
        fine = fine and GA.eq(GA.add(*atoms), ONE) and all(a[()] == F(1, 16) for a in atoms)
        good += 1 if fine else 0
    ok = bad == 0 and good == 6
    GA.check("(iv) x -> x u on the even subalgebra of Cl(3,0) multiplies squares by N(u) and sends the "
             "bivectors into the complement of u (five u, four x); for six modes (u, u') the images of the "
             "three standard modes of three modes complete (u, u') to a flag of four modes, whose sixteen "
             "atoms have scalar part 1/16 and sum 1 and whose bivectors commute and square to 1", ok)
    return ok


def check_incidence_lemma_on_the_points_with_coordinates_zero_and_plus_or_minus_one():
    premise("synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four")
    d = incidence_data(4)
    ok = (d["points"] == 40 and d["pairs"] == 440 and d["relations"] == 1280 and d["rank"] == 425
          and d["bilinear"] == 15 and d["obey"] and d["pairs"] - d["rank"] == 15)
    GA.check("(v) on the 440 incident pairs of the 40 points with coordinates 0, 1, -1 the 1280 additivity "
             "relations have rank 425, so the functions additive in each argument form a space of dimension "
             "15, equal to that of the restrictions of the sixteen bilinear monomials", ok)
    return ok


if __name__ == "__main__":
    check_atoms_of_flags_of_three_modes_span_all_twenty_self_adjoint_even_elements()
    check_atoms_of_flags_of_four_modes_are_balanced_and_span_seventy_of_seventy_two()
    check_two_functionals_with_the_weights_of_the_trace_and_one_of_them_not_positive()
    check_a_mode_cuts_a_block_into_two_null_four_spaces_and_two_orthogonal_modes_cut_out_a_plane()
    check_every_plane_of_the_reference_four_space_is_cut_out_by_a_null_vector()
    check_the_complement_of_a_mode_is_similar_to_three_modes()
    check_incidence_lemma_on_the_points_with_coordinates_zero_and_plus_or_minus_one()
    print("failures:", GA.FAILURES)
