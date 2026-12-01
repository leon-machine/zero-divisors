"""The bound on derivatives as a low-energy statement: first-order family and its logarithms. Exact checks.

Cl(1,3), signature (+,-,-,-). A symmetric map is held as a matrix H with h(a) = sum H[m][n] (a.e_m) e_n, the
convention of the stored first-order results; the stored first-order curvature at momentum p is
R_p[h](B) = -1/2 p ^ h(B.p), with Ricci map, scalar R_p[h] = Q(p) tr h - p.h(p) and Einstein map G_p.
S_p[h] = R_p[h] (Q(p) id - P_p) is the fourth-order map of the stored model C. Units 8 pi G = 1 in the
exchanges.

(i)    the operators polynomial in p, covariant, vanishing on displacements and with conserved values:
       one at degree two, two at degrees four and six, spanned by Q^j G_p and Q^j S_p; the maps on the
       symmetric maps of the space orthogonal to p that commute with the rotors fixing p form a space of
       dimension two;
(ii)   the exchange of the member a G_p + b S_p between conserved sources, and its pole at Q(p) = 0;
(iii)  the signs of the massive modes;
(iv)   the two curvature squares at first order;
(v)    the logarithmic weights of the stored content from the stored coefficient a_4, and the coefficient of
       the long-range correction to the coupling of two bodies at rest;
(vi)   how the four stored models scale with the momentum;
(vii)  the sign of model C's coefficient against the free coefficient b of the stored trace-anomaly result.

The helpers for vectors, maps and the first-order curvature follow the check of the stored result on the
source of the gravitational field; a4_triple and weyl_euler follow the check of the stored trace-anomaly
result.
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
R1_ID = "synthesis.null-plane-data-of-the-first-order-gravitational-field-are-the-shear-of-the-generators"
MODELS_ID = "synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models"
HEAT_ID = "synthesis.imported-heat-kernel-coefficients-and-background-field-gauge"
SAKH_ID = "synthesis.imported-sakharov-induced-gravity-coefficients"
ANOM_ID = "synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall"
KREIN_ID = ("synthesis.krein-quartet-drops-from-the-induced-einstein-hilbert-coefficient-only-under-a-"
            "regulator-that-treats-it-alike")

MOMENTA = [(3, 1, 0, 2), (0, 1, 2, 2), (1, 2, 0, 1), (2, 1, 1, -1), (5, 3, 0, 4), (1, 0, 0, 0), (1, 1, 1, 1)]
NONNULL = [(3, 1, 0, 2), (0, 1, 2, 2), (2, 1, 1, -1), (1, 2, 0, 1)]
GENERIC = [[2, 1, 0, 3], [1, 4, -1, 0], [0, -1, 5, 2], [3, 0, 2, 1]]
GENERIC2 = [[1, 0, 2, 0], [0, 2, 0, 1], [2, 0, 3, 0], [0, 1, 0, 5]]
MEMBERS = [(F(0), F(1, 13)), (F(1, 7), F(0)), (F(1, 7), F(1, 21)), (F(-2, 5), F(3, 11))]   # (nu, b)
STATIC = [(0, 1, 0, 0), (0, 1, 2, 2), (0, 3, 0, 4)]                                        # Q = -1, -9, -25
ONE_ROOT = [F(4), F(-4), F(1, 3)]
ROOT_SETS = [[F(2), F(5)], [F(-2), F(5)], [F(1), F(3), F(7)], [F(-1), F(3), F(-7), F(11)]]
POSITIVE_ROOT_SETS = [[F(2)], [F(2), F(5)], [F(1), F(3), F(7)]]
NULLS = [((1, 0, 0, 1), ((0, 1, 0, 0), (0, 0, 1, 0))),
         ((5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))),
         ((13, 5, 12, 0), ((0, 0, 0, 1), (0, F(12, 13), F(-5, 13), 0)))]


# ---------------------------------------------------------------------------------------------------------
# vectors and symmetric maps
# ---------------------------------------------------------------------------------------------------------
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


def wedge(a, b):
    return scal(F(1, 2), sub(mul(a, b, S), mul(b, a, S)))


def vdotB(a, B):
    return g1(scal(F(1, 2), sub(mul(a, B, S), mul(B, a, S))))


def bsc(X, Y):
    return mul(X, Y, S).get((), F(0))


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
    H = [[F(0)] * D for _ in range(D)]
    for m in range(D):
        img = fn(REC[m])
        for n in range(D):
            H[m][n] = img.get((n,), F(0))
    return H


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


def symm(M):
    return [[F(M[m][n]) + F(M[n][m]) for n in range(D)] for m in range(D)]


def sym_basis():
    out = []
    for m in range(D):
        for n in range(m, D):
            H = zero()
            H[m][n] = F(1)
            H[n][m] = F(1)
            out.append(H)
    return out


def unit(j):
    return [1 if i == j else 0 for i in range(D)]


# ---------------------------------------------------------------------------------------------------------
# the stored first-order curvature, its Einstein map and the fourth-order map
# ---------------------------------------------------------------------------------------------------------
def riem(H, k, B):
    kv = vec(k)
    return scal(F(-1, 2), wedge(kv, apply(H, GA.neg(vdotB(kv, B)))))


def ricci_mat(H, k):
    R = zero()
    for m in range(D):
        img = {}
        for b in range(D):
            img = add(img, vdotB(REC[b], riem(H, k, wedge(E[b], REC[m]))))
        for n in range(D):
            R[m][n] = dot(img, REC[n])
    return R


def einstein(H, p):
    """the closed form of the stored first-order Einstein map at a momentum."""
    hp = mapvec(H, p)
    tau = trace(H)
    out = madd(mscal(Q(p), H), dyad(p), tau)
    out = madd(out, outer(p, hp), -1)
    out = mscal(F(1, 2), out)
    return madd(out, idmat(), -F(1, 2) * (Q(p) * tau - mdot(p, hp)))


def scalar_curv(H, p):
    return Q(p) * trace(H) - mdot(p, mapvec(H, p))


def smap(H, p):
    """S_p[h] = R_p[h] (Q(p) id - P_p)."""
    return mscal(scalar_curv(H, p), madd(mscal(Q(p), idmat()), dyad(p), -1))


def proj(p):
    """Pi_p = id - P_p/Q(p)."""
    return madd(idmat(), dyad(p), -1 / Q(p))


def conserved_part(T, p):
    P = proj(p)
    return mat_of(lambda a: apply(P, apply(T, apply(P, a))))


def member(H, p, a, b):
    return madd(mscal(a, einstein(H, p)), smap(H, p), b)


def field_of_member(Ssrc, p, a, b):
    """the field of a conserved source under a G_p + b S_p, in units 8 pi G = 1:
    h = 2 (S - tr S Pi/3)/(a Q) - (tr S/3) Pi/(Q (a - 3 b Q))."""
    q = Q(p)
    trS = trace(Ssrc)
    tf = madd(Ssrc, proj(p), -trS / 3)
    return madd(mscal(2 / (a * q), tf), proj(p), -trS / (3 * q * (a - 3 * b * q)))


def bilinear(T1, T2):
    return pair(T1, T2) - F(1, 2) * trace(T1) * trace(T2)


def structures(H, p, n):
    """the covariant maps linear in h and homogeneous of degree 2n in p."""
    q = Q(p)
    hp = mapvec(H, p)
    tau = trace(H)
    php = mdot(p, hp)
    out = [mscal(q ** n, H), mscal(q ** (n - 1), outer(p, hp)), mscal(q ** n * tau, idmat()),
           mscal(q ** (n - 1) * tau, dyad(p)), mscal(q ** (n - 1) * php, idmat())]
    if n >= 2:
        out.append(mscal(q ** (n - 2) * php, dyad(p)))
    return out


def conserved_invariant_count(n):
    """(number of structures, dimension of those vanishing on displacements with conserved values)."""
    rows = []
    for p in MOMENTA:
        for j in range(D):
            st = structures(outer(p, unit(j)), p, n)
            for m in range(D):
                for k in range(D):
                    rows.append([s[m][k] for s in st])
        for Hb in sym_basis():
            vals = [mapvec(s, p) for s in structures(Hb, p, n)]
            for m in range(D):
                rows.append([v[m] for v in vals])
    ncol = len(rows[0])
    return ncol, ncol - rank(rows)


def commutant_dimension(axis):
    """for p = e_axis: the dimension of the linear maps of {symmetric T, T(p) = 0} that commute with
    h -> (a -> B x h(a) - h(B x a)) for the three bivectors B of the space orthogonal to p."""
    idx = [i for i in range(D) if i != axis]
    slots = [(m, n) for a, m in enumerate(idx) for n in idx[a:]]
    basis = []
    for (m, n) in slots:
        H = zero()
        H[m][n] = F(1)
        H[n][m] = F(1)
        basis.append(H)
    nb = len(basis)
    gens = [wedge(E[idx[a]], E[idx[b]]) for a in range(len(idx)) for b in range(a + 1, len(idx))]
    rows = []
    for B in gens:
        img = [mat_of(lambda a, Hb=Hb: sub(vdotB_rev(B, apply(Hb, a)), apply(Hb, vdotB_rev(B, a)))) for Hb in basis]
        A = [[img[i][m][n] for i in range(nb)] for (m, n) in slots]        # A[r][i]: coordinate r of B.basis_i
        for r in range(nb):
            for c in range(nb):
                row = [F(0)] * (nb * nb)
                for k in range(nb):
                    row[r * nb + k] += A[k][c]
                    row[k * nb + c] -= A[r][k]
                rows.append(row)
    return nb, len(gens), nb * nb - rank(rows)


def vdotB_rev(B, a):
    """B x a = (B a - a B)/2, the action of a bivector on a vector."""
    return g1(scal(F(1, 2), sub(mul(B, a, S), mul(a, B, S))))


def quad_forms(Ha, Hb, p):
    """the bilinear forms K = 4 Tr(R_a R_b), Ric_a . Ric_b and R_a R_b of the first-order curvature."""
    K = F(0)
    for m in range(D):
        for n in range(m + 1, D):
            B = wedge(E[m], E[n])
            K += bsc(wedge(REC[n], REC[m]), riem(Ha, p, riem(Hb, p, B)))
    Ra, Rb = ricci_mat(Ha, p), ricci_mat(Hb, p)
    return 4 * K, pair(Ra, Rb), trace(Ra) * trace(Rb)


def gradient(form, H, p):
    """the symmetric map g with <d, g> = 2 form(H, d) for every symmetric d."""
    g = zero()
    for m in range(D):
        for n in range(D):
            d = zero()
            d[m][n] += F(1, 2)
            d[n][m] += F(1, 2)
            g[m][n] = 2 * form(H, d, p) * ETA[m] * ETA[n]
    return g


def a4_triple(dim, eR=F(0), eRic=F(0), om=F(0)):
    """360 times the local a_4 density of the stored Fact, as coefficients of (Riem^2, Ric^2, R^2)."""
    return (2 * dim + 30 * om,
            -2 * dim + 180 * eRic ** 2,
            5 * dim + 60 * (eR * dim + eRic) + 180 * eR ** 2 * dim)


def weyl_euler(t):
    """(Riem^2, Ric^2, R^2) -> (c, a, r) with t = c W^2 - a E + r R^2."""
    riem_, ric, r2 = t
    a = (ric + 2 * riem_) / 2
    c = riem_ + a
    return (c, a, r2 - c / 3 + a)


def tt_maps(m1, m2):
    return madd(dyad(m1), dyad(m2), -1), outer(m1, m2)


def theta_two_waves(k1, e1, k2, e2):
    """the part of the stored model D's self-source bilinear in two waves, at p = k1 + k2."""
    p = [k1[i] + k2[i] for i in range(D)]
    pv = vec(p)

    def P(B):
        return add(riem(e1, k1, riem(e2, k2, B)), riem(e2, k2, riem(e1, k1, B)))
    return [[bsc(wedge(pv, REC[m]), P(wedge(pv, REC[n]))) for n in range(D)] for m in range(D)]


