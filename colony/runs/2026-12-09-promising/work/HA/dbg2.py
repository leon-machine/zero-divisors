"""The double-wedge state of the Dirac field on the Kruskal field: exact checks.

Cl(1,3), e_t = gamma_0 with Q(e_t) = 1; e_rho the radial unit vector at fixed angles (sampled as (3 e_1 + 4 e_2)/5),
e_th, e_ph the angular ones.  Kruskal field of the pinned theorem:
hb^{-1}(a) = sqrt F (a.e_t) e_t - sqrt F (rho_0/rho)(a.e_rho) e_rho + (r/rho) a_perp, T = t, X = rho_0 ln(rho/rho_0).
sigma = e_rho e_t is the radial bivector, sigma^2 = 1, sigma sigma~ = -1.  The right unit of the massive even
field is I sigma_3 = e_2 e_1.

(A) the reflection (T, X) -> (-T, -X) (labels t -> -t, rho -> rho_0^2/rho) is a displacement whose displaced field
    is the gauge change of hb by sigma: hb^{-1}(f a; f x) = sigma hb^{-1}(a; x) sigma; it is an involution and
    commutes with the Killing boost;
(B) psi -> sigma psi(f x) maps the Dirac residual D psi I sigma_3 - m psi e_0 to sigma times itself at f x (flat
    instance, polynomial fields, exact derivatives), keeps the density J.e_t and the radial flux and reverses the
    angular flux; sigma commutes with the Killing rotor and with the right unit;
(C) on U = 0, k sigma = -k and sigma = -1 on the fibre E_k; on V = 0, k' sigma = +k' and sigma = +1 on E_k';
    the Killing rotor acts on E_k' as e^{-kappa t/2};
(D) the double-wedge symbol [[c, -eps I s W], [eps I W s, 1 - c]] (c = 1/(1 + q^(2x)), s = q^x/(1 + q^(2x))) is a
    self-adjoint projection for both signs and every period ratio x, with Fermi block c on the wedge;
(E) with cross block s z W, z a rational unit number of span{1, I sigma_3}, the symbol compressed by the horizon
    maps of U = 0 and V = 0 (built from the fibre values of (C)) is the Mellin fibre of the null vacuum,
    [[c, I s], [-I s, 1 - c]] at x = 1, exactly when z = -I (eps = +1) and x = 1; the Hardy vector (1, -I q) is fixed.
Exact arithmetic only (Fractions); q = e^{-pi w} rational, x = beta kappa / 2 pi an integer.
"""
from fractions import Fraction as F

import GA
premise=lambda x: None

SQ = GA.sig(1, 3)
KRUSKAL_ID = "synthesis.h-e-on-the-eternal-hole-from-the-hadamard-condition-in-a-kruskal-gauge"
GCOV_ID = "synthesis.gauge-covariance-of-the-generator-field-and-of-the-hadamard-scaling-limit"
ETERNAL_ID = "synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge"
NULLVAC_ID = "synthesis.null-vacuum-on-a-horizon-generator"
DIMOCK_ID = "synthesis.imported-dimock-dirac-car-algebra-on-a-gravitational-field"
QF_ID = "hawking.imported-quasi-free-states-car-algebra"
PURE_ID = "synthesis.imported-powers-stormer-takesaki-disjointness"
TWO_UNITS_ID = "synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share"
ISTATE_ID = "hawking.i-state-continuum"
GTG_ID = "synthesis.imported-gtg-dictionary"

G = [GA.gen(i) for i in range(4)]
ONE = GA.sc(1)
ZERO = GA.sc(0)
# pinned exact fingerprints of the sampled computations, so that a changed sample or formula is noticed
FP_REFLECT = F(-143437, 450)
FP_DIRAC = F(5200031, 9000)
FP_FIBRE = F(203, 60)
FP_SYMBOL = F(17729140502012, 1229936406205)
FP_HORIZON = F(341287653, 33548905)


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def scalar(x):
    return x.get((), F(0))


def vec(c):
    return GA.add(*[GA.scal(F(ci), G[i]) for i, ci in enumerate(c)])


def vdot(a, b):
    return scalar(GA.scal(F(1, 2), GA.add(m(a, b), m(b, a))))


