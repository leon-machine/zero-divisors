"""Which fields can mix with the first-order gravitational field, and the pole at null momentum. Exact checks.

Cl(1,3), signature (+,-,-,-). A symmetric map is a matrix H with h(a) = sum H[m][n] (a.e_m) e_n, the convention
of the stored first-order results; the stored first-order curvature at momentum p is R_p[h](B) = -1/2 p ^ h(B.p),
with scalar R_p[h] = Q(p) tr h - p.h(p) and Einstein map G_p[h]; C_p = Q(p) id - P_p. Units 8 pi G = 1.

(i)    the covariant derivative D_a M = a.grad M + Omega(a) x M is covariant under a rotor field exactly with the
       stored law of Omega, and a bivector that commutes with the four frame vectors is zero: two rotation gauge
       fields differ by a covariant field;
(ii)   linear covariant maps of degree at most two in p into the conserved symmetric maps: none from a vector,
       none from a bivector, none from a map of vectors to bivectors, none from a spinor;
(iii)  from a second symmetric map q: a plane, spanned by G_p[q] and C_p tr q;
(iv)   several scalars: f0 G_p[h] + 2 (c.chi) C_p = T, (Q(p) z - mu) chi + c R_p[h] = j; symmetric, vanishing on
       displacements, conserved; the change of frame; the kernel at null momentum;
(v)    the exchange between conserved sources and its residue at null momentum: B(T1, T2) + rho tr T1 tr T2 over
       f0, rho = c0 (zeta00)^(-1) c0 / f0 on the kernel of mu; rank 2 exactly when rho = 0;
(vi)   symmetry directions: for an invariant curvature coupling and an invariant potential the directions t v
       lie in the kernel of mu and are orthogonal to c; on two doublets, the criterion c in the range of mu.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

D = 4
S = GA.sig(1, 3)
ETA = [1, -1, -1, -1]
E = [gen(i) for i in range(D)]
REC = [scal(ETA[i], E[i]) for i in range(D)]
FIRST_ORDER_ID = ("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-"
                  "and-four-constraints")
FRAMES_ID = "synthesis.first-order-field-with-one-scalar-mixing-in-two-frames"
MODELS_ID = "synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models"
RUNG_ID = "synthesis.rung-field-d-term-action-and-tree-masses-on-the-lift-locus"
LINEAR_ID = "synthesis.linear-rung-field-has-a-neutral-normal-pair-in-the-scalon-sum"

NULLS = [((1, 0, 0, 1), ((0, 1, 0, 0), (0, 0, 1, 0))),
         ((5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))),
         ((13, 5, 12, 0), ((0, 0, 0, 1), (0, F(12, 13), F(-5, 13), 0)))]
MOMENTA = [(3, 1, 0, 2), (0, 1, 2, 2), (1, 0, 0, 0), (2, 1, 1, 0)]          # Q = 4, -9, 1, 2
GENERIC = [[2, 1, 0, 3], [1, 4, -1, 0], [0, -1, 5, 2], [3, 0, 2, 1]]
GENERIC2 = [[1, 0, 2, 0], [0, 2, 0, 1], [2, 0, 3, 0], [0, 1, 0, 5]]
VECS = [(1, 2, 0, -1), (0, 1, 1, 3), (2, 0, -1, 1), (1, 1, 1, 1)]


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x}


def comps(v):
    return [v.get((i,), F(0)) for i in range(D)]


def dot(a, b):
    return GA.dot(a, b, S)


def mdot(x, y):
    return sum(ETA[i] * F(x[i]) * F(y[i]) for i in range(D))


def Q(k):
    return mdot(k, k)


def g1(x):
    return {b: c for b, c in x.items() if len(b) == 1}


def g2(x):
    return {b: c for b, c in x.items() if len(b) == 2}


def g0(x):
    return x.get((), F(0))


def wedge(a, b):
    return scal(F(1, 2), sub(mul(a, b, S), mul(b, a, S)))


def cross(A, B):
    """A x B = (AB - BA)/2."""
    return scal(F(1, 2), sub(mul(A, B, S), mul(B, A, S)))


def vdotB(a, B):
    return g1(cross(a, B))


def clean(x):
    return {b: c for b, c in x.items() if c != 0}


def apply(H, a):
    out = {}
    for m in range(D):
        am = dot(a, E[m])
        if am == 0:
            continue
        for n in range(D):
            if H[m][n]:
                out = add(out, scal(am * H[m][n], E[n]))
    return out


def mat_of(fn):
    """the matrix of a map of vectors given as a function: H[m] = components of fn(e^m)."""
    return [comps(fn(REC[m])) for m in range(D)]


def outer(x, y):
    return [[F(x[m]) * F(y[n]) + F(y[m]) * F(x[n]) for n in range(D)] for m in range(D)]


def dyad(x):
    return [[F(x[m]) * F(x[n]) for n in range(D)] for m in range(D)]


def idmat():
    return [[F(ETA[m]) if m == n else F(0) for n in range(D)] for m in range(D)]


def zero():
    return [[F(0)] * D for _ in range(D)]


def madd(A, B, c=1):
    return [[A[m][n] + c * B[m][n] for n in range(D)] for m in range(D)]


def mscal(c, A):
    return [[c * x for x in row] for row in A]


def trace(M):
    return sum(ETA[a] * M[a][a] for a in range(D))


def pair(A, B):
    return sum(ETA[a] * ETA[n] * A[a][n] * B[a][n] for a in range(D) for n in range(D))


def mapvec(M, x):
    return comps(apply(M, vec(x)))


def flat(M):
    return [M[m][n] for m in range(D) for n in range(D)]


def rank(rows):
    return GA.mat_rank([list(r) for r in rows]) if rows else 0


def symm(G0):
    return [[F(G0[m][n] + G0[n][m]) for n in range(D)] for m in range(D)]


def is_sym(M):
    return all(ETA[m] * M[m][n] == ETA[n] * M[n][m] for m in range(D) for n in range(D)) or \
        all(M[m][n] == M[n][m] for m in range(D) for n in range(D))


def sym_basis():
    out = []
    for m in range(D):
        for n in range(m, D):
            H = zero()
            H[m][n] = F(1)
            H[n][m] = F(1)
            out.append(H)
    return out


def riem(H, k, B):
    kv = vec(k)
    return scal(F(-1, 2), wedge(kv, apply(H, GA.neg(vdotB(kv, B)))))


def ricci_from_curvature(H, k):
    R = zero()
    for m in range(D):
        img = {}
        for b in range(D):
            img = add(img, vdotB(REC[b], riem(H, k, wedge(E[b], REC[m]))))
        for n in range(D):
            R[m][n] = dot(img, REC[n])
    return R


_RICCI = {}


def ricci_mat(H, k):
    """the Ricci map of the stored curvature of a symmetric H, by linearity from its values on a basis."""
    key = tuple(F(x) for x in k)
    if key not in _RICCI:
        _RICCI[key] = [ricci_from_curvature(Hb, k) for Hb in sym_basis()]
    R = zero()
    i = 0
    for m in range(D):
        for n in range(m, D):
            if H[m][n]:
                R = madd(R, _RICCI[key][i], H[m][n])
            i += 1
    return R


def einstein(H, k):
    R = ricci_mat(H, k)
    t = trace(R)
    return [[R[m][n] - (F(1, 2) * t * ETA[m] if m == n else 0) for n in range(D)] for m in range(D)]


def scalar_curv(H, k):
    return trace(ricci_mat(H, k))


def cone(p):
    """C_p = Q(p) id - P_p."""
    return madd(mscal(Q(p), idmat()), dyad(p), -1)


def conserved_part(T, p):
    P = madd(idmat(), dyad(p), -1 / Q(p))
    out = zero()
    for m in range(D):
        img = apply(P, apply(T, apply(P, REC[m])))
        for n in range(D):
            out[m][n] = img.get((n,), F(0))
    return out


def field_of(Ssrc, p):
    """the stored field of a source, h = 2 (S - 1/2 id tr S)/Q(p)."""
    return mscal(2 / Q(p), madd(Ssrc, idmat(), -F(1, 2) * trace(Ssrc)))


def bilinear(T1, T2):
    return pair(T1, T2) - F(1, 2) * trace(T1) * trace(T2)


# ---- small exact linear algebra on lists of Fractions --------------------------------------------------------

def mv(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A))]


def vv(x, y):
    return sum(a * b for a, b in zip(x, y))


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def tr_(A):
    return [list(r) for r in zip(*A)]


def inv(A):
    n = len(A)
    M = [[F(x) for x in row] + [F(1) if i == j else F(0) for j in range(n)] for i, row in enumerate(A)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        d = M[c][c]
        M[c] = [x / d for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [row[n:] for row in M]


def sub_(A, rows, cols):
    return [[A[i][j] for j in cols] for i in rows]


# ---- (iv), (v): the first-order field with several scalars -------------------------------------------------

# (f0, c, z, mu): z positive symmetric, mu symmetric with kernel spanned by the first d0 coordinate vectors
Z3 = [[F(2), F(1, 2), F(0)], [F(1, 2), F(1), F(1, 3)], [F(0), F(1, 3), F(3)]]
MU_ONE = [[F(0), F(0), F(0)], [F(0), F(5), F(1)], [F(0), F(1), F(2)]]              # one direction without a mass
MU_TWO = [[F(0), F(0), F(0)], [F(0), F(0), F(0)], [F(0), F(0), F(7)]]              # two
MU_FULL = [[F(3), F(1), F(0)], [F(1), F(5), F(1)], [F(0), F(1), F(2)]]             # none
SYSTEMS = [(F(1), [F(1, 3), F(1, 2), F(-1, 4)], Z3, MU_ONE, 1),       # mixing along the massless direction
           (F(1), [F(0), F(1, 2), F(-1, 4)], Z3, MU_ONE, 1),          # mixing orthogonal to it
           (F(5, 6), [F(1, 2), F(-1, 3), F(1)], Z3, MU_TWO, 2),
           (F(5, 6), [F(0), F(0), F(1)], Z3, MU_TWO, 2),
           (F(2, 3), [F(1, 3), F(1, 2), F(-1, 4)], Z3, MU_FULL, 0)]


def system(H, chi, p, par):
    f0, c, z, mu, _ = par
    n = len(c)
    first = madd(mscal(f0, einstein(H, p)), cone(p), 2 * vv(c, chi))
    zc, mc, r = mv(z, chi), mv(mu, chi), scalar_curv(H, p)
    return first, [Q(p) * zc[i] - mc[i] + c[i] * r for i in range(n)]


def pairing(a, b):
    return pair(a[0], b[0]) + 2 * vv(a[1], b[1])


def variables(n):
    unitv = [[F(1) if i == j else F(0) for i in range(n)] for j in range(n)]
    return [(H, [F(0)] * n) for H in sym_basis()] + [(zero(), u) for u in unitv]


def zeta(par):
    f0, c, z, mu, _ = par
    n = len(c)
    return [[z[i][j] + 6 * c[i] * c[j] / f0 for j in range(n)] for i in range(n)]


def kmat(par, q):
    zz = zeta(par)
    n = len(zz)
    return [[q * zz[i][j] - par[3][i][j] for j in range(n)] for i in range(n)]


def solve(T, p, par):
    """the solution with j = 0, through the change of frame h = h' + (2/f0)(c.chi) id."""
    f0, c = par[0], par[1]
    chi = mv(inv(kmat(par, Q(p))), [ci * trace(T) / f0 for ci in c])
    hprime = mscal(1 / f0, field_of(T, p))
    return madd(hprime, idmat(), 2 * vv(c, chi) / f0), chi, hprime