# ---------------------------------------------------------------------------------------------------------
# the checks
# ---------------------------------------------------------------------------------------------------------
def check_local_conserved_first_order_operators_are_spanned_by_two_families():
    premise(FIRST_ORDER_ID)
    premise(R1_ID)
    ok = True
    # the closed forms against the stored curvature
    H0 = symm(GENERIC)
    for p in NONNULL[:2]:
        R = ricci_mat(H0, p)
        G = madd(R, idmat(), -F(1, 2) * trace(R))
        ok = ok and G == einstein(H0, p) and trace(R) == scalar_curv(H0, p)
    # counts at degrees two, four and six
    ok = ok and conserved_invariant_count(1) == (5, 1)
    ok = ok and conserved_invariant_count(2) == (6, 2)
    ok = ok and conserved_invariant_count(3) == (6, 2)
    # the members: Q^j G_p and Q^j S_p vanish on displacements, have conserved values, and are independent
    for p in MOMENTA:
        for j in range(D):
            dsp = outer(p, unit(j))
            ok = ok and flat(einstein(dsp, p)) == [0] * 16 and flat(smap(dsp, p)) == [0] * 16
        for Hb in (H0, symm(GENERIC2)):
            ok = ok and mapvec(einstein(Hb, p), p) == [0] * 4 and mapvec(smap(Hb, p), p) == [0] * 4
            ok = ok and trace(einstein(Hb, p)) == -scalar_curv(Hb, p)
            ok = ok and trace(smap(Hb, p)) == 3 * Q(p) * scalar_curv(Hb, p)
    for p in NONNULL:
        ok = ok and rank([flat(einstein(Hb, p)) for Hb in sym_basis()]) == 6
        ok = ok and rank([flat(smap(Hb, p)) for Hb in sym_basis()]) == 1
        # independent as operators: the stacked 20 x 10 array [Q G; S] has two independent rows of operators
        ok = ok and rank([[x for Hb in sym_basis() for x in flat(mscal(Q(p), einstein(Hb, p)))],
                          [x for Hb in sym_basis() for x in flat(smap(Hb, p))]]) == 2
        # on the two parts: G = Q/2 on the transverse trace-free maps, G[Pi] = -Q Pi, S[Pi] = 3 Q^2 Pi
        Pi = proj(p)
        T = conserved_part(H0, p)
        tf = madd(T, Pi, -trace(T) / 3)
        ok = ok and trace(tf) == 0 and einstein(tf, p) == mscal(Q(p) / 2, tf) and flat(smap(tf, p)) == [0] * 16
        ok = ok and einstein(Pi, p) == mscal(-Q(p), Pi) and smap(Pi, p) == mscal(3 * Q(p) ** 2, Pi)
    # at a null momentum the two are independent operators (used to exclude poles of the coefficients)
    for k, _ in NULLS:
        ok = ok and Q(k) == 0 and einstein(idmat(), k) == dyad(k) and flat(smap(idmat(), k)) == [0] * 16
        ok = ok and smap(dyad([1, 0, 0, 0]), k) == mscal(k[0] ** 2, dyad(k))
    # the commutant of the rotors fixing p, at a timelike and at a spacelike momentum
    ok = ok and commutant_dimension(0) == (6, 3, 2) and commutant_dimension(3) == (6, 3, 2)
    GA.check("(i) covariant polynomial first-order operators vanishing on displacements with conserved values: "
             "1 of 5 at degree two, 2 of 6 at degrees four and six, spanned by Q^j G_p and Q^j S_p; the "
             "commutant of the rotors fixing p on the six conserved symmetric maps has dimension 2", ok)
    return ok