ET = G[0]
ER = vec((0, F(3, 5), F(4, 5), 0))
ETH = vec((0, F(-4, 5), F(3, 5), 0))
EPH = G[3]
SIGMA = m(ER, ET)                    # the radial bivector e_rho e_t
IS3 = m(G[2], G[1])                  # I sigma_3 = gamma_2 gamma_1, the right unit of the massive even field
I4 = m(G[0], G[1], G[2], G[3])


def hinv(a, rootF, r, rho, rho0):
    """The Kruskal field's physical vector over the label displacement a (the pinned theorem's field)."""
    at, ar = vdot(a, ET), -vdot(a, ER)
    perp = GA.sub(GA.sub(a, GA.scal(at, ET)), GA.scal(ar, ER))
    return GA.add(GA.add(GA.scal(rootF * at, ET), GA.scal(rootF * rho0 / rho * ar, ER)), GA.scal(r / rho, perp))


def boost_rotor(s):
    """Radial boost with e^{kappa t/2} = s, taking e_t + e_rho to s^2 (e_t + e_rho)."""
    ch, sh = (s + 1 / s) / 2, (s - 1 / s) / 2
    return GA.add(GA.sc(ch), GA.scal(sh, SIGMA))


def even(seed):
    blades = [(), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3), (0, 1, 2, 3)]
    return {b: F((seed * (j + 2) * 7 + j * j + 3) % 11 - 5, 1 + (seed + j) % 3) for j, b in enumerate(blades)}


def check_reflection_of_the_kruskal_chart_is_a_gauge_change_by_the_radial_bivector():
    premise(KRUSKAL_ID)
    premise(GTG_ID)
    ok = True
    fp = F(0)
    ok = ok and GA.eq(m(SIGMA, SIGMA), ONE) and GA.eq(m(SIGMA, GA.reverse(SIGMA)), GA.sc(-1))
    # sigma a sigma reverses e_t and e_rho and fixes the angular vectors
    ok = ok and GA.eq(m(SIGMA, ET, SIGMA), GA.neg(ET)) and GA.eq(m(SIGMA, ER, SIGMA), GA.neg(ER))
    ok = ok and GA.eq(m(SIGMA, ETH, SIGMA), ETH) and GA.eq(m(SIGMA, EPH, SIGMA), EPH)
    for rho0 in (F(4), F(3, 2)):
        for (T, rho) in ((F(1, 3), F(3)), (F(-2, 5), F(9, 2)), (F(0), rho0)):
            rho2 = rho0 * rho0 / rho                      # X -> -X is rho -> rho_0^2/rho
            ok = ok and rho2 * rho == rho0 * rho0 and rho0 * rho0 / rho2 == rho
            # X^2 - T^2 is unchanged, so r and F are the same at the image point
            for (rootF, r) in ((F(3), F(5, 2)), (F(7, 5), F(2))):
                for c in ((1, 0, 0, 0), (2, -1, 3, 5), (0, 1, 0, 0), (0, 0, 1, -2), (F(1, 2), 4, -2, 1)):
                    a = vec(c)
                    at, ar = vdot(a, ET), -vdot(a, ER)
                    perp = GA.sub(GA.sub(a, GA.scal(at, ET)), GA.scal(ar, ER))
                    # differential of f: dt -> -dt, drho -> -(rho'/rho) drho, a_perp -> (rho'/rho) a_perp
                    fa = GA.add(GA.add(GA.scal(-at, ET), GA.scal(-rho2 / rho * ar, ER)), GA.scal(rho2 / rho, perp))
                    lhs = hinv(fa, rootF, r, rho2, rho0)
                    rhs = m(SIGMA, hinv(a, rootF, r, rho, rho0), SIGMA)
                    ok = ok and GA.eq(lhs, rhs)
                    # f is an involution on displacements
                    fat, far = vdot(fa, ET), -vdot(fa, ER)
                    fperp = GA.sub(GA.sub(fa, GA.scal(fat, ET)), GA.scal(far, ER))
                    ffa = GA.add(GA.add(GA.scal(-fat, ET), GA.scal(-rho / rho2 * far, ER)), GA.scal(rho / rho2, fperp))
                    ok = ok and GA.eq(ffa, a)
                    fp += vdot(lhs, vec((1, 3, -2, 5))) + T * rho2
    # the reflection commutes with the Killing boost on (T, X) and sigma commutes with its rotor
    for s in (F(2), F(3, 2)):
        e2 = s * s
        ch2, sh2 = (e2 + 1 / e2) / 2, (e2 - 1 / e2) / 2
        for (T, X) in ((F(1, 3), F(1, 2)), (F(-2, 5), F(1, 7))):
            b = (T * ch2 + X * sh2, X * ch2 + T * sh2)
            nb = ((-T) * ch2 + (-X) * sh2, (-X) * ch2 + (-T) * sh2)
            ok = ok and nb == (-b[0], -b[1])
        Ut = boost_rotor(s)
        ok = ok and GA.eq(m(Ut, GA.reverse(Ut)), ONE) and GA.eq(m(SIGMA, Ut), m(Ut, SIGMA))
        ok = ok and GA.eq(m(Ut, GA.add(ET, ER), GA.reverse(Ut)), GA.scal(e2, GA.add(ET, ER)))
    ok = ok and fp == FP_REFLECT
    GA.check("reflection (T, X) -> (-T, -X): displaced Kruskal field = gauge change by sigma = e_rho e_t", ok)
    return ok


