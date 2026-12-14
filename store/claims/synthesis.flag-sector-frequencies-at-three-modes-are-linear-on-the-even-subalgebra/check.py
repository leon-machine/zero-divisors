"""Flags adapted to the split in Cl_Q(3,3): rays and frames of the two blocks of the even subalgebra.

Generators e_1, e_2, e_3 (square +1, indices 0..2) and f_1, f_2, f_3 (square -1, indices 3..5). The adjoint is the
linear extension of the inverse on blades; on vectors it is theta: e_j -> e_j, f_j -> -f_j. Ladder pairs
c_j = (e_j + f_j)/2 (creator), a_j = (e_j - f_j)/2 = c_j^dagger, vacuum idempotent P0 = prod a_j c_j, pseudoscalar
Gamma = e_1 f_1 e_2 f_2 e_3 f_3. A ray of the even block is spanned by (x0 + x1 c2 c3 + x2 c1 c3 + x3 c1 c2) P0,
of the odd block by (y0 c1 c2 c3 + y1 c1 + y2 c2 + y3 c3) P0; its projector is E = psi psi^dagger / N.

(i)   for every ray: the annihilator W(E) = {v : v E = 0} has dimension 3 and is null;
(ii)  theta(W) is a complement; an orthogonal basis of W for the positive form w . theta(w') gives three modes
      (u_i, u_i') with u_i in V+, u_i' in V-, and the vacuum projector of that flag is E;
(iii) for a rational orthogonal frame E_0..E_3 of a block the lines W(E_0) meet W(E_k) are spanned by pairwise
      orthogonal w_k, and the atoms of the flag of (w_1, w_2, w_3) in the block are E_0..E_3;
(iv)  a sum of an even and an odd atom is a sector of one flag only for special pairs.
"""
from fractions import Fraction as F
from itertools import product

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

S = GA.sig(3, 3)
SQ = list(S)
ONE = GA.sc(1)
HALF = F(1, 2)
NV = 6
VEC = [gen(i) for i in range(NV)]
CORE_ID = "synthesis.additive-weights-on-the-even-projectors-are-linear-from-three-modes-on"


def m(*xs):
    out = ONE
    for x in xs:
        out = mul(out, x, S)
    return out