def check_exchange_of_every_member_has_einsteins_pole():
    premise(R1_ID)
    premise(MODELS_ID)
    ok = True
    Ha, Hb = symm(GENERIC), symm(GENERIC2)
    for p in NONNULL:
        q = Q(p)
        Ta, Tb = conserved_part(Ha, p), conserved_part(Hb, p)
        tf = pair(Ta, Tb) - F(1, 3) * trace(Ta) * trace(Tb)
        sc = trace(Ta) * trace(Tb)
        ok = ok and bilinear(Ta, Tb) == tf - F(1, 6) * sc
        for (nu, b) in MEMBERS:
            a = 1 + nu * q
            h = field_of_member(Tb, p, a, b)
            ok = ok and member(h, p, a, b) == Tb
            ex = F(1, 2) * pair(Ta, h)
            ok = ok and ex == (tf / a - F(1, 6) * sc / (a - 3 * b * q)) / q
            # the difference from the stored exchange has no pole at Q = 0
            kap = 3 * b - nu
            ok = ok and ex - bilinear(Ta, Tb) / q == -nu * tf / a - F(1, 6) * sc * kap / (1 - kap * q)
    # the stored model C (a = 1, b = 1/12): the stored static factors, and the bound on the departure
    mu = F(1, 12)
    T0 = dyad([1, 0, 0, 0])
    want = [F(16, 15), F(16, 13), F(112, 87)]
    for p, w in zip(STATIC, want):
        q = Q(p)
        h = field_of_member(T0, p, F(1), mu)
        fac = F(1, 2) * pair(T0, h) / (bilinear(T0, T0) / q)
        x = 3 * mu * q
        ok = ok and fac == w and fac - 1 == -x / (3 * (1 - x))
    for x in (F(1, 10), F(-1, 10), F(1, 100), F(-1, 100)):
        eps = abs(x)
        ok = ok and abs(-x / (3 * (1 - x))) <= eps / (3 * (1 - eps))
    ok = ok and F(1, 10) / (3 * (1 - F(1, 10))) == F(1, 27)
    GA.check("(ii) exchange of a G_p + b S_p between conserved sources: (tf/a - tr tr/(6 (a - 3 b Q)))/Q in "
             "units 8 pi G = 1; its difference from the stored exchange has no pole at Q = 0; model C at "
             "mu = 1/12 gives the stored factors 16/15, 16/13, 112/87", ok)
    return ok