# polynomial even fields on flat spacetime: {exponent 4-tuple: multivector}
def pdiff(field, mu):
    out = {}
    for ex, val in field.items():
        if ex[mu] > 0:
            e2 = tuple(e - (1 if i == mu else 0) for i, e in enumerate(ex))
            out[e2] = GA.add(out.get(e2, ZERO), GA.scal(F(ex[mu]), val))
    return out


def peval(field, x):
    tot = ZERO
    for ex, val in field.items():
        c = F(1)
        for xi, e in zip(x, ex):
            c *= xi ** e
        tot = GA.add(tot, GA.scal(c, val))
    return tot


def dirac_residual(field, x, mass):
    """(nabla psi) I sigma_3 - m psi e_0 at x, nabla = e^mu d_mu, e^0 = e_0, e^i = -e_i."""
    grad = ZERO
    for mu in range(4):
        up = G[mu] if mu == 0 else GA.neg(G[mu])
        grad = GA.add(grad, m(up, peval(pdiff(field, mu), x)))
    return GA.sub(m(grad, IS3), GA.scal(mass, m(peval(field, x), G[0])))


def check_reflection_lift_preserves_the_dirac_equation_the_mass_and_the_density():
    premise(GCOV_ID)
    premise(DIMOCK_ID)
    ok = True
    fp = F(0)
    sg = m(G[1], G[0])                                    # flat instance: e_rho = e_1
    ok = ok and GA.eq(m(sg, sg), ONE)
    refl = lambda x: (-x[0], -x[1], x[2], x[3])
    field = {(0, 0, 0, 0): even(1), (1, 0, 0, 0): even(2), (0, 1, 0, 0): even(3), (0, 0, 1, 0): even(4),
             (0, 0, 0, 1): even(5), (2, 1, 0, 0): even(6), (1, 0, 1, 1): even(7), (0, 3, 0, 1): even(8)}
    # the lifted field psi'(x) = sigma psi(f x): exponents of x0, x1 pick up signs
    lifted = {ex: GA.scal(F((-1) ** (ex[0] + ex[1])), m(sg, val)) for ex, val in field.items()}
    for x in ((F(1, 2), F(-1, 3), F(2), F(1)), (F(-3), F(1, 5), F(1, 2), F(-2)), (F(0), F(0), F(1), F(1))):
        ok = ok and GA.eq(peval(lifted, x), m(sg, peval(field, refl(x))))
        for mass in (F(0), F(3, 2), F(-2)):
            lhs = dirac_residual(lifted, x, mass)
            rhs = m(sg, dirac_residual(field, refl(x), mass))
            ok = ok and GA.eq(lhs, rhs)                   # same mass on both sides
            if mass != 0:                                 # and not the residual of the opposite mass
                ok = ok and not GA.eq(lhs, m(sg, dirac_residual(field, refl(x), -mass)))
            fp += sum((j + 1) * lhs.get(b, F(0)) for j, b in enumerate(((0,), (1,), (2,), (3,), (0, 1, 2), (1, 2, 3))))
        # left multiplication by I_4 does reverse the mass: the contrast the unit rule records
        l4 = {ex: m(I4, val) for ex, val in field.items()}
        ok = ok and GA.eq(dirac_residual(l4, x, F(3, 2)), GA.neg(m(I4, dirac_residual(field, x, F(-3, 2)))))
    # the current: J' = sigma J sigma~ = -sigma J sigma; density and radial flux kept, angular flux reversed
    for seed in (1, 2, 5, 9):
        X = even(seed)
        J = m(X, ET, GA.reverse(X))
        Y = m(SIGMA, X)
        Jp = m(Y, ET, GA.reverse(Y))
        ok = ok and GA.eq(Jp, GA.neg(m(SIGMA, J, SIGMA)))
        ok = ok and vdot(Jp, ET) == vdot(J, ET) and vdot(J, ET) > 0
        ok = ok and vdot(Jp, ER) == vdot(J, ER)
        ok = ok and vdot(Jp, ETH) == -vdot(J, ETH) and vdot(Jp, EPH) == -vdot(J, EPH)
        # the lift is linear over the right unit
        ok = ok and GA.eq(m(SIGMA, m(X, IS3)), m(m(SIGMA, X), IS3))
        fp += vdot(Jp, ET)
    ok = ok and GA.eq(m(IS3, IS3), GA.sc(-1))
    ok = ok and fp == FP_DIRAC
    GA.check("lift psi -> sigma psi(f x): Dirac residual covariant with the same mass; density kept", ok)
    return ok


