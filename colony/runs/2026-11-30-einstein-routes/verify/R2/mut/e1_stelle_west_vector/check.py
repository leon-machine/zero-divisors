"""Quadratic invariants of the frozen-point field strength when the frame's metric is allowed on the
form indices: exact checks of the classification, its reduction on torsion-free fields and the
fourth-order symbols.

Cl(2,4) with generators e0 (+1), e1, e2, e3 (-1), e+ (+1), e- (-1); n0 = (e+ + e-)/2, ninf = e+ - e-;
frozen point I = ninf + (Lambda/6) n0, canonical tractor X = n0, Stelle-West vector V = X - (3/Lambda) I;
W = span(e0..e3) = {I, V}^perp. The algebraic engine (products, the stabiliser, the forms K, H, M, the
frame Euler-Lagrange map, the cyclic identity) is the one of the stored classification of curvature-only
densities; the sparse solver and the tensor-product action are added here.

The field strength of a connection preserving I, in the gauge V constant, has values in
Lambda^2(I^perp) = Lambda^2 W + W ^ V (Lorentz block, translation block) and two form indices, which the
soldering e = DV identifies with W. A quadratic density with the frame's metric allowed is B(F, F) vol with
B a symmetric bilinear form on
    U = Lambda^2(I^perp) (x) Lambda^2 W          (dimension 60 = 36 + 24)
invariant under the Lorentz algebra stab(I, V) acting on both factors. A tensor is stored by its
components F(e_c, e_d) = sum_p T[6 p + q] L2W[p], q the index of the pair (c, d).

(1) Invariant symmetric forms: 10 on the Lorentz block, 5 on the translation block, no mixed ones: 15.
    Even under the reflection in e1 acting on values and form indices together: 6 and 3; odd: 4 and 2.
    Invariant linear functionals: 2 and 0. The wedge-only forms (form indices contracted with the
    alternating symbol) span 3 of the 15.
(2) On torsion-free curvatures (the 20 solutions of the cyclic identity in the Lorentz block) the ten
    restrict to a space of dimension 4, spanned by Y (values by the scalar part of the product, form
    indices by the metric), the square of the trace-free Ricci map, the square of the scalar, and the
    wedge-only form Hw. The wedge-only form Mw = eps(I, V, F, F) restricts to Y + Ric0. For
    F = R - c id (c = Lambda/3): Y(F, F) = Y(R, R) + c S - 6 c^2 and the same for Mw, so
    Y(F, F) - Mw(F, F) = - tr(Ric0^2), with every lower-order term included.
(3) Fourth-order symbols on first-order curvatures R1[h, k](B) = (1/2) k ^ h(k . B): the symbol map on
    the four-dimensional space has rank 2 and kernel span(Mw, Hw); values pinned on a transverse
    trace-free map and on the identity at a timelike momentum; all vanish on the two free directions at
    null momentum.
(4) The first-order scalar is tr((Q(k) id - k k) h): the first-order variation of half the scalar
    square is the fourth-order term of the stored massive-mode model.
(5) Inside the wedge-only class the frame Euler-Lagrange map on torsion-free curvatures is affine with
    linear part of rank 10; the forms K and H contribute nothing there.
Exact arithmetic only (Fractions).
"""
from fractions import Fraction as Fr
from itertools import combinations, permutations

import GA
from tp_premise import premise

S = (1, -1, -1, -1, 1, -1)
ETA = (1, -1, -1, -1)
E = [GA.gen(i) for i in range(6)]
N0 = GA.scal(Fr(1, 2), GA.add(E[4], E[5]))
NI = GA.sub(E[4], E[5])
BIV = [GA.mul(E[i], E[j], S) for i, j in combinations(range(6), 2)]
W = E[:4]
REC = [GA.scal(Fr(ETA[i]), W[i]) for i in range(4)]
PAIRS = list(combinations(range(4), 2))
L2W = [GA.mul(W[a], W[b], S) for a, b in PAIRS]

CLASSIFICATION_ID = "synthesis.curvature-only-tractor-actions-are-macdowell-mansouri"
TRACE_FREE_ID = "synthesis.macdowell-mansouri-principle-fixes-the-trace-free-part"
FIELD_SPACE_ID = "synthesis.frozen-point-field-space-is-the-gtg-pair-and-its-omega-equation-is-the-torsion-equation"
MODELS_ID = "synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models"
FIELD_EQUATION_ID = "synthesis.field-equation-linear-in-the-curvature-with-a-conserved-source-is-einsteins"
STELLE_WEST_ID = "dark-energy.frozen-point-makes-stelle-west-vector"


# ---------------------------------------------------------------------------------------------------------
# the engine of the stored classification
# ---------------------------------------------------------------------------------------------------------
def mul(x, y):
    return GA.mul(x, y, S)


