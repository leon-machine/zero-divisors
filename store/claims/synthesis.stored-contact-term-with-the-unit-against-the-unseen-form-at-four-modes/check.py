"""The stored contact term on four modes, with the unit I4, against the unseen form: exact checks.

The contact term is rebuilt as the stored entity builds it: Cl(1,3) with four tower planes (generators 4..11),
modes A k1 (plane 0), B k2 (1), A k3 (2), B k4 (3), v = (e + f)/2 creates, w = (e - f)/2 annihilates, fields
Psi_A = u1 w_0 + u3 w_2, Psi_B = u2 w_1 + u4 w_3 with u massless spinors, currents J^mu = proj(Psi* g0 g^mu Psi),
H = J_A . J_B, at the stored configuration k1 = (5,3,4,0), k2 = (5,-3,-4,0), k3 = (5,0,0,5), k4 = (5,0,0,-5).
Its ground part lies in span{1, I4}; it is then held in Cl(4,4) (e1 f1 e2 f2 e3 f3 e4 f4, modes numbered 1..4)
with coefficients a + b I4, written QI(a, b): the unit of QI stands for I4, which commutes with every tower
generator. The adjoint is the inverse on blades and the conjugation of the numbers.

Module: the left ideal spanned by s_I = v_I P0 (sixteen elements); an element acts by left multiplication, a
matrix with entries in span{1, I4}; even elements are block diagonal for the parity of I.
"""
from fractions import Fraction as F
from itertools import combinations

import GA
from GA import QI
from tp_premise import premise

CONTACT_ID = "field-theory.contact-interactions-tower"
FOUR_ID = "synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block"

S4 = (1, -1, -1, -1)
I4G = {(0, 1, 2, 3): F(1)}
IS3 = {(1, 2): F(-1)}
G0 = GA.gen(0)
EVEN4 = [{b: F(1)} for b in GA.all_blades(4) if len(b) % 2 == 0]
GUP = [GA.gen(0), GA.neg(GA.gen(1)), GA.neg(GA.gen(2)), GA.neg(GA.gen(3))]
NPL = 4
ST = tuple(list(S4) + [1, -1] * NPL)
CONFIG = ((5, 3, 4, 0), (5, -3, -4, 0), (5, 0, 0, 5), (5, 0, 0, -5))
S8 = tuple([1, -1] * 4)
ZQ, ONE, UNIT = QI(0), QI(1), QI(0, 1)


# ---------------------------------------------------------------- the stored construction (ground and planes)
def _scl(c, x):
    return {b: c * v for b, v in x.items() if c * v != 0}


