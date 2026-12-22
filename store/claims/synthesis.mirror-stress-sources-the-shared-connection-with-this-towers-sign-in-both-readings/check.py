"""The tower of reversed signature on the shared connection, in its two readings: exact checks.

The space of tractors is R^6 with generators 0..5 and squares (+,-,-,-,+,-) in Cl(2,4); the reversed tower has every
square negated, Cl(4,2).  n_0 = (e_4 + e_5)/2, n_inf = e_4 - e_5.  A connection is what it does to vectors: an
element A acts by A x v = (1/2)(A v - v A) in the algebra at hand.  Fractions only.

(i)   the two readings give the covariant derivative of this tower, with I' = -I, V' = V or I' = I, V' = -V;
(ii)  with F' computed from A', the frozen-point functional has the value of this tower's in both;
(iii) the Einstein form of the reversed field, from the torsion-free connection, is this tower's;
(iv)  the stress forms of a fluid, a scalar field, a Maxwell field and a vacuum term;
(v)   the scalar field equation.
"""
from fractions import Fraction as F

import GA
import gtg
from gtg import Jet

SQ = (1, -1, -1, -1, 1, -1)
SR = tuple(-s for s in SQ)
S4 = SQ[:4]
R4 = SR[:4]
HALF = F(1, 2)
NO = {(4,): HALF, (5,): HALF}
NI = {(4,): F(1), (5,): F(-1)}
VOL = tuple(range(6))
# values on the sample fields, so that a slip common to the two sides of an identity is seen
PIN_FUNCTIONAL = [F(4832, 3), F(-62096, 5)]
PIN_EINSTEIN = (F(3, 4), F(-26, 9), F(-257, 18))
PIN_SCALAR = [F(-989, 27), F(283, 54), F(427, 12)]


