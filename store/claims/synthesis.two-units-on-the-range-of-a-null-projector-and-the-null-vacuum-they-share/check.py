"""The two units on the range of a null projector, and the null vacuum they share: exact checks.

Cl(1,3), signature (+,-,-,-), blade basis; spinors are even multivectors (real dimension 8). Real-linear maps of
the even subalgebra are held as 8 x 8 matrices of Fractions in the even blade basis, maps of the whole algebra
as 16 x 16 matrices.

(i)   Gamma = L_{I_4} R_{I sigma_3} is a symmetric involution commuting with every even left multiplication;
      on the range of the projector of a null direction (four real dimensions) its two eigenspaces have two
      dimensions each, and L_{I_4} = -R_{I sigma_3} on one and +R_{I sigma_3} on the other;
(ii)  on plane waves of the even Dirac equation, p psi = m psi gamma_0 with Q(p) = m^2: the solution space has
      four dimensions, L_{I_4} and Gamma carry it onto the solution space of mass -m, which meets it in zero for
      m > 0, and R_{I sigma_3} preserves it; at m = 0 all three preserve it;
(iii) psi -> psi w, w = (1 + gamma_0)(1 + sigma_3)/2, is a bijection of the even subalgebra onto a left ideal of
      dimension eight, carrying R_{I sigma_3} to R_{I_4} and psi -> psi gamma_0 to the identity, so that p psi = m psi gamma_0
      becomes (p - m)(psi w) = 0, the sign of the stored Dirac line; with (1 - gamma_0) the sign of m is reversed;
(iv)  at one frequency p of the generator, where d/du acts as p times a quarter turn eps of the plane of
      cos(pu), sin(pu): for either unit j the symbol S_j of the null vacuum is a projection, the two symbols
      differ exactly on the half where the units are opposite, and j(1 - 2 S_j) = -sgn(p) eps for both;
(v)   a symbol linear for R_{I sigma_3} gives a covariance commuting with L_{I_4} exactly when it commutes with
      Gamma, and then the symbol for L_{I_4} is S on the half where the units agree and 1 - S on the other.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, neg, sc, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
E = [gen(i) for i in range(4)]
BL = GA.all_blades(4)
EVB = [b for b in BL if len(b) % 2 == 0]
EV = [{b: F(1)} for b in EVB]
ALL = [{b: F(1)} for b in BL]
UNITS_ID = "synthesis.massless-frequency-sign-relative-to-i4-is-not-the-chirality"
CANON_ID = "synthesis.canonical-part-of-a-spinor-on-a-null-plane"
VAC_ID = "synthesis.null-vacuum-on-a-horizon-generator"


def M(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = mul(r, x, S)
    return r


I4 = M(E[0], E[1], E[2], E[3])
SIG3 = M(E[3], E[0])
IS3 = M(I4, SIG3)


def vec(x, blades=BL):
    return GA.basis_vector_of(x, blades)


def rank(xs):
    return GA.rank_of_vectors([vec(x) for x in xs]) if xs else 0


def mat(f):
    """8 x 8 matrix of a real-linear map f of the even subalgebra (columns are images of the basis)."""
    cols = [vec(f(p), EVB) for p in EV]
    return [[cols[c][r] for c in range(8)] for r in range(8)]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def madd(A, B, c=1):
    return [[A[i][j] + c * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mscal(c, A):
    return [[c * a for a in row] for row in A]


def ident(n):
    return [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)]


def transpose(A):
    return [list(r) for r in zip(*A)]


def is_zero(A):
    return all(a == 0 for row in A for a in row)


def kron(A, B):
    n, m = len(A), len(B)
    return [[A[i // m][j // m] * B[i % m][j % m] for j in range(n * m)] for i in range(n * m)]


def mrank(A):
    return GA.rank_of_vectors(A)


def Gam(p):
    return M(I4, p, IS3)


def null_projector(a):
    """Lambda(a) = a gamma_0 / (2 a_0) for a null vector a with a_0 != 0."""
    a0 = a.get((0,), F(0))
    return scal(F(1) / (2 * a0), M(a, E[0]))


def vector(c0, c1, c2, c3):
    return add(scal(c0, E[0]), scal(c1, E[1]), scal(c2, E[2]), scal(c3, E[3]))


NULLS = [vector(1, 0, 0, -1), vector(1, 0, 0, 1), vector(5, 3, 4, 0), vector(13, 5, 0, -12), vector(9, 1, 4, 8)]


def check_the_two_units_agree_on_one_half_of_a_null_range_and_are_opposite_on_the_other():
    premise(UNITS_ID)
    premise(CANON_ID)
    ok = GA.eq(IS3, M(E[2], E[1])) and GA.eq(M(IS3, IS3), sc(-1)) and GA.eq(M(I4, I4), sc(-1))
    G = mat(Gam)
    LI = mat(lambda p: M(I4, p))
    RH = mat(lambda p: M(p, IS3))
    one = ident(8)
    # Gamma is a symmetric involution, L_{I_4} = -Gamma R_{I sigma_3}, both units are skew
    ok = ok and is_zero(madd(mm(G, G), one, -1)) and is_zero(madd(G, transpose(G), -1))
    ok = ok and is_zero(madd(LI, mm(G, RH))) and is_zero(madd(LI, transpose(LI))) and is_zero(madd(RH, transpose(RH)))
    # Gamma and R_{I sigma_3} commute with every even left multiplication
    for X in EV:
        LX = mat(lambda p, X=X: M(X, p))
        ok = ok and is_zero(madd(mm(G, LX), mm(LX, G), -1)) and is_zero(madd(mm(RH, LX), mm(LX, RH), -1))
    dims = []
    for a in NULLS:
        ok = ok and M(a, a) == {}
        Lam = null_projector(a)
        ok = ok and GA.eq(M(Lam, Lam), Lam)
        V = [M(Lam, p) for p in EV]
        Vp = [add(v, Gam(v)) for v in V]
        Vm = [sub(v, Gam(v)) for v in V]
        dims.append((rank(V), rank(Vp), rank(Vm)))
        ok = ok and all(GA.eq(M(I4, v), neg(M(v, IS3))) for v in Vp)
        ok = ok and all(GA.eq(M(I4, v), M(v, IS3)) for v in Vm)
        # neither half is zero, so the two units are different complex structures on the range
        ok = ok and any(not GA.eq(M(I4, v), M(v, IS3)) for v in V)
    ok = ok and dims == [(4, 2, 2)] * 5
    GA.check("left I_4 and right I sigma_3 agree on a 2-dimensional half of each null range and are opposite on the other", ok)
    return ok


def solutions(p, m):
    """Even psi with p psi = m psi gamma_0: the images of chi -> p chi gamma_0 + m chi."""
    return [add(M(p, x, E[0]), scal(m, x)) for x in EV]


def check_left_i4_reverses_the_mass_and_right_i_sigma3_keeps_it():
    premise(UNITS_ID)
    ok = True
    # the algebra: a (I_4 psi) I sigma_3 = -I_4 (a psi I sigma_3), (I_4 psi) gamma_0 = I_4 (psi gamma_0)
    for p in EV:
        for a in E:
            ok = ok and GA.eq(M(a, M(I4, p), IS3), neg(M(I4, M(a, p, IS3))))
            ok = ok and GA.eq(M(a, Gam(p), IS3), neg(M(I4, M(a, p, IS3), IS3)))
            ok = ok and GA.eq(M(a, M(p, IS3), IS3), M(M(a, p, IS3), IS3))
        ok = ok and GA.eq(M(M(I4, p), E[0]), M(I4, M(p, E[0])))
        ok = ok and GA.eq(M(Gam(p), E[0]), M(I4, M(p, E[0]), IS3))
        ok = ok and GA.eq(M(M(p, IS3), E[0]), M(M(p, E[0]), IS3))
    counts = []
    for (c, m) in [((5, 3, 0, 0), 4), ((5, 0, 0, 3), 4), ((13, 0, 12, 0), 5), ((7, 2, 3, 0), 6), ((17, 8, 0, 0), 15)]:
        p = vector(*c)
        ok = ok and GA.eq(M(p, p), sc(m * m))
        plus, minus = solutions(p, m), solutions(p, -m)
        ok = ok and all(GA.eq(M(p, x), scal(m, M(x, E[0]))) for x in plus)
        ok = ok and all(GA.eq(M(p, M(I4, x)), scal(-m, M(M(I4, x), E[0]))) for x in plus)
        ok = ok and all(GA.eq(M(p, Gam(x)), scal(-m, M(Gam(x), E[0]))) for x in plus)
        ok = ok and all(GA.eq(M(p, M(x, IS3)), scal(m, M(M(x, IS3), E[0]))) for x in plus)
        # no nonzero solution of mass m is carried by I_4 to a solution of mass m
        counts.append((rank(plus), rank(minus), rank(plus) + rank(minus) - rank(plus + minus)))
    ok = ok and counts == [(4, 4, 0)] * 5
    # at m = 0 the plane waves of a null momentum are kept by all three maps
    for a in NULLS:
        zero = solutions(a, 0)
        ok = ok and rank(zero) == 4
        ok = ok and rank(zero + [M(I4, x) for x in zero] + [Gam(x) for x in zero] + [M(x, IS3) for x in zero]) == 4
    GA.check("I_4 and Gamma carry mass m to mass -m, the two solution spaces meet in zero for m > 0, R_{I sigma_3} keeps m", ok)
    return ok


def check_right_i4_on_the_bispinor_ideal_is_right_i_sigma3_on_the_even_field():
    premise(CANON_ID)
    q = scal(F(1, 2), add(sc(1), SIG3))
    w = M(add(sc(1), E[0]), q)
    ok = GA.eq(M(q, q), q)
    img = [M(p, w) for p in EV]
    ideal = [M(x, q) for x in ALL]
    ok = ok and rank(img) == 8 and rank(ideal) == 8 and rank(img + ideal) == 8
    ok = ok and all(GA.eq(M(M(p, IS3), w), M(M(p, w), I4)) for p in EV)
    ok = ok and all(GA.eq(M(p, E[0], w), M(p, w)) for p in EV)
    # on the ideal right I_4 is right I sigma_3, and left I_4 is a different map
    ok = ok and all(GA.eq(M(x, I4), M(x, IS3)) for x in ideal)
    ok = ok and sum(1 for p in EV if not GA.eq(M(I4, M(p, w)), M(M(p, w), I4))) == 8
    ok = ok and all(GA.eq(M(I4, M(p, w)), neg(M(M(Gam(p), w), I4))) for p in EV)
    # with (1 - gamma_0) in place of (1 + gamma_0) the mass term changes sign, and the unit is carried the same way
    w2 = M(sub(sc(1), E[0]), q)
    ok = ok and all(GA.eq(M(p, E[0], w2), neg(M(p, w2))) for p in EV) and rank([M(p, w2) for p in EV]) == 8
    ok = ok and all(GA.eq(M(M(p, IS3), w2), M(M(p, w2), I4)) for p in EV)
    # so p psi = m psi gamma_0 on even psi is (p - m)(psi w) = 0 on the ideal, the sign of the stored Dirac line
    # S(k) = (k - m)^{-1}; with w2 it is (p + m)(psi w2) = 0
    p, m = vector(5, 3, 0, 0), 4
    ok = ok and all(M(sub(p, sc(m)), M(x, w)) == {} for x in solutions(p, m))
    ok = ok and rank([M(sub(p, sc(m)), M(x, w)) for x in solutions(p, -m)]) == 4
    ok = ok and all(M(add(p, sc(m)), M(x, w2)) == {} for x in solutions(p, m))
    GA.check("psi -> psi (1 + gamma_0)(1 + sigma_3)/2 carries R_{I sigma_3} to R_{I_4} and the even Dirac equation to the bispinor one", ok)
    return ok


EPS = [[F(0), F(-1)], [F(1), F(0)]]


def check_the_null_vacuum_symbols_differ_but_the_covariance_does_not_contain_the_unit():
    premise(VAC_ID)
    premise(UNITS_ID)
    ok = True
    G = mat(Gam)
    LI = mat(lambda p: M(I4, p))
    RH = mat(lambda p: M(p, IS3))
    ranks = []
    for a in NULLS[:3]:
        Lam = mat(lambda p, L=null_projector(a): M(L, p))
        for pfreq in (F(3), F(7, 2), F(-2)):
            sgn = 1 if pfreq > 0 else -1
            absp = pfreq * sgn
            ddu = mscal(pfreq, EPS)
            big = kron(Lam, ident(2))
            covs, syms = [], []
            for J in (LI, RH):
                P = kron(mm(J, Lam), ddu)            # P_j = j d/du on the range
                ok = ok and is_zero(madd(mm(P, P), mscal(absp * absp, big), -1))
                sign_P = mscal(F(1) / absp, P)       # P^2 = p^2, so sgn(P) = P/|p|
                Sj = mscal(F(1, 2), madd(big, sign_P, -1))
                ok = ok and is_zero(madd(mm(Sj, Sj), Sj, -1))
                covs.append(mm(kron(mm(J, Lam), ident(2)), madd(big, mscal(2, Sj), -1)))
                syms.append(Sj)
            # the covariance is -sgn(p) eps on the range for both units
            want = mscal(-sgn, kron(Lam, EPS))
            ok = ok and is_zero(madd(covs[0], want, -1)) and is_zero(madd(covs[1], want, -1))
            # the symbols agree on the half Gamma = -1 and are complementary on the half Gamma = +1
            agree = kron(mscal(F(1, 2), mm(Lam, madd(ident(8), G, -1))), ident(2))
            opp = kron(mscal(F(1, 2), mm(Lam, madd(ident(8), G))), ident(2))
            ok = ok and is_zero(mm(agree, madd(syms[0], syms[1], -1)))
            ok = ok and is_zero(mm(opp, madd(madd(syms[0], syms[1]), big, -1)))
            ranks.append((mrank(syms[0]), mrank(syms[1]), mrank(madd(syms[0], syms[1], -1)), mrank(big)))
    ok = ok and ranks == [(4, 4, 4, 8)] * 9
    GA.check("for either unit j(1 - 2 S_j) = -sgn(p) eps, while the two symbols differ on the opposite half", ok)
    return ok


def check_a_symbol_not_commuting_with_gamma_is_not_gauge_invariant_for_the_other_unit():
    premise(UNITS_ID)
    ok = True
    G = mat(Gam)
    LI = mat(lambda p: M(I4, p))
    RH = mat(lambda p: M(p, IS3))
    Lam = mat(lambda p, L=null_projector(NULLS[0]): M(L, p))
    one = ident(8)
    # symbols linear for R_{I sigma_3} on the range of Lambda(gamma_0 - gamma_3): X = 1/2 + 1/4 Gamma commutes with
    # Gamma; Y = 1/2 + 1/4 T, T psi = gamma_1 psi gamma_0 I sigma_3, does not (T is a symmetric involution that
    # commutes with Lambda and with R_{I sigma_3} and anticommutes with Gamma, so it exchanges the two halves)
    T = mat(lambda p: M(E[1], p, E[0], IS3))
    ok = ok and is_zero(madd(mm(T, T), one, -1)) and is_zero(madd(T, transpose(T), -1))
    ok = ok and is_zero(madd(mm(T, G), mm(G, T))) and is_zero(madd(mm(T, Lam), mm(Lam, T), -1))
    LX = madd(mscal(F(1, 2), one), mscal(F(1, 4), G))
    RY = madd(mscal(F(1, 2), one), mscal(F(1, 4), T))
    # the range is that of Lambda = (1 - sigma_3)/2, and both symbols have (S - 1/2)^2 = 1/16 on it
    ok = ok and is_zero(madd(Lam, mscal(F(1, 2), madd(one, mat(lambda p: M(SIG3, p)), -1)), -1))
    for Sym, commutes in ((mm(LX, Lam), True), (mm(RY, Lam), False)):
        dev = madd(Sym, mscal(F(1, 2), Lam), -1)
        ok = ok and is_zero(madd(mm(dev, dev), mscal(F(1, 16), Lam), -1))
        ok = ok and is_zero(madd(mm(Sym, RH), mm(RH, Sym), -1)) and is_zero(madd(Sym, transpose(Sym), -1))
        C = mm(mm(RH, Lam), madd(Lam, mscal(2, Sym), -1))
        comm_G = is_zero(madd(mm(Sym, G), mm(G, Sym), -1))
        comm_L = is_zero(madd(mm(C, LI), mm(LI, C), -1))
        ok = ok and comm_G == commutes and comm_L == commutes
        if commutes:
            # the symbol for the unit L_{I_4}: C = L_{I_4}(1 - 2 S'), S' = S where the units agree, 1 - S where opposite
            Sp = mscal(F(1, 2), madd(Lam, mm(mm(LI, Lam), C)))
            agree = mscal(F(1, 2), mm(Lam, madd(one, G, -1)))
            opp = mscal(F(1, 2), mm(Lam, madd(one, G)))
            ok = ok and is_zero(mm(agree, madd(Sp, Sym, -1))) and is_zero(mm(opp, madd(madd(Sp, Sym), Lam, -1)))
            ok = ok and mrank(agree) == 2 and mrank(opp) == 2
            ok = ok and is_zero(madd(mm(opp, opp), opp, -1)) and is_zero(madd(madd(agree, opp), Lam, -1))
    GA.check("a charge-invariant symbol is I_4-invariant exactly when it commutes with Gamma, and then S' = S or 1 - S by half", ok)
    return ok
