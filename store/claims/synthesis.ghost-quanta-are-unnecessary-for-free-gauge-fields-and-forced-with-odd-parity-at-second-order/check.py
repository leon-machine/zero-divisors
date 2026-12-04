"""Ghost quanta: unnecessary for free gauge fields, forced with odd parity at second order. Exact checks.

Conventions of the stored quartet result: at a nonzero null k the one-quantum space has the polarisations e_0..e_3 with
Krein Gram -(e_m . e_n) (the Gupta-Bleuler form), a ghost c and an antighost cb with <c, cb>_K = 1, and the charge
Q1 u = -(k.u) c, Q1 cb = k. Fock space: graded-symmetric words in the modes (bosons: polynomials with the positive form
<z^n, z^n> = n!; ghosts: exterior words), Krein form through the signed permutation of the basis, operators extended as
graded derivations. Vectors are elements of Cl(1,3) (GA.py), products of vectors by GA.dot.
(1) No ghosts: the kernel of the subsidiary operator L (the derivation with L|w> = k.w) on T polarisation quanta has
    dimensions 1, 3, 6, 10 (T = 0..3) and the Krein form on it has signature (T + 1, 0, rest): positive semi-definite
    with a quotient of the dimension of the stored cohomology.
(2) The derivation extending Q1 squares to zero on words with at most three quanta when the ghost quanta are odd, and
    not when they are even: on the word e_0 cb its square is -2 (k.e_0) c k.
(3) Two null momenta k1, k2, one quantum at each: the closed vectors of ghost number zero are M + al c1 cb2 + be cb1 c2
    with k1.M = -al k2 and M.k2 = be k1; their Krein norm is M.M + 2 al be and equals the sum over the transverse plane.
(4) The tree tensor of two gauge quanta emitted by a scalar line: the part symmetric in the generators is annihilated
    by both contractions; the antisymmetric part has k1.M = -(P.k2/q^2) k2 and M.k2 = (P.k1/q^2) k1, so it is closed
    only with nonzero ghost components, and only with the coefficient -1 of the self-coupling term.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement

import GA
from tp_premise import premise

FREE_KREIN_ID = "synthesis.free-krein-form-and-ghost-pair-forced-by-covariance-gauge-exactness-and-photon-energy"
TREE_TENSOR_ID = "synthesis.tree-tensor-of-a-scalar-line-with-two-gauge-quanta-from-the-stored-density"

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


def charge(k, off, n):
    """Q1 e_m = -(k.e_m) c, Q1 cb = k on the modes off..off+5 = e_0..e_3, c, cb."""
    Q = [[F(0)] * n for _ in range(n)]
    for m in range(4):
        Q[off + 4][off + m] = -dot(k, GA.gen(m))
        Q[off + m][off + 5] = comp(k)[m]
    return Q


def symmetry(off):
    return {off: (off, -1), off + 1: (off + 1, 1), off + 2: (off + 2, 1), off + 3: (off + 3, 1),
            off + 4: (off + 5, 1), off + 5: (off + 4, 1)}


K1 = vec((5, 3, 4, 0))
K2 = vec((5, -3, -4, 0))
E1 = GA.gen(3)
E2 = vec((0, F(4, 5), F(-3, 5), 0))


def two_momenta():
    V = Modes(([0] * 4 + [1, 1]) * 2, dict(list(symmetry(0).items()) + list(symmetry(6).items())))
    A, B = charge(K1, 0, 12), charge(K2, 6, 12)
    Q = [[A[i][j] + B[i][j] for j in range(12)] for i in range(12)]
    return V, Q


# ---------------------------------------------------------------- tensors on pairs of polarisations
def outer(u, w):
    return [[a * b for b in comp(w)] for a in comp(u)]


def tadd(*Ts):
    return [[sum((T[m][n] for T in Ts), F(0)) for n in range(4)] for m in range(4)]


def tscal(c, T):
    return [[c * x for x in r] for r in T]


METRIC = [[F(SQ[m]) if m == n else F(0) for n in range(4)] for m in range(4)]


def first(k, M):
    """The vector M(k, .)."""
    return [sum((SQ[m] * comp(k)[m] * M[m][n] for m in range(4)), F(0)) for n in range(4)]


def second(M, k):
    """The vector M(., k)."""
    return [sum((SQ[n] * comp(k)[n] * M[m][n] for n in range(4)), F(0)) for m in range(4)]


def value(M, u, w):
    return sum((SQ[m] * SQ[n] * comp(u)[m] * comp(w)[n] * M[m][n] for m in range(4) for n in range(4)), F(0))


def square(M):
    return sum((SQ[m] * SQ[n] * M[m][n] ** 2 for m in range(4) for n in range(4)), F(0))


def transverse_sum(M):
    return sum((value(M, a, b) ** 2 for a in (E1, E2) for b in (E1, E2)), F(0))


def tree(p, pp, k1, k2, lam):
    """The tree tensor of a scalar line p -> pp emitting quanta k1, k2 (p = pp + k1 + k2):
    X_b X_a tau_1 + X_a X_b tau_2 - {X_a, X_b} metric + lam [X_a, X_b] s = {X_a, X_b} M_S + [X_a, X_b] M_A."""
    d1 = -2 * dot(p, k1)
    d2 = -2 * dot(p, k2)
    two = F(2)
    t1 = tscal(1 / d1, outer(GA.sub(GA.scal(two, p), k1), GA.add(GA.scal(two, pp), k2)))
    t2 = tscal(1 / d2, outer(GA.add(GA.scal(two, pp), k1), GA.sub(GA.scal(two, p), k2)))
    P = GA.add(p, pp)
    q = GA.neg(GA.add(k1, k2))
    q2 = dot(q, q)
    s = tadd(outer(P, GA.sub(q, k1)), tscal(dot(P, GA.sub(k1, k2)), METRIC), outer(GA.sub(k2, q), P))
    s = tscal(1 / q2, s)
    MS = tadd(tscal(F(1, 2), tadd(t1, t2)), tscal(F(-1), METRIC))
    MA = tadd(tscal(F(1, 2), tadd(t2, tscal(F(-1), t1))), tscal(lam, s))
    return MS, MA, P, q2


def fock_vector(M, al, be):
    out = {(m, 6 + n): M[m][n] for m in range(4) for n in range(4) if M[m][n] != 0}
    if al != 0:
        out[(4, 11)] = al
    if be != 0:
        out[(5, 10)] = be
    return out


# ---------------------------------------------------------------- checks
def check_subsidiary_condition_without_ghosts_gives_the_stored_physical_space():
    premise(FREE_KREIN_ID)
    V = Modes([0] * 4, {0: (0, -1), 1: (1, 1), 2: (2, 1), 3: (3, 1)})
    kc = comp(K1)
    found = []
    for T in range(4):
        S = sector(V, T)
        Sm = sector(V, T - 1) if T else []
        di = {w: i for i, w in enumerate(Sm)}
        M = [[F(0)] * len(S) for _ in Sm]
        for j, w in enumerate(S):
            for m in set(w):
                lst = list(w)
                lst.remove(m)
                M[di[tuple(lst)]][j] += SQ[m] * kc[m] * w.count(m)
        if Sm:
            ker = GA.field_kernel(M)
        else:
            ker = [[F(1)]]
        vs = [{S[i]: v[i] for i in range(len(S)) if v[i] != 0} for v in ker]
        G = [[krein(V, a, b) for b in vs] for a in vs]
        found.append((len(ker), GA.congruence_signature(G)))
    # kernel = polynomials on k-perp (dimension of the T-th symmetric power of a 3-space); the Krein form on it is
    # positive semi-definite, positive part of the dimension T + 1 of the stored cohomology (stored: 1, 2, 3, 4)
    ok = found == [(1, (1, 0, 0)), (3, (2, 0, 1)), (6, (3, 0, 3)), (10, (4, 0, 6))]
    ok = ok and dot(K1, K1) == 0 and dot(K1, E1) == 0 and dot(K1, E2) == 0 and dot(E1, E1) == -1 == dot(E2, E2)
    GA.check("(i) no ghosts: ker L on T = 0..3 polarisation quanta has dimensions 1, 3, 6, 10 and Krein signature "
             "(T + 1, 0, rest), the positive part of the dimension of the stored cohomology", ok)
    return ok


def check_charge_is_nilpotent_only_with_odd_ghost_quanta():
    Q = charge(K1, 0, 6)
    bad = {}
    for parity in (1, 0):
        V = Modes([0] * 4 + [parity] * 2, symmetry(0))
        bad[parity] = [sum(1 for w in sector(V, T) if derive(V, Q, 1, derive(V, Q, 1, {w: F(1)})))
                       for T in range(4)]
    ok = bad[1] == [0, 0, 0, 0] and bad[0] == [0, 0, 10, 40]
    V = Modes([0] * 6, symmetry(0))
    sq = derive(V, Q, 1, derive(V, Q, 1, {(0, 5): F(1)}))
    # even ghosts: Q^2 (e_0 cb) = -2 (k.e_0) c k = -10 c (5 e_0 + 3 e_1 + 4 e_2)
    ok = ok and sq == {(0, 4): F(-50), (1, 4): F(-30), (2, 4): F(-40)}
    GA.check("(ii) the derivation extending Q1 squares to zero on all words of at most three quanta with odd ghost "
             "quanta; with even ones it fails on 10 words of two quanta and 40 of three, Q^2(e_0 cb) = -2(k.e_0) c k", ok)
    return ok


def check_two_quantum_closed_vectors_and_their_norm():
    V, Q = two_momenta()
    gh = ([0] * 4 + [1, -1]) * 2
    S11 = [w for w in sector(V, 2) if w[0] < 6 <= w[1]]
    S = {g: [w for w in S11 if gh[w[0]] + gh[w[1]] == g] for g in (-1, 0, 1)}

    def mat(src, dst):
        di = {w: i for i, w in enumerate(dst)}
        M = [[F(0)] * len(src) for _ in dst]
        for j, w in enumerate(src):
            for w2, c in derive(V, Q, 1, {w: F(1)}).items():
                M[di[w2]][j] = c
        return M
    ker = GA.field_kernel(mat(S[0], S[1]))
    vs = [{S[0][i]: v[i] for i in range(len(S[0])) if v[i] != 0} for v in ker]
    G = [[krein(V, a, b) for b in vs] for a in vs]
    ok = (len(S11), len(S[0]), len(S[1]), len(S[-1])) == (36, 18, 8, 8)
    ok = ok and len(ker) == 11 and GA.mat_rank(mat(S[-1], S[0])) == 7 and GA.congruence_signature(G) == (4, 0, 7)
    ok = ok and krein(V, {(4, 11): F(1)}, {(5, 10): F(1)}) == 1 and krein(V, {(4, 11): F(1)}, {(4, 11): F(1)}) == 0
    # every closed vector, and a combination with both ghost components, obeys the two conditions and the identity
    combo = {}
    for t, v in enumerate(vs):
        for w, c in v.items():
            combo[w] = combo.get(w, F(0)) + (t + 1) * c
    seen_ghost = False
    for v in vs + [combo]:
        M = [[v.get((m, 6 + n), F(0)) for n in range(4)] for m in range(4)]
        al, be = v.get((4, 11), F(0)), v.get((5, 10), F(0))
        ok = ok and first(K1, M) == [-al * x for x in comp(K2)] and second(M, K2) == [be * x for x in comp(K1)]
        ok = ok and krein(V, v, v) == square(M) + 2 * al * be == transverse_sum(M)
        seen_ghost = seen_ghost or (al != 0 and be != 0)
    ok = ok and seen_ghost
    # conversely a vector with no ghost part and k1.M != 0 is not closed
    ok = ok and bool(derive(V, Q, 1, fock_vector(outer(K2, E1), 0, 0)))
    GA.check("(iii) one quantum at each of k1, k2: 36 words, 18 of ghost number zero, 11 closed, 7 exact, Krein "
             "signature (4, 0, 7); closed means k1.M = -al k2 and M.k2 = be k1, and the norm M.M + 2 al be is the "
             "transverse sum", ok)
    return ok


def check_tree_vector_of_a_scalar_line_is_closed_only_with_its_ghost_components():
    premise(TREE_TENSOR_ID)
    V, Q = two_momenta()
    p, pp = vec((5, 1, 2, 2)), vec((-5, 1, 2, 2))
    ok = dot(p, p) == 16 == dot(pp, pp) and GA.eq(GA.sub(p, pp), GA.add(K1, K2)) and dot(K2, K2) == 0
    MS, MA, P, q2 = tree(p, pp, K1, K2, F(-1))
    al, be = dot(P, K2) / q2, dot(P, K1) / q2
    ok = ok and q2 == 100 and al == F(11, 50) and be == -al
    zero = [F(0)] * 4
    ok = ok and first(K1, MS) == zero and second(MS, K2) == zero
    ok = ok and first(K1, MA) == [-al * x for x in comp(K2)] and second(MA, K2) == [be * x for x in comp(K1)]
    # the Fock vectors: the symmetric part is closed with no ghosts; the antisymmetric part only with both
    ok = ok and not derive(V, Q, 1, fock_vector(MS, 0, 0))
    psi = fock_vector(MA, al, be)
    ok = ok and not derive(V, Q, 1, psi)
    ok = ok and bool(derive(V, Q, 1, fock_vector(MA, 0, 0))) and bool(derive(V, Q, 1, fock_vector(MA, al, 0)))
    ok = ok and bool(derive(V, Q, 1, fock_vector(MA, -al, be)))
    # norms: the polarisation sum alone overcounts the transverse sum by 2 al^2 = (P.k2)^2 / (2 (k1.k2)^2)
    ok = ok and square(MA) == F(354409, 992250) and transverse_sum(MA) == F(645898, 2480625)
    ok = ok and krein(V, psi, psi) == transverse_sum(MA) == square(MA) - 2 * al ** 2
    ok = ok and 2 * al ** 2 == F(121, 1250) == dot(P, K2) ** 2 / (2 * dot(K1, K2) ** 2)
    ok = ok and square(MS) == transverse_sum(MS) == F(5338, 3969)
    # another coefficient of the self-coupling term: k1.M_A is not along k2, so no ghost components close it
    for lam in (F(0), F(1), F(-2)):
        MAl = tree(p, pp, K1, K2, lam)[1]
        v = first(K1, MAl)
        c2 = comp(K2)
        ok = ok and any(v[m] * c2[n] != v[n] * c2[m] for m in range(4) for n in range(4))
    GA.check("(iv) scalar line p = (5,1,2,2), p' = (-5,1,2,2), k1 = (5,3,4,0), k2 = (5,-3,-4,0): symmetric part "
             "closed without ghosts; antisymmetric part has k1.M = -(11/50) k2, M.k2 = -(11/50) k1, closed only "
             "with ghost components 11/50, -11/50; transverse sum 645898/2480625 = M.M - 121/1250; coefficients "
             "0, 1, -2 of the self-coupling term cannot be closed", ok)
    return ok


if __name__ == "__main__":
    check_subsidiary_condition_without_ghosts_gives_the_stored_physical_space()
    check_charge_is_nilpotent_only_with_odd_ghost_quanta()
    check_two_quantum_closed_vectors_and_their_norm()
    check_tree_vector_of_a_scalar_line_is_closed_only_with_its_ghost_components()
    print("failures:", GA.FAILURES)