def _star(x, s):
    out = {}
    for b, c in x.items():
        g = len(b)
        sign = (-1) ** (g * (g - 1) // 2)
        for i in b:
            if s[i] == -1:
                sign = -sign
        out[b] = sign * c
    return {b: c for b, c in out.items() if c != 0}


def _chi(e, p):
    return _scl(F(1, 2), GA.sub(p, _scl(F(e), GA.mul(GA.mul(I4G, p, S4), IS3, S4))))


def _proj(x):
    out = {}
    for b, c in x.items():
        g = tuple(i for i in b if i < 4)
        if g == () or g == (0, 1, 2, 3):
            out[b] = c
    return out


def _kvec(k):
    return GA.add(*[_scl(F(k[i]), GA.gen(i)) for i in range(4) if k[i] != 0])


def _spinor(k, e=1):
    for b in EVEN4:
        f = _scl(F(1) / (2 * F(k[0])), GA.mul(GA.mul(_kvec(k), G0, S4), _chi(e, b), S4))
        if not GA.is_zero(f):
            return f


def _cur(a, b):
    out = []
    for mu in range(4):
        z = _proj(GA.mul(GA.mul(GA.mul(_star(a, S4), G0, S4), GUP[mu], S4), b, S4))
        out.append(QI(z.get((), F(0)), z.get((0, 1, 2, 3), F(0))))
    return out


def _mdot(J1, J2):
    return J1[0] * J2[0] - J1[1] * J2[1] - J1[2] * J2[2] - J1[3] * J2[3]


def _plane(q):
    e_, f_ = 4 + 2 * q, 5 + 2 * q
    return (GA.add(_scl(F(1, 2), GA.gen(e_)), _scl(F(1, 2), GA.gen(f_))),
            GA.add(_scl(F(1, 2), GA.gen(e_)), _scl(F(-1, 2), GA.gen(f_))))


def _m(x, y):
    return GA.mul(x, y, ST)


def stored_contact_term():
    """H = J_A . J_B at the stored configuration, and the spinors."""
    us = [_spinor(k) for k in CONFIG]
    PL = [_plane(q) for q in range(NPL)]
    PsiA = GA.add(_m(us[0], PL[0][1]), _m(us[2], PL[2][1]))
    PsiB = GA.add(_m(us[1], PL[1][1]), _m(us[3], PL[3][1]))

    def fieldcur(Psi):
        return [_proj(_m(_m(_m(_star(Psi, ST), G0), GUP[mu]), Psi)) for mu in range(4)]
    JA, JB = fieldcur(PsiA), fieldcur(PsiB)
    H = _m(JA[0], JB[0])
    for i in range(1, 4):
        H = GA.sub(H, _m(JA[i], JB[i]))
    return H, us


def to_tower(H12):
    """An element of the twelve-generator algebra whose ground part is in span{1, I4}, as an element of Cl(4,4)
    with numbers a + b I4."""
    out = {}
    for b, c in H12.items():
        g = tuple(i for i in b if i < 4)
        tw = tuple(i - 4 for i in b if i >= 4)
        if g not in ((), (0, 1, 2, 3)):
            return None
        out[tw] = out.get(tw, ZQ) + (QI(c, 0) if g == () else QI(0, c))
    return {b: c for b, c in out.items() if c != ZQ}


# ---------------------------------------------------------------- Cl(4,4) with numbers of span{1, I4}
def mul(x, y):
    return GA.mul(x, y, S8)


def addq(*xs):
    out = {}
    for x in xs:
        for b, c in x.items():
            out[b] = out.get(b, ZQ) + c
    return {b: c for b, c in out.items() if c != ZQ}


def sc(c, x):
    c = c if isinstance(c, QI) else QI(F(c))
    return {b: c * v for b, v in x.items() if c * v != ZQ}


def subq(x, y):
    return addq(x, sc(-1, y))


def comm(x, y):
    return subq(mul(x, y), mul(y, x))


def dag(x):
    out = {}
    for b, c in x.items():
        g = len(b)
        sign = (-1) ** (g * (g - 1) // 2)
        for i in b:
            if S8[i] == -1:
                sign = -sign
        out[b] = c.conj() * sign
    return out


ID8 = {(): ONE}
EV = [{(2 * j,): ONE} for j in range(4)]
FV = [{(2 * j + 1,): ONE} for j in range(4)]
V = [sc(F(1, 2), addq(EV[j], FV[j])) for j in range(4)]
W = [sc(F(1, 2), subq(EV[j], FV[j])) for j in range(4)]
ON = [mul(V[j], W[j]) for j in range(4)]
OFF = [mul(W[j], V[j]) for j in range(4)]
BMINUS = mul(mul(FV[0], FV[1]), mul(FV[2], FV[3]))
X = mul(mul(V[2], V[3]), mul(W[1], W[0]))                       # v3 v4 w2 w1 in the numbering 1..4
E0 = mul(mul(ON[0], ON[1]), mul(OFF[2], OFF[3]))                # modes 1, 2 on and 3, 4 off
P0 = mul(mul(OFF[0], OFF[1]), mul(OFF[2], OFF[3]))


def tau(c, x):
    """<(1 + c f1 f2 f3 f4) x>_0, a number."""
    return mul(addq(ID8, sc(c, BMINUS)), x).get((), ZQ)


def weight_part(x, alpha):
    """The component of x of weights alpha under ad(on_j), each weight in {-1, 0, 1}."""
    for j, a in enumerate(alpha):
        a1 = comm(ON[j], x)
        a2 = comm(ON[j], a1)
        if a == 1:
            x = sc(F(1, 2), addq(a2, a1))
        elif a == -1:
            x = sc(F(1, 2), subq(a2, a1))
        else:
            x = subq(x, a2)
    return x


def rotation(T, C, S):
    """1 + (1 - C) T^2 + S T for T with T^3 = -T."""
    return addq(ID8, sc(1 - C, mul(T, T)), sc(S, T))


def separating_generator(H):
    """X - X^dagger from nested commutators of I4 on_j and I4 H; also the two intermediate elements."""
    def D(j, x):
        return comm(sc(UNIT, ON[j]), x)
    Y = sc(UNIT, H)
    for j in range(4):
        Y = D(j, D(j, Y))
    Y2 = sc(F(1, 2), subq(Y, D(0, D(1, Y))))                    # I4 (m X + mbar X^dagger)
    Y3 = D(0, Y2)                                               # m X - mbar X^dagger
    m = weight_part(H, (-1, -1, 1, 1))
    b0 = sorted(X)[0]
    m = m.get(b0, ZQ) / X[b0]
    T = sc(1 / (m.re * m.re + m.im * m.im), subq(sc(m.re, Y3), sc(m.im, Y2)))
    return T, Y2, Y3, m


# ---------------------------------------------------------------- the module and exact ranks
SUBSETS = [c for r in range(5) for c in combinations(range(4), r)]
PARITY = [len(I) % 2 for I in SUBSETS]


def _module_basis():
    basis = []
    for I in SUBSETS:
        x = P0
        for j in reversed(I):
            x = mul(V[j], x)
        basis.append(x)
    marks = []
    for i, y in enumerate(basis):
        marks.append([b for b in sorted(y) if all(b not in z for k, z in enumerate(basis) if k != i)][0])
    return basis, marks


BASIS, MARKS = _module_basis()


def rep(x):
    """Matrix of left multiplication by x on the module, entries in span{1, I4}."""
    cols = []
    for y in BASIS:
        z = mul(x, y)
        cols.append([z.get(MARKS[i], ZQ) / BASIS[i][MARKS[i]] for i in range(16)])
    return [[cols[j][i] for j in range(16)] for i in range(16)]


EVI = [i for i in range(16) if PARITY[i] == 0]
ODI = [i for i in range(16) if PARITY[i] == 1]


def block_diagonal(A):
    return all(A[i][j] == ZQ for i in range(16) for j in range(16) if PARITY[i] != PARITY[j])


def blocks(x):
    """The two parity blocks (8 by 8, entries in span{1, I4}) of an even element, or None if it is not block
    diagonal on the module."""
    A = rep(x)
    if not block_diagonal(A):
        return None
    return [[[A[i][j] for j in idx] for i in idx] for idx in (EVI, ODI)]


def _comm8(A, B):
    n = len(A)
    out = [[ZQ] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            a = A[i][k]
            if a != ZQ:
                for j in range(n):
                    if B[k][j] != ZQ:
                        out[i][j] = out[i][j] + a * B[k][j]
            b = B[i][k]
            if b != ZQ:
                for j in range(n):
                    if A[k][j] != ZQ:
                        out[i][j] = out[i][j] - b * A[k][j]
    return out


def mcomm(A, B):
    """Commutator of two block-diagonal elements held as pairs of blocks."""
    return [_comm8(A[0], B[0]), _comm8(A[1], B[1])]


def real_vector(A):
    """Real coordinates of a pair of blocks."""
    return [x for blk in A for row in blk for z in row for x in (z.re, z.im)]


def closure_dimension(gens, cap):
    """Dimension of the Lie algebra generated by gens (exact, by incremental elimination), up to cap."""
    rows, piv, elems = [], [], []

    def add(Mx):
        v = real_vector(Mx)
        for r, pc in zip(rows, piv):
            if v[pc] != 0:
                f = v[pc]
                v = [a - f * b for a, b in zip(v, r)]
        pc = next((i for i, a in enumerate(v) if a != 0), None)
        if pc is None:
            return False
        rows.append([a / v[pc] for a in v])
        piv.append(pc)
        elems.append(Mx)
        return True
    for g in gens:
        add(g)
    i = 0
    while i < len(elems) and len(elems) < cap:
        for g in gens:
            add(mcomm(g, elems[i]))
        i += 1
    return len(elems)


# words of nested commutators (generator, parent) spanning the algebra generated by the twelve bivectors
# e_i e_j, f_i f_j (generators 0..11) and I4 H (generator 12); parent -1 is the generator itself
WORDS = [
    (0, -1), (1, -1), (2, -1), (3, -1), (4, -1), (5, -1), (6, -1), (7, -1), (8, -1), (9, -1),
    (10, -1), (11, -1), (12, -1), (12, 0), (12, 1), (12, 2), (12, 3), (12, 4), (12, 5), (12, 6),
    (12, 7), (12, 8), (12, 9), (12, 10), (12, 11), (0, 13), (1, 13), (2, 13), (3, 13), (4, 13),
    (5, 13), (6, 13), (7, 13), (8, 13), (9, 13), (10, 13), (11, 13), (12, 13), (1, 14), (2, 14),
    (3, 14), (4, 14), (5, 14), (6, 14), (7, 14), (8, 14), (9, 14), (10, 14), (11, 14), (12, 14),
    (2, 15), (3, 15), (4, 15), (5, 15), (6, 15), (7, 15), (8, 15), (9, 15), (10, 15), (11, 15),
    (12, 15), (3, 16), (4, 16), (5, 16), (6, 16), (7, 16), (8, 16), (9, 16), (10, 16), (11, 16),
    (12, 16), (4, 17), (5, 17), (6, 17), (7, 17), (8, 17), (9, 17), (10, 17), (11, 17), (12, 17),
    (5, 18), (6, 18), (7, 18), (8, 18), (9, 18), (10, 18), (11, 18), (12, 18), (6, 19), (7, 19),
    (8, 19), (10, 19), (11, 19), (12, 19), (8, 20), (9, 20), (11, 20), (12, 20), (10, 21), (12, 21),
    (10, 22), (12, 22), (11, 23), (12, 23), (12, 24), (7, 25), (10, 25), (12, 25), (5, 26), (6, 26),
    (12, 26), (12, 27), (12, 28), (12, 29), (12, 30), (12, 31), (12, 32), (12, 33), (12, 34), (12, 35),
    (1, 37), (2, 37), (4, 37), (5, 37), (10, 37), (2, 49), (4, 107),
]


# ================================================================ checks
def check_stored_contact_term_on_four_modes_and_its_exchange_part():
    """H is even, self-adjoint, commutes with both charges; its part of weights (-1, -1, +1, +1) under the
    mode numbers is m v3 v4 w2 w1 with m = 3/20 + (1/5) I4, the stored amplitude J_A(3,1) . J_B(4,2); the part
    of weight zero fixes the atoms of the standard flag; H is not a polynomial in the mode numbers."""
    premise(CONTACT_ID)
    H12, us = stored_contact_term()
    H = to_tower(H12)
    ok = H is not None and len(H) == 43 and all(len(b) % 2 == 0 for b in H)
    ok = ok and subq(dag(H), H) == {}
    QA, QB = addq(ON[0], ON[2]), addq(ON[1], ON[3])
    ok = ok and comm(H, QA) == {} and comm(H, QB) == {}
    part = weight_part(H, (-1, -1, 1, 1))
    m = QI(F(3, 20), F(1, 5))
    amp = _mdot(_cur(us[2], us[0]), _cur(us[3], us[1]))
    ok = ok and subq(part, sc(m, X)) == {} and amp == m and m.re * m.re + m.im * m.im == F(1, 16)
    H0 = weight_part(H, (0, 0, 0, 0))
    ok = ok and len(H0) == 9 and comm(H0, E0) == {} and comm(H0, P0) == {} and comm(H, E0) != {}
    sizes = [len(weight_part(H, a)) for a in ((-1, 1, 1, -1), (1, 0, -1, 0), (0, 1, 0, -1))]
    ok = ok and sizes == [16, 12, 12]
    GA.check("stored contact term on four modes: exchange part m X with m the stored amplitude %s" % (amp,), ok)
    return ok


def check_separating_generator_and_rational_rotations_on_a_standard_flag_atom():
    """X - X^dagger is a combination of nested commutators of I4 on_j and I4 H, rational, with cube minus
    itself; its rotations are rational even unitaries and tau_c(u E0 u^dagger) = (1 - 2 C S c)/16; the rotation
    generated by the exchange part alone gives (1 + (4/5) 2 C S c)/16; the second family of functionals."""
    premise(CONTACT_ID)
    premise(FOUR_ID)
    H = to_tower(stored_contact_term()[0])
    T, Y2, Y3, m = separating_generator(H)
    Xd = dag(X)
    ok = subq(Y2, sc(UNIT, addq(sc(m, X), sc(m.conj(), Xd)))) == {}
    ok = ok and subq(Y3, subq(sc(m, X), sc(m.conj(), Xd))) == {}
    ok = ok and subq(T, subq(X, Xd)) == {} and all(c.im == 0 for c in T.values()) and len(T) == 8
    ok = ok and addq(mul(mul(T, T), T), T) == {} and addq(dag(T), T) == {}
    ok = ok and all(len(b) % 2 == 0 for b in T)
    # E0 is an atom of the standard flag: weight 1/16 under every tau_c
    ok = ok and tau(F(0), E0) == QI(F(1, 16)) and tau(F(2), E0) == QI(F(1, 16)) and mul(E0, E0) == E0
    table = {}
    for (C, S) in ((F(3, 5), F(4, 5)), (F(3, 5), F(-4, 5)), (F(20, 29), F(21, 29))):
        u = rotation(T, C, S)
        ok = ok and subq(mul(u, dag(u)), ID8) == {} and all(c.im == 0 for c in u.values())
        Eu = mul(mul(u, E0), dag(u))
        for c in (F(0), F(1), F(-1), F(2), F(-2), F(1, 2)):
            val = tau(c, Eu)
            ok = ok and val == QI((1 - 2 * C * S * c) / 16)
            if abs(c) <= 1:
                ok = ok and val.re >= 0
        table[(C, S)] = tau(F(2), Eu).re
    ok = ok and table == {(F(3, 5), F(4, 5)): F(-23, 400), (F(3, 5), F(-4, 5)): F(73, 400),
                          (F(20, 29), F(21, 29)): F(-839, 13456)}
    # the exchange part alone, with its phase: G = 4 I4 (m X + mbar X^dagger), |m| = 1/4
    G = sc(4, Y2)
    ok = ok and addq(mul(mul(G, G), G), G) == {} and addq(dag(G), G) == {}
    u = rotation(G, F(3, 5), F(4, 5))
    slope = (tau(F(1), mul(mul(u, E0), dag(u))).re - F(1, 16)) * 16
    ok = ok and subq(mul(u, dag(u)), ID8) == {} and slope == F(4, 5) * F(24, 25) and m.im * 4 == F(4, 5)
    # the functionals x -> <(1 - k Pi) x>_0, Pi the idempotent of s_12 + s_34
    y = addq(mul(mul(V[0], V[1]), P0), mul(mul(V[2], V[3]), P0))
    Pi = sc(F(1, 2), mul(y, dag(y)))
    u = rotation(T, F(3, 5), F(4, 5))
    Eu = mul(mul(u, E0), dag(u))
    overlap = mul(Pi, Eu).get((), ZQ)
    k = F(3, 2)
    ok = ok and subq(mul(Pi, Pi), Pi) == {} and Pi.get((), ZQ) == QI(F(1, 16)) and overlap == QI(F(49, 800))
    # Pi = g Pi_+ g^dagger with g = e1 (I4 f2) and Pi_+ the idempotent of s_empty + s_1234
    yp = addq(P0, mul(mul(mul(V[0], V[1]), mul(V[2], V[3])), P0))
    Pip = sc(F(1, 2), mul(yp, dag(yp)))
    g = sc(UNIT, mul(EV[0], FV[1]))
    ok = ok and subq(mul(g, dag(g)), ID8) == {} and subq(mul(Pip, Pip), Pip) == {}
    ok = ok and subq(Pi, mul(mul(g, Pip), dag(g))) == {}
    ok = ok and Eu.get((), ZQ).re - k * overlap.re == F(-47, 1600) and F(1, 16) - k * F(1, 16) < 0
    GA.check("separating generator from the stored contact term; weights at c = 2: %s" % sorted(table.values()), ok)
    return ok


def check_lie_algebra_of_the_free_phases_and_the_contact_term_has_dimension_26():
    """The Lie algebra generated by I4 on_j (j = 1..4) and I4 H: dimension 26 by exact rank, inside the
    anti-self-adjoint elements commuting with both charges (dimension 36)."""
    premise(CONTACT_ID)
    H = to_tower(stored_contact_term()[0])
    gens = [blocks(sc(UNIT, ON[j])) for j in range(4)] + [blocks(sc(UNIT, H))]
    ok = all(g is not None for g in gens)
    dim = closure_dimension(gens, 40) if ok else 0
    # the commutant of the two charges on the module: blocks of sizes 1, 2, 1, 2, 4, 2, 1, 2, 1
    sizes = {}
    for I in SUBSETS:
        key = (sum(1 for j in I if j in (0, 2)), sum(1 for j in I if j in (1, 3)))
        sizes[key] = sizes.get(key, 0) + 1
    bound = sum(n * n for n in sizes.values())
    ok = ok and dim == 26 and bound == 36 and sorted(sizes.values()) == [1, 1, 1, 1, 2, 2, 2, 2, 4]
    GA.check("free phases and contact term generate dimension %d of %d" % (dim, bound), ok)
    return ok


def check_lie_algebra_of_the_split_bivectors_and_the_contact_term_has_dimension_127():
    """127 nested commutators of the twelve bivectors e_i e_j, f_i f_j and I4 H are linearly independent over
    the rationals (exact rank), all block diagonal and anti-self-adjoint; I4 H has the same trace 7/4 I4 on both
    parity blocks and the bivectors trace zero, so the generated algebra is the 127-dimensional space of
    anti-self-adjoint even elements with equal traces on the two blocks."""
    premise(CONTACT_ID)
    H = to_tower(stored_contact_term()[0])
    gens = [blocks(mul(EV[i], EV[j])) for i in range(4) for j in range(i + 1, 4)]
    gens += [blocks(mul(FV[i], FV[j])) for i in range(4) for j in range(i + 1, 4)]
    gens.append(blocks(sc(UNIT, H)))
    ok = len(gens) == 13 and all(g is not None for g in gens)
    elems = []
    for (g, par) in WORDS:
        elems.append(gens[g] if par < 0 else mcomm(gens[g], elems[par]))
    ok = ok and len(elems) == 127
    ok = ok and all(blk[i][j] == ZQ - blk[j][i].conj() for n in (12, 40, 126) for blk in elems[n]
                    for i in range(8) for j in range(8))
    rank = GA.rank_of_vectors([real_vector(x) for x in elems])
    tr = [tuple(sum((blk[i][i] for i in range(8)), ZQ) for blk in g) for g in gens]
    ok = ok and rank == 127 and len(EVI) == 8 and len(ODI) == 8
    ok = ok and all(t == (ZQ, ZQ) for t in tr[:12]) and tr[12] == (QI(0, F(7, 4)), QI(0, F(7, 4)))
    # the twelve bivectors alone close: every commutator of two of them is in their span
    twelve = [real_vector(g) for g in gens[:12]]
    closed = GA.rank_of_vectors(twelve + [real_vector(mcomm(gens[a], gens[b])) for a in range(12)
                                          for b in range(a + 1, 12)])
    ok = ok and closed == 12
    GA.check("split bivectors and I4 H: rank %d of 127 words; bivectors alone %d" % (rank, closed), ok)
    return ok