class Numbers(object):
    def __init__(self, seed):
        self.s = seed

    def __call__(self, n=4):
        self.s = (self.s * 1103515245 + 12345) % 2147483648
        return F((self.s // 256) % (2 * n + 1) - n)


def lin(*terms):
    return GA.add(*[GA.scal(c, x) for c, x in terms])


def act(A, v, sq):
    return GA.scal(HALF, GA.sub(GA.mul(A, v, sq), GA.mul(v, A, sq)))


def ext(*xs):
    """exterior product: the Clifford product of a form with every square zero."""
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, (0,) * 6)
    return out


def frozen(rho, no, ni):
    """I = n_inf + rho n_0, u = n_inf - rho n_0 for a null pair."""
    return lin((1, ni), (rho, no)), lin((1, ni), (-rho, no))


def readings(rho):
    """(n_0, n_inf, X, rho) of this tower and of the reversed one in its two readings."""
    return ((SQ, NO, NI, rho, 1), (SR, NO, GA.neg(NI), -rho, 1), (SR, GA.neg(NO), NI, -rho, -1))


def check_both_readings_carry_this_towers_covariant_derivative():
    num = Numbers(5)
    ok = True
    basis = [GA.gen(i) for i in range(6)]
    for rho in (F(2, 3), F(-1, 2)):
        Om = {(i, j): num() for i in range(4) for j in range(i + 1, 4)}
        g = {(i,): num() for i in range(4)}
        I0, u0 = frozen(rho, NO, NI)
        A0 = GA.sub(Om, ext(u0, g))
        V0 = lin((1, NO), (-1 / (2 * rho), I0))
        for sq, no, ni, r, frame in readings(rho)[1:]:
            ok = ok and GA.dot(no, ni, sq) == 1 and GA.dot(no, no, sq) == 0 == GA.dot(ni, ni, sq)
            I, u = frozen(r, no, ni)
            A = GA.sub(GA.neg(Om), ext(u, GA.scal(frame, g)))
            ok = ok and GA.eq(A, GA.neg(A0)) and all(GA.eq(act(A, v, sq), act(A0, v, SQ)) for v in basis)
            # V = X - (3/Lambda) I with 3/Lambda = 1/(2 rho); it is moved to the frame vector
            V = lin((1, no), (-1 / (2 * r), I))
            ok = ok and GA.eq(I, GA.scal(-frame, I0)) and GA.eq(V, GA.scal(frame, V0))
            ok = ok and GA.dot(I, I, sq) == 2 * r == -GA.dot(I0, I0, SQ) and act(A, I, sq) == {}
            ok = ok and GA.eq(act(A, V, sq), GA.scal(frame, g)) and GA.eq(act(A0, V0, SQ), g)
    GA.check("for rho = 2/3 and -1/2 the reversed tower's connection is minus this tower's as an element and the same "
             "map of the vectors; I' = -I with V' = V, or I' = I with V' = -V and the frame reversed", ok)
    return ok


def functional(sq, I, V, Fs):
    """Q(I)^{-1} times the coefficient of I^V^F^F, summed over the three splittings of the four directions."""
    pairs = (((0, 1), (2, 3), 1), ((0, 2), (1, 3), -1), ((0, 3), (1, 2), 1))
    tot = sum(s * ext(I, V, Fs[a], Fs[b]).get(VOL, F(0)) for a, b, s in pairs)
    return tot / GA.dot(I, I, sq)


def field_strength(A, dA, sq):
    """F(e_m, e_n) = d_m A_n - d_n A_m + A_m x A_n in the algebra with squares sq."""
    return {(m, n): GA.add(GA.sub(dA[m][n], dA[n][m]), act(A[m], A[n], sq)) for m in range(4) for n in range(m + 1, 4)}


def check_the_frozen_point_functional_is_the_same_in_both_readings():
    num = Numbers(11)
    ok = True
    values = []
    for rho in (F(3, 4), F(-5, 2)):
        def biv():
            return {(i, j): num() for i in range(4) for j in range(i + 1, 4)}

        def vec():
            return {(i,): num() for i in range(4)}
        # Omega and the frame with their first derivatives at a point, given freely
        Om, g = [biv() for _ in range(4)], [vec() for _ in range(4)]
        dOm, dg = [[biv() for _ in range(4)] for _ in range(4)], [[vec() for _ in range(4)] for _ in range(4)]
        I0, u0 = frozen(rho, NO, NI)
        V0 = lin((1, NO), (-1 / (2 * rho), I0))
        F0 = field_strength([GA.sub(Om[m], ext(u0, g[m])) for m in range(4)],
                            [[GA.sub(dOm[m][n], ext(u0, dg[m][n])) for n in range(4)] for m in range(4)], SQ)
        val = functional(SQ, I0, V0, F0)
        values.append(val)
        for sq, no, ni, r, frame in readings(rho)[1:]:
            I, u = frozen(r, no, ni)
            V = lin((1, no), (-1 / (2 * r), I))
            Fr = field_strength([GA.sub(GA.neg(Om[m]), ext(u, GA.scal(frame, g[m]))) for m in range(4)],
                                [[GA.sub(GA.neg(dOm[m][n]), ext(u, GA.scal(frame, dg[m][n]))) for n in range(4)]
                                 for m in range(4)], sq)
            ok = ok and all(GA.eq(Fr[k], GA.neg(F0[k])) for k in F0)
            ok = ok and functional(sq, I, V, Fr) == val
            # the numerator alone changes sign, and so does the prefactor
            ok = ok and functional(SQ, I, V, Fr) == -val
            # the reversed tower's own element of grade six has the opposite orientation in both readings
            own = ext(*([GA.gen(i) for i in range(4)] + [lin((1, no), (HALF, ni)), lin((1, no), (-HALF, ni))]))
            ok = ok and own == {VOL: F(-1)}
    ok = ok and values == PIN_FUNCTIONAL
    GA.check("with F' computed from A' in Cl(4,2), F' = -F and Q(I)^{-1} eps(I, V, F, F) of the reversed tower equals "
             "this tower's for both readings along one fixed element; its own element has the opposite orientation", ok)
    return ok


def einstein_form(fld, sq):
    """E(e_m, e_n) = g_m . calG(g_n), and the scalar, in the store's sign for the algebra with squares sq."""
    Rc = fld.curvature()
    gv = [gtg.m_val(x) for x in fld.g]
    s = gtg.ricci_scalar(Rc, sq)
    return [[gtg.vdot(gv[m], gtg.einstein(Rc, gv[n], sq), sq) for n in range(4)] for m in range(4)], s, gv


def sample_fields(seed):
    """one generic coframe, read in Cl(1,3) and in Cl(3,1), with its torsion-free rotation fields."""
    num = Numbers(seed)

    def poly(v0):
        X = [Jet.var(i, 0, 4, 2) for i in range(4)]
        j = Jet.const(v0, 4)
        for i in range(4):
            j = j + X[i] * num() * F(1, 3)
            for k in range(i, 4):
                j = j + X[i] * X[k] * num() * HALF
        return j
    TH = [[poly(1 if a == m else 0) for m in range(4)] for a in range(4)]
    return gtg.Field(TH, sq=S4), gtg.Field(TH, sq=R4)


def check_the_reversed_field_has_this_towers_einstein_form():
    f, fr = sample_fields(23)
    ok = f.torsion_free() and fr.torsion_free()
    ok = ok and all(gtg.m_val(fr.Om[m]) == gtg.m_neg(gtg.m_val(f.Om[m])) for m in range(4))
    E0, s0, gv = einstein_form(f, S4)
    E1, s1, _ = einstein_form(fr, R4)
    ok = ok and E0 == E1 and s1 == -s0 != 0 and any(E0[m][n] for m in range(4) for n in range(4))
    ok = ok and (E0[0][0], E0[1][2], s0) == PIN_EINSTEIN
    # Lambda g(a, b) is unchanged under (g, Lambda) -> (-g, -Lambda)
    lam = F(7, 3)
    ok = ok and all(lam * gtg.vdot(gv[m], gv[n], S4) == -lam * gtg.vdot(gv[m], gv[n], R4) for m in range(4) for n in range(4))
    GA.check("on a sample coframe read in Cl(1,3) and in Cl(3,1) the torsion-free Omega changes sign as an element, "
             "the scalar changes sign, and the Einstein form g_m . G(g_n) is the same", ok)
    return ok


def check_the_stress_form_of_each_kind_of_matter_is_the_same():
    num = Numbers(37)
    ok = True
    rng = range(4)
    for _ in range(3):
        # own time direction e_0; own conventions: signature sign s = +1 for (+,-,-,-), -1 for (-,+,+,+)
        rho, p, m2, phi, vac = num() + 9, num(), num() + 5, num(), num() + 6
        d = [num() for _ in rng]
        A = [[F(0)] * 4 for _ in rng]
        for i in rng:
            for j in range(i + 1, 4):
                A[i][j] = num()
                A[j][i] = -A[i][j]
        forms = []
        for s, sq in ((1, S4), (-1, R4)):
            g = [[F(sq[i]) if i == j else F(0) for j in rng] for i in rng]      # g(e_i, e_j), its own inverse
            low = [g[0][i] for i in rng]                                         # u . e_i for u = e_0
            X = sum(sq[i] * d[i] * d[i] for i in rng)
            FF = sum(sq[i] * sq[j] * A[i][j] ** 2 for i in rng for j in rng)
            fluid = [[(rho + p) * low[i] * low[j] - s * p * g[i][j] for j in rng] for i in rng]
            scalar = [[d[i] * d[j] - HALF * g[i][j] * (X - s * m2 * phi ** 2) for j in rng] for i in rng]
            maxwell = [[-s * sum(sq[k] * A[i][k] * A[j][k] for k in rng) + s * F(1, 4) * g[i][j] * FF
                        for j in rng] for i in rng]
            vacuum = [[s * vac * g[i][j] for j in rng] for i in rng]
            forms.append((fluid, scalar, maxwell, vacuum))
            ok = ok and fluid[0][0] == rho and vacuum[0][0] == vac
            ok = ok and scalar[0][0] == HALF * (sum(x * x for x in d) + m2 * phi ** 2)
            ok = ok and maxwell[0][0] == HALF * (sum(A[0][i] ** 2 for i in rng) + sum(A[i][j] ** 2 for i in (1, 2, 3)
                                                                                      for j in range(i + 1, 4)))
        ok = ok and forms[0] == forms[1]
    GA.check("for a fluid, a massive scalar field, a Maxwell field and a vacuum term, each written in the usual form of "
             "its own signature with positive energy, the two signatures give one and the same symmetric form", ok)
    return ok


def check_the_scalar_equation_is_the_same():
    # s g^{ij} d_i d_j phi + m^2 phi - s xi R phi on a jet, with R = -(the store's scalar) of each tower's own field
    num = Numbers(53)
    f, fr = sample_fields(23)
    R = {1: -einstein_form(f, S4)[1], -1: -einstein_form(fr, R4)[1]}
    ok = R[1] != 0
    first = []
    for _ in range(3):
        dd = [num() for _ in range(4)]
        m2, xi, phi = num() + 5, F(1, 6) + num(), num() + 5
        vals = []
        for s, sq in ((1, S4), (-1, R4)):
            box = sum(sq[i] * dd[i] for i in range(4))
            vals.append(s * box + m2 * phi - s * xi * R[s] * phi)
        ok = ok and vals[0] == vals[1]
        first.append(vals[0])
    ok = ok and first == PIN_SCALAR
    GA.check("the scalar equation with mass and curvature coupling, written in each signature with the scalar of the "
             "field computed there, is one equation", ok)
    return ok