def check_signs_of_the_massive_modes():
    premise(MODELS_ID)
    ok = True

    def residues(roots):
        """residues of 1/(Q c(Q)), c(Q) = prod (1 - Q/r), at Q = 0 and at each root."""
        out = [F(1)]
        for r in roots:
            dc = -F(1) / r
            for s in roots:
                if s != r:
                    dc *= 1 - F(r) / s
            out.append(1 / (r * dc))
        return out
    # one root: the residue at the massive pole is minus the residue at Q = 0
    for r in ONE_ROOT:
        ok = ok and residues([r]) == [1, -1]
    # the sum of all residues vanishes; with two real roots of one sign the massive residues are -r2/(r2-r1), r1/(r2-r1)
    for roots in ROOT_SETS:
        res = residues(roots)
        ok = ok and sum(res) == 0 and sum(res[1:]) == -1
    ok = ok and residues([F(2), F(5)]) == [1, F(-5, 3), F(2, 3)]
    # helicity two: the exchange carries + tf/(Q a): a massive residue of the sign opposite to the massless
    # one appears whenever a has a real root
    for roots in POSITIVE_ROOT_SETS:
        ok = ok and min(residues(roots)[1:]) < 0
    # helicity zero: the exchange carries - tr tr/(6 Q c): one root gives the massive residue + 1/6,
    # two real roots give one massive mode of each sign
    ok = ok and [-F(1, 6) * x for x in residues([F(4)])] == [F(-1, 6), F(1, 6)]
    two = [-F(1, 6) * x for x in residues([F(2), F(5)])]
    ok = ok and two == [F(-1, 6), F(5, 18), F(-1, 9)]
    # two roots of opposite signs: both massive residues of the sign of the single mode
    ok = ok and [-F(1, 6) * x for x in residues([F(-2), F(5)])] == [F(-1, 6), F(5, 42), F(1, 21)]
    # the stored model C: mass squared 1/(3 mu) = 4 at mu = 1/12; the map vanishes on id there
    mu = F(1, 12)
    for p in [(2, 0, 0, 0), (3, 1, 0, 2)]:
        ok = ok and Q(p) == 1 / (3 * mu) and flat(member(idmat(), p, F(1), mu)) == [0] * 16
    GA.check("(iii) residues of 1/(Q c(Q)): [1, -1] for one root, sum zero in general; the massive partner of "
             "helicity two has the sign opposite to the massless pole, the single massive mode of helicity "
             "zero the same sign", ok)
    return ok