def regular_form(par, q):
    """q c K(q)^(-1) c written through blocks on the kernel of mu and its complement; defined at q = 0 too."""
    f0, c, z, mu, d0 = par
    n = len(c)
    zz = zeta(par)
    if d0 == 0:
        return q * vv(c, mv(inv(kmat(par, q)), c))
    a, b = list(range(d0)), list(range(d0, n))
    if not b:
        return vv(c, mv(inv(zz), c))
    c0, c1 = [c[i] for i in a], [c[i] for i in b]
    Dm = [[q * zz[i][j] - mu[i][j] for j in b] for i in b]
    Di = inv(Dm)
    z01, z10, z00 = sub_(zz, a, b), sub_(zz, b, a), sub_(zz, a, a)
    X = mm(mm(z01, Di), z10)
    W = inv([[z00[i][j] - q * X[i][j] for j in range(d0)] for i in range(d0)])
    Dc1 = mv(Di, c1)
    u = mv(z01, Dc1)
    return (vv(c0, mv(W, c0)) - 2 * q * vv(c0, mv(W, u)) + q * vv(c1, Dc1) + q * q * vv(u, mv(W, u)))


def rho(par):
    """the coefficient of tr T1 tr T2 in the residue at null momentum, times f0: c0 zeta00^(-1) c0 / f0."""
    return regular_form(par, F(0)) / par[0] if par[4] else F(0)