I4 = mul(mul(W[0], W[1]), mul(W[2], W[3]))
I6 = mul(I4, mul(E[4], E[5]))


def grade(x, k):
    return {b: c for b, c in x.items() if len(b) == k}


def wedge(x, y, r, s):
    return grade(mul(x, y), r + s)


def comm(x, y):
    return GA.scal(Fr(1, 2), GA.sub(mul(x, y), mul(y, x)))


def sc(x):
    return x.get((), Fr(0))


def dot(a, b):
    return GA.dot(a, b, S)


def nullspace(rows, n):
    piv = {}
    for r in rows:
        r = list(r)
        for c, pr in piv.items():
            if r[c] != 0:
                f = r[c]
                r = [a - f * b for a, b in zip(r, pr)]
        c0 = next((c for c in range(n) if r[c] != 0), None)
        if c0 is None:
            continue
        p = r[c0]
        r = [a / p for a in r]
        for c, pr in list(piv.items()):
            if pr[c0] != 0:
                f = pr[c0]
                piv[c] = [a - f * b for a, b in zip(pr, r)]
        piv[c0] = r
    out = []
    for fc in [c for c in range(n) if c not in piv]:
        x = [Fr(0)] * n
        x[fc] = Fr(1)
        for c, pr in piv.items():
            x[c] = -pr[fc]
        out.append(x)
    return out


def coords(x, basis):
    blades = sorted({b for u in basis for b in u} | set(x))
    n = len(basis)
    m = [[u.get(b, Fr(0)) for u in basis] + [x.get(b, Fr(0))] for b in blades]
    cols, row = [], 0
    for col in range(n):
        p = next((r for r in range(row, len(m)) if m[r][col] != 0), None)
        if p is None:
            continue
        m[row], m[p] = m[p], m[row]
        pv = m[row][col]
        m[row] = [a / pv for a in m[row]]
        for r in range(len(m)):
            if r != row and m[r][col] != 0:
                f = m[r][col]
                m[r] = [a - f * b for a, b in zip(m[r], m[row])]
        cols.append(col)
        row += 1
    assert all(m[r][n] == 0 for r in range(row, len(m)))
    out = [Fr(0)] * n
    for i, col in enumerate(cols):
        out[col] = m[i][n]
    return out


def stabiliser(vectors):
    rows = []
    for v in vectors:
        imgs = [comm(b, v) for b in BIV]
        for bb in sorted({k for im in imgs for k in im}):
            rows.append([im.get(bb, Fr(0)) for im in imgs])
    return [GA.add(*[GA.scal(c, BIV[i]) for i, c in enumerate(x) if c != 0]) for x in nullspace(rows, 15)]


def act(xi, U, how=comm):
    cols = [coords(how(xi, u), U) for u in U]
    return [[cols[j][i] for j in range(len(U))] for i in range(len(U))]


def reflection(w, U):
    winv = GA.scal(Fr(1) / dot(w, w), w)
    return act(w, U, how=lambda a, u: mul(mul(a, u), winv))


def data(lam):
    I = GA.add(NI, GA.scal(lam / 6, N0))
    X = N0
    V = GA.sub(X, GA.scal(Fr(2) / lam, I))
    return I, X, V


def forms(I, V):
    K = lambda a, b: sc(mul(a, b))
    H = lambda a, b: sc(mul(wedge(wedge(a, I, 2, 1), V, 3, 1), wedge(wedge(b, I, 2, 1), V, 3, 1)))
    M = lambda a, b: sc(mul(wedge(wedge(wedge(a, b, 2, 2), I, 4, 1), V, 5, 1), I6))
    return K, H, M


def flat(Mt):
    return [c for row in Mt for c in row]


EPS4 = {}
for _p in permutations(range(4)):
    _s = 1
    for _i in range(4):
        for _j in range(_i + 1, 4):
            if _p[_i] > _p[_j]:
                _s = -_s
    EPS4[_p] = _s
EPSF = {}
for _q1 in range(6):
    for _q2 in range(6):
        _idx = PAIRS[_q1] + PAIRS[_q2]
        if len(set(_idx)) == 4:
            EPSF[(_q1, _q2)] = EPS4[_idx]


# ---------------------------------------------------------------------------------------------------------
# added here: invariant forms on a tensor product, by sparse elimination
# ---------------------------------------------------------------------------------------------------------
def sparse_nullity(rows, n):
    piv = {}
    for r in rows:
        r = dict(r)
        while r:
            c = min(r)
            if c in piv:
                f = r[c]
                for k, v in piv[c].items():
                    nv = r.get(k, 0) - f * v
                    if nv == 0:
                        r.pop(k, None)
                    else:
                        r[k] = nv
            else:
                f = r[c]
                piv[c] = {k: v / f for k, v in r.items()}
                break
    return n - len(piv)