def check_two_curvature_squares_at_first_order():
    premise(FIRST_ORDER_ID)
    premise(MODELS_ID)
    ok = True

    def weyl_sq(A, B, p):
        K, r2, s2 = quad_forms(A, B, p)
        return K - 2 * r2 + s2 / 3

    def scalar_sq(A, B, p):
        return quad_forms(A, B, p)[2]

    for p in NONNULL[:2]:
        for H in (symm(GENERIC), symm(GENERIC2)):
            K, r2, s2 = quad_forms(H, H, p)
            ok = ok and K != 0 and K - 4 * r2 + s2 == 0             # the Euler combination
            gW, gR = gradient(weyl_sq, H, p), gradient(scalar_sq, H, p)
            G, Sm = einstein(H, p), smap(H, p)
            ok = ok and gR == mscal(2, Sm)
            ok = ok and gW == madd(mscal(2 * Q(p), G), Sm, F(2, 3)) and trace(gW) == 0
            # stationarity of <h, G h>/4 + cW W^2 + cR R^2 - <h, T>/2 (units 8 pi G = 1):
            # (1 + 4 cW Q) G + 4 (cR + cW/3) S = T
            cW, cR = F(1, 5), F(-2, 7)
            lhs = madd(madd(mscal(F(1, 2), G), gW, cW), gR, cR)
            ok = ok and mscal(2, lhs) == member(H, p, 1 + 4 * cW * Q(p), 4 * (cR + cW / 3))
            # the scalar part does not see the Weyl square
            ok = ok and (1 + 4 * cW * Q(p)) - 3 * 4 * (cR + cW / 3) * Q(p) == 1 - 12 * cR * Q(p)
    GA.check("(iv) at first order the Euler combination K - 4 Ric.Ric + R^2 vanishes identically, the gradient "
             "of R^2 is 2 S_p and that of the Weyl square is 2 Q G_p + (2/3) S_p, trace-free", ok)
    return ok