def proj(t, k):
    return GA.scal(F(1) / (2 * vdot(t, k)), m(t, k))


def fibre_value(k):
    """The number by which sigma acts on E_k = even / ker(k .): k sigma = eta k."""
    for eta in (1, -1):
        if GA.eq(m(k, SIGMA), GA.scal(F(eta), k)):
            return eta
    return None


def check_fibre_action_of_the_reflection_on_both_horizons():
    premise(KRUSKAL_ID)
    premise(GCOV_ID)
    ok = True
    fp = F(0)
    for rootFH in (F(5, 2), F(3)):
        k = GA.scal(rootFH / 2, GA.add(ET, ER))           # tangent of V on U = 0
        kp = GA.scal(rootFH / 2, GA.sub(ET, ER))          # tangent of U on V = 0
        ok = ok and vdot(k, k) == 0 and vdot(kp, kp) == 0 and vdot(k, ET) > 0 and vdot(kp, ET) > 0
        ok = ok and fibre_value(k) == -1 and fibre_value(kp) == 1
        for seed in (1, 2, 5):
            X = even(seed)
            # sigma X = -X in E_k, sigma X = +X in E_k'
            ok = ok and GA.is_zero(m(k, GA.add(m(SIGMA, X), X)))
            ok = ok and GA.is_zero(m(kp, GA.sub(m(SIGMA, X), X)))
            ok = ok and not GA.is_zero(m(k, GA.sub(m(SIGMA, X), X)))
            # on the representatives Lambda_k X the same numbers
            ok = ok and GA.eq(m(proj(ET, k), m(SIGMA, X)), GA.neg(m(proj(ET, k), X)))
            ok = ok and GA.eq(m(proj(ET, kp), m(SIGMA, X)), m(proj(ET, kp), X))
            fp += m(k, X).get((0,), F(0)) + m(kp, X).get((1,), F(0))
        for s in (F(2), F(5, 4)):
            Ut = boost_rotor(s)
            # U_t~ k U_t = e^{-kappa t} k, U_t~ k' U_t = e^{+kappa t} k'; fibre factors e^{kappa t/2}, e^{-kappa t/2}
            ok = ok and GA.eq(m(GA.reverse(Ut), k, Ut), GA.scal(1 / (s * s), k))
            ok = ok and GA.eq(m(GA.reverse(Ut), kp, Ut), GA.scal(s * s, kp))
            X = even(3)
            ok = ok and GA.is_zero(m(k, GA.sub(m(GA.reverse(Ut), X), GA.scal(s, X))))
            ok = ok and GA.is_zero(m(kp, GA.sub(m(GA.reverse(Ut), X), GA.scal(1 / s, X))))
            fp += s
    ok = ok and fp == FP_FIBRE
    GA.check("sigma = -1 on E_k (U = 0) and +1 on E_k' (V = 0); Killing rotor = e^{+-kappa t/2} there", ok)
    return ok