# ---- (vi): two doublets, the group U(2) on (alpha, beta) by (X, conjugate of X), as real 8 x 8 matrices -----

def real_form(A, B, conj=False):
    """the real 4 x 4 matrix of the 2 x 2 matrix A + (unit) B acting on (x, y) -> x + (unit) y."""
    s = -1 if conj else 1
    out = [[F(0)] * 4 for _ in range(4)]
    for i in range(2):
        for j in range(2):
            out[i][j] = F(A[i][j])
            out[i][j + 2] = -s * F(B[i][j])
            out[i + 2][j] = s * F(B[i][j])
            out[i + 2][j + 2] = F(A[i][j])
    return out


def block(A, B):
    out = [[F(0)] * 8 for _ in range(8)]
    for i in range(4):
        for j in range(4):
            out[i][j] = A[i][j]
            out[i + 4][j + 4] = B[i][j]
    return out


def generators():
    """the four generators T1, T2, T3, Y of the stored slot mixing group on alpha, conjugated on beta."""
    Z2 = [[0, 0], [0, 0]]
    half = F(1, 2)
    spec = [(Z2, [[0, half], [half, 0]]),                      # (unit/2)(E45 + E54)
            ([[0, half], [-half, 0]], Z2),                     # (1/2)(E45 - E54)
            (Z2, [[half, 0], [0, -half]]),                     # (unit/2)(E44 - E55)
            (Z2, [[half, 0], [0, half]])]                      # (unit/2)(E44 + E55)
    return [block(real_form(A, B), real_form(A, B, conj=True)) for A, B in spec]


