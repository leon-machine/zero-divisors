"""The positive physical space as a rank condition: exact checks.

A graded Krein space V = sum of V^n (ghost number n), the form pairing V^n with V^-n, of signature (p, q) on V^0; a
charge Q of degree +1, nilpotent and Krein-self-adjoint; r the rank of Q from V^-1 to V^0. The form on the cohomology
at ghost number zero then has signature (p - r, q - r).
Model: two colours of gauge quanta at one null momentum k, in the conventions of the stored quartet result
(polarisations e_0..e_3 with Krein Gram -(e_m . e_n), ghost c and antighost cb with <c, cb>_K = 1), and a ghost
matrix A: Q1 (u e_b) = -(k.u) sum_a A_ab c_a, Q1 cb_a = sum_b A_ab k e_b. A = 1 is the stored free charge.
(1) Q is nilpotent and self-adjoint for every A; on the sectors of one and two quanta the signature of the cohomology
    is (p - r, q - r) for A = [[1, g], [g, 1]] at g = 0, 1/2, 1, -1, 2: positive except at g = 1, -1, where the rank
    drops from 2 to 1 (one quantum) and from 15 to 9 (two quanta) and 1, resp. 6, negative directions appear.
(2) Zero momentum: the charge vanishes, r = 0, and the cohomology is the whole space, of signature (6, 2), (25, 15).
(3) First-order deformations of the stored free charge on the 36 words with one quantum of each colour: the space of
    maps Q' of ghost number +1, Krein-self-adjoint, with Q0 Q' + Q' Q0 = 0 has dimension 106, and every one of them
    sends every closed vector of ghost number zero into the image of Q0 (the first-order lift exists); the image has
    dimension 7 in a space of dimension 8, so the test is not empty.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement

import GA
from tp_premise import premise

FREE_KREIN_ID = "synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy"

SQ = GA.sig(1, 3)


def vec(c):
    return GA.add(*[GA.scal(F(c[m]), GA.gen(m)) for m in range(4)])


def comp(v):
    return [v.get((m,), F(0)) for m in range(4)]


def dot(u, w):
    return GA.dot(u, w, SQ)


# ---------------------------------------------------------------- graded Fock space
class Modes(object):
    """Modes with parities par and a signed permutation J of the basis: <x, y>_K = <x, J y>_+."""

    def __init__(self, par, J):
        self.par, self.J, self.n = par, J, len(par)


def normal(lst, par):
    lst = list(lst)
    sg = 1
    for i in range(1, len(lst)):
        j = i
        while j > 0 and lst[j - 1] > lst[j]:
            if par[lst[j - 1]] and par[lst[j]]:
                sg = -sg
            lst[j - 1], lst[j] = lst[j], lst[j - 1]
            j -= 1
    for i in range(len(lst) - 1):
        if lst[i] == lst[i + 1] and par[lst[i]]:
            return 0, None
    return sg, tuple(lst)


def sector(V, T):
    return [w for w in combinations_with_replacement(range(V.n), T)
            if not any(w[i] == w[i + 1] and V.par[w[i]] for i in range(T - 1))]


def derive(V, X, xpar, state):
    """The derivation extending the one-quantum operator X (parity xpar), applied to a vector {word: coefficient}."""
    out = {}
    for st, c0 in state.items():
        passed = 0
        for r, j in enumerate(st):
            sg0 = -1 if (xpar and passed % 2) else 1
            for i in range(V.n):
                if X[i][j] == 0:
                    continue
                sg, w2 = normal(st[:r] + (i,) + st[r + 1:], V.par)
                if sg == 0:
                    continue
                out[w2] = out.get(w2, F(0)) + c0 * sg0 * sg * X[i][j]
            passed += V.par[j]
    return {w: c for w, c in out.items() if c != 0}


def pos_norm(w):
    out = 1
    i = 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i]:
            j += 1
        for t in range(2, j - i + 1):
            out *= t
        i = j
    return F(out)


def krein(V, x, y):
    tot = F(0)
    for w, c in y.items():
        lst = []
        sg = 1
        for j in w:
            i, s = V.J[j]
            lst.append(i)
            sg *= s
        s2, w2 = normal(lst, V.par)
        if s2 and w2 in x:
            tot += x[w2] * c * sg * s2 * pos_norm(w2)
    return tot


def symmetry(off):
    return {off: (off, -1), off + 1: (off + 1, 1), off + 2: (off + 2, 1), off + 3: (off + 3, 1),
            off + 4: (off + 5, 1), off + 5: (off + 4, 1)}



K = vec((5, 3, 4, 0))
GH2 = ([0] * 4 + [1, -1]) * 2


def two_colours(A, k):
    V = Modes(([0] * 4 + [1, 1]) * 2, dict(list(symmetry(0).items()) + list(symmetry(6).items())))
    Q = [[F(0)] * 12 for _ in range(12)]
    for a in range(2):
        for b in range(2):
            for m in range(4):
                Q[6 * a + 4][6 * b + m] += -F(A[a][b]) * dot(k, GA.gen(m))
                Q[6 * b + m][6 * a + 5] += F(A[a][b]) * comp(k)[m]
    return V, Q


def by_ghost_number(V, words, gh):
    sec = {}
    for w in words:
        g = sum(gh[j] for j in w)
        if g not in sec:
            sec[g] = []
        sec[g].append(w)
    return sec


def matrix(V, Q, src, dst):
    di = {w: i for i, w in enumerate(dst)}
    M = [[F(0)] * len(src) for _ in dst]
    for j, w in enumerate(src):
        for w2, c in derive(V, Q, 1, {w: F(1)}).items():
            M[di[w2]][j] = c
    return M


def gram(V, words):
    return [[krein(V, {a: F(1)}, {b: F(1)}) for b in words] for a in words]


def physical(V, Q, T):
    """((p, q) of the Krein form at ghost number zero, rank of Q into it, signature of the form on ker Q there,
    nilpotent and self-adjoint on the sector)."""
    S = sector(V, T)
    sec = by_ghost_number(V, S, GH2)
    S0 = sec[0]
    p, q, z = GA.congruence_signature(gram(V, S0))
    r = GA.mat_rank(matrix(V, Q, sec[-1], S0))
    ker = GA.field_kernel(matrix(V, Q, S0, sec[1]))
    vs = [{S0[i]: v[i] for i in range(len(S0)) if v[i] != 0} for v in ker]
    sg = GA.congruence_signature([[krein(V, a, b) for b in vs] for a in vs])
    images = {w: derive(V, Q, 1, {w: F(1)}) for w in S}
    good = all(not derive(V, Q, 1, images[w]) for w in S)
    good = good and all(krein(V, {a: F(1)}, images[b]) == krein(V, images[a], {b: F(1)}) for a in S for b in S)
    return (p, q, z), r, sg, good


def check_signature_of_the_physical_space_is_p_minus_r_and_q_minus_r():
    ok = True
    expect = {F(0): ((2, (4, 0, 2)), (15, (10, 0, 15))), F(1, 2): ((2, (4, 0, 2)), (15, (10, 0, 15))),
              F(1): ((1, (5, 1, 1)), (9, (16, 6, 9))), F(-1): ((1, (5, 1, 1)), (9, (16, 6, 9))),
              F(2): ((2, (4, 0, 2)), (15, (10, 0, 15)))}
    for g, exp in expect.items():
        V, Q = two_colours([[1, g], [g, 1]], K)
        for T, (r_exp, sg_exp) in zip((1, 2), exp):
            pq, r, sg, good = physical(V, Q, T)
            ok = ok and good and pq == ((6, 2, 0) if T == 1 else (25, 15, 0)) and r == r_exp and sg == sg_exp
            # the rule: positive part p - r, negative part q - r, radical of dimension r
            ok = ok and sg == (pq[0] - r, pq[1] - r, r)
    GA.check("(i), (ii), (iv) two colours with ghost matrix [[1, g], [g, 1]]: nilpotent and self-adjoint for every "
             "g; signature of the form on ker Q at ghost number zero is (p - r, q - r, r) with (p, q) = (6, 2), "
             "(25, 15); r = 2, 15 and positive at g = 0, 1/2, 2; r = 1, 9 with 1, 6 negative directions at g = 1, -1",
             ok)
    return ok


def check_zero_momentum_has_no_quartets():
    V, Q = two_colours([[1, 0], [0, 1]], vec((0, 0, 0, 0)))
    a = physical(V, Q, 1)
    b = physical(V, Q, 2)
    ok = a == ((6, 2, 0), 0, (6, 2, 0), True) and b == ((25, 15, 0), 0, (25, 15, 0), True)
    # at a nonzero null momentum the same sectors are positive
    V, Q = two_colours([[1, 0], [0, 1]], K)
    ok = ok and physical(V, Q, 1)[2] == (4, 0, 2) and dot(K, K) == 0
    GA.check("(iv) zero momentum: the charge vanishes, r = 0, the cohomology is the whole sector with signature "
             "(6, 2) and (25, 15); at k = (5, 3, 4, 0) it is (4, 0) with radical 2", ok)
    return ok


def check_every_first_order_deformation_lifts_the_closed_vectors():
    premise(FREE_KREIN_ID)
    V, Q = two_colours([[1, 0], [0, 1]], K)
    W = [w for w in sector(V, 2) if w[0] < 6 <= w[1]]          # one quantum of each colour
    n = len(W)
    gh = [sum(GH2[j] for j in w) for w in W]
    Qm = matrix(V, Q, W, W)
    G = gram(V, W)
    ok = n == 36 and [gh.count(g) for g in (-2, -1, 0, 1, 2)] == [1, 8, 18, 8, 1]
    ok = ok and all(x == 0 for row in GA.mat_mul(Qm, Qm) for x in row) and GA.mat_eq(GA.mat_mul(G, G), [
        [F(int(i == j)) for j in range(n)] for i in range(n)])
    lvl = {g: [i for i in range(n) if gh[i] == g] for g in (-2, -1, 0, 1, 2)}
    # the hypothesis of (iii) on this sector: no cohomology off ghost number zero
    rk = {g: GA.mat_rank([[Qm[i][j] for j in lvl[g]] for i in lvl[g + 1]]) for g in (-2, -1, 0, 1)}
    ok = ok and rk == {-2: 1, -1: 7, 0: 7, 1: 1}
    # self-adjoint maps of ghost number +1: X = E + G E^T G with E supported on ghost numbers -2 -> -1 and -1 -> 0
    unk = [(i, j) for j in lvl[-2] for i in lvl[-1]] + [(i, j) for j in lvl[-1] for i in lvl[0]]

    perm = {}
    for a in range(n):
        b = next(j for j in range(n) if G[a][j] != 0)
        perm[a] = (b, G[a][b])                                   # G is a signed permutation matrix

    def entries(i, j):
        """The nonzero entries of X = E + G E^T G for E the unit matrix at (i, j)."""
        (a, sa), (b, sb) = perm[j], perm[i]
        return {(i, j): F(1), (a, b): sa * sb}
    qcol = {j: [(i, Qm[i][j]) for i in range(n) if Qm[i][j] != 0] for j in range(n)}
    qrow = {i: [(j, Qm[i][j]) for j in range(n) if Qm[i][j] != 0] for i in range(n)}
    eqs = {}
    for t, (i, j) in enumerate(unk):
        for (r, c), v in entries(i, j).items():
            for (a, q) in qcol[r]:                                # (Q0 X)[a][c] += Q0[a][r] X[r][c]
                if (a, c) not in eqs:
                    eqs[(a, c)] = {}
                eqs[(a, c)][t] = eqs[(a, c)].get(t, F(0)) + q * v
            for (b, q) in qrow[c]:                                # (X Q0)[r][b] += X[r][c] Q0[c][b]
                if (r, b) not in eqs:
                    eqs[(r, b)] = {}
                eqs[(r, b)][t] = eqs[(r, b)].get(t, F(0)) + q * v
    rows = [[e.get(t, F(0)) for t in range(len(unk))] for e in eqs.values() if any(x != 0 for x in e.values())]
    sols = GA.field_kernel(rows)

    def full(coeffs):
        X = [[F(0)] * n for _ in range(n)]
        for t, (i, j) in enumerate(unk):
            if coeffs[t] != 0:
                for (r, c), v in entries(i, j).items():
                    X[r][c] += coeffs[t] * v
        return X
    closed = GA.field_kernel([[Qm[i][j] for j in lvl[0]] for i in lvl[1]])
    image = [[Qm[i][j] for i in lvl[1]] for j in lvl[0]]
    moved = 0
    lifts = True
    for t, s in enumerate(sols):
        X = full(s)
        GX = [[perm[a][1] * X[perm[a][0]][b] for b in range(n)] for a in range(n)]
        ok = ok and all(GX[a][b] == GX[b][a] for a in range(n) for b in range(a))
        if t in (0, 53, 105):                                    # dense recomputation on three of them
            C1, C2 = GA.mat_mul(Qm, X), GA.mat_mul(X, Qm)
            ok = ok and all(C1[a][b] + C2[a][b] == 0 for a in range(n) for b in range(n))
            ok = ok and any(x != 0 for row in X for x in row)
        for x in closed:
            y = [sum((X[i][lvl[0][t]] * x[t] for t in range(len(lvl[0]))), F(0)) for i in lvl[1]]
            if any(c != 0 for c in y):
                moved += 1
                lifts = lifts and GA.rank_of_vectors(image + [y]) == 7
    ok = ok and len(unk) == 152 and len(closed) == 11 and GA.rank_of_vectors(image) == 7
    ok = ok and len(sols) == 106 and moved == 357 and lifts
    # a vector of ghost number one outside the image exists, so the test is not empty
    ok = ok and GA.rank_of_vectors(image + [[F(int(i == 0)) for i in range(8)]]) == 8
    GA.check("(iii) two colours, one quantum of each (36 words, ghost numbers 1, 8, 18, 8, 1; ranks of Q0 1, 7, 7, "
             "1, so no cohomology off ghost number zero): the self-adjoint maps of ghost number +1 anticommuting "
             "with Q0 form a space of dimension 106, and each sends each of the 11 closed vectors (357 nonzero images) into the "
             "7-dimensional image of Q0 in the 8-dimensional space of ghost number one", ok)
    return ok


if __name__ == "__main__":
    check_signature_of_the_physical_space_is_p_minus_r_and_q_minus_r()
    check_zero_momentum_has_no_quartets()
    check_every_first_order_deformation_lifts_the_closed_vectors()
    print("failures:", GA.FAILURES)