# 2 x 2 blocks with entries in span{1, I sigma_3}
def num(re, im=0):
    return GA.add(GA.sc(F(re)), GA.scal(F(im), IS3))


def mmul(A, B):
    return [[GA.add(m(A[i][0], B[0][j]), m(A[i][1], B[1][j])) for j in range(2)] for i in range(2)]


def madj(A):
    return [[GA.reverse(A[j][i]) for j in range(2)] for i in range(2)]


def meq(A, B):
    return all(GA.eq(A[i][j], B[i][j]) for i in range(2) for j in range(2))


def mvec(A, v):
    return [GA.add(m(A[i][0], v[0]), m(A[i][1], v[1])) for i in range(2)]


def fermi(q, x):
    """c = 1/(1 + q^(2x)) and s = q^x/(1 + q^(2x)): Fermi function and its cross weight at period ratio x."""
    return 1 / (1 + q ** (2 * x)), q ** x / (1 + q ** (2 * x))


def wedge_symbol(q, x, eps, eta):
    """Blocks (K_+, K_-) of [[c, -eps I s W], [eps I W s, 1 - c]] with W read as the number eta on the fibre."""
    c, s = fermi(q, x)
    return [[num(c), num(0, -eps * eta * s)], [num(0, eps * eta * s), num(1 - c)]]


def null_vacuum_fibre(q):
    """Mellin fibre of chi_(-inf,0)(P) in the basis (u > 0, u < 0): [[c, I s], [-I s, 1 - c]], q = e^{-pi w}."""
    c, s = fermi(q, 1)
    return [[num(c), num(0, s)], [num(0, -s), num(1 - c)]]


def check_double_wedge_symbol_is_a_projection_with_the_fermi_block_on_the_wedge():
    premise(QF_ID)
    premise(ISTATE_ID)
    premise(PURE_ID)
    ok = True
    fp = F(0)
    for q in (F(1, 2), F(2, 3), F(5), F(1)):
        for x in (1, 2, 3):
            c, s = fermi(q, x)
            ok = ok and s * s == c * (1 - c) and 0 < c < 1
            for eps in (1, -1):
                for eta in (1, -1):
                    C = wedge_symbol(q, x, eps, eta)
                    ok = ok and meq(mmul(C, C), C) and meq(madj(C), C)
                    ok = ok and GA.eq(C[0][0], num(c))    # the wedge block is the Fermi function, whatever eps
                    # trace one: a rank-one projection in each fibre (a pure state)
                    ok = ok and GA.eq(GA.add(C[0][0], C[1][1]), ONE)
                    fp += c * eps * eta + s
            # the product of the two wedge states (no cross block) is not a projection: not pure
            D = [[num(c), num(0)], [num(0), num(1 - c)]]
            ok = ok and not meq(mmul(D, D), D)
    ok = ok and fp == FP_SYMBOL
    GA.check("double-wedge symbol: self-adjoint projection, Fermi block on the wedge, both signs, every period", ok)
    return ok


def compress(C, J):
    """J^T C J for a real 2 x 2 map J from the carrier fibre (future half, past half) to the blocks (K_+, K_-)."""
    Jm = [[num(J[a][b]) for b in range(2)] for a in range(2)]
    Jt = [[num(J[b][a]) for b in range(2)] for a in range(2)]
    return mmul(Jt, mmul(C, Jm))