def invariants():
    """symmetric matrices of |alpha|^2, |beta|^2, Re(alpha^T beta), Im(alpha^T beta); coordinates
    (Re alpha_1, Re alpha_2, Im alpha_1, Im alpha_2, Re beta_1, Re beta_2, Im beta_1, Im beta_2)."""
    I1 = [[F(1) if i == j and i < 4 else F(0) for j in range(8)] for i in range(8)]
    I2 = [[F(1) if i == j and i >= 4 else F(0) for j in range(8)] for i in range(8)]
    I3 = [[F(0)] * 8 for _ in range(8)]
    I4m = [[F(0)] * 8 for _ in range(8)]
    for a in range(2):
        # Re: x_a u_a - y_a w_a ; Im: x_a w_a + y_a u_a, with alpha = x + unit y, beta = u + unit w
        for (i, j, s, M) in ((a, 4 + a, 1, I3), (2 + a, 6 + a, -1, I3), (a, 6 + a, 1, I4m), (2 + a, 4 + a, 1, I4m)):
            M[i][j] += F(s, 2)
            M[j][i] += F(s, 2)
    return [I1, I2, I3, I4m]


# ------------------------------------------------------------------------------------------------------------

def check_two_rotation_gauge_fields_differ_by_a_covariant_field():
    ok = True
    k, v, w = vec((1, 0, 0, 1)), vec((0, 2, -1, 0)), vec((1, 3, 1, 2))
    kv = mul(k, v, S)
    ok = ok and dot(k, k) == 0 and dot(k, v) == 0 and clean(mul(kv, kv, S)) == {}
    M0 = add(add(wedge(E[0], E[2]), scal(F(3), E[1])), scal(F(2), wedge(E[1], E[3])))
    M1 = add(wedge(E[2], E[3]), scal(F(-1), E[0]))
    u = vec((2, 1, 0, 1))
    Om = {0: add(scal(F(1, 2), wedge(E[0], E[1])), wedge(E[1], E[2])), 1: scal(F(3), wedge(E[0], E[3])),
          2: add(wedge(E[1], E[3]), scal(F(-2), wedge(E[0], E[2]))), 3: scal(F(1, 3), wedge(E[2], E[3]))}
    phi0 = F(2, 3)
    counted = 0
    for mu_ in range(D):
        a = REC[mu_]
        aw, au = dot(a, w), dot(a, u)

        def U(s):
            return add({(): F(1)}, scal(F(1, 2) * (phi0 + s * aw), kv))

        def Ut(s):
            return add({(): F(1)}, scal(F(-1, 2) * (phi0 + s * aw), kv))

        def Mf(s):
            return add(M0, scal(F(5) + s * au, M1))

        def Mp(s):
            return mul(mul(U(s), Mf(s), S), Ut(s), S)

        ok = ok and clean(sub(mul(U(F(1)), Ut(F(1)), S), {(): F(1)})) == {}
        # exact derivative at s = 0 of a polynomial of degree at most four
        dMp = scal(F(1, 12), sub(scal(F(8), sub(Mp(F(1)), Mp(F(-1)))), sub(Mp(F(2)), Mp(F(-2)))))
        dM = scal(au, M1)
        dU = scal(F(1, 2) * aw, kv)
        for coeff, want in ((F(-2), True), (F(-1), False), (F(2), False)):
            Omp = add(mul(mul(U(0), Om[mu_], S), Ut(0), S), scal(coeff, mul(dU, Ut(0), S)))
            lhs = add(dMp, cross(Omp, Mp(0)))
            rhs = mul(mul(U(0), add(dM, cross(Om[mu_], Mf(0))), S), Ut(0), S)
            same = clean(sub(lhs, rhs)) == {}
            if aw != 0:
                ok = ok and same == want
                counted += 1
            else:
                ok = ok and same
    ok = ok and counted == 12
    # a bivector that commutes with the four frame vectors is zero: the map B -> (B x e_mu) has rank 6
    bivs = [wedge(E[i], E[j]) for i in range(D) for j in range(i + 1, D)]
    rows = []
    for B in bivs:
        row = []
        for m in range(D):
            row += comps(g1(cross(B, E[m])))
        rows.append(row)
    ok = ok and len(bivs) == 6 and rank(rows) == 6
    GA.check("(i) with the rotor field U = 1 + (1/2) phi k v (k null, v orthogonal to k, phi linear) the derivative "
             "a.grad M + Omega(a) x M of a multivector field is covariant with the stored law "
             "Omega -> U Omega U~ - 2 (a.grad U) U~ and not with the coefficient -1 or +2 (12 cases); a "
             "bivector commuting with the four frame vectors is zero (rank 6), so two fields with that law "
             "differ by a covariant field", ok)
    return ok