def tensor_action(A1, A2):
    """columns of A1 (x) 1 + 1 (x) A2 on the index i1 * k2 + i2 (A[i][j]: coefficient of basis i in the
    image of basis j)."""
    k1, k2 = len(A1), len(A2)
    cols = []
    for j1 in range(k1):
        for j2 in range(k2):
            col = {}
            for i1 in range(k1):
                if A1[i1][j1] != 0:
                    col[i1 * k2 + j2] = col.get(i1 * k2 + j2, 0) + A1[i1][j1]
            for i2 in range(k2):
                if A2[i2][j2] != 0:
                    col[j1 * k2 + i2] = col.get(j1 * k2 + i2, 0) + A2[i2][j2]
            cols.append({k: v for k, v in col.items() if v != 0})
    return cols


def count_forms(colsU, nU, colsV=None, nV=None, signs=None, parity=0):
    """dimension of the space of bilinear forms B with B(xi u, v) + B(u, xi v) = 0 for every generator;
    symmetric forms on U when colsV is None. signs (a +-1 per basis element) with parity = +1 or -1 keeps
    the forms even or odd under the diagonal reflection."""
    sym = colsV is None
    if sym:
        colsV, nV = colsU, nU
        idx = {}
        for i in range(nU):
            for j in range(i, nU):
                idx[(i, j)] = len(idx)
        var = lambda i, j: idx[(i, j) if i <= j else (j, i)]
        nv = len(idx)
    else:
        var = lambda i, j: i * nV + j
        nv = nU * nV
    rows = []
    for cu, cv in zip(colsU, colsV):
        for i in range(nU):
            for j in range(i if sym else 0, nV):
                r = {}
                for m, v in cu[i].items():
                    r[var(m, j)] = r.get(var(m, j), 0) + v
                for m, v in cv[j].items():
                    r[var(i, m)] = r.get(var(i, m), 0) + v
                r = {k: Fr(v) for k, v in r.items() if v != 0}
                if r:
                    rows.append(r)
    if parity:
        for i in range(nU):
            for j in range(i if sym else 0, nV):
                if signs[i] * signs[j] != parity:
                    rows.append({var(i, j): Fr(1)})
    return sparse_nullity(rows, nv)


def count_linear(colsU, nU):
    rows = []
    for cu in colsU:
        for i in range(nU):
            r = {m: Fr(v) for m, v in cu[i].items()}
            if r:
                rows.append(r)
    return sparse_nullity(rows, nU)


def diagonal_signs(Rm):
    n = len(Rm)
    assert all(Rm[i][j] == 0 for i in range(n) for j in range(n) if i != j)
    assert all(Rm[i][i] in (1, -1) for i in range(n))
    return [int(Rm[i][i]) for i in range(n)]


# ---------------------------------------------------------------------------------------------------------
# tensors of the Lorentz block, the named forms, Ricci map and scalar
# ---------------------------------------------------------------------------------------------------------
def F_of(T):
    out = []
    for q in range(6):
        b = {}
        for p in range(6):
            if T[p * 6 + q] != 0:
                b = GA.add(b, GA.scal(T[p * 6 + q], L2W[p]))
        out.append(b)
    return out


def sgn(q):
    c, d = PAIRS[q]
    return ETA[c] * ETA[d]


def Y(F, G):
    """values by the scalar part of the product, form indices by the frame's metric."""
    return sum(sgn(q) * sc(mul(F[q], G[q])) for q in range(6))


def Yd(F, G):
    """as Y with one value replaced by its dual I4 G."""
    return sum(sgn(q) * sc(mul(F[q], mul(I4, G[q]))) for q in range(6))


def wedge_form(Bv):
    """the wedge-only density of a form Bv on the values: form indices by the alternating symbol."""
    return lambda F, G: sum(s * Bv(F[q1], G[q2]) for (q1, q2), s in EPSF.items())


def two_form(F):
    Rd = {}
    for q, (r, s) in enumerate(PAIRS):
        Rd[(r, s)] = F[q]
        Rd[(s, r)] = GA.neg(F[q])
    return Rd


def cyclic(T):
    Rd = two_form(F_of(T))
    out = []
    for a, b, c in combinations(range(4), 3):
        v = GA.add(comm(Rd[(a, b)], W[c]), comm(Rd[(b, c)], W[a]), comm(Rd[(c, a)], W[b]))
        out.extend([v.get((i,), Fr(0)) for i in range(4)])
    return out


def ricci(T):
    """Ric(e_b) = d_a . R(a ^ e_b) = sum_n M[b][n] e_n for the operator R(e_c ^ e_d) = F(e_c, e_d)."""
    Rd = two_form(F_of(T))
    M = [[Fr(0)] * 4 for _ in range(4)]
    for b in range(4):
        img = {}
        for a in range(4):
            if a != b:
                img = GA.add(img, comm(REC[a], Rd[(a, b)]))
        for n in range(4):
            M[b][n] = img.get((n,), Fr(0))
    return M


