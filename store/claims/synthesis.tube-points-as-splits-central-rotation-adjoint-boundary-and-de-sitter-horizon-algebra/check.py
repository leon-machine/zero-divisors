"""synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra: exact checks.

Model: Cl(3,4) = Cl(2,4)_C with the frame of
synthesis.positive-conformal-energy-gives-positive-null-translations: indices 0..3 are e0 (square +1),
e1, e2, e3 (square -1); 4 is nu (+1); 5 is e_- (-1); 6 is the adjoined vector e (+1), so that
I7 = I6 e is central with square -1.  nInf = nu + e_-, nO = (nu - e_-)/2, X(x) = nO + x - Q(x) nInf/2,
P_a = a nInf/2, T_x = 1 + P_x, Z = e0 nu.  A complex point m = x + I7 y has
X(m) = R + I7 S with R = X(x) + Q(y) nInf/2 and S = y - <x, y> nInf; its central rotation is
Z_m = S R / Q(y).  Exact rationals throughout.
"""
from fractions import Fraction as F

import GA as g
from tp_premise import premise

SQ = (1, -1, -1, -1, 1, -1, 1)


def vec(*c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


E = [vec(*[1 if j == i else 0 for j in range(7)]) for i in range(7)]
e0, e1, e2, e3, nu, em, ee = E
GEN = E[:6]
ONE = g.sc(1)


def mul(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = g.mul(r, x, SQ)
    return r


def ip(a, b):
    return g.dot(a, b, SQ)


def Q(a):
    return ip(a, a)


def comm(a, b):
    return g.sub(mul(a, b), mul(b, a))


def eq(a, b):
    return g.is_zero(g.sub(a, b))


def co(x):
    """Nonzero coefficients of a multivector, keyed by blade."""
    return {b: c for b, c in x.items() if c != 0}


NINF = g.add(nu, em)
NO = g.scal(F(1, 2), g.sub(nu, em))
I6 = mul(e0, e1, e2, e3, nu, em)
I7 = mul(I6, ee)
Z0 = mul(e0, nu)
ORIGIN = {}


def st(*c):
    return vec(*c)


def X(x):
    return g.add(NO, x, g.scal(-Q(x) / 2, NINF))


def ReX(x, y):
    return g.add(X(x), g.scal(Q(y) / 2, NINF))


def ImX(x, y):
    return g.sub(y, g.scal(ip(x, y), NINF))


def Xc(x, y):
    return g.add(ReX(x, y), mul(I7, ImX(x, y)))


def Zm(x, y):
    return g.scal(1 / Q(y), mul(ImX(x, y), ReX(x, y)))


def P(a):
    return g.scal(F(1, 2), mul(a, NINF))


def T(x):
    return g.add(ONE, P(x))


def Tinv(x):
    return g.sub(ONE, P(x))


def conj(A):
    """Clifford conjugation: the anti-automorphism that is -1 on vectors."""
    return {b: c * (-1) ** (len(b) * (len(b) + 1) // 2) for b, c in A.items()}


def dagger(x, y, A):
    """A -> Z_m conj(A) Z_m^{-1}, Z_m^{-1} = -Z_m."""
    z = Zm(x, y)
    return mul(z, conj(A), g.neg(z))


def tube_of(Xcx):
    """For a complex null vector c X(m), c nonzero in span{1, I7}: the pair (x, y) of m."""
    re = {b: c for b, c in Xcx.items() if len(b) == 1}
    im = co(g.neg(mul(I7, g.sub(Xcx, re))))
    a, b = ip(re, NINF), ip(im, NINF)
    d = a * a + b * b
    R = g.scal(1 / d, g.add(g.scal(a, re), g.scal(b, im)))
    S = g.scal(1 / d, g.sub(g.scal(a, im), g.scal(b, re)))
    return ({k: c for k, c in R.items() if k[0] < 4 and c != 0},
            {k: c for k, c in S.items() if k[0] < 4 and c != 0})


def bivector_coords(B):
    return [B.get((i, j), F(0)) for i in range(6) for j in range(i + 1, 6)]


def rank(bivs):
    return g.rank_of_vectors([bivector_coords(B) for B in bivs])


BIV = [mul(GEN[i], GEN[j]) for i in range(6) for j in range(i + 1, 6)]

# sample tube points (module level: sample inputs, not asserted values)
XA, YA = st(F(1, 2), 1, 0, F(-1, 3)), st(2, 1, 0, 0)
XB, YB = st(3, -1, 2, 0), st(-3, 1, 1, 0)
YU = st(F(5, 4), F(3, 4), 0, 0)
SU = st(F(3, 4), F(5, 4), 0, 0)
HUB = F(2, 3)
LAM = 3 * HUB * HUB
IL = g.add(NINF, g.scal(LAM / 6, NO))
NF, NP = g.add(YU, SU), g.sub(YU, SU)
KB = g.scal(F(1, 2), mul(SU, YU))


def G(a):
    return g.scal(F(1, 2), mul(a, IL))


def rotors():
    a = st(1, F(1, 2), 0, 0)
    r = F(3)
    c = st(0, 1, 2, 0)
    dil = (g.add(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(em, nu))),
           g.sub(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(em, nu))))
    bst = (g.add(g.sc(F(5, 4)), g.scal(F(3, 4), mul(e1, e0))),
           g.sub(g.sc(F(5, 4)), g.scal(F(3, 4), mul(e1, e0))))
    spc = (g.add(ONE, mul(c, NO)), g.sub(ONE, mul(c, NO)))
    cay = (g.add(g.sc(F(3, 5)), g.scal(F(4, 5), Z0)), g.sub(g.sc(F(3, 5)), g.scal(F(4, 5), Z0)))
    return [(T(a), Tinv(a)), dil, bst, spc, cay]


def check_plane_of_a_tube_point_and_the_bijection_with_splits():
    """(i): Gram matrix of (R_m, S_m); the plane and its orientation recover m and mbar."""
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    premise("std-algebra.complexification-is-the-odd-extension")
    ok = eq(mul(I7, I7), g.sc(-1)) and all(eq(mul(I7, v), mul(v, I7)) for v in E)
    ok &= ip(NO, NINF) == 1 and Q(NO) == 0 and Q(NINF) == 0
    RA, SA = ReX(XA, YA), ImX(XA, YA)
    ok &= (Q(YA), Q(RA), Q(SA), ip(RA, SA)) == (3, 3, 3, 0)
    RB, SB = ReX(XB, YB), ImX(XB, YB)
    ok &= (Q(YB), Q(RB), Q(SB), ip(RB, SB)) == (7, 7, 7, 0)
    ok &= co(RA) == {(0,): F(1, 2), (1,): F(1), (3,): F(-1, 3), (4,): F(175, 72), (5,): F(103, 72)}
    ok &= co(SA) == {(0,): F(2), (1,): F(1)} and ip(XA, YA) == 0
    ok &= g.is_zero(mul(Xc(XA, YA), Xc(XA, YA)))
    # a rotated and rescaled oriented basis of the plane gives the same point; the reversed one gives mbar
    b1 = g.add(g.scal(F(3), RA), g.scal(F(4), SA))
    b2 = g.sub(g.scal(F(3), SA), g.scal(F(4), RA))
    ok &= (Q(b1), Q(b2), ip(b1, b2)) == (75, 75, 0)
    ok &= tube_of(g.add(b1, mul(I7, b2))) == (co(XA), co(YA))
    ok &= tube_of(g.sub(b1, mul(I7, b2))) == (co(XA), co(g.neg(YA)))
    # a positive plane never lies in nInf-perp: the Gram form there has a one-dimensional positive part
    perp = [NINF, e0, e1, e2, e3]
    gram = [[ip(a, b) for b in perp] for a in perp]
    ok &= g.congruence_signature(gram)[0] == 1
    g.check("(i) Q(R) = Q(S) = Q(y), R.S = 0; the oriented plane recovers m, the reversed one mbar", ok)
    return ok


def check_central_rotation_formula_centraliser_and_equivariance():
    """(ii): Z_m = T_x (P_y + y^{-1} nO) T_x^{-1}; Z_m^2 = -1; centraliser of dimension 7; equivariance."""
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    ok = eq(Zm(ORIGIN, e0), Z0)
    for x, y in [(XA, YA), (XB, YB), (ORIGIN, YU)]:
        z = Zm(x, y)
        ok &= eq(mul(z, z), g.sc(-1)) and eq(Zm(x, g.neg(y)), g.neg(z))
        yinv = g.scal(1 / Q(y), y)
        ok &= eq(z, mul(T(x), g.add(P(y), mul(yinv, NO)), Tinv(x)))
        ok &= rank([comm(z, B) for B in BIV]) == 8
    zA = Zm(XA, YA)
    ok &= zA[(0, 4)] == F(175, 108) and zA[(0, 5)] == F(103, 108) and zA[(1, 3)] == F(-1, 9)
    seen = []
    for Rr, Ri in rotors():
        ok &= eq(mul(Rr, Ri), ONE)
        x2, y2 = tube_of(mul(Rr, Xc(XA, YA), Ri))
        ok &= eq(mul(Rr, zA, Ri), Zm(x2, y2)) and y2[(0,)] > 0
        seen.append(Q(y2))
    ok &= seen == [F(3), F(243), F(3), F(3888, 649993), F(151875, 526513)]
    g.check("(ii) central rotation: closed form, square -1, centraliser 7-dimensional, equivariant", ok)
    return ok


def check_adjoint_of_the_positive_structure_is_the_blade_inverse_of_the_split():
    """(iii): Z_m X(m) = -I7 X(m), Z_m X(mbar) = I7 X(mbar), {X(m), X(mbar)} = 4 Q(y);
    A -> Z_m conj(A) Z_m^{-1} is +1 on P_m and -1 on its orthogonal complement."""
    premise("synthesis.positive-structure-is-twistor-form-at-imaginary-time")
    premise("synthesis.clifford-conjugation-is-the-twistor-adjoint-and-its-trace-form-is-the-one-particle-gupta-bleuler-form")
    premise("std-algebra.complexification-is-the-odd-extension")
    ok = True
    z = Zm(XA, YA)
    Xm, Xb = Xc(XA, YA), Xc(XA, g.neg(YA))
    ok &= eq(mul(z, Xm), g.neg(mul(I7, Xm))) and eq(mul(z, Xb), mul(I7, Xb))
    ok &= co(g.add(mul(Xm, Xb), mul(Xb, Xm))) == {(): F(12)}
    # the stored base point: J = I7 Z, X(+-I7 e0) = nu (1 -+ J), the blade inverse of the stored frame
    J = mul(I7, Z0)
    ok &= eq(mul(J, J), ONE) and eq(Xc(ORIGIN, e0), mul(nu, g.sub(ONE, J)))
    ok &= [co(dagger(ORIGIN, e0, v)) for v in GEN] == [co(e0), co(g.neg(e1)), co(g.neg(e2)), co(g.neg(e3)), co(nu), co(g.neg(em))]
    # a general point: +1 on the plane, -1 on the complement, an anti-automorphism
    R, S = ReX(XA, YA), ImX(XA, YA)
    ok &= eq(dagger(XA, YA, R), R) and eq(dagger(XA, YA, S), S)
    minus = 0
    for v in GEN:
        vp = g.sub(v, g.add(g.scal(ip(v, R) / Q(R), R), g.scal(ip(v, S) / Q(S), S)))
        minus += eq(dagger(XA, YA, vp), g.neg(vp))
    ok &= minus == 6
    ok &= eq(dagger(XA, YA, mul(e0, e1, nu)), mul(dagger(XA, YA, nu), dagger(XA, YA, e1), dagger(XA, YA, e0)))
    # another point of the forward tube gives another adjoint: the adjoint of e0 at m = I7 (5/4, 3/4, 0, 0)
    ok &= co(dagger(ORIGIN, YU, e0)) == {(0,): F(17, 8), (1,): F(15, 8)}
    ok &= co(dagger(XA, YA, e0)) == {(0,): F(11, 6), (1,): F(5, 3), (3,): F(-1, 9), (4,): F(175, 216), (5,): F(103, 216)}
    g.check("(iii) the adjoint of h_m is A -> Z_m conj(A) Z_m^{-1}, the blade inverse of the split of P_m", ok)
    return ok


def check_splits_adapted_to_null_pairs_inside_the_tube():
    """(iv): the ascent pair's lines force x = 0 and leave Q(y) and the direction; two null pairs leave three
    parameters; sample dual bases and their tube points."""
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    ok = True
    v1, w1 = NO, g.scal(F(1, 2), NINF)
    v2, w2 = g.scal(F(1, 2), g.add(e0, e1)), g.scal(F(1, 2), g.sub(e0, e1))
    anti = [co(g.add(mul(a, b), mul(b, a))) for a, b in [(v1, w1), (v2, w2), (v1, w2), (v2, w1), (v1, v2), (w1, w2)]]
    ok &= anti == [{(): F(1)}, {(): F(1)}, {}, {}, {}, {}]
    y8 = st(3, 1, 0, 0)
    ok &= Q(y8) == 8 and eq(dagger(ORIGIN, y8, w1), g.scal(F(1, 8), v1)) and eq(dagger(ORIGIN, y8, v1), g.scal(F(8), w1))
    ok &= eq(dagger(ORIGIN, YU, w1), v1)
    ok &= co(dagger(st(F(1, 3), 0, 1, 0), YA, w1)) == {(0,): F(1, 9), (2,): F(1, 3), (4,): F(17, 54), (5,): F(-1, 54)}
    found = []
    for A in (((F(1), F(1)), (F(0), F(1))), ((F(2), F(0)), (F(0), F(3))), ((F(1), F(2)), (F(1), F(3)))):
        det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
        Ai = ((A[1][1] / det, -A[0][1] / det), (-A[1][0] / det, A[0][0] / det))
        vp = [g.add(g.scal(A[0][j], v1), g.scal(A[1][j], v2)) for j in range(2)]
        wp = [g.add(g.scal(Ai[j][0], w1), g.scal(Ai[j][1], w2)) for j in range(2)]
        f1, f2 = g.add(vp[0], wp[0]), g.add(vp[1], wp[1])
        ok &= (Q(f1), Q(f2), ip(f1, f2)) == (1, 1, 0)
        x, y = tube_of(g.add(f1, mul(I7, f2)))
        ok &= eq(dagger(x, y, f1), f1) and eq(dagger(x, y, f2), f2)
        img = dagger(x, y, vp[0])
        ok &= eq(img, g.add(g.scal(2 * ip(img, v1), w1), g.scal(2 * ip(img, v2), w2)))
        found.append((x, y))
    ok &= found[0] == ({(0,): F(1, 4), (1,): F(1, 4)}, {(0,): F(3, 4), (1,): F(-1, 4)})
    ok &= found[1] == ({}, {(0,): F(5, 6), (1,): F(2, 3)})
    ok &= found[2] == ({(0,): F(7, 10), (1,): F(7, 10)}, {(0,): F(3, 5), (1,): F(-2, 5)})
    g.check("(iv) adapted splits are tube points: scale Q(y) for the ascent pair, three parameters for two pairs", ok)
    return ok


def check_component_and_orientation_signs_of_adapted_complex_structures():
    """(v): Z_mbar = -Z_m; for the eight complex structures J_s of the stored flags result,
    e0 ^ J_s e0 = s0 Z, and the orientation on the complement is s1 s2, unchanged by J -> -J."""
    premise("synthesis.z-adapted-witt-flags-energy-sign-follows-the-flag-bit")
    ok = True
    vol4 = mul(e1, e2, e3, em)
    table = {}
    for s0 in (1, -1):
        for s1 in (1, -1):
            for s2 in (1, -1):
                Je0, Je1, Je3 = g.scal(s0, nu), g.scal(s1, e2), g.scal(s2, em)
                ok &= eq(g.scal(F(1, 2), comm(e0, Je0)), g.scal(s0, Z0))
                ok &= eq(g.scal(s0, Z0), Zm(ORIGIN, g.scal(s0, e0)))
                or4 = mul(e1, Je1, e3, Je3)
                ok &= eq(or4, g.scal(s1 * s2, mul(e1, e2, e3, em)))
                ok &= eq(mul(e0, Je0, or4), g.scal(-s0 * s1 * s2, I6))
                table[(s0, s1 * s2)] = table.get((s0, s1 * s2), []) + [(s0, s1, s2)]
    ok &= sorted(len(v) for v in table.values()) == [2, 2, 2, 2]
    ok &= all((-a, -b, -c) in table[(-s, t)] for (s, t), v in table.items() for (a, b, c) in v)
    ok &= eq(mul(vol4, vol4), ONE) and eq(Zm(XA, g.neg(YA)), g.neg(Zm(XA, YA)))
    g.check("(v) the sign on the plane is the tube's component; the sign on the complement is a second sign", ok)
    return ok


def check_boundary_limit_is_a_nilpotent_bivector_at_the_stored_point():
    """(vi): Z_{x + I7 t y0} = N_x(y0)/t + t P_{y0}; N_x(y0) = (y0 - <x, y0> nInf) ^ X(x), nilpotent,
    annihilating X(x); the limit plane has Gram matrix diag(0, 1); the stored dilation orbit."""
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    ok = True
    N = mul(T(XA), mul(YU, NO), Tinv(XA))
    dX = g.sub(YU, g.scal(ip(XA, YU), NINF))
    ok &= eq(N, mul(dX, X(XA))) and g.is_zero(mul(N, N)) and g.is_zero(comm(N, X(XA)))
    ok &= [[Q(X(XA)), ip(X(XA), dX)], [ip(dX, X(XA)), Q(dX)]] == [[0, 0], [0, 1]]
    for t in (F(1, 7), F(3)):
        ok &= eq(Zm(XA, g.scal(t, YU)), g.add(g.scal(1 / t, N), g.scal(t, P(YU))))
    ok &= N[(0, 4)] == F(317, 288) and N[(1, 4)] == F(55, 96)
    other = mul(T(XA), mul(e0, NO), Tinv(XA))
    ok &= other[(0, 4)] == F(85, 72) and not eq(N, other)
    # the stored orbit identity: rho^-2 D Z D~ = P_e0 + rho^-4 e0 nO, and D Z D~ = Z at the point I7 rho^2 e0
    rho = F(3)
    D = g.add(g.sc((rho + 1 / rho) / 2), g.scal((rho - 1 / rho) / 2, mul(em, nu)))
    Di = g.sub(g.sc((rho + 1 / rho) / 2), g.scal((rho - 1 / rho) / 2, mul(em, nu)))
    ok &= eq(mul(D, Z0, Di), Zm(ORIGIN, g.scal(F(9), e0)))
    ok &= eq(g.scal(F(1, 9), mul(D, Z0, Di)), g.add(P(e0), g.scal(F(1, 81), mul(e0, NO))))
    g.check("(vi) boundary: t Z_m tends to the nilpotent N_x(y0) at X(x); the limit depends on the direction", ok)
    return ok


def check_de_sitter_central_rotation_is_the_compact_generator_of_the_horizon_algebra():
    """(vii): at H = 2/3, kappa Z_m = u I = G_n + G_n' exactly at rho = 2/H = 3; the so(1,2) relations;
    the boost orbit; I in P_m exactly on (1 + s^2) Q(y) = 12/Lambda; the stored case x = 0, y along e0."""
    premise("synthesis.de-sitter-horizon-translation-is-conformal-null-rotation")
    premise("synthesis.edge-premise-and-univalence-on-the-de-sitter-static-patch-from-a-stationary-hadamard-state")
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    premise("synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-einstein-scale")
    ok = Q(IL) == F(4, 9) and LAM == F(4, 3) and Q(YU) == 1 and Q(SU) == -1 and ip(YU, SU) == 0
    ok &= Q(NF) == 0 and Q(NP) == 0 and ip(NF, NP) == 2
    z = Zm(ORIGIN, g.scal(F(3), YU))
    ok &= eq(g.scal(HUB, z), mul(YU, IL)) and eq(g.scal(HUB, z), g.add(G(NF), G(NP)))
    ok &= eq(G(NF), g.add(P(NF), g.scal(LAM / 12, mul(NF, NO))))
    ok &= eq(ReX(ORIGIN, g.scal(F(3), YU)), g.scal(F(9, 2), IL))
    # the stored case x = 0, y = rho e0: plane span(nO + rho^2 nInf/2, e0), Re X = (rho^2/2) I at Lambda = 12/rho^2
    ok &= eq(ReX(ORIGIN, g.scal(F(3), e0)), g.scal(F(9, 2), IL)) and eq(ImX(ORIGIN, g.scal(F(3), e0)), g.scal(F(3), e0))
    ok &= eq(ReX(ORIGIN, g.scal(F(3), e0)), g.add(NO, g.scal(F(9, 2), NINF))) and F(12, 9) == LAM
    Ep, Em = g.scal(1 / HUB, G(NF)), g.scal(1 / HUB, G(NP))
    ok &= g.is_zero(comm(KB, IL)) and eq(comm(KB, NF), NF)
    ok &= eq(comm(KB, Ep), Ep) and eq(comm(KB, Em), g.neg(Em)) and eq(comm(Ep, Em), g.scal(-2, KB))
    ok &= g.is_zero(mul(Ep, Ep)) and g.is_zero(mul(Em, Em))
    D = g.sub(Ep, Em)
    ok &= eq(comm(KB, z), D) and eq(comm(KB, D), z) and eq(comm(z, D), g.scal(4, KB))
    # the boost e^{lambda K} with e^{lambda/2} = 2: Ad maps kappa Z to 4 G_n + G_n'/4
    r = F(2)
    B = g.add(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(SU, YU)))
    Bi = g.sub(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(SU, YU)))
    ok &= eq(mul(B, Bi), ONE)
    ok &= eq(mul(B, g.scal(HUB, z), Bi), g.add(g.scal(F(4), G(NF)), g.scal(F(1, 4), G(NP))))
    # only rho = 2/H puts Z_m in the algebra
    inside = [rank([Ep, Em, KB, Zm(ORIGIN, g.scal(rr, YU))]) for rr in (F(1), F(3), F(5))]
    ok &= inside == [4, 3, 4]
    # I in P_m on (1 + s^2) Q(y) = 12/Lambda = 9, with x = s y; not at a neighbouring scale
    s = F(3, 4)
    y = g.scal(F(12, 5), YU)
    x = g.scal(s, y)
    ok &= Q(y) * (1 + s * s) == 9 and 12 / LAM == 9
    R, S = ReX(x, y), ImX(x, y)
    ok &= eq(IL, g.add(g.scal(ip(IL, R) / Q(R), R), g.scal(ip(IL, S) / Q(S), S)))
    R2, S2 = ReX(x, g.scal(F(2), YU)), ImX(x, g.scal(F(2), YU))
    ok &= not eq(IL, g.add(g.scal(ip(IL, R2) / Q(R2), R2), g.scal(ip(IL, S2) / Q(S2), S2)))
    g.check("(vii) de Sitter: kappa Z_m = G_n + G_n' at rho^2 = 12/Lambda, the compact generator of an so(1,2)", ok)
    return ok


