"""Exact checks: a window Sugawara split with no remainder is a Lie bracket on dual channels, currents, channels.

Channels V = k^n (columns), dual channels V* (rows), f a Lie algebra of n x n matrices, C a symmetric invariant
tensor in f (x) f, C_{xy,zu}.  The bracket on g = V* + f + V: commutator on f, [X, s] = X s, [X, t*] = -t* X,
[s, t*] = D(s, t*) with D(s, t*)_{wu} = sum C_{ty,wu} s_y t_t, and [V, V] = [V*, V*] = 0.
A_C(a,b,c,d) = C_{ac,bd} - C_{ad,bc}, K_C = sum_y C_{xy,yu} (the stored window lemma's tensors).
(1) small families: the bracket is a Lie bracket exactly when A_C = 0; every solution is the Sugawara vector
    kappa_i = 1/(2 + lambda_i) up to scale; then K_C = 1/2 and the Killing form is (2 + lambda_i) tr on f_i.
(2) windows: for a passing family the energy equals the sum of the Sugawara parts on every state of a window;
    for a failing family the one-body part is off and a quartic remainder is left.
(3) the sixteen channels in Cl(5,5): [psi, phi*] = <psi phi*>_0 + (1/3) <psi phi*>_2, and the Jacobi identity:
    on the triples of two channels and a dual channel, and on every triple of basis elements of the algebra of
    dimension 78 (all types), where a wrong ratio of the coefficients fails.
(4) the 78-dimensional algebra: Killing form 6 tr on the bivectors, 32 on the number generator; 72 roots of one
    length; six simple roots whose Cartan matrix has the E6 diagram.
(5) stored subalgebras of the chain, with every invariant quadratic tensor of their centraliser torus.
"""
import itertools
from fractions import Fraction as F

import GA
import fock
from tp_premise import premise

PARENT = "synthesis.window-energy-of-one-generation-is-exactly-the-so10-sugawara-energy"


# ------------------------------------------------------------------ exact matrices (lists of rows of Fractions)
def _zero(n):
    return [[F(0)] * n for _ in range(n)]