def check_logarithmic_weights_of_the_stored_content_and_the_long_range_coefficient():
    premise(HEAT_ID)
    premise(SAKH_ID)
    premise(ANOM_ID)
    premise(KREIN_ID)
    ok = True

    def tscale(s, t):
        return tuple(s * x for x in t)

    def tadd(*ts):
        return tuple(sum(x) for x in zip(*ts))
    dirac = tscale(-1, a4_triple(4, eR=F(-1, 4), om=F(-1, 2)))
    weyl_f = weyl_euler(tscale(F(1, 2), dirac))
    vect = weyl_euler(tadd(a4_triple(4, eRic=F(-1), om=F(-1)), tscale(-2, a4_triple(1))))
    ok = ok and weyl_f == (9, F(11, 2), 0) and vect == (36, 62, 0)
    n_weyl, n_vec, n_scal = 48, 12, 8
    totals = {}
    for xi in (F(0), F(1, 6), F(1, 4)):
        sc = weyl_euler(a4_triple(1, eR=-xi))
        ok = ok and sc == (3, 1, 5 * (1 - 6 * xi) ** 2)
        totals[xi] = tuple(n_weyl * weyl_f[i] + n_vec * vect[i] + n_scal * sc[i] for i in range(3))
    ok = ok and totals[F(1, 6)] == (888, 1016, 0) and totals[F(0)] == (888, 1016, 40)
    ok = ok and totals[F(1, 4)] == (888, 1016, 10)
    # slopes of the two coefficients per unit of ln(cut-off^2), times pi^2: w/(2 * 360 * 16)
    sW = F(totals[F(0)][0], 2 * 360 * 16)
    ok = ok and sW == F(37, 480)
    ok = ok and F(40, 2 * 360 * 16) == F(1, 288)
    # contact term of the static exchange of two unit masses, units 8 pi G = 1: -(2/3) nu - kappa/6 with
    # nu = 4 cW, kappa = 12 cR, that is -2 ((4/3) cW + cR)
    cW, cR = F(3, 7), F(5, 11)
    ok = ok and -F(2, 3) * (4 * cW) - F(1, 6) * (12 * cR) == -2 * (F(4, 3) * cW + cR)
    # coefficient of G/(pi r^2) in the long-range correction: (1/180) ((4/3) wW + wR)
    for xi, want in ((F(1, 6), F(296, 45)), (F(0), F(34, 5)), (F(1, 4), F(199, 30))):
        wW, _, wR = totals[xi]
        ok = ok and F(1, 180) * (F(4, 3) * wW + wR) == want
    # per field: 1, 3, 12 over 45 for a conformal scalar, a Weyl field and a vector; 9/4 of the first for a
    # minimal scalar, that is 1/20
    ok = ok and [F(1, 180) * F(4, 3) * w for w in (3, 9, 36)] == [F(1, 45), F(3, 45), F(12, 45)]
    ok = ok and F(1, 180) * (F(4, 3) * 3 + 5) == F(1, 20)
    # with 1/G = B Lambda^2/(12 pi) (the stored induced form) and c_W = sW L/pi^2, the zero of
    # 1 + 32 pi G c_W Q lies at |Q|/Lambda^2 = B/(12 * 32 * sW L) = 5 B/(148 L); B = 8 gives 10/(37 L)
    ok = ok and 1 / (12 * 32 * sW) == F(5, 148) and 8 * F(5, 148) == F(10, 37)
    # the stored coefficient of the anomalous term: 2 alpha pi^2 = 2 * 1016/(360 * 16) = 127/360
    ok = ok and F(2 * totals[F(1, 6)][1], 360 * 16) == F(127, 360)
    GA.check("(v) logarithmic weights of the stored content from the stored a_4: Weyl square 888, Euler 1016, "
             "R^2 40 (1 - 6 xi)^2; slopes 37/(480 pi^2) and (1 - 6 xi)^2/(288 pi^2); long-range coefficient "
             "296/45 + (2/9)(1 - 6 xi)^2 in units G/(pi r^2)", ok)
    return ok