def check_ladder_relations_through_a_central_rotation_and_transitivity_on_the_tube():
    """(viii) and (ii): for unit a in P_m and w in the complement, K = w a/2, D = [K, Z_m]: [K, D] = Z_m,
    [Z_m, D] = 4K, and the ladder identities with a central unit; at the de Sitter point D = (G_n - G_n')/H;
    a rotor T_x D B of Spin+ carries the base point to a general forward tube point."""
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    premise("std-algebra.complexification-is-the-odd-extension")
    premise("synthesis.de-sitter-horizon-translation-is-conformal-null-rotation")
    ok = True
    good = 0
    for a in (e0, nu):
        for w in (e1, e2, e3, em):
            K = g.scal(F(1, 2), mul(w, a))
            D = comm(K, Z0)
            Lp = g.add(K, g.scal(F(1, 2), mul(I7, D)))
            Lm = g.sub(K, g.scal(F(1, 2), mul(I7, D)))
            good += (eq(comm(K, D), Z0) and eq(comm(Z0, D), g.scal(4, K))
                     and eq(comm(Z0, Lp), g.scal(2, mul(I7, Lp))) and eq(comm(Z0, Lm), g.scal(-2, mul(I7, Lm)))
                     and eq(comm(Lm, Lp), mul(I7, Z0)))
    ok &= good == 8
    # the patch's triple at H = 2/3, rho = 3: K = (1/2) s u, D = (G_n - G_n')/H, G_n = (H/2)(Z + D)
    z = Zm(ORIGIN, g.scal(F(3), YU))
    D = comm(KB, z)
    ok &= eq(g.scal(HUB, D), g.sub(G(NF), G(NP)))
    ok &= eq(G(NF), g.scal(HUB / 2, g.add(z, D))) and eq(G(NP), g.scal(HUB / 2, g.sub(z, D)))
    Lp = g.add(KB, g.scal(F(1, 2), mul(I7, D)))
    Lm = g.sub(KB, g.scal(F(1, 2), mul(I7, D)))
    ok &= eq(comm(z, Lp), g.scal(2, mul(I7, Lp))) and eq(comm(z, Lm), g.scal(-2, mul(I7, Lm)))
    ok &= eq(comm(Lm, Lp), mul(I7, z))
    ok &= eq(mul(z, z), g.sc(F(-1))) and eq(mul(D, D), g.sc(F(1))) and eq(mul(KB, KB), g.sc(F(1, 4)))
    # transitivity sample: T_x D B carries I7 e0 to x + I7 (17/2, 15/2, 0, 0)
    r = F(2)
    Bo = (g.add(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(e1, e0))),
          g.sub(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(e1, e0))))
    Dl = (g.add(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(em, nu))),
          g.sub(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(em, nu))))
    gg = mul(T(XA), Dl[0], Bo[0])
    gi = mul(Bo[1], Dl[1], Tinv(XA))
    ok &= eq(mul(gg, gi), ONE)
    ok &= tube_of(mul(gg, Xc(ORIGIN, e0), gi)) == (co(XA), {(0,): F(17, 2), (1,): F(15, 2)})
    ok &= eq(mul(gg, Z0, gi), Zm(XA, st(F(17, 2), F(15, 2), 0, 0)))
    g.check("(viii) ladder relations of every so(1,2) through Z_m; the patch's triple; (ii) transitivity", ok)
    return ok