def scalar(T):
    M = ricci(T)
    return sum(M[a][a] for a in range(4))


def trace_free(M):
    s = sum(M[a][a] for a in range(4))
    return [[M[a][b] - (s / 4 if a == b else 0) for b in range(4)] for a in range(4)]


def ric0(T1, T2):
    M, N = trace_free(ricci(T1)), trace_free(ricci(T2))
    return sum(M[a][b] * N[b][a] for a in range(4) for b in range(4))


def unit_tensors():
    out = []
    for i in range(36):
        T = [Fr(0)] * 36
        T[i] = Fr(1)
        out.append(T)
    return out


def identity_tensor():
    T = [Fr(0)] * 36
    for q in range(6):
        T[q * 6 + q] = Fr(1)
    return T


def algebraic():
    unit = unit_tensors()
    return nullspace([list(r) for r in zip(*[cyclic(x) for x in unit])], 36)


def named(lam):
    I, X, V = data(lam)
    K, H, M = forms(I, V)
    fns = {
        "Y": lambda a, b: Y(F_of(a), F_of(b)),
        "Ric0": ric0,
        "S2": lambda a, b: scalar(a) * scalar(b),
        "Hw": lambda a, b: wedge_form(K)(F_of(a), F_of(b)),
        "Mw": lambda a, b: wedge_form(M)(F_of(a), F_of(b)),
        "Yd": lambda a, b: Yd(F_of(a), F_of(b)),
    }
    return fns


def gram(fn, basis):
    return [[fn(a, b) for b in basis] for a in basis]


def tadd(T1, T2, c=1):
    return [a + c * b for a, b in zip(T1, T2)]


# ---------------------------------------------------------------------------------------------------------
# first-order curvature at a momentum (the stored first-order formula R1(B) = (1/2) k ^ h(k . B))
# ---------------------------------------------------------------------------------------------------------
def vecW(c):
    out = {}
    for i in range(4):
        if c[i] != 0:
            out = GA.add(out, GA.scal(Fr(c[i]), W[i]))
    return out


def apply_h(Hm, v):
    """h(e_m) = sum_n Hm[m][n] e_n."""
    out = {}
    for m in range(4):
        am = v.get((m,), Fr(0))
        if am != 0:
            for n in range(4):
                if Hm[m][n] != 0:
                    out = GA.add(out, GA.scal(am * Hm[m][n], W[n]))
    return out


def first_order_curvature(Hm, k):
    kv = vecW(k)
    T = [Fr(0)] * 36
    for q, (c, d) in enumerate(PAIRS):
        kB = comm(kv, wedge(W[c], W[d], 1, 1))
        img = GA.scal(Fr(1, 2), wedge(kv, apply_h(Hm, kB), 1, 1)) if kB else {}
        cs = coords(img, L2W) if img else [Fr(0)] * 6
        for p in range(6):
            T[p * 6 + q] = cs[p]
    return T


def symmetric_maps():
    out = []
    for m in range(4):
        for n in range(m, 4):
            Hm = [[Fr(0)] * 4 for _ in range(4)]
            Hm[m][n] = Fr(ETA[n])
            Hm[n][m] = Fr(ETA[m])
            out.append(Hm)
    return out


def dyad(u, v):
    """h(a) = (a . u) v + (a . v) u."""
    ul = [u[i] * ETA[i] for i in range(4)]
    vl = [v[i] * ETA[i] for i in range(4)]
    return [[Fr(ul[m] * v[n] + vl[m] * u[n]) for n in range(4)] for m in range(4)]


def Qv(k):
    return sum(ETA[i] * k[i] * k[i] for i in range(4))


MOMENTA = [(3, 1, 0, 2), (1, 0, 0, 1), (0, 1, 2, 2), (2, 1, -1, 3), (5, 0, 0, 3), (1, 1, 1, 0)]


def _premises():
    for pid in (CLASSIFICATION_ID, STELLE_WEST_ID, FIELD_SPACE_ID):
        premise(pid)