def check_scaling_of_the_four_stored_models_with_the_momentum():
    premise(MODELS_ID)
    ok = True
    T0 = dyad([1, 0, 0, 0])
    beta = F(3, 5)
    mu = F(1, 12)
    for p in STATIC:
        vals_a, vals_c = [], []
        for s in (1, 2, 5):
            ps = [s * x for x in p]
            q = Q(ps)
            # model A: source T + beta Pi_p T, Pi_p T = tr T Pi/3, stored operator
            Sb = madd(T0, proj(ps), beta * trace(T0) / 3)
            hA = field_of_member(Sb, ps, F(1), F(0))
            vals_a.append(F(1, 2) * pair(T0, hA) / (bilinear(T0, T0) / q))
            hC = field_of_member(T0, ps, F(1), mu)
            vals_c.append(F(1, 2) * pair(T0, hC) / (bilinear(T0, T0) / q))
        ok = ok and vals_a == [1 - beta / 3] * 3                 # no scale: the stored factor at every s
        ok = ok and len(set(vals_c)) == 3                        # model C runs with the scale
        # model C is model A with beta = kappa Q/(1 - kappa Q), kappa = 3 mu: 0 at Q = 0 and -1 at large |Q|
        for s, v in zip((1, 2, 5), vals_c):
            x = 3 * mu * Q([s * c for c in p])
            ok = ok and v == 1 - (x / (1 - x)) / 3
    ok = ok and 1 - F(-1) / 3 == F(4, 3)
    # model D: its self-source is of degree six in the momenta, the second-order Einstein map of degree two
    (k1, (m1, m2)), (k2, (n1, n2)) = NULLS[0], NULLS[1]
    e1 = madd(tt_maps(m1, m2)[0], tt_maps(m1, m2)[1], 2)
    e2 = madd(tt_maps(n1, n2)[0], tt_maps(n1, n2)[1], -1)
    th = theta_two_waves(k1, e1, k2, e2)
    th2 = theta_two_waves([2 * x for x in k1], e1, [2 * x for x in k2], e2)
    ok = ok and any(x != 0 for x in flat(th)) and th2 == mscal(2 ** 6, th)
    p = [k1[i] + k2[i] for i in range(D)]
    ok = ok and einstein(e1, [2 * x for x in p]) == mscal(2 ** 2, einstein(e1, p))
    GA.check("(vi) model A's static factor 1 - beta/3 is the same at every scale of the momentum; model C's "
             "runs, equal to model A's with beta = 3 mu Q/(1 - 3 mu Q); model D's self-source scales with "
             "the sixth power", ok)
    return ok