def check_vectors_bivectors_connections_and_spinors_do_not_mix_within_two_derivatives():
    premise(FIRST_ORDER_ID)
    ok = True
    I4 = mul(mul(E[0], E[1], S), mul(E[2], E[3], S), S)
    pts = MOMENTA + [k for k, _ in NULLS[:2]]
    # a vector A: the symmetric covariant maps of degree at most two in p are (p.A) id and Delta_p[A]
    rows = []
    for p in pts:
        for A in VECS:
            c1 = mapvec(mscal(mdot(p, A), idmat()), p)
            c2 = mapvec(outer(p, A), p)
            ok = ok and c2 == [Q(p) * F(A[n]) + mdot(p, A) * F(p[n]) for n in range(D)]
            rows += [[c1[n], c2[n]] for n in range(D)]
    ok = ok and len(rows) == 96 and rank(rows) == 2
    # of degree three, (p.A) C_p is conserved; it vanishes on A with p.A = 0 and is not unchanged by A -> A + p
    p, A = MOMENTA[0], VECS[0]
    ok = ok and mapvec(mscal(mdot(p, A), cone(p)), p) == [0] * 4 and mdot(p, A) == 3 and Q(p) == 4
    # a bivector B (a field strength or a two-form): Delta_p[B.p] and the same for the dual I B
    bsamples = [add(wedge(E[0], E[1]), scal(F(2), wedge(E[2], E[3]))),
                add(wedge(E[0], E[2]), add(scal(F(-1), wedge(E[1], E[3])), scal(F(3), wedge(E[1], E[2])))),
                add(wedge(E[0], E[3]), wedge(E[1], E[2]))]
    rows = []
    for p in pts:
        for B in bsamples:
            cols = []
            for Bx in (B, g2(mul(I4, B, S))):
                x = comps(vdotB(vec(p), Bx))
                ok = ok and mdot(x, p) == 0
                img = mapvec(outer(p, x), p)
                ok = ok and img == [Q(p) * xi for xi in x]
                cols.append(img)
            rows += [[cols[0][n], cols[1][n]] for n in range(D)]
    ok = ok and len(rows) == 72 and rank(rows) == 2
    # a map K of vectors to bivectors (the difference of two rotation gauge fields): six structures of degree one
    kmaps = []
    for seed in (1, 2, 3):
        K = []
        for m in range(D):
            B = {}
            n = 0
            for i in range(D):
                for j in range(i + 1, D):
                    n += 1
                    B = add(B, scal(F(((seed * 7 + m * 5 + n * 3) % 11) - 5), wedge(E[i], E[j])))
            K.append(B)
        kmaps.append(K)
    rows = []
    for p in pts[:5]:
        pv = vec(p)
        for K in kmaps:
            cols = []
            for dual in (False, True):
                def Kof(a, K=K, dual=dual):
                    out = {}
                    for m in range(D):
                        out = add(out, scal(dot(a, E[m]), K[m]))
                    return g2(mul(I4, out, S)) if dual else out

                def kap(x, y, z):
                    return g0(mul(Kof(x), wedge(y, z), S))

                t = [sum(kap(E[c], REC[c], REC[n]) for c in range(D)) for n in range(D)]       # trace vector
                tlow = [ETA[n] * t[n] for n in range(D)]
                tv = {(n,): tlow[n] for n in range(D) if tlow[n]}
                tp = dot(tv, pv)
                S1 = [[kap(REC[m], REC[n], pv) + kap(REC[n], REC[m], pv) for n in range(D)] for m in range(D)]
                S1 = [[ETA[n] * S1[m][n] for n in range(D)] for m in range(D)]                  # as h(e^m) components
                S3 = mscal(tp, idmat())
                S4 = outer(p, comps(tv))
                for Smat in (S1, S3, S4):
                    cols.append(mapvec(Smat, p))
            rows += [[col[n] for col in cols] for n in range(D)]
    ok = ok and len(rows) == 60 and rank(rows) == 6
    # a spinor: the rotor -1 = (e1 e2)^2 fixes every vector and reverses every spinor
    R = mul(mul(E[1], E[2], S), mul(E[1], E[2], S), S)
    psi = add({(): F(2)}, add(wedge(E[0], E[1]), scal(F(3), I4)))
    ok = ok and clean(R) == {(): F(-1)} and all(clean(sub(mul(mul(R, E[m], S), GA.reverse(R), S), E[m])) == {}
                                                for m in range(D))
    ok = ok and clean(add(mul(R, psi, S), psi)) == {}
    GA.check("(ii) conservation at six momenta leaves no combination of (p.A) id and Delta_p[A] for a vector A "
             "(rank 2 on 96 rows), none of Delta_p[B.p] and Delta_p[(I B).p] for a bivector B (rank 2 on 72 rows), "
             "none of the six maps of degree one from a map K of vectors to bivectors (rank 6 on 60 rows); "
             "(p.A) C_p of degree three is conserved; the rotor -1 fixes the vectors and reverses a spinor", ok)
    return ok