def dagger(x):
    out = {}
    for b, c in x.items():
        k = len(b)
        sign = (-1) ** (k * (k - 1) // 2)
        for i in b:
            sign *= SQ[i]
        out[b] = c * sign
    return out


def theta(v):
    return {b: (c if b[0] < 3 else -c) for b, c in v.items()}


def vdot(a, b):
    return GA.dot(a, b, S)


def pform(a, b):
    """the positive form a . theta(b)."""
    return vdot(a, theta(b))


C = [scal(HALF, add(VEC[j], VEC[j + 3])) for j in range(3)]
A = [scal(HALF, sub(VEC[j], VEC[j + 3])) for j in range(3)]
P0 = m(A[0], C[0], A[1], C[1], A[2], C[2])
GAMMA = m(VEC[0], VEC[3], VEC[1], VEC[4], VEC[2], VEC[5])
EVEN_BASIS = [ONE, m(C[1], C[2]), m(C[0], C[2]), m(C[0], C[1])]
ODD_BASIS = [m(C[0], C[1], C[2]), C[0], C[1], C[2]]


def spinor(coeffs, odd=False):
    out = {}
    for x, b in zip(coeffs, ODD_BASIS if odd else EVEN_BASIS):
        if x != 0:
            out = add(out, scal(x, m(b, P0)))
    return out


def projector(coeffs, odd=False):
    psi = spinor(coeffs, odd)
    n = sum(F(x) * F(x) for x in coeffs)
    return scal(F(1) / n, m(psi, dagger(psi)))


def kernel(rows, ncols):
    """a basis of {x : sum_j rows[i][j] x_j = 0} over the rationals."""
    mat = [list(r) for r in rows]
    piv = []
    r = 0
    for col in range(ncols):
        p = next((i for i in range(r, len(mat)) if mat[i][col] != 0), None)
        if p is None:
            continue
        mat[r], mat[p] = mat[p], mat[r]
        pv = mat[r][col]
        mat[r] = [x / pv for x in mat[r]]
        for i in range(len(mat)):
            if i != r and mat[i][col] != 0:
                fct = mat[i][col]
                mat[i] = [x - fct * y for x, y in zip(mat[i], mat[r])]
        piv.append(col)
        r += 1
    free = [c for c in range(ncols) if c not in piv]
    out = []
    for fc in free:
        x = [F(0)] * ncols
        x[fc] = F(1)
        for i, pc in enumerate(piv):
            x[pc] = -mat[i][fc]
        out.append(x)
    return out


BLADES = GA.all_blades(NV)


def annihilator(Es):
    """coordinates of a basis of {v in V : v E = 0 for every E in Es}."""
    cols = []
    for E in Es:
        cols.append([GA.basis_vector_of(m(VEC[j], E), BLADES) for j in range(NV)])
    rows = []
    for col in cols:
        for i in range(len(BLADES)):
            row = [col[j][i] for j in range(NV)]
            if any(row):
                rows.append(row)
    return kernel(rows, NV)


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


def gram_schmidt(ws):
    out = []
    for w in ws:
        x = dict(w)
        for y in out:
            x = sub(x, scal(pform(x, y) / pform(y, y), y))
        out.append(x)
    return out


def flag_data(ws):
    """for pairwise orthogonal null w_i: (norms c_i, number projectors n_i = w_i^dagger w_i/(2 c_i))."""
    cs = [pform(w, w) for w in ws]
    ns = [scal(F(1) / (2 * c), m(dagger(w), w)) for w, c in zip(ws, cs)]
    return cs, ns


def is_flag(ws):
    cs, ns = flag_data(ws)
    ok = all(c > 0 for c in cs)
    for i in range(3):
        for j in range(3):
            ok &= GA.is_zero(add(m(ws[i], ws[j]), m(ws[j], ws[i])))
            ok &= GA.eq(add(m(ws[i], dagger(ws[j])), m(dagger(ws[j]), ws[i])), GA.sc(2 * cs[i] * int(i == j)))
    for i in range(3):
        u = add(ws[i], dagger(ws[i]))
        up = sub(ws[i], dagger(ws[i]))
        ok &= all(b[0] < 3 for b in u) and all(b[0] >= 3 for b in up)
        ok &= m(u, u) == GA.sc(2 * cs[i]) and m(up, up) == GA.sc(-2 * cs[i])
        ok &= GA.eq(m(ns[i], ns[i]), ns[i]) and GA.eq(dagger(ns[i]), ns[i])
    return ok


def atom(ns, occ):
    out = ONE
    for n, o in zip(ns, occ):
        out = m(out, n if o else sub(ONE, n))
    return out


def rays(limit):
    out = []
    for r in product(range(-limit, limit + 1), repeat=4):
        if any(r) and next(x for x in r if x != 0) > 0:
            out.append(r)
    return out


EXTRA_RAYS = [(2, -3, 5, 7), (0, 0, 4, -9), (0, 6, 0, 0), (11, 1, -1, 2)]


def check_every_rational_ray_of_a_block_is_the_vacuum_of_a_flag_adapted_to_the_split():
    premise(CORE_ID)
    ok = True
    ok &= GA.eq(m(GAMMA, GAMMA), ONE) and GA.eq(dagger(GAMMA), GAMMA) and GA.eq(m(P0, P0), P0)
    ok &= all(GA.eq(dagger(C[j]), A[j]) for j in range(3))
    ok &= all(GA.eq(dagger(VEC[i]), theta(VEC[i])) for i in range(NV))
    count = 0
    for odd in (False, True):
        for r in rays(1) + EXTRA_RAYS:
            E = projector(r, odd)
            ok &= GA.eq(m(E, E), E) and GA.eq(dagger(E), E)
            ok &= GA.eq(m(GAMMA, E), scal(-1 if odd else 1, E)) and 8 * E.get((), F(0)) == 1
            W = [vec(c) for c in annihilator([E])]
            ok &= len(W) == 3
            ok &= all(vdot(x, y) == 0 for x in W for y in W)
            both = [GA.basis_vector_of(x, BLADES) for x in W] + [GA.basis_vector_of(theta(x), BLADES) for x in W]
            ok &= GA.rank_of_vectors(both) == 6
            ws = gram_schmidt(W)
            ok &= is_flag(ws)
            _, ns = flag_data(ws)
            ok &= GA.eq(atom(ns, (0, 0, 0)), E)
            count += 1
    ok &= count == 88
    GA.check("(i), (ii) for the 40 rays with coordinates in {-1,0,1} and 4 larger ones, in each block: the "
             "projector is an even self-adjoint idempotent of trace 1 in 8; its annihilator in V has dimension 3 "
             "and is null; with its image under theta it spans V; Gram-Schmidt for w . theta(w') gives three "
             "modes with u in V+, u' in V-, and the vacuum projector of that flag is the given one", ok)
    return ok


FRAMES = [((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)),
          ((1, 1, 1, 1), (1, -1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1)),
          ((1, 2, 0, 0), (2, -1, 0, 0), (0, 0, 3, 1), (0, 0, 1, -3)),
          ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1)),
          ((2, 1, 0, 0), (1, -2, 5, 0), (1, -2, -1, 3), (1, -2, -1, -2))]


