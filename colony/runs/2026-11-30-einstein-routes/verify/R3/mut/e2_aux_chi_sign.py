"""The first-order gravitational field mixed with one scalar, in two frames. Exact checks.

Cl(1,3), signature (+,-,-,-). A symmetric map is a matrix H with h(a) = sum H[m][n] (a.e_m) e_n, the convention
of the stored first-order results; the stored first-order curvature at momentum p is R_p[h](B) = -1/2 p ^ h(B.p),
with scalar R_p[h] = Q(p) tr h - p.h(p) and Einstein map G_p[h]. Units 8 pi G = 1.

The system: fields (h, chi), chi a scalar; sources (T, j);
    f0 G_p[h] + 2 c (Q(p) id - P_p) chi = T,        z (Q(p) - m2) chi + c R_p[h] = j,
symmetric for the pairing <h1, h2> + 2 chi1 chi2.

(i)    the mixings of a scalar with h that vanish on displacements and have at most two derivatives form one line;
(ii)   the system is symmetric, vanishes on displacements, has conserved values, keeps the two free directions
       at null momentum, and gains one kernel direction on the shell of the scalar;
(iii)  the change of frame h = h' + (2c/f0) chi id removes the mixing; the solution and the exchange;
(iv)   without a mass the frame of h is the stored model A with beta = -6 c^2/(z f0 + 6 c^2);
(v)    with a mass, chi eliminated, it has the operator form of the stored model C with a coefficient that
       depends on Q(p) and a static strength 2 c^2/(z f0 + 6 c^2) below 1/3; model C itself is the case z = 0;
(vi)   at zero spatial momentum the form in the velocities has a cross term between tr h and chi, and its inverse
       a cross term between the two momenta;
(vii)  the scalar's own part at c = v/6, f0 = -v^2/6, z = 1, m2 = 0 is unchanged by a first-order change of scale.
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
WEYL_FLAT_ID = ("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-"
                "is-the-trace-free-channel")
MODELS_ID = "synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models"

NULLS = [((1, 0, 0, 1), ((0, 1, 0, 0), (0, 0, 1, 0))),
         ((5, 3, 0, 4), ((0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5)))),
         ((13, 5, 12, 0), ((0, 0, 0, 1), (0, F(12, 13), F(-5, 13), 0)))]
MOMENTA = [(3, 1, 0, 2), (0, 1, 2, 2), (1, 0, 0, 0), (2, 1, 1, 0)]          # Q = 4, -9, 1, 2
STATIC = [(0, 0, 0, 1), (0, 1, 2, 2), (0, 3, 4, 0)]                        # Q = -1, -9, -25
GENERIC = [[2, 1, 0, 3], [1, 4, -1, 0], [0, -1, 5, 2], [3, 0, 2, 1]]
GENERIC2 = [[1, 0, 2, 0], [0, 2, 0, 1], [2, 0, 3, 0], [0, 1, 0, 5]]
# (f0, c, z, m2): the first is the scalar of curvature coupling 1/6 and vacuum value 1/2 with m2 = 3
PARAMS = [(F(23, 24), F(1, 12), F(1), F(3)), (F(2, 3), F(1, 3), F(1), F(0)), (F(11, 9), F(-1, 3), F(1), F(34, 11)),
          (F(1), F(1, 2), F(2), F(7))]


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
    """Q(p) id - P_p."""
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


def system(H, chi, p, par):
    f0, c, z, m2 = par
    return (madd(mscal(f0, einstein(H, p)), cone(p), 2 * c * chi),
            z * (Q(p) - m2) * chi + c * scalar_curv(H, p))


def pairing(a, b):
    return pair(a[0], b[0]) + 2 * a[1] * b[1]


def variables():
    return [(H, F(0)) for H in sym_basis()] + [(zero(), F(1))]


def sources(p):
    T = conserved_part([[F(x) for x in row] for row in GENERIC], p)
    T1 = conserved_part([[F(x) for x in row] for row in GENERIC2], p)
    return T, T1


def solve(T, j, p, par):
    """the solution of the system through the change of frame of (iii)."""
    f0, c, z, m2 = par
    zz = z + 6 * c * c / f0
    chi = (j + c * trace(T) / f0) / (zz * Q(p) - z * m2)
    hprime = mscal(1 / f0, field_of(T, p))
    return madd(hprime, idmat(), 2 * c / f0 * chi), chi, hprime


def check_mixings_of_a_scalar_with_the_field_form_one_line():
    premise(FIRST_ORDER_ID)
    ok = True
    for p in MOMENTA + [k for k, _ in NULLS]:
        # scalar curvature of the stored curvature against the closed form, and its value on the identity
        ok = ok and all(scalar_curv(H, p) == Q(p) * trace(H) - mdot(p, mapvec(H, p)) for H in sym_basis())
        ok = ok and scalar_curv(idmat(), p) == 3 * Q(p) and einstein(idmat(), p) == mscal(-1, cone(p))
        ok = ok and all(pair(H, cone(p)) == scalar_curv(H, p) for H in sym_basis())
    # the values by linearity agree with the curvature formed directly, on maps that are not basis elements
    for G0 in (GENERIC, GENERIC2):
        Hsym = [[F(G0[m][n] + G0[n][m]) for n in range(D)] for m in range(D)]
        ok = ok and all(ricci_mat(Hsym, p) == ricci_from_curvature(Hsym, p) for p in MOMENTA[:2])
    # covariant maps of degree at most two in p: a0 id + a1 Q(p) id + a2 P_p; the mixing <C, h> chi must vanish
    # on the displacements, that is C(p) = 0 at every p
    rows = []
    for p in MOMENTA + [(2, 0, 0, 0), (0, 0, 3, 0)]:
        cands = [idmat(), mscal(Q(p), idmat()), dyad(p)]
        for n in range(D):
            rows.append([mapvec(C, p)[n] for C in cands])
    # rank 2 of 3, and the solution line is (0, 1, -1): the map Q(p) id - P_p
    ok = ok and rank(rows) == 2 and len(rows) == 24 and all(r[1] - r[2] == 0 for r in rows)
    ok = ok and [r[0] != 0 for r in rows].count(True) == 12 and rows[16] == [2, 8, 8] and rows[22] == [3, -27, -27]
    ok = ok and rows[0] == [3, 12, 12] and rows[5] == [1, -9, -9]
    GA.check("(i) R_p[h] = Q(p) tr h - p.h(p) = <h, Q(p) id - P_p>, 3 Q(p) on the identity, and G_p[id] = "
             "P_p - Q(p) id, at seven momenta; among a0 id + a1 Q(p) id + a2 P_p the maps that annihilate p at "
             "every momentum form one line (rank 2 of 3 on 24 rows), spanned by Q(p) id - P_p", ok)
    return ok


def check_system_is_symmetric_conserved_and_keeps_the_two_free_directions():
    premise(FIRST_ORDER_ID)
    ok = True
    var = variables()
    for par in PARAMS:
        f0, c, z, m2 = par
        zz = z + 6 * c * c / f0
        for p in MOMENTA + [k for k, _ in NULLS]:
            imgs = [system(H, x, p, par) for H, x in var]
            ok = ok and all(pairing(var[i], imgs[j]) == pairing(var[j], imgs[i]) for i in range(11) for j in range(i))
            ok = ok and all(mapvec(X[0], p) == [0] * 4 for X in imgs)
            for j in range(D):
                X = system(outer(p, unit(j)), F(0), p, par)
                ok = ok and flat(X[0]) == [0] * 16 and X[1] == 0
            kernel = 11 - rank([flat(X[0]) + [X[1]] for X in imgs])
            if Q(p) == 0:
                ok = ok and kernel == (7 if m2 == 0 else 6)
            elif zz * Q(p) == z * m2:
                ok = ok and kernel == 5
            else:
                ok = ok and kernel == 4
        for k, (m1, m2v) in NULLS:
            for e in (madd(dyad(m1), dyad(m2v), -1), outer(m1, m2v)):
                X = system(e, F(0), k, par)
                ok = ok and flat(X[0]) == [0] * 16 and X[1] == 0
    # the shell of the scalar is met by the samples: z Q = z m2 - 6 c^2 Q / f0
    shells = [(par, p) for par in PARAMS for p in MOMENTA if (par[2] + 6 * par[1] ** 2 / par[0]) * Q(p) == par[2] * par[3]]
    ok = ok and len(shells) == 2 and shells[0][1] == (2, 1, 1, 0) and shells[1][1] == (3, 1, 0, 2)
    GA.check("(ii) for four sets of constants at seven momenta the system is symmetric for <h1, h2> + 2 chi1 chi2, "
             "vanishes on displacements and has conserved values; its kernel has dimension 4 off the cone and "
             "off the scalar's shell, 5 on the shell (met twice), 6 at null momentum (7 without a mass), and "
             "holds the two free directions at null momentum", ok)
    return ok


def check_change_of_frame_removes_the_mixing_and_the_exchange():
    premise(FIRST_ORDER_ID)
    premise(R1_ID)
    premise(WEYL_FLAT_ID)
    ok = True
    for par in PARAMS:
        f0, c, z, m2 = par
        zz = z + 6 * c * c / f0
        for p in MOMENTA:
            if zz * Q(p) == z * m2:
                continue
            T, T1 = sources(p)
            ok = ok and mapvec(T, p) == [0] * 4 and einstein(field_of(T, p), p) == T
            # in the frame h' the map equation holds no chi and the scalar equation gains 6 c^2 Q / f0
            for H, x in variables():
                Hs = madd(H, idmat(), 2 * c / f0 * x)
                X = system(Hs, x, p, par)
                ok = ok and X[0] == mscal(f0, einstein(H, p))
                ok = ok and X[1] == (zz * Q(p) - z * m2) * x + c * scalar_curv(H, p)
            for j in (F(0), F(2)):
                h, chi, hprime = solve(T, j, p, par)
                X = system(h, chi, p, par)
                ok = ok and X[0] == T and X[1] == j
                ok = ok and mscal(f0, einstein(hprime, p)) == T
                # the response of a second source to h is its response to h' and a coupling of its trace to chi
                ok = ok and F(1, 2) * pair(T1, h) == F(1, 2) * pair(T1, hprime) + c / f0 * trace(T1) * chi
                if j == 0:
                    beta = c * c / (f0 * zz) * Q(p) / (Q(p) - z * m2 / zz)
                    ok = ok and F(1, 2) * pair(T1, h) == (bilinear(T1, T) + beta * trace(T1) * trace(T)) / (f0 * Q(p))
    # two bodies at rest: the factor on the stored exchange is (1/f0)(1 + (2 c^2/(f0 zz)) Q/(Q - z m2/zz))
    A = mscal(7, dyad(unit(0)))
    B = mscal(11, dyad(unit(0)))
    par = PARAMS[0]
    factors = []
    for p in STATIC:
        h, chi, hprime = solve(B, F(0), p, par)
        factors.append(pair(A, h) / pair(A, field_of(B, p)))
    ok = ok and factors == [F(2240, 2139), F(2304, 2185), F(16256, 15387)]
    ok = ok and all(f > F(24, 23) for f in factors) and factors[0] < factors[1] < factors[2] < F(24, 23) * F(73, 72)
    GA.check("(iii) with h = h' + (2c/f0) chi id the map equation is f0 G_p[h'] = T and the scalar equation is "
             "(zz Q(p) - z m2) chi + c R_p[h'] = j, zz = z + 6 c^2/f0; the solution solves the system; a second "
             "source responds to h as to h' with its trace coupled to chi; the exchange is (B(T1, T) + beta tr T1 "
             "tr T)/(f0 Q(p)) with beta = (c^2/(f0 zz)) Q/(Q - z m2/zz); for f0 = 23/24, c = 1/12, z = 1, m2 = 3 "
             "two bodies at rest have 2240/2139, 2304/2185, 16256/15387 times the stored exchange at Q = -1, -9, -25, "
             "between 24/23 and (24/23)(73/72)", ok)
    return ok


def check_without_a_mass_the_first_frame_is_the_stored_scalar_admixture():
    premise(MODELS_ID)
    premise(R1_ID)
    ok = True
    betas = []
    for par in [(F(2, 3), F(1, 3), F(1), F(0)), (F(23, 24), F(1, 12), F(1), F(0)), (F(1), F(1, 2), F(2), F(0))]:
        f0, c, z, m2 = par
        betaA = -6 * c * c / (z * f0 + 6 * c * c)
        betas.append(betaA)
        for p in MOMENTA:
            T, T1 = sources(p)
            h, chi, hprime = solve(T, F(0), p, par)
            # model A: the stored equation G_p[h] = S/f0 with S = T + (betaA/3) tr T (id - P_p/Q(p))
            Sb = madd(T, cone(p), betaA / 3 * trace(T) / Q(p))
            ok = ok and mscal(f0, einstein(h, p)) == Sb
            ok = ok and F(1, 2) * pair(T1, h) == (bilinear(T1, T) - betaA / 6 * trace(T1) * trace(T)) / (f0 * Q(p))
    ok = ok and betas == [F(-1, 2), F(-1, 24), F(-3, 7)] and all(-1 < b < 0 for b in betas)
    GA.check("(iv) at m2 = 0 the field h solves the stored first-order equation with constant 1/f0 and source "
             "T + (beta/3) tr T (id - P_p/Q(p)), the stored model A, with beta = -6 c^2/(z f0 + 6 c^2): -1/2, "
             "-1/24, -3/7 for three sets of constants, each between -1 and 0", ok)
    return ok


def check_with_a_mass_the_first_frame_is_a_fourth_order_equation():
    premise(MODELS_ID)
    ok = True
    mus = []
    for par in PARAMS:
        f0, c, z, m2 = par
        zz = z + 6 * c * c / f0
        for p in MOMENTA:
            if zz * Q(p) == z * m2 or Q(p) == m2:
                continue
            T, T1 = sources(p)
            for j in (F(0), F(2)):
                h, chi, hprime = solve(T, j, p, par)
                left = madd(mscal(z * f0 * (Q(p) - m2), einstein(h, p)), cone(p), -2 * c * c * scalar_curv(h, p))
                right = madd(mscal(z * (Q(p) - m2), T), cone(p), -2 * c * j)
                ok = ok and left == right
            # the form of model C, G_p[h] + mu (Q id - P_p) R_p[h] = T/f0, with mu depending on Q(p)
            mu = 2 * c * c / (z * f0 * (m2 - Q(p)))
            h, chi, hprime = solve(T, F(0), p, par)
            ok = ok and madd(einstein(h, p), cone(p), mu * scalar_curv(h, p)) == mscal(1 / f0, T)
            if par == PARAMS[0]:
                mus.append(mu)
    ok = ok and mus == [F(-1, 69), F(1, 828), F(1, 138), F(1, 69)]
    # the massive mode: 1/(3 mu) = Q exactly at Q = z m2/zz
    f0, c, z, m2 = PARAMS[0]
    shell = z * m2 / (z + 6 * c * c / f0)
    ok = ok and shell == F(69, 24) and 1 / (3 * (2 * c * c / (z * f0 * (m2 - shell)))) == shell
    # two bodies at rest: the strength of the added static term is 2 c^2/(z f0 + 6 c^2), below model C's 1/3
    A = mscal(7, dyad(unit(0)))
    Bm = mscal(11, dyad(unit(0)))
    strengths = []
    for par in PARAMS:
        f0, c, z, m2 = par
        zz = z + 6 * c * c / f0
        strength = 2 * c * c / (z * f0 + 6 * c * c)
        strengths.append(strength)
        for p in STATIC:
            h, chi, hprime = solve(Bm, F(0), p, par)
            factor = pair(A, h) / pair(A, field_of(Bm, p))
            ok = ok and factor == (1 + strength * Q(p) / (Q(p) - z * m2 / zz)) / f0
    ok = ok and strengths == [F(1, 72), F(1, 6), F(2, 17), F(1, 7)] and all(0 < s < F(1, 3) for s in strengths)
    # outside (N): z = 0 and the scalar block a constant -w; eliminating chi gives the stored model C exactly
    for f0, c, w in [(F(23, 24), F(1, 12), F(2)), (F(2, 3), F(1, 3), F(5))]:
        mu = 2 * c * c / (f0 * w)
        for p in STATIC + MOMENTA:
            for H in sym_basis()[:4] + [idmat()]:
                chi = -c * scalar_curv(H, p) / w
                first = madd(mscal(f0, einstein(H, p)), cone(p), 2 * c * chi)
                ok = ok and -w * chi + c * scalar_curv(H, p) == 0
                ok = ok and first == mscal(f0, madd(einstein(H, p), cone(p), mu * scalar_curv(H, p)))
        for p in STATIC:
            # the solution of model C's equation for a static source, as in the stored check of model C
            eff = madd(Bm, cone(p), -mu * trace(Bm) / (3 * mu * Q(p) - 1))
            h = mscal(1 / f0, field_of(eff, p))
            ok = ok and madd(einstein(h, p), cone(p), mu * scalar_curv(h, p)) == mscal(1 / f0, Bm)
            ok = ok and pair(A, h) / pair(A, field_of(Bm, p)) == (1 + F(1, 3) * Q(p) / (Q(p) - 1 / (3 * mu))) / f0
    ok = ok and 2 * F(1, 12) ** 2 / (F(23, 24) * 2) == F(1, 138)
    GA.check("(v, strength) two bodies at rest have (1/f0)(1 + s Q/(Q - z m2/zz)) times the stored exchange with "
             "s = 2 c^2/(z f0 + 6 c^2) = 1/72, 1/6, 2/17, 1/7 for the four sets of constants, each below 1/3; for "
             "z = 0 and the scalar block -w the system with chi eliminated is the stored model C with "
             "mu = 2 c^2/(f0 w) (1/138 for f0 = 23/24, c = 1/12, w = 2) and static strength 1/3", ok)
    GA.check("(v) with chi eliminated the field obeys z f0 (Q - m2) G_p[h] - 2 c^2 (Q id - P_p) R_p[h] = "
             "z (Q - m2) T - 2 c (Q id - P_p) j, of fourth order; for j = 0 it has the operator form of the stored model C "
             "with mu = 2 c^2/(z f0 (m2 - Q)) (-1/69, 1/828, 1/138, 1/69 at Q = 4, -9, 1, 2 for the first set of "
             "constants), and 1/(3 mu) = Q at the scalar's shell Q = 69/24", ok)
    return ok


def check_velocities_of_the_field_and_the_scalar_are_mixed_in_the_first_frame():
    premise(FIRST_ORDER_ID)
    ok = True
    p = (1, 0, 0, 0)
    f0, c, z = F(23, 24), F(1, 12), F(1)
    par = (f0, c, z, F(0))
    # variables: the six spatial components and chi; at this momentum the system is the form in the velocities
    spatial = [H for H in sym_basis() if H[0] == [F(0)] * D]
    var = [(H, F(0)) for H in spatial] + [(zero(), F(1))]
    ok = ok and len(spatial) == 6
    # the components along e0 are displacements at this momentum and drop out
    for j in range(D):
        X = system(outer(p, unit(j)), F(0), p, par)
        ok = ok and flat(X[0]) == [0] * 16 and X[1] == 0
    K = [[pairing(a, system(b[0], b[1], p, par)) for b in var] for a in var]
    ok = ok and rank(K) == 7 and all(K[i][j] == K[j][i] for i in range(7) for j in range(7))
    # trace sector: s = sum of the spatial diagonal components, with chi
    sdir = (madd(idmat(), dyad(unit(0)), -1), F(0))
    xdir = (zero(), F(1))
    kss = pairing(sdir, system(sdir[0], sdir[1], p, par))
    ksx = pairing(sdir, system(xdir[0], xdir[1], p, par))
    kxx = pairing(xdir, system(xdir[0], xdir[1], p, par))
    ok = ok and (kss, ksx, kxx) == (-3 * f0, 6 * c, 2 * z) and (kss, ksx, kxx) == (F(-23, 8), F(1, 2), 2)
    det = kss * kxx - ksx * ksx
    ok = ok and det == -6 * (z * f0 + 6 * c * c) and det == -6
    inverse_cross = -ksx / det
    ok = ok and inverse_cross == F(1, 12)
    # in the frame h' the cross term is absent
    sprime = (madd(sdir[0], idmat(), 0), F(0))
    xprime = (mscal(2 * c / f0, idmat()), F(1))
    ok = ok and pairing(sprime, system(xprime[0], xprime[1], p, par)) == 0
    GA.check("(vi) at zero spatial momentum the components along e0 drop out and the form in the six spatial "
             "components and chi has rank 7; on the pair (spatial trace part, chi) it is (-3 f0, 6 c; 6 c, 2 z) "
             "= (-23/8, 1/2; 1/2, 2), determinant -6 (z f0 + 6 c^2) = -6, so its inverse has the cross entry 1/12: in the first "
             "frame the energy holds the product of the field's momentum and the scalar's; in the frame h' the "
             "cross entry is zero", ok)
    return ok


def check_scalar_part_at_the_conformal_value_is_unchanged_by_a_change_of_scale():
    premise(FIRST_ORDER_ID)
    ok = True
    for v in (F(1, 2), F(3), F(-2, 5)):
        for p in MOMENTA + [k for k, _ in NULLS]:
            xi = F(1, 6)
            par = (-xi * v * v, xi * v, F(1), F(0))
            # delta h = 2 w id, delta chi = -w v
            X = system(mscal(2, idmat()), -v, p, par)
            ok = ok and flat(X[0]) == [0] * 16 and X[1] == 0
            # not so at another coupling, at non-null momentum
            other = (-F(1, 5) * v * v, F(1, 5) * v, F(1), F(0))
            Y = system(mscal(2, idmat()), -v, p, other)
            ok = ok and ((Y[1] != 0) == (Q(p) != 0))
    # with the Einstein term restored, f0 = 1 - xi v^2 and c = xi v: the first set of constants
    ok = ok and (1 - F(1, 6) * F(1, 2) ** 2, F(1, 6) * F(1, 2)) == (PARAMS[0][0], PARAMS[0][1])
    GA.check("(vii) for f0 = -v^2/6, c = v/6, z = 1, m2 = 0 the system vanishes on (h, chi) = (2 id, -v) at "
             "seven momenta and three values of v, and for the coupling 1/5 it does not off the cone; "
             "f0 = 1 - v^2/6 and c = v/6 at v = 1/2 are 23/24 and 1/12", ok)
    return ok