def check_sign_of_the_model_c_coefficient_against_the_free_anomaly_coefficient():
    premise(MODELS_ID)
    premise(ANOM_ID)
    ok = True

    def deriv(c):
        return [c[k + 1] * (k + 1) for k in range(len(c) - 1)]
    # a wave profile: the cosine series through degree 12; the second derivative is minus the profile and
    # the fourth derivative is the profile, on the coefficients kept
    cosine, fact = [], 1
    for k in range(13):
        fact = fact * k if k else 1
        cosine.append(F((-1) ** (k // 2), fact) if k % 2 == 0 else F(0))
    d2 = deriv(deriv(cosine))
    d4 = deriv(deriv(d2))
    ok = ok and d2 == [-x for x in cosine[:11]] and d4 == cosine[:9]
    # so E + X (box id - grad grad) R, of symbols G_p times the second and S_p times the fourth derivative
    # on h f(p.x), is on a wave -(G_p - X S_p): model C with mu = -X.  Units 8 pi G = 1: X = b/3.
    H = symm(GENERIC)
    for b in (F(3, 4), F(-5, 2)):
        X = b / 3
        mu = -X
        for p in NONNULL[:3]:
            G, Sm = einstein(H, p), smap(H, p)
            wave = madd(mscal(-1, G), Sm, X)
            ok = ok and mscal(-1, wave) == member(H, p, F(1), mu)
            # the trace of the added map is b times box of the scalar: 3 X Q R_p = b Q R_p
            ok = ok and trace(mscal(X, Sm)) == -b * Q(p) * scalar_curv(H, p)
            ok = ok and trace(member(H, p, F(1), mu)) == -(1 + b * Q(p)) * scalar_curv(H, p)
        # the helicity-zero root 1/(3 mu) = -1/b: a mass exactly for b < 0
        ok = ok and 1 / (3 * mu) == -1 / b and ((1 / (3 * mu) > 0) == (b < 0))
    # a field depending on time alone (p = e_0, h spatial): the added map vanishes on e_0 and is
    # X R_p on each e_j: the stored rho_b = 0 and T_b(e_j) = (b/3) (second time derivative of R) e_j
    p = (1, 0, 0, 0)
    hs = madd(idmat(), dyad(p), -1)
    Sm = smap(hs, p)
    ok = ok and scalar_curv(hs, p) == 3 and mapvec(Sm, p) == [0] * 4
    ok = ok and mapvec(Sm, (0, 1, 0, 0)) == [0, 3, 0, 0] and mapvec(Sm, (0, 0, 0, 1)) == [0, 0, 0, 3]
    GA.check("mu against b: on a wave the fourth derivatives carry the sign opposite to the second, so the "
             "conserved first-order map of trace b box R, (b/3) S_p, makes the equation model C with "
             "mu = -b/3 in units 8 pi G = 1; its scalar root -1/b is a mass exactly for b < 0", ok)
    return ok


if __name__ == "__main__":
    import sys
    fns = [check_local_conserved_first_order_operators_are_spanned_by_two_families,
           check_exchange_of_every_member_has_einsteins_pole,
           check_signs_of_the_massive_modes,
           check_two_curvature_squares_at_first_order,
           check_logarithmic_weights_of_the_stored_content_and_the_long_range_coefficient,
           check_scaling_of_the_four_stored_models_with_the_momentum,
           check_sign_of_the_model_c_coefficient_against_the_free_anomaly_coefficient]
    sys.exit(0 if all([f() for f in fns]) else 1)