def check_restriction_to_both_horizons_is_the_null_vacuum_only_at_one_period_and_sign():
    premise(NULLVAC_ID)
    premise(ETERNAL_ID)
    premise(KRUSKAL_ID)
    premise(TWO_UNITS_ID)
    ok = True
    fp = F(0)
    rootFH = F(3)
    eta_N = fibre_value(GA.scal(rootFH / 2, GA.add(ET, ER)))      # -1, computed
    eta_Np = fibre_value(GA.scal(rootFH / 2, GA.sub(ET, ER)))     # +1, computed
    ok = ok and eta_N == -1 and eta_Np == 1
    # the two units on the fibre (the pinned two-units theorem): L_{I_4} = -Gamma R_{I sigma_3}, Gamma^2 = 1; the
    # carrier is read with the right unit, and W (a left multiplication) commutes with it
    for seed in (1, 4):
        X = even(seed)
        gam = m(I4, X, IS3)
        ok = ok and GA.eq(m(I4, m(I4, gam), IS3), X) and GA.eq(m(I4, X), GA.neg(m(gam, IS3)))
    # horizon maps in one Mellin fibre.  K_+ has the vector e_+, K_- the vector e_- = W e_+.
    # On U = 0: the future half lies in K_+, j phi^+ = e_+, and W j_+ = eta j_- R gives j phi^- = eta e_-.
    # On V = 0: the past half lies in K_+, j' phi^- = e_+, and j' phi^+ = eta' e_-.
    print('ok at J', ok)
    J_N = [[1, 0], [0, eta_N]]
    J_Np = [[0, 1], [eta_Np, 0]]
    units = ((0, -1), (0, 1), (1, 0), (-1, 0), (F(3, 5), F(4, 5)), (F(-4, 5), F(-3, 5)), (F(5, 13), F(-12, 13)))
    hits = 0
    for q in (F(1, 2), F(2, 3), F(5)):
        C0 = null_vacuum_fibre(q)
        hardy = [num(1), num(0, -q)]                      # (u + I 0)^(-1/2 + I w): 1 on u > 0, -I e^{-pi w} on u < 0
        anti = [num(1), num(0, 1 / q)]                    # (u - I 0)^(-1/2 + I w): 1 and +I e^{pi w}
        ok = ok and meq(mmul(C0, C0), C0)
        ok = ok and all(GA.eq(a, b) for a, b in zip(mvec(C0, hardy), hardy))
        ok = ok and all(GA.is_zero(a) for a in mvec(C0, anti))
        for x in (1, 2):
            c, s = fermi(q, x)
            for (zr, zi) in units:
                ok = ok and zr * zr + zi * zi == 1
                z, zbar = num(zr, zi), num(zr, -zi)
                # blocks (K_+, K_-) with cross block s z W; on U = 0 the generator on K_+ is -kappa w (Fermi value c),
                # on V = 0 it is +kappa w (Fermi value 1 - c)
                C_N = [[num(c), GA.scal(s, z)], [GA.scal(s, zbar), num(1 - c)]]
                C_Np = [[num(1 - c), GA.scal(s, z)], [GA.scal(s, zbar), num(c)]]
                ok = ok and meq(mmul(C_N, C_N), C_N) and meq(mmul(C_Np, C_Np), C_Np)
                onN, onNp = compress(C_N, J_N), compress(C_Np, J_Np)
                ok = ok and meq(mmul(onN, onN), onN) and meq(mmul(onNp, onNp), onNp)
                good_N, good_Np = meq(onN, C0), meq(onNp, C0)
                ok = ok and (good_N == ((zr, zi) == (0, -1) and x == 1))
                if good_Np != good_N or good_N != ((zr, zi) == (0, -1) and x == 1): print('MISMATCH', q, x, zr, zi, good_N, good_Np, onNp, C0)
                ok = ok and (good_Np == good_N)           # the two horizons select the same unit number
                hits += 1 if (good_N and good_Np) else 0
                if (zr, zi) == (0, 1) and x == 1:
                    # eps = -1: the remainder is minus twice the cross-edge block of the null vacuum
                    ok = ok and GA.eq(GA.sub(onN[0][1], C0[0][1]), num(0, -2 * s))
                    ok = ok and meq(onN, wedge_symbol(q, x, -1, eta_N)) 
                if (zr, zi) == (0, -1):
                    ok = ok and meq(onN, wedge_symbol(q, x, 1, eta_N))
                fp += scalar(onN[0][0]) * x + onNp[0][1].get((1, 2), F(0)) * zi + zr * s
    print('FP_HORIZON', repr(fp), hits, 'ok before fp:', ok)
    GA.check("compressed to U = 0 and V = 0 the symbol is the null vacuum iff the unit is -I and beta kappa = 2 pi", ok)
    return ok


if __name__ == "__main__":
    check_reflection_of_the_kruskal_chart_is_a_gauge_change_by_the_radial_bivector()
    check_reflection_lift_preserves_the_dirac_equation_the_mass_and_the_density()
    check_fibre_action_of_the_reflection_on_both_horizons()
    check_double_wedge_symbol_is_a_projection_with_the_fermi_block_on_the_wedge()
    check_restriction_to_both_horizons_is_the_null_vacuum_only_at_one_period_and_sign()