# ---------------------------------------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------------------------------------
def check_fifteen_invariant_forms_ten_on_the_lorentz_block_five_on_the_translation_block():
    _premises()
    ok = True
    for lam in (Fr(9, 7), Fr(-3)):
        I, X, V = data(lam)
        gIV = stabiliser([I, V])
        gI = stabiliser([I])
        VT = [wedge(W[a], V, 1, 1) for a in range(4)]
        ok = ok and len(gIV) == 6 and len(gI) == 10
        ok = ok and GA.rank_of_vectors([coords(u, BIV) for u in L2W + VT] + [coords(u, BIV) for u in gI]) == 10
        ok = ok and all(GA.is_zero(comm(u, I)) for u in L2W + VT)
        AL = [act(xi, L2W) for xi in gIV]
        AT = [act(xi, VT) for xi in gIV]
        UL = [tensor_action(a, a) for a in AL]
        UT = [tensor_action(t, a) for t, a in zip(AT, AL)]
        sL = diagonal_signs(reflection(E[1], L2W))
        sT = diagonal_signs(reflection(E[1], VT))
        signsL = [sL[p] * sL[q] for p in range(6) for q in range(6)]
        signsT = [sT[p] * sL[q] for p in range(4) for q in range(6)]
        ok = ok and count_forms(UL, 36) == 10 and count_forms(UT, 24) == 5
        ok = ok and count_forms(UL, 36, UT, 24) == 0
        ok = ok and count_forms(UL, 36, signs=signsL, parity=1) == 6
        ok = ok and count_forms(UL, 36, signs=signsL, parity=-1) == 4
        ok = ok and count_forms(UT, 24, signs=signsT, parity=1) == 3
        ok = ok and count_forms(UT, 24, signs=signsT, parity=-1) == 2
        ok = ok and count_linear(UL, 36) == 2 and count_linear(UT, 24) == 0
    GA.check("invariant quadratic forms with the frame's metric: 10 + 5 + 0 mixed; even 6 + 3, odd 4 + 2; linear 2 + 0", ok)
    assert ok


def wedge_gram(Bv, vals):
    n = len(vals)
    g = []
    for p1 in range(n):
        for q1 in range(len(PAIRS)):
            for p2 in range(n):
                for q2 in range(len(PAIRS)):
                    s = EPSF.get((q1, q2))
                    g.append(s * Bv(vals[p1], vals[p2]) if s else Fr(0))
    return g


def check_wedge_only_forms_span_three_of_the_fifteen():
    _premises()
    ok = True
    for lam, mval in ((Fr(9, 7), Fr(-7, 3)), (Fr(-3), Fr(1))):
        I, X, V = data(lam)
        K, H, M = forms(I, V)
        VT = [wedge(W[a], V, 1, 1) for a in range(4)]
        grams = [wedge_gram(Bv, L2W + VT) for Bv in (K, H, M)]
        ok = ok and GA.rank_of_vectors(grams) == 3
        # on the Lorentz block alone K and H agree, so two wedge-only forms there
        lor = [wedge_gram(Bv, L2W) for Bv in (K, H, M)]
        ok = ok and GA.rank_of_vectors(lor) == 2 and lor[0] == lor[1]
        # pinned: the alternating symbol pairs each of the 6 argument pairs with its complement, so each
        # value-form entry occurs 6 times; K is diagonal on the 10 values, H on the 6 of the Lorentz block,
        # M pairs each of the 6 Lorentz values with its dual
        ok = ok and len(EPSF) == 6 and sorted(EPSF.values()) == [-1, -1, 1, 1, 1, 1]
        ok = ok and [sum(1 for t in g if t != 0) for g in grams] == [60, 36, 36]
        ok = ok and K(L2W[0], L2W[0]) == 1 and K(L2W[5], L2W[5]) == -1 and K(L2W[0], L2W[5]) == 0
        ok = ok and K(VT[1], VT[1]) == Fr(-3) / lam and H(VT[1], VT[1]) == 0
        ok = ok and M(L2W[0], L2W[5]) == M(L2W[5], L2W[0]) and M(L2W[0], L2W[0]) == 0
        ok = ok and M(L2W[0], L2W[5]) == -1 and K(VT[1], VT[1]) == mval and dot(V, V) == mval
    GA.check("wedge-only forms K, H, M: rank 3 on the reduced values, rank 2 on the Lorentz block", ok)
    assert ok