def check_every_rational_orthogonal_frame_of_a_block_is_the_frame_of_one_flag():
    premise(CORE_ID)
    ok = True
    for odd in (False, True):
        for fr in FRAMES:
            ok &= all(sum(x * y for x, y in zip(fr[i], fr[j])) == 0 for i in range(4) for j in range(i))
            Es = [projector(r, odd) for r in fr]
            ok &= all(GA.is_zero(m(Es[i], Es[j])) for i in range(4) for j in range(4) if i != j)
            ok &= GA.eq(add(*Es), scal(HALF, add(ONE, scal(-1 if odd else 1, GAMMA))))
            ws = []
            for k in (1, 2, 3):
                line = annihilator([Es[0], Es[k]])
                ok &= len(line) == 1
                ws.append(vec(line[0]))
            ok &= all(pform(ws[i], ws[j]) == 0 for i in range(3) for j in range(i))
            ok &= is_flag(ws)
            _, ns = flag_data(ws)
            ok &= GA.eq(atom(ns, (0, 0, 0)), Es[0])
            ok &= GA.eq(atom(ns, (0, 1, 1)), Es[1]) and GA.eq(atom(ns, (1, 0, 1)), Es[2])
            ok &= GA.eq(atom(ns, (1, 1, 0)), Es[3])
            # the eight atoms sum to 1 and the four of the other parity lie in the other block
            other = [atom(ns, o) for o in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))]
            ok &= GA.eq(add(*(Es + other)), ONE)
            ok &= all(GA.eq(m(GAMMA, x), scal(1 if odd else -1, x)) for x in other)
    # rays that are not orthogonal give lines that are not orthogonal for the positive form
    E0, Ea, Eb = projector((1, 0, 0, 0)), projector((0, 1, 0, 0)), projector((0, 1, 1, 0))
    la = vec(annihilator([E0, Ea])[0])
    lb = vec(annihilator([E0, Eb])[0])
    ok &= not GA.is_zero(m(Ea, Eb)) and pform(la, lb) != 0
    GA.check("(iii) for five rational orthogonal frames in each block: W(E_0) meet W(E_k) is a line for "
             "k = 1, 2, 3, the three generators are pairwise orthogonal for w . theta(w'), they are the modes of "
             "a flag adapted to the split, and its four atoms in the block are E_0, E_1, E_2, E_3; the other "
             "four atoms lie in the other block", ok)
    return ok


VACUUM_RAY = (1, 0, 0, 0)
TOP_RAY = (1, 0, 0, 0)          # c1 c2 c3 P0 in the odd block
ONE_RAYS = ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
MIXED_RAY = (1, 1, 0, 0)        # (c1 c2 c3 + c1) P0


def overlap(X, Y):
    """8 <X Y>_0: the trace of the product in the module of dimension eight."""
    return 8 * m(X, Y).get((), F(0))


def check_block_projectors_are_flag_sectors_and_mixed_ones_need_special_pairs():
    premise(CORE_ID)
    ok = True
    # a projector of rank two in the even block is a sum of two atoms of the flag of a frame through it
    Es = [projector(r) for r in FRAMES[3]]
    E2 = add(Es[0], Es[1])
    ok &= GA.eq(m(E2, E2), E2) and overlap(E2, ONE) == 2 and overlap(E2, Es[0]) == 1 and overlap(E2, Es[3]) == 0
    # the odd atoms of a flag with vacuum E are its one-particle rays and its top ray; relative to the vacuum
    # ray of the even block the common annihilator has dimension 2 on the one-particle rays and 0 otherwise
    E = projector(VACUUM_RAY)
    dims = {}
    for r in rays(1):
        d = len(annihilator([E, projector(r, True)]))
        dims[d] = dims.get(d, 0) + 1
        ok &= d == (2 if r[0] == 0 else 0)
    ok &= dims == {2: 13, 0: 27}
    # a ray with a top part and a one-particle part: overlaps 1/2, 1/2, 0, 0 with the top ray and the three
    # one-particle rays, so it is none of the odd atoms of a flag whose vacuum is E
    Eo = projector(MIXED_RAY, True)
    ok &= overlap(Eo, projector(TOP_RAY, True)) == HALF
    ok &= [overlap(Eo, projector(r, True)) for r in ONE_RAYS] == [HALF, 0, 0]
    ok &= overlap(Eo, E) == 0 and overlap(Eo, Eo) == 1
    mixed = add(E, Eo)
    ok &= GA.eq(m(mixed, mixed), mixed) and GA.eq(dagger(mixed), mixed) and overlap(mixed, ONE) == 2
    GA.check("(iv) a rank-two projector of a block is a sum of two atoms of one flag; for the vacuum ray of the "
             "even block and the 40 odd rays with coordinates in {-1,0,1}, the common annihilator has dimension "
             "2 for the 13 one-particle rays and 0 for the 27 others; a ray with a top part and a one-particle "
             "part has overlaps 1/2, 1/2, 0, 0 with the top ray and the one-particle rays", ok)
    return ok


if __name__ == "__main__":
    fns = [check_every_rational_ray_of_a_block_is_the_vacuum_of_a_flag_adapted_to_the_split,
           check_every_rational_orthogonal_frame_of_a_block_is_the_frame_of_one_flag,
           check_block_projectors_are_flag_sectors_and_mixed_ones_need_special_pairs]
    res = [fn() for fn in fns]
    print("ALL PASS" if all(res) and not GA.FAILURES else "FAILURES: %s" % GA.FAILURES)