def check_second_symmetric_map_mixes_through_a_plane_of_operators():
    premise(FIRST_ORDER_ID)
    ok = True
    qs = [symm(GENERIC), symm(GENERIC2), symm([[0, 1, 2, 0], [0, 0, 0, 3], [1, 0, 1, 0], [2, 0, 0, 0]])]
    pts = MOMENTA + [k for k, _ in NULLS[:2]]

    def structures(q, p):
        qp = mapvec(q, p)
        return [q, mscal(trace(q), idmat()), mscal(Q(p), q), mscal(Q(p) * trace(q), idmat()),
                mscal(trace(q), dyad(p)), mscal(mdot(p, qp), idmat()), outer(p, qp)]

    rows = []
    for p in pts:
        for q in qs:
            st = structures(q, p)
            imgs = [mapvec(X, p) for X in st]
            rows += [[img[n] for img in imgs] for n in range(D)]
            # the two solutions: Q q + (p.q(p)) id - Delta_p[q(p)] and tr q C_p, and the Einstein map in their span
            sol1 = madd(madd(st[2], st[5]), st[6], -1)
            sol2 = madd(st[3], st[4], -1)
            ok = ok and mapvec(sol1, p) == [0] * 4 and mapvec(sol2, p) == [0] * 4
            ok = ok and sol2 == mscal(trace(q), cone(p))
            ok = ok and einstein(q, p) == mscal(F(1, 2), madd(sol1, sol2, -1))
    ok = ok and len(rows) == 72 and rank(rows) == 5
    GA.check("(iii) among the seven symmetric covariant maps of degree at most two from a second symmetric map q, "
             "conservation at six momenta leaves a plane (rank 5 of 7 on 72 rows), spanned by "
             "Q q + (p.q(p)) id - Delta_p[q(p)] and tr q C_p; G_p[q] is half the first minus half the second", ok)
    return ok