def check_torsion_free_curvatures_carry_four_forms_and_the_macdowell_mansouri_one_is_y_plus_ricci():
    _premises()
    premise(TRACE_FREE_ID)
    alg = algebraic()
    ok = len(alg) == 20
    for lam in (Fr(9, 7), Fr(-3)):
        fns = named(lam)
        G = {n: flat(gram(f, alg)) for n, f in fns.items()}
        ok = ok and GA.rank_of_vectors([G[n] for n in ("Y", "Ric0", "S2", "Hw")]) == 4
        ok = ok and GA.rank_of_vectors(list(G.values())) == 4
        ok = ok and all(m == y + r for m, y, r in zip(G["Mw"], G["Y"], G["Ric0"]))
        ok = ok and all(d == -h for d, h in zip(G["Yd"], G["Hw"]))
        Tid = identity_tensor()
        ok = ok and scalar(Tid) == 12 and not any(cyclic(Tid)) and ric0(Tid, Tid) == 0
        ok = ok and fns["Y"](Tid, Tid) == -6 and fns["Mw"](Tid, Tid) == -6
        ok = ok and fns["Hw"](Tid, Tid) == 0
        for T in alg:
            s = scalar(T)
            ok = ok and 2 * fns["Y"](T, Tid) == -s and 2 * fns["Mw"](T, Tid) == -s and fns["Hw"](T, Tid) == 0
        # F = R - c id on a sample: the difference of the two densities is minus the trace-free Ricci square
        c = lam / 3
        R = [Fr(0)] * 36
        for i, T in enumerate(alg):
            R = tadd(R, T, Fr(i % 5 - 2, 1 + i % 3))
        Fw = tadd(R, Tid, -c)
        s = scalar(R)
        ok = ok and ric0(R, R) != 0 and s != 0
        ok = ok and fns["Y"](Fw, Fw) == fns["Y"](R, R) + c * s - 6 * c * c
        ok = ok and fns["Y"](Fw, Fw) - fns["Mw"](Fw, Fw) == -ric0(R, R)
        ok = ok and scalar(Fw) == s - 12 * c
        # the de Sitter field, R = c id, is a double zero of all of them
        ds = [c * t for t in Tid]
        ok = ok and not any(tadd(ds, Tid, -c))
    GA.check("torsion-free curvatures: four forms; eps(I,V,F,F) = Y + Ric0; Y(F,F) - eps(I,V,F,F) = -tr(Ric0^2)", ok)
    assert ok


def check_restrictions_of_the_ten_lorentz_block_forms_have_rank_four():
    """the ten invariant forms are not computed as a basis; the rank of their restrictions is bounded below
    by the four named forms (invariant by construction) and above by the count of invariant forms on the
    20-dimensional space of algebraic curvatures, computed directly."""
    _premises()
    I, X, V = data(Fr(9, 7))
    gIV = stabiliser([I, V])
    alg = algebraic()
    # action of the Lorentz algebra on the algebraic curvatures, in the basis alg
    AL = [act(xi, L2W) for xi in gIV]
    cols36 = [tensor_action(a, a) for a in AL]
    comp = lambda T: [T[p * 6 + q] * sgn(q) for p in range(6) for q in range(6)]
    basis = [comp(T) for T in alg]
    ok = GA.rank_of_vectors(basis) == 20
    acts = []
    for cols in cols36:
        colsK = []
        for v in basis:
            img = [Fr(0)] * 36
            for j in range(36):
                if v[j] != 0:
                    for i, a in cols[j].items():
                        img[i] += a * v[j]
            ok = ok and GA.rank_of_vectors(basis + [img]) == 20
            x = nullspace([list(r) for r in zip(*(basis + [img]))], 21)[0]
            colsK.append({i: -x[i] / x[20] for i in range(20) if x[i] != 0})
        acts.append(colsK)
    ok = ok and count_forms(acts, 20) == 4
    GA.check("the algebraic curvatures are an invariant subspace carrying exactly four invariant quadratic forms", ok)
    assert ok


def check_fourth_order_symbol_has_rank_two_with_kernel_the_wedge_only_forms():
    _premises()
    premise(MODELS_ID)
    fns = named(Fr(9, 7))
    names = ("Y", "Ric0", "S2", "Hw", "Mw", "Yd")
    sym = {n: [] for n in names}
    ok = True
    for k in MOMENTA:
        Ts = [first_order_curvature(Hm, k) for Hm in symmetric_maps()]
        ok = ok and all(not any(cyclic(T)) for T in Ts) and GA.rank_of_vectors(Ts) == 6
        for n in names:
            sym[n].extend([fns[n](Ts[i], Ts[j]) for i in range(10) for j in range(i, 10)])
    ok = ok and GA.rank_of_vectors([sym[n] for n in ("Y", "Ric0", "S2", "Hw")]) == 2
    ok = ok and GA.rank_of_vectors([sym["Ric0"], sym["S2"]]) == 2
    ok = ok and not any(sym["Mw"]) and not any(sym["Hw"]) and not any(sym["Yd"])
    ok = ok and all(a + b == 0 for a, b in zip(sym["Y"], sym["Ric0"]))
    # pinned values at the timelike momentum k = (3, 1, 0, 2), Q(k) = 4
    k = (3, 1, 0, 2)
    m1, m2 = (0, 0, 1, 0), (1, 3, 0, 0)
    ok = ok and Qv(k) == 4 and Qv(m1) == -1 and Qv(m2) == -8
    Tx = first_order_curvature(dyad(m1, m2), k)
    ok = ok and scalar(Tx) == 0 and fns["Ric0"](Tx, Tx) == 64 and fns["Y"](Tx, Tx) == -64
    ok = ok and 4 * fns["Ric0"](Tx, Tx) == Qv(k) ** 2 * 2 * Qv(m1) * Qv(m2)
    ident = [[Fr(1) if m == n else Fr(0) for n in range(4)] for m in range(4)]
    Ti = first_order_curvature(ident, k)
    ok = ok and scalar(Ti) == 12 and fns["Ric0"](Ti, Ti) == 12 and fns["S2"](Ti, Ti) == 144
    ok = ok and fns["Mw"](Ti, Ti) == 0 and fns["Mw"](Tx, Tx) == 0
    # the two free directions at null momentum: nonzero curvature, every symbol zero
    kn = (1, 0, 0, 1)
    for pol in (dyad((0, 1, 0, 0), (0, 0, 1, 0)),
                [[a - b for a, b in zip(r1, r2)] for r1, r2 in
                 zip(dyad((0, 1, 0, 0), (0, 1, 0, 0)), dyad((0, 0, 1, 0), (0, 0, 1, 0)))]):
        Tn = first_order_curvature(pol, kn)
        ok = ok and any(Tn) and all(fns[n](Tn, Tn) == 0 for n in names)
    GA.check("fourth-order symbols: rank 2 on the four forms, kernel the wedge-only forms; pinned values 64, 12, 144", ok)
    assert ok


