"""The free Krein form and the ghost pair of a gauge field, forced: exact checks.

Cl(1,3), signature (+,-,-,-); k = 5 g0 + 3 g1 + 4 g2 (null), kb = (5 g0 - 3 g1 - 4 g2)/50 (null, k.kb = 1).
One-quantum space: polarisation vectors u (components on g0..g3) and, later, two odd modes.

(i)   Energy form of the null modes. The bivectors f with k f = 0 form a two-dimensional space, the image of
      k-perp under u -> k ^ u (kernel span{k}); for f = k eps, eps in k-perp, the stress -1/2 f a f equals
      -Q(eps) (k.a) k for every a, whatever the representative eps, and I_4 f has the same stress.
(ii)  Covariant forms. The stabiliser of k in the Lorentz bivectors is three-dimensional; the bilinear forms on
      the polarisations it preserves form a two-dimensional space, spanned by the metric and k (x) k (no
      antisymmetric one); all six bivectors preserve only the metric.
(iii) The form is fixed. alpha g + beta k (x) k agrees with the energy form on k-perp exactly when alpha = -1,
      beta free; it then has signature (3, 1) for every beta; the shear u -> u - (beta/2)(k.u) k carries it to
      -g, fixes k and keeps k.u.
(iv)  The ghost pair. With one odd mode no self-adjoint charge with k exact is nilpotent. With two, the charge
      is fixed by the image of the second odd mode; it is nilpotent exactly on the null lines of the odd Gram
      matrix predicted by the proof, never for a definite odd Gram matrix, and in the canonical basis it is
      Q u = -(k.u) c, Q cb = k, Q c = 0 with <c, cb> = 1, for every beta.
(v)   Cohomology. One quantum: ker Q = k-perp + span{c}, im Q = span{k, c}, cohomology k-perp/k with Gram
      matrix the energy form; the homotopy R k = cb, R c = -kb gives Q R + R Q = projection on the quartet.
      Two quanta (graded-symmetric Fock space): Q^2 = 0, Q self-adjoint, Q R + R Q = number of quartet quanta,
      ghost-number-zero cohomology of dimension 3 with signature (3, 0, rank) on ker Q, and the Gram matrix of
      eps1^2, eps1 eps2, eps2^2 is that of the Fock space over the energy form: 2 N1^2, N1 N2, 2 N2^2.
(vi)  Colour. The bilinear forms on a three-dimensional colour algebra with structure constants epsilon_abc
      invariant under the adjoint action are the multiples of one form.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement

import GA
from tp_premise import premise

S = GA.sig(1, 3)
G4 = (1, -1, -1, -1)
K = (5, 3, 4, 0)
KB = (F(5, 50), F(-3, 50), F(-4, 50), F(0))
EPS1 = (0, 0, 0, 1)
EPS2 = (0, 4, -3, 0)
BIV = [(i, j) for i in range(4) for j in range(i + 1, 4)]
MODES_ID = "field-theory.fock-space-maxwell-modes"
STRESS_ID = "synthesis.imported-maxwell-stress-spacetime-algebra"


def vec(c):
    return {(i,): F(c[i]) for i in range(4) if c[i] != 0}


def comp(x):
    return [x.get((i,), F(0)) for i in range(4)]


def unit(m):
    return tuple(1 if i == m else 0 for i in range(4))


def mdot(u, w):
    return sum((F(G4[m]) * u[m] * w[m] for m in range(4)), F(0))


def act(B, u):
    """Action of a bivector on a vector, B.u = (Bu - uB)/2."""
    return GA.scal(F(1, 2), GA.sub(GA.mul(B, u, S), GA.mul(u, B, S)))


def stress(f, a):
    return GA.scal(F(-1, 2), GA.mul(GA.mul(f, vec(a), S), f, S))


def i4():
    return GA.mul(GA.mul(GA.gen(0), GA.gen(1), S), GA.mul(GA.gen(2), GA.gen(3), S), S)


def mm(A, B):
    return GA.mat_mul(A, B)


def tr(A):
    return [list(r) for r in zip(*A)]


def zero(n, m=None):
    return [[F(0)] * (m or n) for _ in range(n)]


def is_zero_mat(A):
    return all(x == 0 for r in A for x in r)


def W(alpha, beta):
    """Gram matrix of alpha g + beta k (x) k on the frame (k (x) k as a form: (k.u)(k.w))."""
    kl = [F(G4[m]) * K[m] for m in range(4)]
    return [[(F(alpha) * G4[m] if m == n else F(0)) + F(beta) * kl[m] * kl[n] for n in range(4)] for m in range(4)]


def form(M, u, w):
    return sum((M[m][n] * u[m] * w[n] for m in range(4) for n in range(4)), F(0))


# ------------------------------------------------------------------ (i)
def check_null_modes_carry_an_energy_form_equal_to_minus_the_square_of_the_polarisation():
    premise(MODES_ID)
    premise(STRESS_ID)
    k = vec(K)
    ok = mdot(K, K) == 0 and mdot(K, KB) == 1 and mdot(KB, KB) == 0
    # the modes {f : k f = 0} are two-dimensional
    cols = []
    for b in BIV:
        p = GA.mul(k, {b: F(1)}, S)
        blades = [bl for bl in GA.all_blades(4)]
        cols.append([p.get(bl, F(0)) for bl in blades])
    M = [[cols[j][i] for j in range(6)] for i in range(len(cols[0]))]
    modes = GA.field_kernel(M)
    ok = ok and len(modes) == 2
    # the image of k-perp under u -> k ^ u is the same two-dimensional space; kernel span{k}
    perp = [K, EPS1, EPS2]
    ok = ok and all(mdot(K, e) == 0 for e in perp) and GA.rank_of_vectors([list(map(F, e)) for e in perp]) == 3
    imgs = []
    for e in perp:
        f = GA.mul(k, vec(e), S)
        ok = ok and all(len(b) == 2 for b in f) and GA.is_zero(GA.mul(k, f, S))
        imgs.append([f.get(b, F(0)) for b in BIV])
    ok = ok and GA.rank_of_vectors(imgs) == 2 and all(x == 0 for x in imgs[0])
    ok = ok and GA.rank_of_vectors(imgs + [list(v) for v in modes]) == 2
    # the stress of f = k eps is -Q(eps) (k.a) k, for every a and every representative
    norms = []
    for e in (EPS1, EPS2, (5, 3, 4, 7), (10, 10, 5, -2), (0, 4, -3, 2)):
        ok = ok and mdot(K, e) == 0
        f = GA.mul(k, vec(e), S)
        n = -mdot(e, e)
        norms.append(n)
        for m in range(4):
            ok = ok and GA.eq(stress(f, unit(m)), GA.scal(n * mdot(K, unit(m)), k))
        g = GA.mul(i4(), f, S)
        ok = ok and GA.is_zero(GA.mul(k, g, S))
        ok = ok and all(GA.eq(stress(g, unit(m)), stress(f, unit(m))) for m in range(4))
    ok = ok and norms == [1, 25, 49, 29, 29]
    # the energy density on g0 is N (k.g0)^2 = 25 N
    f1 = GA.mul(k, vec(EPS1), S)
    ok = ok and GA.dot(stress(f1, unit(0)), GA.gen(0), S) == 25
    GA.check("null modes: two-dimensional, stress -1/2 f a f = -Q(eps)(k.a)k for f = k eps, I_4-invariant", ok)
    return ok


# ------------------------------------------------------------------ (ii)
def stabiliser(kv):
    cols = [comp(act({b: F(1)}, vec(kv))) for b in BIV]
    M = [[cols[j][i] for j in range(6)] for i in range(4)]
    return [{BIV[j]: v[j] for j in range(6) if v[j] != 0} for v in GA.field_kernel(M)]


def invariant_forms(gens):
    rows = []
    for B in gens:
        A = [comp(act(B, vec(unit(m)))) for m in range(4)]
        for m in range(4):
            for n in range(4):
                row = [F(0)] * 16
                for i in range(4):
                    row[i * 4 + n] += A[m][i]
                    row[m * 4 + i] += A[n][i]
                rows.append(row)
    return GA.field_kernel(rows)


def check_covariant_forms_at_a_null_momentum_are_the_metric_and_the_square_of_the_momentum():
    st = stabiliser(K)
    ok = len(st) == 3
    ok = ok and all(GA.is_zero(act(B, vec(K))) for B in st)
    inv = invariant_forms(st)
    ok = ok and len(inv) == 2
    flat = lambda M: [M[m][n] for m in range(4) for n in range(4)]
    # each invariant form is a g + b k(x)k: a from its value on (g3, g3), b from its value on (g0, g0) = a + 25 b
    pairs = []
    for v in inv:
        a = -v[15]
        b = (v[0] - a) / 25
        ok = ok and list(v) == flat(W(a, b))
        pairs.append((a, b))
    ok = ok and sorted(pairs) == [(F(-1), F(-1, 16)), (F(0), F(1, 16))]
    ok = ok and all(v[m * 4 + n] == v[n * 4 + m] for v in inv for m in range(4) for n in range(4))
    # all six bivectors preserve only the multiples of the metric
    six = [GA.mul(GA.gen(i), GA.gen(j), S) for (i, j) in BIV]
    full = invariant_forms(six)
    ok = ok and len(full) == 1 and full[0][15] != 0 and list(full[0]) == flat(W(-full[0][15], 0))
    # a non-invariant form is detected: the Euclidean form of the frame
    eu = [F(int(m == n)) for m in range(4) for n in range(4)]
    ok = ok and GA.rank_of_vectors([list(v) for v in inv] + [eu]) == 3
    GA.check("stabiliser of a null k: dimension 3, invariant bilinear forms span{g, k(x)k}", ok)
    return ok


# ------------------------------------------------------------------ (iii)
def check_energy_form_fixes_the_multiple_of_the_metric_and_a_shear_removes_the_rest():
    premise(MODES_ID)
    perp = [K, EPS1, EPS2]
    energy = [[F(0), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(25)]]   # N on k, eps1, eps2 (polarised)
    # alpha g + beta kk restricted to k-perp is alpha g: solve for alpha on the three vectors
    ok = True
    for beta in (0, 2, F(-7, 3)):
        Wm = W(-1, beta)
        ok = ok and all(form(Wm, perp[i], perp[j]) == energy[i][j] for i in range(3) for j in range(3))
        ok = ok and GA.congruence_signature(Wm) == (3, 1, 0)
        ok = ok and form(Wm, K, unit(0)) == -5 and form(Wm, K, K) == 0
        # the shear u -> u - (beta/2)(k.u) k
        lam = -F(beta) / 2
        T = [[(F(1) if m == n else F(0)) + lam * K[m] * G4[n] * K[n] for n in range(4)] for m in range(4)]
        ok = ok and mm(mm(tr(T), W(-1, 0)), T) == Wm
        ok = ok and [sum(T[m][n] * K[n] for n in range(4)) for m in range(4)] == [F(x) for x in K]
        kl = [[F(G4[n]) * K[n] for n in range(4)]]
        ok = ok and mm(kl, T) == kl
    for alpha in (1, -2, F(1, 3)):
        Wm = W(alpha, 0)
        ok = ok and (form(Wm, EPS1, EPS1) == 1) == (alpha == -1)
    ok = ok and form(W(1, 5), EPS2, EPS2) == -25
    # no member with alpha != 0 is semi-definite; alpha = 0 is, with the field-strength form zero
    for alpha, beta in ((1, 0), (-1, 0), (1, 3), (-1, -3), (F(1, 7), 100)):
        p, n, z = GA.congruence_signature(W(alpha, beta))
        ok = ok and p >= 1 and n >= 1 and z == 0
    ok = ok and GA.congruence_signature(W(0, 1)) == (1, 0, 3)
    for b in BIV:
        t = comp(act({b: F(1)}, vec(K)))        # the test vector k.m of a bivector m
        ok = ok and all(form(W(0, 1), t, unit(m)) == 0 for m in range(4))
    GA.check("energy form fixes alpha = -1; signature (3,1) for every beta; shear to -g fixes k and k.u", ok)
    return ok


# ------------------------------------------------------------------ (iv)
def build_charge(gram, v, beta):
    """Basis g0..g3, o1, o2 (odd).  Krein Gram: W(-1, beta) on vectors, gram on the odd modes.  The charge with
    Q o2 = k, Q o1 = v, and Q u fixed by self-adjointness: gram . (coefficients of Q u) = (W(v,u), W(k,u))."""
    Wm = W(-1, beta)
    Kr = zero(6)
    for m in range(4):
        for n in range(4):
            Kr[m][n] = Wm[m][n]
    for a in range(2):
        for b in range(2):
            Kr[4 + a][4 + b] = F(gram[a][b])
    det = F(gram[0][0]) * gram[1][1] - F(gram[0][1]) * gram[1][0]
    inv = [[F(gram[1][1]) / det, -F(gram[0][1]) / det], [-F(gram[1][0]) / det, F(gram[0][0]) / det]]
    Q = zero(6)
    for m in range(4):
        Q[m][4] = F(v[m])
        Q[m][5] = F(K[m])
        rhs = [form(Wm, v, unit(m)), form(Wm, K, unit(m))]
        Q[4][m] = inv[0][0] * rhs[0] + inv[0][1] * rhs[1]
        Q[5][m] = inv[1][0] * rhs[0] + inv[1][1] * rhs[1]
    return Q, Kr


def self_adjoint(Q, Kr):
    return mm(tr(Q), Kr) == mm(Kr, Q)


def nilpotent(Q):
    return is_zero_mat(mm(Q, Q))


def scaled(t):
    return tuple(F(t) * x for x in K)


def check_gauge_exactness_forces_the_ghost_pair_and_the_charge():
    ok = True
    # one odd mode o with <o, o> = s and Q o = k: self-adjointness gives Q u = -(k.u)/s o, and Q^2 u = -(k.u)/s k
    for s in (1, -1, 3):
        Q = zero(5)
        for m in range(4):
            Q[m][4] = F(K[m])
            Q[4][m] = -F(G4[m]) * K[m] / s
        Kr = zero(5)
        for m in range(4):
            Kr[m][m] = -F(G4[m])
        Kr[4][4] = F(s)
        ok = ok and mm(tr(Q), Kr) == mm(Kr, Q) and not is_zero_mat(mm(Q, Q))
        Q2 = mm(Q, Q)
        ok = ok and [Q2[m][0] for m in range(4)] == [-F(5) * K[m] / s for m in range(4)]
    # two odd modes: the charge is self-adjoint by construction; nilpotent exactly as the proof predicts
    hyper = [[0, 1], [1, 0]]
    for beta in (0, 2, F(-7, 3)):
        Q, Kr = build_charge(hyper, (0, 0, 0, 0), beta)
        ok = ok and self_adjoint(Q, Kr) and nilpotent(Q)
        # canonical form: Q u = -(k.u) c on o1 = c, Q cb = k, Q c = 0
        ok = ok and all(Q[4][m] == -F(G4[m]) * K[m] and Q[5][m] == 0 for m in range(4))
        ok = ok and [Q[m][5] for m in range(4)] == [F(x) for x in K] and all(Q[m][4] == 0 for m in range(4))
        for v in (scaled(1), scaled(-1), (0, 0, 0, 1), (1, 0, 0, 0), tuple(KB)):
            Qv, Kv = build_charge(hyper, v, beta)
            ok = ok and self_adjoint(Qv, Kv) and not nilpotent(Qv)
    # Gram diag(1, -1): the null lines are o1 +- o2, so Q o1 = -+ k (v = -t k with 1 - t^2 = 0)
    lor = [[1, 0], [0, -1]]
    found = [t for t in range(-3, 4) if nilpotent(build_charge(lor, scaled(-t), 0)[0])]
    ok = ok and found == [-1, 1]
    # Gram [[2, 1], [1, 0]]: x + 2 t y + t^2 s = 2 + 2 t = 0, so t = -1 and v = k
    skew = [[2, 1], [1, 0]]
    found = [t for t in range(-3, 4) if nilpotent(build_charge(skew, scaled(-t), 0)[0])]
    ok = ok and found == [-1]
    # definite odd Gram matrices: no nilpotent charge on the line v = -t k
    for gram in ([[1, 0], [0, 1]], [[-1, 0], [0, -1]], [[2, 1], [1, 2]]):
        ok = ok and not any(nilpotent(build_charge(gram, scaled(F(t, 2)), 0)[0]) for t in range(-6, 7))
    GA.check("one odd mode: no nilpotent charge; two: forced to Q u = -(k.u)c, Q cb = k, <c,cb> = 1", ok)
    return ok


# ------------------------------------------------------------------ (v) graded Fock space, two quanta
PAR = [0, 0, 0, 0, 0, 0]
GH = [0, 0, 0, 0, 1, -1]
JMAP = {0: (0, -1), 1: (1, 1), 2: (2, 1), 3: (3, 1), 4: (5, 1), 5: (4, 1)}


def normal(lst):
    lst = list(lst)
    sg = 1
    for i in range(1, len(lst)):
        j = i
        while j > 0 and lst[j - 1] > lst[j]:
            if PAR[lst[j - 1]] and PAR[lst[j]]:
                sg = -sg
            lst[j - 1], lst[j] = lst[j], lst[j - 1]
            j -= 1
    for i in range(len(lst) - 1):
        if lst[i] == lst[i + 1] and PAR[lst[i]]:
            return 0, None
    return sg, tuple(lst)


def sector(T):
    return [w for w in combinations_with_replacement(range(6), T)
            if not any(w[i] == w[i + 1] and PAR[w[i]] for i in range(T - 1))]


def dgamma(X, xpar, vecd):
    out = {}
    for state, c0 in vecd.items():
        passed = 0
        for r, j in enumerate(state):
            sg0 = -1 if (xpar and passed % 2) else 1
            for i in range(6):
                if X[i][j] == 0:
                    continue
                sg, w2 = normal(state[:r] + (i,) + state[r + 1:])
                if sg:
                    out[w2] = out.get(w2, F(0)) + c0 * sg0 * sg * X[i][j]
            passed += PAR[j]
    return {w: c for w, c in out.items() if c != 0}


def pos_norm(w):
    return F(2) if (len(w) == 2 and w[0] == w[1]) else F(1)


def krein(x, y):
    """<x, y>_K = <x, Gamma(J) y>_+ on vectors of the two-quanta sector."""
    tot = F(0)
    for w, c in y.items():
        sg, w2 = normal([JMAP[j][0] for j in w])
        s = sg
        for j in w:
            s *= JMAP[j][1]
        if w2 in x:
            tot += x[w2] * pos_norm(w2) * s * c
    return tot


def sym2(u, w):
    out = {}
    for i in range(4):
        for j in range(4):
            c = F(u[i]) * w[j]
            if c:
                _, m = normal((i, j))
                out[m] = out.get(m, F(0)) + c
    return out


def one_quantum_data():
    Q, Kr = build_charge([[0, 1], [1, 0]], (0, 0, 0, 0), 0)
    R = zero(6)
    # R k = cb, R c = -kb, zero on kb and the transverse plane: R u = -(kb.u)... solved on the basis k, kb, eps1, eps2
    basis = [K, KB, EPS1, EPS2]
    B = [[F(basis[j][i]) for j in range(4)] for i in range(4)]
    Binv = solve_inverse(B)
    for m in range(4):
        R[5][m] = Binv[0][m]             # coefficient of k in e_m, sent to cb
    for i in range(4):
        R[i][4] = -KB[i]
    P = zero(6)
    for m in range(4):
        for i in range(4):
            P[i][m] = K[i] * Binv[0][m] + KB[i] * Binv[1][m]
    P[4][4] = F(1)
    P[5][5] = F(1)
    return Q, Kr, R, P


def solve_inverse(B):
    n = len(B)
    A = [list(B[i]) + [F(1) if i == j else F(0) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]


def check_cohomology_is_the_fock_space_of_the_null_modes_with_their_energy_form():
    premise(MODES_ID)
    Q, Kr, R, P = one_quantum_data()
    ok = self_adjoint(Q, Kr) and nilpotent(Q)
    QR = mm(Q, R)
    RQ = mm(R, Q)
    ok = ok and [[QR[i][j] + RQ[i][j] for j in range(6)] for i in range(6)] == P
    ok = ok and mm(P, P) == P and GA.mat_rank(P) == 4
    # one quantum: rank Q = 2, ker of dimension 4 = k-perp + span{c}; cohomology of dimension 2 with Gram (1, 25)
    ok = ok and GA.mat_rank(Q) == 2
    for e in (K, EPS1, EPS2):
        col = [F(x) for x in e] + [F(0), F(0)]
        ok = ok and all(sum(Q[i][j] * col[j] for j in range(6)) == 0 for i in range(6))
    gram = [[form(W(-1, 0), a, b) for b in (EPS1, EPS2)] for a in (EPS1, EPS2)]
    ok = ok and gram == [[1, 0], [0, 25]]
    # two quanta
    S2 = sector(2)
    ok = ok and len(S2) == 19
    for w in S2:
        x = {w: F(1)}
        ok = ok and dgamma(Q, 1, dgamma(Q, 1, x)) == {}
        a = dgamma(Q, 1, dgamma(R, 1, x))
        b = dgamma(R, 1, dgamma(Q, 1, x))
        nq = dgamma(P, 0, x)
        tot = dict(a)
        for key, c in b.items():
            tot[key] = tot.get(key, F(0)) + c
        ok = ok and {key: c for key, c in tot.items() if c != 0} == nq
        for w2 in S2:
            y = {w2: F(1)}
            ok = ok and krein(dgamma(Q, 1, x), y) == krein(x, dgamma(Q, 1, y))
    gh = lambda w: sum(GH[j] for j in w)
    z0 = [w for w in S2 if gh(w) == 0]
    zp = [w for w in S2 if gh(w) == 1]
    zm = [w for w in S2 if gh(w) == -1]
    ok = ok and (len(z0), len(zp), len(zm)) == (11, 4, 4)
    out_mat = [[dgamma(Q, 1, {w: F(1)}).get(t, F(0)) for w in z0] for t in zp]
    in_cols = [[dgamma(Q, 1, {w: F(1)}).get(t, F(0)) for t in z0] for w in zm]
    ker = GA.field_kernel(out_mat)
    rank_in = GA.rank_of_vectors(in_cols)
    ok = ok and len(ker) == 7 and rank_in == 4 and len(ker) - rank_in == 3
    kv = [{z0[i]: v[i] for i in range(len(z0)) if v[i] != 0} for v in ker]
    G = [[krein(a, b) for b in kv] for a in kv]
    ok = ok and GA.congruence_signature(G) == (3, 0, 4)
    reps = [sym2(EPS1, EPS1), sym2(EPS1, EPS2), sym2(EPS2, EPS2)]
    ok = ok and all(dgamma(Q, 1, r) == {} for r in reps)
    G2 = [[krein(a, b) for b in reps] for a in reps]
    ok = ok and G2 == [[2, 0, 0], [0, 25, 0], [0, 0, 1250]]
    # the representatives are independent modulo im Q
    rows = [[r.get(t, F(0)) for t in z0] for r in reps]
    ok = ok and GA.rank_of_vectors(rows + in_cols) == 3 + rank_in
    GA.check("cohomology: k-perp/k with the energy form; two quanta: dimension 3, Gram 2, 25, 1250", ok)
    return ok


# ------------------------------------------------------------------ (vi)
def check_colour_invariant_form_is_unique_for_three_colours():
    eps = {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1, (0, 2, 1): -1, (2, 1, 0): -1, (1, 0, 2): -1}
    rows = []
    for a in range(3):
        ad = [[F(eps.get((a, c, b), 0)) for c in range(3)] for b in range(3)]   # ad_a e_c = eps_{acb} e_b
        for m in range(3):
            for n in range(3):
                row = [F(0)] * 9
                for i in range(3):
                    row[i * 3 + n] += ad[i][m]
                    row[m * 3 + i] += ad[i][n]
                rows.append(row)
    inv = GA.field_kernel(rows)
    ok = len(inv) == 1
    v = inv[0]
    ok = ok and v[0] != 0 and all(v[i * 3 + j] == (v[0] if i == j else 0) for i in range(3) for j in range(3))
    GA.check("colour: the adjoint-invariant bilinear forms of three colours are the multiples of one", ok)
    return ok


if __name__ == "__main__":
    check_null_modes_carry_an_energy_form_equal_to_minus_the_square_of_the_polarisation()
    check_covariant_forms_at_a_null_momentum_are_the_metric_and_the_square_of_the_momentum()
    check_energy_form_fixes_the_multiple_of_the_metric_and_a_shear_removes_the_rest()
    check_gauge_exactness_forces_the_ghost_pair_and_the_charge()
    check_cohomology_is_the_fock_space_of_the_null_modes_with_their_energy_form()
    check_colour_invariant_form_is_unique_for_three_colours()
    print("FAILURES:", GA.FAILURES)