def check_several_scalars_system_change_of_frame_and_kernel_at_null_momentum():
    premise(FIRST_ORDER_ID)
    premise(FRAMES_ID)
    ok = True
    dims = []
    for par in SYSTEMS:
        f0, c, z, mu, d0 = par
        n = len(c)
        var = variables(n)
        ok = ok and rank(mu) == n - d0 and all(mu[i][j] == 0 for i in range(d0) for j in range(n))
        for p in MOMENTA + [k for k, _ in NULLS]:
            imgs = [system(H, x, p, par) for H, x in var]
            ok = ok and all(pairing(var[i], imgs[j]) == pairing(var[j], imgs[i])
                            for i in range(10 + n) for j in range(i))
            ok = ok and all(mapvec(X[0], p) == [0] * 4 for X in imgs)
            for j in range(D):
                X = system(outer(p, [1 if i == j else 0 for i in range(D)]), [F(0)] * n, p, par)
                ok = ok and flat(X[0]) == [0] * 16 and X[1] == [0] * n
            kernel = 10 + n - rank([flat(X[0]) + X[1] for X in imgs])
            if Q(p) == 0:
                ok = ok and kernel == 6 + d0
                dims.append(kernel)
                # the kernel direction of a massless scalar nu is ((2/f0)(c.nu) id, nu): its part in h is a
                # multiple of the identity, which is no displacement and no free direction unless c.nu = 0
                for a in range(d0):
                    nu = [F(1) if i == a else F(0) for i in range(n)]
                    X = system(mscal(2 * c[a] / f0, idmat()), nu, p, par)
                    ok = ok and flat(X[0]) == [0] * 16 and X[1] == [0] * n
                    Y = system(zero(), nu, p, par)
                    ok = ok and (flat(Y[0]) == [0] * 16) == (c[a] == 0)
            elif rank(kmat(par, Q(p))) == n:
                ok = ok and kernel == 4
        # the change of frame h = h' + (2/f0)(c.chi) id: the map equation holds no chi
        for p in MOMENTA:
            for H, x in var:
                X = system(madd(H, idmat(), 2 * vv(c, x) / f0), x, p, par)
                ok = ok and X[0] == mscal(f0, einstein(H, p))
                want = mv(kmat(par, Q(p)), x)
                ok = ok and X[1] == [want[i] + c[i] * scalar_curv(H, p) for i in range(n)]
    ok = ok and dims == [7] * 6 + [8] * 6 + [6] * 3
    ok = ok and scalar_curv(idmat(), MOMENTA[0]) == 12 and einstein(idmat(), MOMENTA[0]) == mscal(-1, cone(MOMENTA[0]))
    GA.check("(iv) five systems of three scalars at seven momenta: symmetric for <h1, h2> + 2 chi1.chi2, vanishing "
             "on displacements, conserved; kernel of dimension 4 off the cone and off the shells and 6 + d0 at "
             "null momentum, d0 the number of scalar directions without a mass; the kernel direction of such a "
             "scalar nu is ((2/f0)(c.nu) id, nu); with h = h' + (2/f0)(c.chi) id the map equation is "
             "f0 G_p[h'] = T and the scalars obey (Q(p) zeta - mu) chi = j + (c/f0) tr T, zeta = z + 6 c c/f0", ok)
    return ok


def check_exchange_and_its_residue_at_null_momentum():
    premise(FIRST_ORDER_ID)
    premise(FRAMES_ID)
    premise(MODELS_ID)
    ok = True
    for par in SYSTEMS:
        f0, c, z, mu, d0 = par
        n = len(c)
        for p in MOMENTA:
            q = Q(p)
            if rank(kmat(par, q)) < n:
                continue
            T = conserved_part([[F(x) for x in row] for row in GENERIC], p)
            T1 = conserved_part([[F(x) for x in row] for row in GENERIC2], p)
            h, chi, hprime = solve(T, p, par)
            X = system(h, chi, p, par)
            ok = ok and X[0] == T and X[1] == [0] * n
            beta = vv(c, mv(inv(kmat(par, q)), c)) * q / f0
            ok = ok and F(1, 2) * pair(T1, h) == (bilinear(T1, T) + beta * trace(T1) * trace(T)) / (f0 * q)
            ok = ok and q * vv(c, mv(inv(kmat(par, q)), c)) == regular_form(par, q)
        for q in (F(1, 7), F(-2, 5), F(3)):
            if rank(kmat(par, q)) == n:
                ok = ok and q * vv(c, mv(inv(kmat(par, q)), c)) == regular_form(par, q)
    rhos = [rho(par) for par in SYSTEMS]
    ok = ok and rhos == [F(1, 24), F(0), F(46, 381), F(0), F(0)]
    # one scalar without a mass: rho = c^2/(f0 zeta), the stored value of the two-frame result at m = 0
    one = (F(2, 3), [F(1, 3)], [[F(1)]], [[F(0)]], 1)
    ok = ok and rho(one) == F(1, 3) ** 2 / (F(2, 3) * (1 + 6 * F(1, 9) / F(2, 3))) == F(1, 12)
    # the residue form B + rho tr tr on the conserved sources at a null momentum: rank 2 exactly at rho = 0
    ranks = []
    for k, (m1, m2) in NULLS:
        basis = [dyad(k), outer(k, m1), outer(k, m2), dyad(m1), dyad(m2), outer(m1, m2)]
        ok = ok and all(mapvec(T, k) == [0] * 4 for T in basis)
        delta = madd(dyad(m1), dyad(m2))
        ok = ok and bilinear(delta, delta) == 0 and trace(delta) == -2 and pair(delta, delta) == 2
        for r in (F(0), F(1, 24), F(46, 381), F(-1, 5)):
            gram = [[bilinear(A, B) + r * trace(A) * trace(B) for B in basis] for A in basis]
            ranks.append(rank(gram))
            ok = ok and bilinear(delta, delta) + r * trace(delta) ** 2 == 4 * r
    ok = ok and ranks == [2, 3, 3, 3] * 3
    GA.check("(v) the solution with j = 0 and the exchange (B(T1, T) + beta_p tr T1 tr T)/(f0 Q(p)), "
             "beta_p = Q(p) c K^(-1) c/f0, K = Q(p) zeta - mu; Q c K^(-1) c is regular at Q = 0 with value "
             "c0 zeta00^(-1) c0 on the kernel of mu, so rho = 1/24, 0, 46/381, 0, 0 for the five systems and "
             "c^2/(f0 zeta) = 1/12 for one scalar; on the six conserved sources at a null momentum "
             "B + rho tr tr has rank 2 at rho = 0 and rank 3 otherwise, the third direction of value 4 rho", ok)
    return ok