def check_first_order_scalar_and_the_fourth_order_term_of_the_massive_mode_model():
    premise(MODELS_ID)
    premise(FIELD_EQUATION_ID)
    ok = True
    for k in MOMENTA:
        q = Qv(k)
        for Hm in symmetric_maps() + [dyad((1, 2, 0, 1), (0, 1, 1, 3))]:
            T = first_order_curvature(Hm, k)
            tr = sum(Hm[m][m] for m in range(4))
            hk = apply_h(Hm, vecW(k))
            khk = dot(vecW(k), hk) if hk else Fr(0)
            ok = ok and scalar(T) == q * tr - khk
    # at k = (3, 1, 0, 2): the scalar of the identity is 3 Q(k) = 12, and of k k it vanishes
    k = (3, 1, 0, 2)
    ok = ok and scalar(first_order_curvature(dyad(k, k), k)) == 0
    ident = [[Fr(1) if m == n else Fr(0) for n in range(4)] for m in range(4)]
    ok = ok and scalar(first_order_curvature(ident, k)) == 3 * Qv(k) == 12
    GA.check("first-order scalar is tr((Q(k) id - k k) h): half its square varies to the stored fourth-order term", ok)
    assert ok


def frame_el(B, Rd, c):
    out = []
    for d in range(4):
        for u in range(4):
            tot = Fr(0)
            for p, s in EPS4.items():
                if p[0] == d:
                    Fw = GA.add(GA.neg(Rd[(p[2], p[3])]), GA.scal(c, wedge(W[p[2]], W[p[3]], 1, 1)))
                    tot += s * B(wedge(W[u], W[p[1]], 1, 1), Fw)
            out.append(tot)
    return out


def check_wedge_only_class_has_frame_equations_affine_in_the_curvature():
    _premises()
    premise(TRACE_FREE_ID)
    premise(FIELD_EQUATION_ID)
    alg = algebraic()
    ok = True
    images = []
    for lam in (Fr(9, 7), Fr(-3)):
        I, X, V = data(lam)
        K, H, M = forms(I, V)
        c = lam / 3
        zero = two_form(F_of([Fr(0)] * 36))
        lin = lambda B, T, cc: [p - q for p, q in zip(frame_el(B, two_form(F_of(T)), cc), frame_el(B, zero, cc))]
        LM = [lin(M, T, c) for T in alg]
        ok = ok and GA.rank_of_vectors(LM) == 10
        ok = ok and LM == [lin(M, T, 5 * c) for T in alg]                 # the linear part does not see c
        ok = ok and GA.rank_of_vectors([lin(K, T, c) for T in alg]) == 0
        ok = ok and GA.rank_of_vectors([lin(H, T, c) for T in alg]) == 0
        ok = ok and not any(frame_el(K, zero, c)) and not any(frame_el(H, zero, c))
        const = frame_el(M, zero, c)
        ok = ok and any(const) and frame_el(M, zero, 5 * c) == [5 * t for t in const]
        ok = ok and GA.rank_of_vectors(LM + [const]) == 10                # the constant term is the image of c id
        # sum of two samples: additivity of the linear part
        ok = ok and lin(M, tadd(alg[3], alg[11], 2), c) == [a + 2 * b for a, b in zip(LM[3], LM[11])]
        images.append(LM)
    GA.check("wedge-only class: frame map affine in the curvature, linear part of rank 10, K and H inert", ok)
    assert ok