def _one(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def _E(n, a, b):
    M = _zero(n)
    M[a][b] = F(1)
    return M


def _mm(A, B):
    n = len(A)
    out = _zero(n)
    for i in range(n):
        Ai, Oi = A[i], out[i]
        for l in range(n):
            a = Ai[l]
            if a:
                Bl = B[l]
                for j in range(n):
                    if Bl[j]:
                        Oi[j] += a * Bl[j]
    return out


def _lin(n, *pairs):
    out = _zero(n)
    for c, X in pairs:
        c = F(c)
        if not c:
            continue
        for i in range(n):
            Xi, Oi = X[i], out[i]
            for j in range(n):
                if Xi[j]:
                    Oi[j] += c * Xi[j]
    return out


def _comm(A, B):
    return _lin(len(A), (1, _mm(A, B)), (-1, _mm(B, A)))


def _trprod(A, B):
    n = len(A)
    return sum((A[i][j] * B[j][i] for i in range(n) for j in range(n) if A[i][j]), F(0))


def _inv(G):
    k = len(G)
    A = [list(r) + [F(int(i == j)) for j in range(k)] for i, r in enumerate(G)]
    for c in range(k):
        p = next(r for r in range(c, k) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(k):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [r[k:] for r in A]


def _dual(B):
    """the trace-dual family: tr(B^a B_b) = delta_ab"""
    n = len(B[0])
    Gi = _inv([[_trprod(X, Y) for Y in B] for X in B])
    return [_lin(n, *[(Gi[a][b], B[b]) for b in range(len(B)) if Gi[a][b]]) for a in range(len(B))]


def _tensor(B, D):
    """C_{xy,zu} = sum_A D_A[x][y] B_A[z][u]"""
    n = len(B[0])
    C = {}
    for M, Md in zip(B, D):
        nz = [(z, u, M[z][u]) for z in range(n) for u in range(n) if M[z][u]]
        for x in range(n):
            for y in range(n):
                d = Md[x][y]
                if d:
                    for z, u, c in nz:
                        C[(x, y, z, u)] = C.get((x, y, z, u), 0) + d * c
    return {k: v for k, v in C.items() if v}


def _cas(B):
    return _tensor(B, _dual(B))


def _combo(*pairs):
    C = {}
    for c, T in pairs:
        for k, v in T.items():
            C[k] = C.get(k, 0) + F(c) * v
    return {k: v for k, v in C.items() if v}


def _A_of(C):
    """A_C(a,b,c,d) = C_{ac,bd} - C_{ad,bc}, as a dictionary on (a,b,c,d)"""
    A = {}
    for (a, c, b, d), v in C.items():
        A[(a, b, c, d)] = A.get((a, b, c, d), 0) + v
        A[(a, b, d, c)] = A.get((a, b, d, c), 0) - v
    return {k: v for k, v in A.items() if v}


def _K_of(C, n):
    K = _zero(n)
    for (x, y, z, u), v in C.items():
        if y == z:
            K[x][u] += v
    return K


def _lam(B):
    """the adjoint Casimir: sum_A [B^A, [B_A, X]] = lam X for every X of the family (None if not a scalar)"""
    D, n = _dual(B), len(B[0])
    vals = set()
    for X in B:
        acc = _zero(n)
        for M, Md in zip(B, D):
            acc = _lin(n, (1, acc), (1, _comm(Md, _comm(M, X))))
        for i in range(n):
            for j in range(n):
                if X[i][j]:
                    vals.add(acc[i][j] / X[i][j])
                elif acc[i][j]:
                    return None
    return vals.pop() if len(vals) == 1 else None


def _nullspace(rows, m):
    R = [list(r) for r in rows]
    piv, r = [], 0
    for c in range(m):
        p = next((i for i in range(r, len(R)) if R[i][c] != 0), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        pv = R[r][c]
        R[r] = [x / pv for x in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != 0:
                f = R[i][c]
                R[i] = [x - f * y for x, y in zip(R[i], R[r])]
        piv.append(c)
        r += 1
    out = []
    for fc in [c for c in range(m) if c not in piv]:
        v = [F(0)] * m
        v[fc] = F(1)
        for i, pc in enumerate(piv):
            v[pc] = -R[i][fc]
        out.append(v)
    return out


def _solutions(tensors):
    """all kappa with sum_i kappa_i A_{C_i} = 0"""
    As = [_A_of(C) for C in tensors]
    keys = set().union(*[set(A) for A in As])
    rows = {tuple(A.get(k, F(0)) for A in As) for k in keys}
    return _nullspace(sorted(rows), len(tensors))


# ------------------------------------------------------------------ the bracket on V* + f + V
def _D(C, n):
    """D[x][t] = [e_x, e_t^*], the matrix with entries C_{tx,wu}"""
    D = [[_zero(n) for _ in range(n)] for _ in range(n)]
    for (t, x, w, u), v in C.items():
        D[x][t][w][u] += v
    return D


def _bracket(D, n, a, b):
    """elements are triples (matrix in f, column s, row t)"""
    (X, s, t), (Y, s2, t2) = a, b
    Z = _comm(X, Y)
    for x in range(n):
        for tt in range(n):
            c = s[x] * t2[tt] - s2[x] * t[tt]
            if c:
                Z = _lin(n, (1, Z), (c, D[x][tt]))
    sv = [sum((X[i][j] * s2[j] - Y[i][j] * s[j] for j in range(n)), F(0)) for i in range(n)]
    tv = [sum((t[i] * Y[i][j] - t2[i] * X[i][j] for i in range(n)), F(0)) for j in range(n)]
    return (Z, sv, tv)


def _basis(FB, n):
    z = [F(0)] * n
    out = [(M, z, z) for M in FB]
    for x in range(n):
        out.append((_zero(n), [F(int(i == x)) for i in range(n)], z))
    for x in range(n):
        out.append((_zero(n), z, [F(int(i == x)) for i in range(n)]))
    return out


def _add3(n, *us):
    return (_lin(n, *[(1, u[0]) for u in us]), [sum(c) for c in zip(*[u[1] for u in us])],
            [sum(c) for c in zip(*[u[2] for u in us])])


def _is_zero3(u):
    return not any(any(r) for r in u[0]) and not any(u[1]) and not any(u[2])


def _jacobi_failures(D, FB, n):
    Bs = _basis(FB, n)
    bad = 0
    for i in range(len(Bs)):
        for j in range(i + 1, len(Bs)):
            bij = _bracket(D, n, Bs[i], Bs[j])
            for k in range(j + 1, len(Bs)):
                J = _add3(n, _bracket(D, n, bij, Bs[k]),
                          _bracket(D, n, _bracket(D, n, Bs[j], Bs[k]), Bs[i]),
                          _bracket(D, n, _bracket(D, n, Bs[k], Bs[i]), Bs[j]))
                if not _is_zero3(J):
                    bad += 1
    return bad


def _entries(M):
    return {(i, j): c for i, r in enumerate(M) for j, c in enumerate(r) if c}


def _structure_constants(FB, n, Ds):
    """for each bracket tensor D of the list Ds: the brackets [b_i, b_j], i < j, of the basis _basis(FB, n) of
    V* + f + V (currents, then channels, then dual channels), as dictionaries of coordinates on that basis; zero
    brackets are left out.  A bracket of two currents, or of a channel with a dual channel, is expanded on FB by
    the trace form, and the expansion is required to give the bracket back (the brackets close on the family).
    The brackets with a current do not depend on D and are computed once"""
    nf = len(FB)
    ent = [_entries(M) for M in FB]
    at = {}                                                     # position (j, i) -> the (k, FB^k[i][j])
    for k, Md in enumerate(_dual(FB)):
        for (i, j), d in _entries(Md).items():
            at[(j, i)] = at.get((j, i), []) + [(k, d)]

    def coords(Z):                                              # c_k = tr(FB^k Z), Z given by its entries
        c = {}
        for pos, z in Z.items():
            for k, d in at.get(pos, ()):
                c[k] = c.get(k, 0) + d * z
        c = {k: a for k, a in c.items() if a}
        back = {}
        for k, a in c.items():
            for pos, m in ent[k].items():
                back[pos] = back.get(pos, 0) + a * m
        assert {pos: m for pos, m in back.items() if m} == Z
        return c

    base = {}
    for a in range(nf):
        for b in range(a + 1, nf):                              # [X, Y] = XY - YX
            Z = {}
            for (i, l), x in ent[a].items():
                for (p, q), y in ent[b].items():
                    if l == p:
                        Z[(i, q)] = Z.get((i, q), 0) + x * y
                    if q == i:
                        Z[(p, l)] = Z.get((p, l), 0) - y * x
            base[(a, b)] = coords({pos: m for pos, m in Z.items() if m})
        for x in range(n):                                      # [X, e_x] = X e_x and [X, e_x^*] = -e_x^* X
            base[(a, nf + x)] = {nf + i: FB[a][i][x] for i in range(n) if FB[a][i][x]}
            base[(a, nf + n + x)] = {nf + n + j: -FB[a][x][j] for j in range(n) if FB[a][x][j]}
    tables = []
    for D in Ds:
        sc = dict(base)
        for x in range(n):
            for t in range(n):                                  # [e_x, e_t^*] = D(e_x, e_t^*)
                sc[(nf + x, nf + n + t)] = coords(_entries(D[x][t]))
        tables.append({pair: c for pair, c in sc.items() if c})
    return tables


def _jacobi_on_all_triples(sc, N):
    """over all triples i < j < k of the N basis elements: the number of triples, of those in which some double
    bracket has a nonzero term, and of those whose Jacobi sum [[i, j], k] + [[j, k], i] + [[k, i], j] is not zero"""
    full = [dict() for _ in range(N)]
    for (i, j), c in sc.items():
        full[i][j] = c
        full[j][i] = {k: -a for k, a in c.items()}

    def double(first, r, acc):                                  # acc += [first, b_r]; the number of nonzero terms
        terms = 0
        for m, a in first.items():
            second = full[m].get(r)
            if second:
                terms += 1
                for l, b in second.items():
                    acc[l] = acc.get(l, 0) + a * b
        return terms

    triples = live = bad = 0
    for i in range(N):
        for j in range(i + 1, N):
            bij = full[i].get(j)
            for k in range(j + 1, N):
                triples += 1
                bjk, bki = full[j].get(k), full[k].get(i)
                acc, terms = {}, 0
                if bij:
                    terms += double(bij, k, acc)
                if bjk:
                    terms += double(bjk, i, acc)
                if bki:
                    terms += double(bki, j, acc)
                live += bool(terms)
                bad += any(acc.values())
    return triples, live, bad


def _killing(D, FB, n, a, b):
    """tr_g(ad a ad b) on g = V* + f + V, the trace over f taken with the trace-dual family"""
    FBd = _dual(FB)
    Bs = _basis(FB, n)
    tot = F(0)
    for k, e in enumerate(Bs):
        w = _bracket(D, n, a, _bracket(D, n, b, e))
        if k < len(FB):
            tot += _trprod(FBd[k], w[0])
        elif k < len(FB) + n:
            tot += w[1][k - len(FB)]
        else:
            tot += w[2][k - len(FB) - n]
    return tot


# ------------------------------------------------------------------ small families
def _sl(n):
    return [_E(n, a, b) for a in range(n) for b in range(n) if a != b] + \
           [_lin(n, (1, _E(n, a, a)), (-1, _E(n, a + 1, a + 1))) for a in range(n - 1)]


def _kron(A, B):
    p, q = len(A), len(B)
    M = _zero(p * q)
    for i in range(p):
        for j in range(p):
            if A[i][j]:
                for k in range(q):
                    for l in range(q):
                        M[i * q + k][j * q + l] = A[i][j] * B[k][l]
    return M


def _so3():
    return [_lin(3, (1, _E(3, a, b)), (-1, _E(3, b, a))) for a in range(3) for b in range(a + 1, 3)]


def _sym3():
    """sl(2) on the cubic forms: e, f, h on a space of dimension 4"""
    e, f, h = _zero(4), _zero(4), _zero(4)
    for i in range(3):
        e[i][i + 1] = F(i + 1)
        f[i + 1][i] = F(3 - i)
    for i in range(4):
        h[i][i] = F(3 - 2 * i)
    assert _comm(e, f) == h
    return [e, f, h]


def _families():
    two = _sl(2)
    return {
        "gl(2)": (2, [_sl(2), [_one(2)]]),
        "gl(3)": (3, [_sl(3), [_one(3)]]),
        "so(3) + 1 on three channels": (3, [_so3(), [_one(3)]]),
        "sl(2) + sl(2) + 1 on 2 x 2": (4, [[_kron(X, _one(2)) for X in two], [_kron(_one(2), X) for X in two],
                                          [_one(4)]]),
        "sl(2) + 1 on cubic forms": (4, [_sym3(), [_one(4)]]),
    }


def check_bracket_is_a_lie_bracket_exactly_when_the_antisymmetrised_tensor_vanishes():
    fams = _families()
    expected_lam = {"gl(2)": [F(4)], "gl(3)": [F(6)], "so(3) + 1 on three channels": [F(1)],
                    "sl(2) + sl(2) + 1 on 2 x 2": [F(2), F(2)], "sl(2) + 1 on cubic forms": [F(2, 5)]}
    passing = 0
    for name, (n, ideals) in fams.items():
        tens = [_cas(B) for B in ideals]
        lams = [_lam(B) if len(B) > 1 else F(0) for B in ideals]
        assert lams[:-1] == expected_lam[name] and lams[-1] == 0
        sug = [1 / (2 + l) for l in lams]                      # the Sugawara coefficients
        sols = _solutions(tens)
        FB = [M for B in ideals for M in B]
        C = _combo(*zip(sug, tens))
        D = _D(C, n)
        if name == "sl(2) + 1 on cubic forms":
            # no coefficients remove the remainder; the bracket with the Sugawara coefficients is not a Lie bracket
            assert sols == [] and _A_of(C) != {}
            assert _jacobi_failures(D, FB, n) > 0
            K = _K_of(C, n)
            assert K == _lin(n, (F(7, 16), _one(n)))            # and the one-body coefficient is not 1/2
            continue
        passing += 1
        # one solution up to scale, and it is the Sugawara vector
        assert len(sols) == 1
        s = sols[0]
        assert all(s[i] * sug[-1] == sug[i] * s[-1] for i in range(len(sug))) and s[-1] != 0
        assert _A_of(C) == {}
        assert _jacobi_failures(D, FB, n) == 0                  # every triple of basis elements, all types
        assert _K_of(C, n) == _lin(n, (F(1, 2), _one(n)))       # K_C = 1/2: forced, not assumed
        # Killing form: (2 + lambda_i) tr on f_i; channels pair with dual channels by t* s
        Bs = _basis(FB, n)
        for B, l in zip(ideals, lams):
            X = (B[0], [F(0)] * n, [F(0)] * n)
            Y = (_dual(B)[0], [F(0)] * n, [F(0)] * n)
            assert _killing(D, FB, n, X, Y) == (2 + l) * _trprod(B[0], _dual(B)[0]) == 2 + l
        ex, e0t, e1t = Bs[len(FB)], Bs[len(FB) + n], Bs[len(FB) + n + 1]
        assert _killing(D, FB, n, ex, e0t) == 1 and _killing(D, FB, n, ex, e1t) == 0
        # a wrong coefficient breaks the Jacobi identity
        Cbad = _combo(*zip([sug[0] + F(1, 7)] + sug[1:], tens))
        assert _A_of(Cbad) != {} and _jacobi_failures(_D(Cbad, n), FB, n) > 0
        # central values add up to the number of channels
        assert sum((2 * len(B) * k for B, k in zip(ideals, sug)), F(0)) == n
    assert passing == 4
    return True


# ------------------------------------------------------------------ windows
class _Win(object):
    def __init__(self, n, L):
        self.n, self.L = n, L

    def idx(self, x, k):
        return x * self.L + k

    def cur(self, M, m, v):
        out = {}
        for x in range(self.n):
            for y in range(self.n):
                a = M[x][y]
                if not a:
                    continue
                for k in range(self.L):
                    if 0 <= k + m < self.L:
                        for s, c in fock.cre_on(self.idx(x, k), fock.ann_on(self.idx(y, k + m), v)).items():
                            out[s] = out.get(s, 0) + a * c
        return {s: c for s, c in out.items() if c}

    def energy(self, v):
        out = {}
        for S, c in v.items():
            e = sum((F(2 * k + 1, 2) for x in range(self.n) for k in range(self.L) if S >> self.idx(x, k) & 1), F(0))
            if e:
                out[S] = e * c
        return out

    def phi(self, B, D, v):
        """2 sum_{q>=1} J(D_A)_{-q} J(B_A)_q v + J(D_A)_0 J(B_A)_0 v"""
        out = {}
        for q in range(self.L):
            for M, Md in zip(B, D):
                inner = self.cur(M, q, v)
                if inner:
                    for s, c in self.cur(Md, -q, inner).items():
                        out[s] = out.get(s, 0) + (2 if q else 1) * c
        return {s: c for s, c in out.items() if c}


def _vsub(u, v):
    out = dict(u)
    for s, c in v.items():
        out[s] = out.get(s, 0) - c
    return {s: c for s, c in out.items() if c}


def _sum_of_sugawara_parts(W, ideals, lams, v):
    out = {}
    for B, l in zip(ideals, lams):
        for s, c in W.phi(B, _dual(B), v).items():
            out[s] = out.get(s, 0) + c / (2 + l)
    return {s: c for s, c in out.items() if c}


def _ket(S):
    return {S: F(1)}


def _scaled(c, v):
    return {s: c * x for s, x in v.items() if c * x}


def _states(W, counts=None):
    return [S for S in range(1 << W.n * W.L) if counts is None or fock.popcount(S) in counts]


def check_window_energy_is_the_sum_of_the_sugawara_parts_for_a_passing_family_only():
    premise(PARENT)
    premise("field-theory.imported-tower-limit")
    fams = _families()
    # passing: so(3) + 1 on three channels, a window of two levels, every basis state
    n, ideals = fams["so(3) + 1 on three channels"]
    W = _Win(n, 2)
    lams = [_lam(ideals[0]), F(0)]
    assert lams[0] == 1 and len(_states(W)) == 64
    for S in _states(W):
        assert _sum_of_sugawara_parts(W, ideals, lams, _ket(S)) == W.energy(_ket(S))
    # the Sugawara denominators are needed: 2 + lambda = 3, not 4
    assert any(_sum_of_sugawara_parts(W, ideals, [F(2), F(0)], _ket(S)) != W.energy(_ket(S)) for S in _states(W))
    # passing: sl(2) + sl(2) + 1 on four channels, two levels, the states of at most two fermions
    n, ideals = fams["sl(2) + sl(2) + 1 on 2 x 2"]
    W = _Win(n, 2)
    few = _states(W, (0, 1, 2))
    assert len(few) == 37
    for S in few:
        assert _sum_of_sugawara_parts(W, ideals, [F(2), F(2), F(0)], _ket(S)) == W.energy(_ket(S))
    # failing: sl(2) + 1 on cubic forms; by the stored lemma the sum is (7/8) H minus a quartic remainder
    n, ideals = fams["sl(2) + 1 on cubic forms"]
    W = _Win(n, 2)
    lams = [_lam(ideals[0]), F(0)]
    assert lams[0] == F(2, 5)
    ones, twos = _states(W, (1,)), _states(W, (2,))
    assert len(ones) == 8 and len(twos) == 28
    for S in ones:                                   # the quartic term vanishes on one fermion
        assert _sum_of_sugawara_parts(W, ideals, lams, _ket(S)) == _scaled(F(7, 8), W.energy(_ket(S)))
    left = [S for S in twos
            if _sum_of_sugawara_parts(W, ideals, lams, _ket(S)) != _scaled(F(7, 8), W.energy(_ket(S)))]
    assert len(left) == 24                           # a remainder that is not a one-body operator
    return True


# ------------------------------------------------------------------ the sixteen channels in Cl(5,5)
MODES = 5
SQ = GA.sig(MODES, MODES)          # e_j = generator j (square +1), f_j = generator MODES + j (square -1)


def _gm(*xs):
    out = GA.sc(F(1))
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def _vw():
    v = [GA.scal(F(1, 2), GA.add(GA.gen(j), GA.gen(MODES + j))) for j in range(MODES)]     # creates
    w = [GA.scal(F(1, 2), GA.sub(GA.gen(j), GA.gen(MODES + j))) for j in range(MODES)]     # annihilates
    return v, w


def _module():
    """the even half of the ideal Cl(5,5) P, its dual, and the matrices of the 45 bivector blades on it"""
    v, w = _vw()
    P = _gm(*[_gm(w[j], v[j]) for j in range(MODES)])
    subsets = sorted([S for S in itertools.product((0, 1), repeat=MODES) if sum(S) % 2 == 0],
                     key=lambda S: (sum(S), tuple(-x for x in S)))
    psi, phi, lead = [], [], []
    for S in subsets:
        on = [j for j in range(MODES) if S[j]]
        psi.append(_gm(*([v[j] for j in on] + [P])))
        phi.append(_gm(*([P] + [w[j] for j in reversed(on)])))
        lead.append(tuple(on))                         # the blade e_S occurs in psi_T only for T = S
    def coords(y):
        return [y.get(lead[i], F(0)) / psi[i][lead[i]] for i in range(len(psi))]
    blades = [(p, q) for p in range(2 * MODES) for q in range(p + 1, 2 * MODES)]
    mats = {}
    for b in blades:
        M = _zero(len(psi))
        for j, s in enumerate(psi):
            y = GA.mul({b: F(1)}, s, SQ)
            col = coords(y)
            for i, c in enumerate(col):
                M[i][j] = c
        mats[b] = M
    return v, w, P, psi, phi, blades, mats, coords


def _bivector_family(mats, blades):
    B = [_lin(16, (F(1, 2), mats[b])) for b in blades]         # the generators (1/2) g_p g_q
    return B


def check_the_sixteen_bracket_is_the_scalar_part_plus_a_third_of_the_bivector_part():
    premise(PARENT)
    premise("synthesis.spin10-clause-content-is-the-neutral-singlet-choice")
    premise("synthesis.slot-module-light-ray-arrays-are-weyl-components")
    v, w, P, psi, phi, blades, mats, coords = _module()
    n = len(psi)
    assert n == 16 and len(blades) == 45
    assert GA.eq(GA.mul(P, P, SQ), P) and P[()] == F(1, 32)
    premise("std-algebra.witt-basis-car")
    one = GA.sc(F(1))
    for j in range(MODES):
        assert GA.is_zero(GA.mul(w[j], P, SQ))                 # the empty state
        assert GA.is_zero(GA.mul(v[j], v[j], SQ)) and GA.is_zero(GA.mul(w[j], w[j], SQ))
        assert GA.eq(GA.add(GA.mul(v[j], w[j], SQ), GA.mul(w[j], v[j], SQ)), one)
        for l in range(j):
            assert GA.anticommutes(v[j], w[l], SQ) and GA.anticommutes(v[j], v[l], SQ)
    for i in (0, 3, 15):
        for j in (0, 3, 9, 15):                                # phi_i psi_j = delta_ij P
            assert GA.eq(GA.mul(phi[i], psi[j], SQ), P if i == j else {})
    # the 45 bivectors: trace form, Casimir in the sixteen, adjoint Casimir (the stored 45/16 and 4)
    B = _bivector_family(mats, blades)
    Bd = _dual(B)
    Cso = _tensor(B, Bd)
    assert _K_of(Cso, n) == _lin(n, (F(45, 16), _one(n)))
    X = B[7]
    acc = _zero(n)
    for M, Md in zip(B, Bd):
        acc = _lin(n, (1, acc), (1, _comm(Md, _comm(M, X))))
    assert acc == _lin(n, (4, X))
    CN = _cas([_one(n)])
    ksug = (F(1, 6), F(1, 2))                                  # 1/(2 + 4) and 1/(2 + 0)
    Dmat = _D(_combo((ksug[0], Cso), (ksug[1], CN)), n)
    # the geometric-algebra form: [psi_x, phi_t] = <psi_x phi_t>_0 + (1/3) <psi_x phi_t>_2
    third = F(1, 3)
    def bracket_ga(x, t, coeff):
        prod = GA.mul(psi[x], phi[t], SQ)
        M = _lin(n, (prod.get((), F(0)), _one(n)))
        for b in blades:
            c = prod.get(b, F(0))
            if c:
                M = _lin(n, (1, M), (coeff * c, mats[b]))
        return M
    pairs = [(x, t) for x in range(n) for t in range(n) if (x + 3 * t) % 4 == 0]
    assert len(pairs) == 64
    for x, t in pairs:
        assert bracket_ga(x, t, third) == Dmat[x][t]
    assert bracket_ga(1, 2, F(1, 2)) != Dmat[1][2]
    # the Jacobi identity on channels, channels, dual channels: D(x,t) e_u = D(u,t) e_x, all 16 * 120 triples
    count = 0
    for x in range(n):
        for u in range(x + 1, n):
            for t in range(n):
                assert all(Dmat[x][t][i][u] == Dmat[u][t][i][x] for i in range(n))
                count += 1
    assert count == 1920
    # it is the stored tensor identity A_so(10) = -3 A_N, and no other ratio of the coefficients works
    Aso, AN = _A_of(Cso), _A_of(CN)
    assert set(Aso) == set(AN) and len(AN) == 480 and {Aso[k] / AN[k] for k in AN} == {F(-3)}
    assert _solutions([Cso, CN]) == [[F(1, 3), F(1)]]            # (1/6) : (1/2)
    Dbad = _D(_combo((F(1, 6), Cso), (F(1, 3), CN)), n)
    assert any(Dbad[0][t][i][1] != Dbad[1][t][i][0] for t in range(n) for i in range(n))
    # the Jacobi identity on every triple of basis elements of the algebra of dimension 78, of every type
    # (45 bivectors, the number generator, 16 channels, 16 dual channels): it is a Lie algebra
    FB = B + [_one(n)]
    N = len(FB) + 2 * n
    sc, scbad = _structure_constants(FB, n, [Dmat, Dbad])
    assert N == 78 and len(sc) == 2008                          # 2008 of the 3003 pairs have a nonzero bracket
    assert _jacobi_on_all_triples(sc, N) == (76076, 47256, 0)   # triples, with a nonzero term, failing
    # and the test can fail: with the ratio (1/6) : (1/3) the same brackets are nonzero and the identity is
    # violated on 480 triples
    assert len(scbad) == 2008 and _jacobi_on_all_triples(scbad, N) == (76076, 47256, 480)
    return True


def _so10_data():
    v, w, P, psi, phi, blades, mats, coords = _module()
    B = _bivector_family(mats, blades)
    Cso, CN = _cas(B), _cas([_one(16)])
    D = _D(_combo((F(1, 6), Cso), (F(1, 2), CN)), 16)
    return v, w, psi, coords, B, D


def check_killing_form_and_dynkin_diagram_of_the_algebra_of_dimension_seventy_eight():
    premise(PARENT)
    premise("synthesis.spin10-clause-content-is-the-neutral-singlet-choice")
    v, w, psi, coords, B, D = _so10_data()
    n = 16
    def mat(x):
        M = _zero(n)
        for j, s in enumerate(psi):
            for i, c in enumerate(coords(GA.mul(x, s, SQ))):
                M[i][j] = c
        return M
    # Cartan elements h_j = v_j w_j - 1/2 and the number generator; root vectors v_a v_b, w_a w_b, v_a w_b
    H = [mat(GA.sub(_gm(v[j], w[j]), GA.sc(F(1, 2)))) for j in range(MODES)] + [_one(n)]
    rv = []
    for a in range(MODES):
        for b in range(MODES):
            if a != b:
                rv.append(mat(_gm(v[a], w[b])))
            if a < b:
                rv.append(mat(_gm(v[a], v[b])))
                rv.append(mat(_gm(w[a], w[b])))
    assert len(rv) == 40 and len(H) == 6
    roots = []
    for X in rv:
        wt = []
        for h in H:
            c = _comm(h, X)
            vals = {c[i][j] / X[i][j] for i in range(n) for j in range(n) if X[i][j]}
            assert len(vals) == 1 and all(c[i][j] == 0 for i in range(n) for j in range(n) if not X[i][j])
            wt.append(vals.pop())
        roots.append(tuple(wt))
    for x in range(n):                                          # channels and dual channels
        wt = tuple(h[x][x] for h in H)
        assert all(h[i][j] == 0 for h in H for i in range(n) for j in range(n) if i != j)
        roots.append(wt)
        roots.append(tuple(-c for c in wt))
    assert len(roots) == 72 and len(set(roots)) == 72 and len(H) + len(roots) == 78
    # Killing form on the Cartan elements: the sum over the roots; it is 6 tr on the bivectors, 32 on 1
    G = [[sum((r[i] * r[j] for r in roots), F(0)) for j in range(6)] for i in range(6)]
    for i in range(6):
        for j in range(6):
            assert G[i][j] == (6 if max(i, j) < MODES else 2) * _trprod(H[i], H[j])
    assert G[5][5] == 32 and G[0][0] == 24 and G[0][5] == 0
    # channels pair with dual channels by t* s: tr_g(ad e_x ad e_t^*) = delta_xt, from the bracket itself
    FB = B + [_one(n)]
    FBd = _dual(B) + [_lin(n, (F(1, 16), _one(n)))]
    def kill_vt(x, t):
        tot = sum((D[u][t][u][x] for u in range(n)), F(0))                      # trace over the channels
        for M, Md in zip(FB, FBd):                                              # trace over the currents
            for y in range(n):
                if M[t][y]:
                    tot += M[t][y] * _trprod(Md, D[x][y])
        return tot
    assert kill_vt(0, 0) == 1 and kill_vt(5, 5) == 1 and kill_vt(15, 15) == 1 and kill_vt(2, 7) == 0
    # the root system: one length, six simple roots, Cartan matrix with the E6 diagram
    Gi = _inv(G)
    def ip(a, b):
        return sum((a[i] * Gi[i][j] * b[j] for i in range(6) for j in range(6)), F(0))
    assert {ip(r, r) for r in roots} == {F(1, 12)}
    gen = [F(1), F(1, 3), F(1, 9), F(1, 27), F(1, 81), F(1, 5)]                 # a functional in general position
    val = lambda r: sum((a * b for a, b in zip(r, gen)), F(0))
    assert all(val(r) != 0 for r in roots)
    pos = [r for r in roots if val(r) > 0]
    sums = {tuple(a + b for a, b in zip(r, s)) for r in pos for s in pos}
    simple = [r for r in pos if r not in sums]
    assert len(pos) == 36 and len(simple) == 6
    cart = [[2 * ip(a, b) / ip(b, b) for b in simple] for a in simple]
    assert all(cart[i][i] == 2 for i in range(6))
    assert all(cart[i][j] in (0, -1) and cart[i][j] == cart[j][i] for i in range(6) for j in range(6) if i != j)
    adj = {i: [j for j in range(6) if j != i and cart[i][j] != 0] for i in range(6)}
    deg = sorted(len(adj[i]) for i in range(6))
    assert deg == [1, 1, 1, 2, 2, 3]
    centre = [i for i in range(6) if len(adj[i]) == 3][0]
    arms = []
    for st in adj[centre]:
        length, prev, cur = 1, centre, st
        while True:
            nx = [j for j in adj[cur] if j != prev]
            if not nx:
                break
            prev, cur = cur, nx[0]
            length += 1
        arms.append(length)
    assert sorted(arms) == [1, 2, 2]                            # the E6 diagram (D6 would have arms 1, 1, 3)
    # determinant of the Cartan matrix
    M = [list(r) for r in cart]
    det = F(1)
    for c in range(6):
        p = next(r for r in range(c, 6) if M[r][c] != 0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            det = -det
        det *= M[c][c]
        for r in range(c + 1, 6):
            f = M[r][c] / M[c][c]
            M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    assert det == 3
    # the grading: charges of the roots under the number generator are 0 (forty) and +1, -1 (sixteen each)
    charges = sorted(r[5] for r in roots)
    assert charges.count(0) == 40 and charges.count(1) == 16 and charges.count(-1) == 16
    return True


# ------------------------------------------------------------------ stored subalgebras on the sixteen
NM = 5
CH = sorted([S for S in range(1 << NM) if fock.popcount(S) % 2 == 0], key=lambda S: (fock.popcount(S), S))
POS = {S: i for i, S in enumerate(CH)}


def _bil(kind, a, b):
    M = _zero(16)
    for j, S in enumerate(CH):
        s = {S: F(1)}
        if kind == "ab":
            t = fock.cre_on(a, fock.ann_on(b, s))
        elif kind == "cc":
            t = fock.cre_on(a, fock.cre_on(b, s))
        else:
            t = fock.ann_on(a, fock.ann_on(b, s))
        for T, c in t.items():
            M[POS[T]][j] += c
    return M


def _allbil(modes):
    g = []
    for a in modes:
        for b in modes:
            M = _bil("ab", a, b)
            if a == b:
                M = _lin(16, (1, M), (F(-1, 2), _one(16)))
            g.append(M)
    for a in modes:
        for b in modes:
            if a < b:
                g.append(_bil("cc", a, b))
                g.append(_bil("aa", a, b))
    return g


def _slm(modes):
    g = [_bil("ab", a, b) for a in modes for b in modes if a != b]
    g += [_lin(16, (1, _bil("ab", modes[i], modes[i])), (-1, _bil("ab", modes[i + 1], modes[i + 1])))
          for i in range(len(modes) - 1)]
    return g


def _classes(key):
    d = {}
    for S in CH:
        d[key(S)] = d.get(key(S), []) + [POS[S]]
    return [d[k] for k in sorted(d)]


def _ptensor(P, Q):
    C = {}
    for x in P:
        for z in Q:
            C[(x, x, z, z)] = C.get((x, x, z, z), 0) + F(1)
    if P is not Q:
        for x in Q:
            for z in P:
                C[(x, x, z, z)] = C.get((x, x, z, z), 0) + F(1)
    return C


def _family_solutions(ideals, projs):
    """solutions of sum kappa A = 0 over the Casimir tensors of the ideals and all P_j (x) P_k + P_k (x) P_j;
    returns the solutions and, for each unknown, the pair of multiplet dimensions (None for an ideal)"""
    tens = [_cas(B) for B in ideals]
    kinds = [None] * len(ideals)
    for i in range(len(projs)):
        for j in range(i, len(projs)):
            tens.append(_ptensor(projs[i], projs[j]))
            kinds.append((len(projs[i]), len(projs[j]), i == j))
    return _solutions(tens), kinds


def check_stored_subalgebras_of_the_chain_only_so10_with_the_number_generator_removes_the_remainder():
    premise(PARENT)
    premise("synthesis.standard-model-currents-of-the-sixteen-channels-levels-and-window-sugawara-split")
    premise("standard-model.automorphisms-preserve-slot-pair-split-are")
    premise("synthesis.cpt-closure-forces-slot-module-and-chirality")
    slot, pair = (0, 1), (2, 3, 4)
    nslot = lambda S: fock.popcount(S & 3)
    npair = lambda S: fock.popcount(S >> 2)
    # so(10) with the one projector: a line, the Sugawara ratio (1/6) : (1/32)
    sols, kinds = _family_solutions([_allbil(range(NM))], [list(range(16))])
    assert len(_allbil(range(NM))) == 45 and sols == [[F(16, 3), F(1)]]
    assert F(1, 6) * 1 == F(16, 3) * F(1, 32)
    # the whole gl(16): the stored level-one tensor sum E_xy (x) E_yx + 1 (x) 1 has A = 0
    Cgl = {}
    for x in range(16):
        for y in range(16):
            Cgl[(x, y, y, x)] = Cgl.get((x, y, y, x), 0) + F(1)
            Cgl[(x, x, y, y)] = Cgl.get((x, x, y, y), 0) + F(1)
    assert _A_of(Cgl) == {}
    # not singled out among all subalgebras: the sum of the gl of the six gauge multiplets also has A = 0
    Cblocks = {}
    for cls in _classes(lambda S: (fock.popcount(S & 3), fock.popcount(S >> 2))):
        for x in cls:
            for y in cls:
                Cblocks[(x, y, y, x)] = Cblocks.get((x, y, y, x), 0) + F(1)
                Cblocks[(x, x, y, y)] = Cblocks.get((x, x, y, y), 0) + F(1)
    assert len(Cblocks) == 2 * (36 + 9 + 9 + 4 + 1 + 1) - 16 and _A_of(Cblocks) == {}
    # su(5) with the three degree projectors (1 + 10 + 5): only the singlet's own tensor, where A is empty
    sols, kinds = _family_solutions([_slm((0, 1, 2, 3, 4))], _classes(lambda S: fock.popcount(S)))
    assert len(sols) == 1 and [kinds[i] for i, c in enumerate(sols[0]) if c] == [(1, 1, True)]
    # Pati-Salam: su(4) + su(2)_L + su(2)_R with the two projectors of the rung parity: no solution
    suL = _slm(slot)
    suR = [_bil("cc", 0, 1), _bil("aa", 0, 1), _lin(16, (1, _bil("ab", 0, 0)), (1, _bil("ab", 1, 1)), (-1, _one(16)))]
    su4 = _allbil(pair)
    assert len(su4) == 15 and all(_comm(X, Y) == _zero(16) for X in suL for Y in suR)
    assert all(_comm(X, Y) == _zero(16) for X in su4[:4] for Y in suL + suR)
    ps_classes = _classes(lambda S: nslot(S) % 2)
    assert sorted(len(c) for c in ps_classes) == [8, 8]
    sols, kinds = _family_solutions([su4, suL, suR], ps_classes)
    assert sols == []
    # left-right: su(3) + su(2)_L + su(2)_R with four projectors: no solution
    lr_classes = _classes(lambda S: (nslot(S) % 2, npair(S) % 3 == 0))
    assert sorted(len(c) for c in lr_classes) == [2, 2, 6, 6]
    sols, kinds = _family_solutions([_slm(pair), suL, suR], lr_classes)
    assert sols == []
    # the Standard Model algebra su(3) + su(2) with all six projectors (hypercharge and number among their
    # combinations): the solutions live on the two singlets only
    sm_classes = _classes(lambda S: (nslot(S), npair(S)))
    assert sorted(len(c) for c in sm_classes) == [1, 1, 2, 3, 3, 6]
    sols, kinds = _family_solutions([_slm(pair), suL], sm_classes)
    assert len(kinds) == 23 and len(sols) == 2
    for s in sols:
        assert [kinds[i] for i, c in enumerate(s) if c] == [(1, 1, True)]
    # the stored central values of the gauge factors and the number current fall short of sixteen
    lam3, lam2 = _lam(_slm(pair)), _lam(suL)
    assert (lam3, lam2) == (F(3, 2), F(1))
    assert 2 * 8 / (2 + lam3) + 2 * 3 / (2 + lam2) + 1 + 1 == F(60, 7) and 16 - F(60, 7) == F(52, 7)
    assert 2 * 45 / F(6) + 1 == 16
    return True