def check_symmetry_directions_do_not_mix_and_the_criterion_on_two_doublets():
    premise(RUNG_ID)
    premise(LINEAR_ID)
    ok = True
    gens = generators()
    invs = invariants()
    # the generators are antisymmetric, close as u(2), and leave the four quadratic invariants unchanged
    for t in gens:
        ok = ok and tr_(t) == [[-x for x in row] for row in t]
        for Sm in invs:
            St = mm(Sm, t)
            ok = ok and all(St[i][j] + St[j][i] == 0 for i in range(8) for j in range(8))

    def comm(a, b):
        ab, ba = mm(a, b), mm(b, a)
        return [[ab[i][j] - ba[i][j] for j in range(8)] for i in range(8)]

    ok = ok and comm(gens[0], gens[1]) == [[-x for x in row] for row in gens[2]]
    ok = ok and all(comm(gens[3], gens[j]) == [[F(0)] * 8 for _ in range(8)] for j in range(3))
    vacua = [[F(3), F(0), F(0), F(0), F(2), F(0), F(0), F(0)],          # a charge-preserving point
             [F(3), F(1), F(0), F(2), F(2), F(-1), F(1), F(0)],         # a generic point
             [F(0), F(0), F(0), F(0), F(-2), F(0), F(0), F(0)]]         # the stored family point, alpha = 0
    orbit_dims, results = [], []
    for v in vacua:
        grads = [[2 * x for x in mv(Sm, v)] for Sm in invs]
        tvs = [mv(t, v) for t in gens]
        orbit_dims.append(rank(tvs))
        ok = ok and all(vv(g, tv) == 0 for g in grads for tv in tvs)
        for weights in ((1, 2, 0, 0), (1, 2, 3, 5), (0, 0, 0, 0)):
            # V = (1/2) sum_i w_i (I_i(phi) - I_i(v))^2: stationary at v, mu = sum_i w_i grad I_i grad I_i^T
            mu = [[sum(F(w) * g[i] * g[j] for w, g in zip(weights, grads)) for j in range(8)] for i in range(8)]
            ok = ok and all(mv(mu, tv) == [0] * 8 for tv in tvs)
            for coup in ((1, 0, 0, 0), (1, 1, 0, 0), (0, 0, 1, 0), (2, 0, 0, 1)):
                # curvature coupling F = sum_i f_i I_i, mixing c = grad F(v) up to a constant
                c = [sum(F(f) * g[i] for f, g in zip(coup, grads)) for i in range(8)]
                in_range = rank(mu + [c]) == rank(mu)
                results.append((rank(mu), in_range))
                ok = ok and all(vv(c, tv) == 0 for tv in tvs)
    ok = ok and orbit_dims == [3, 4, 3] and len(results) == 36
    ok = ok and results == [(2, True), (2, True), (2, True), (2, False),
                            (3, True), (3, True), (3, True), (3, True),
                            (0, False), (0, False), (0, False), (0, False),
                            (2, True), (2, True), (2, False), (2, False),
                            (4, True), (4, True), (4, True), (4, True),
                            (0, False), (0, False), (0, False), (0, False),
                            (1, True), (1, True), (1, False), (1, False),
                            (3, True), (3, True), (3, True), (3, True),
                            (0, True), (0, False), (0, False), (0, False)]
    GA.check("(vi) on two doublets (eight real components) the four generators are antisymmetric, close, and "
             "leave |alpha|^2, |beta|^2 and the two parts of alpha^T beta unchanged; at the charge-preserving "
             "point alpha = (3, 0), beta = (2, 0), at a generic point and at the family point alpha = 0, "
             "beta = (-2, 0) the directions t v (orbit dimensions 3, 4, 3) lie in the kernel of mu and are "
             "orthogonal to the gradient of every invariant; the mixing c lies in the range of mu when the "
             "coupling uses only invariants the potential holds, and, when it uses one the potential omits, only where that gradient lies in the span "
             "of the others (at the family point with a potential in |alpha|^2, |beta|^2: for neither part of "
             "alpha^T beta)", ok)
    return ok