def check_fields_with_the_frozen_einstein_equation_are_double_zeros_of_the_fourth_order_forms():
    _premises()
    premise(TRACE_FREE_ID)
    alg = algebraic()
    # the Weyl part: algebraic curvatures with vanishing Ricci map
    rows = [list(r) for r in zip(*[flat(ricci(T)) for T in alg])]
    ker = nullspace(rows, 20)
    ok = len(ker) == 10
    lam = Fr(9, 7)
    c = lam / 3
    fns = named(lam)
    Tid = identity_tensor()
    for x in ker[:4]:
        Wt = [Fr(0)] * 36
        for i in range(20):
            if x[i] != 0:
                Wt = tadd(Wt, alg[i], x[i])
        R = tadd(Wt, Tid, c)                      # an Einstein curvature with the frozen constant
        Fw = tadd(R, Tid, -c)
        ok = ok and any(Wt) and scalar(R) == 4 * lam and scalar(Fw) == 0
        ok = ok and all(fns["Ric0"](Fw, T) == 0 and scalar(Fw) * scalar(T) == 0 for T in alg)
        # with another constant the scalar form sees it and the trace-free Ricci form does not
        R2 = tadd(Wt, Tid, 2 * c)
        F2 = tadd(R2, Tid, -c)
        ok = ok and scalar(F2) == 4 * lam and all(fns["Ric0"](F2, T) == 0 for T in alg)
    GA.check("Einstein curvatures with the frozen constant are double zeros of tr(Ric0^2) and (S - 4 Lambda)^2", ok)
    assert ok


def ricci_part(T):
    """the curvature Sch(a) ^ b + a ^ Sch(b) built from the Schouten map Sch = (Ric - (S/6) id)/2 of T."""
    M = ricci(T)
    s = sum(M[a][a] for a in range(4))
    P = [[(M[a][b] - (s / 6 if a == b else 0)) / 2 for b in range(4)] for a in range(4)]
    out = [Fr(0)] * 36
    for q, (c, d) in enumerate(PAIRS):
        img = GA.add(wedge(apply_h(P, W[c]), W[d], 1, 1), wedge(W[c], apply_h(P, W[d]), 1, 1))
        cs = coords(img, L2W) if img else [Fr(0)] * 6
        for p in range(6):
            out[p * 6 + q] = cs[p]
    return out


def check_both_densities_are_weyl_square_ricci_square_and_scalar_square_with_one_sign_changed():
    _premises()
    premise(TRACE_FREE_ID)
    alg = algebraic()
    ok = True
    for lam in (Fr(9, 7), Fr(-3)):
        fns = named(lam)
        c = lam / 3
        Tid = identity_tensor()
        R = [Fr(0)] * 36
        for i, T in enumerate(alg):
            R = tadd(R, T, Fr(2 * (i % 4) - 3, 1 + i % 2))
        Wt = tadd(R, ricci_part(R), -1)
        ok = ok and not any(cyclic(Wt)) and not any(flat(ricci(Wt))) and any(Wt)
        Fw = tadd(R, Tid, -c)
        s = scalar(R)
        yw, r0 = fns["Y"](Wt, Wt), ric0(R, R)
        ok = ok and yw != 0 and r0 != 0 and s != 4 * lam
        ok = ok and 24 * fns["Y"](Fw, Fw) == 24 * yw - 12 * r0 - (s - 4 * lam) ** 2
        ok = ok and 24 * fns["Mw"](Fw, Fw) == 24 * yw + 12 * r0 - (s - 4 * lam) ** 2
        # the same as an identity of bilinear forms on a basis of the algebraic curvatures
        wb = [tadd(T, ricci_part(T), -1) for T in alg]
        ok = ok and all(not any(flat(ricci(w))) for w in wb) and GA.rank_of_vectors(wb) == 10
        Gy, Gm, Gr = gram(fns["Y"], alg), gram(fns["Mw"], alg), gram(ric0, alg)
        Gw = gram(fns["Y"], wb)
        sv = [scalar(T) for T in alg]
        for i in range(20):
            for j in range(20):
                ok = ok and 24 * Gy[i][j] == 24 * Gw[i][j] - 12 * Gr[i][j] - sv[i] * sv[j]
                ok = ok and 24 * Gm[i][j] == 24 * Gw[i][j] + 12 * Gr[i][j] - sv[i] * sv[j]
        # the Weyl square alone is on the line of the two: Y(W, W) = (Y + Mw)/2 + (S - 4 Lambda)^2 / 24
        ok = ok and 24 * yw == 12 * (fns["Y"](Fw, Fw) + fns["Mw"](Fw, Fw)) + (s - 4 * lam) ** 2
    GA.check("Y(F,F) and eps(I,V,F,F) are the Weyl square, the trace-free Ricci square with opposite signs, and (S - 4 Lambda)^2/24", ok)
    assert ok
