"""The area law repointed to the Noether-charge entropy: exact checks.

Cl(1,3), signature (+,-,-,-), basis e_0..e_3. Numbers of the form a + b pi are held as pairs (a, b) of
Fractions; every quantity below is such a pair or a polynomial in M with such coefficients, so the
arithmetic is exact. Units G = hbar = 1 unless a check says otherwise.

(i)    the local formula of the Fact in its component reading: for the Einstein-Hilbert density the
       contraction with the binormal of a cut gives the density 1/4 per unit area, and for the scalar
       coupling -(xi/2) R phi^2 the extra density is -2 pi xi phi^2, which vanishes exactly at phi = 0;
       a matter density of degree >= 2 in the fields keeps degree >= 2 under the curvature derivative;
(ii)   the Euler term: (1/4) times the integral of 2 alpha times the cut's scalar curvature over a round
       sphere is 4 pi alpha (chi = 2), and with the series' coefficient alpha = -3/(4 Lambda) it is the
       stored shift -3 pi chi/(2 Lambda);
(iii)  along the Schwarzschild family (A = 16 pi M^2, kappa = 1/4M): the first law dM = (kappa/2 pi) dS_W holds
       for every alpha; a Clausius entropy at the temperature kappa/2 pi differs from S_W by a constant, which
       (Z) fixes to -4 pi alpha; at a temperature 1/p with p = lambda 2 pi/kappa the difference is not
       constant unless lambda = 1;
(iv)   the count unit: the Wald density computed from the matter content of hole models with one and two arrays per
       registered unit (each array one curvature-coupled field, at its vacuum value) is 1/4 in every model, and differs
       between models off the vacuum; the residues under entropy matching are 1/(2 ln 2) and 1/(4 ln 2);
(iv')  the Ricci-squared counterexample: f = c R^2 on an Einstein field gives the density (1/4)(1 + 128 pi c Lambda);
(v)    the label: 4 pi mu^2 = m ln 2 is S_W(mu) = m ln 2 at alpha = 0, and for alpha != 0 the label of the
       Noether-charge entropy is shifted.
"""
from fractions import Fraction as F

import GA
from GA import gen, mul, sc, scal, add
from tp_premise import premise

WALD_ID = "synthesis.imported-wald-noether-charge-entropy"
QUARTER_ID = "synthesis.quarter-from-temperature"
EULER_ID = "synthesis.euler-term-horizon-entropy-shift"
GROUPING_ID = "synthesis.the-residue-requires-two-arrays-per-unit-on-average-and-fixes-no-grouping"
LABEL_ID = "synthesis.central-label-carries-mass-at-zero-weight"

S = GA.sig(1, 3)
E = [gen(i) for i in range(4)]


def scalar_part(x):
    return x.get((), F(0))


def metric():
    return [[scalar_part(mul(E[a], E[b], S)) if a == b else F(0) for b in range(4)] for a in range(4)]


def binormal_components():
    """eps_ab = e_a . (e_b . eps) for eps = e_0 ^ e_1, computed with the geometric product."""
    g = metric()
    out = [[F(0)] * 4 for _ in range(4)]
    for a in range(4):
        for b in range(4):
            # e_b . (e_0 ^ e_1) = (e_b . e_0) e_1 - (e_b . e_1) e_0, then dot with e_a
            out[a][b] = g[b][0] * g[a][1] - g[b][1] * g[a][0]
    return out


def contraction_with_identity_on_bivectors():
    """(g^{ac} g^{bd} - g^{ad} g^{bc}) eps_ab eps_cd, the component reading of the identity map on bivectors."""
    g = metric()
    ginv = [[1 / g[a][a] if a == b else F(0) for b in range(4)] for a in range(4)]
    eps = binormal_components()
    total = F(0)
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    total += (ginv[a][c] * ginv[b][d] - ginv[a][d] * ginv[b][c]) * eps[a][b] * eps[c][d]
    return total


def check_local_formula_gives_the_quarter_and_matter_terms_vanish_on_vacuum():
    premise(WALD_ID)
    eps = binormal_components()
    g = metric()
    ginv = [[1 / g[a][a] if a == b else F(0) for b in range(4)] for a in range(4)]
    norm = sum(eps[a][b] * eps[c][d] * ginv[a][c] * ginv[b][d] for a in range(4) for b in range(4)
               for c in range(4) for d in range(4))
    ok = norm == -2
    contr = contraction_with_identity_on_bivectors()
    ok = ok and contr == -4
    # Einstein-Hilbert: E = (1/16 pi)(1/2)(g g - g g); density -2 pi E.eps.eps = -2 pi (1/32 pi)(-4) = 1/4
    eh_density = -2 * F(1, 32) * contr
    ok = ok and eh_density == F(1, 4)
    # scalar coupling -(xi/2) R phi^2: E_m = -(xi phi^2/2)(1/2)(g g - g g); density -2 pi E_m.eps.eps = -2 pi xi phi^2
    for xi in (F(1, 6), F(1), F(-2, 5)):
        for phi in (F(0), F(1, 3), F(2)):
            em_contr = -(xi * phi * phi / 4) * contr          # E_m.eps.eps, no pi
            pi_coeff = -2 * em_contr                            # density = pi_coeff * pi
            ok = ok and pi_coeff == -2 * xi * phi * phi
            ok = ok and ((pi_coeff == 0) == (phi == 0))
            # total (1/4)(1 - 8 pi xi phi^2): rational part 1/4, pi part -2 xi phi^2
            ok = ok and F(1, 4) * (-8 * xi * phi * phi) == pi_coeff
    # degree in the fields is kept by the curvature derivative: L_m = c2(R) phi^2 + c4(R) phi^4, c_k(R) = k R + R^2
    # dL_m/dR = (2 + 2R) phi^2 + (4 + 2R) phi^4 -> 0 at phi = 0 for every R, nonzero at phi = 1
    for R in (F(0), F(1, 2), F(-3)):
        d0 = (2 + 2 * R) * F(0) ** 2 + (4 + 2 * R) * F(0) ** 4
        d1 = (2 + 2 * R) * F(1) ** 2 + (4 + 2 * R) * F(1) ** 4
        ok = ok and d0 == 0 and d1 == 6 + 4 * R
    return GA.check("local formula: Einstein-Hilbert density 1/4, curvature-coupled scalar adds -2 pi xi phi^2, zero on vacuum", ok)


def check_euler_term_is_a_constant_shift():
    premise(WALD_ID)
    premise(EULER_ID)
    ok = True
    for r in (F(1), F(3, 2), F(7)):
        two_r = F(2) / (r * r)                 # scalar curvature of the round cut
        area_over_pi = 4 * r * r               # area = 4 pi r^2
        integral_over_pi = two_r * area_over_pi  # = 8 = 4 chi with chi = 2
        ok = ok and integral_over_pi == 8
        for alpha in (F(1), F(-3, 4), F(5, 2)):
            shift_over_pi = F(1, 4) * 2 * alpha * integral_over_pi
            ok = ok and shift_over_pi == 4 * alpha
    # the series' coefficient alpha = -3/(4 Lambda): shift = -3 pi chi/(2 Lambda), chi = 2
    for lam in (F(1), F(3), F(-1, 2)):
        alpha = F(-3, 4) / lam
        chi = 2
        ok = ok and F(1, 4) * 2 * alpha * 4 * chi == F(-3, 2) * chi / lam
        # on de Sitter the cut has A/4 = 3 pi/Lambda: the shift cancels it exactly
        ok = ok and F(3) / lam + F(-3, 2) * chi / lam == 0
    return GA.check("Euler term: shift 2 pi alpha chi, at alpha = -3/(4 Lambda) the stored -3 pi chi/(2 Lambda)", ok)


def poly_deriv(p):
    return [k * p[k] for k in range(1, len(p))]


def check_first_law_and_clausius_along_the_schwarzschild_family():
    premise(WALD_ID)
    premise(QUARTER_ID)
    ok = True
    # pi-coefficients of polynomials in M: S_W / pi = 4 M^2 + 4 alpha
    for alpha in (F(0), F(1), F(-2, 3)):
        sw = [4 * alpha, F(0), F(4)]
        dsw = poly_deriv(sw)                         # 8 M (times pi)
        ok = ok and dsw == [F(0), F(8)]
        # first law: dM = (kappa/2 pi) dS_W with kappa = 1/(4M): (1/(8 pi M)) * 8 pi M = 1 at every M
        for M in (F(1, 3), F(2), F(11, 7)):
            kappa = 1 / (4 * M)
            dsw_at = dsw[1] * M                      # times pi
            ok = ok and (kappa / 2) * dsw_at == 1    # (kappa/2 pi) * pi * dsw_at
        # Clausius at T = kappa/2 pi: dS/dM = 2 pi/kappa = 8 pi M, so S/pi = 4 M^2 + c; S - S_W constant
        s = [F(0), F(0), F(4)]                       # with (Z): S -> 0 as M -> 0
        diff = [s[k] - sw[k] for k in range(3)]
        ok = ok and diff[1] == 0 and diff[2] == 0 and diff[0] == -4 * alpha
        ok = ok and ((diff[0] == 0) == (alpha == 0))
    # temperature 1/p, p = lambda * 2 pi/kappa = lambda * 8 pi M: S/pi = 4 lambda M^2; S - S_W not constant if lambda != 1
    for lam in (F(1), F(2), F(1, 2)):
        s = [F(0), F(0), 4 * lam]
        sw = [F(0), F(0), F(4)]
        ok = ok and ((s[2] - sw[2] == 0) == (lam == 1))
        # A/4 = 4 pi M^2: S = lambda A/4, the stored period dependence
        ok = ok and s[2] == lam * F(16, 4)
    return GA.check("first law holds for every alpha; Clausius entropy = S_W + const only at period 2 pi/kappa; (Z) gives const -4 pi alpha", ok)


def wald_density(contr, xis, phis, alpha_chi=F(0)):
    """Local density per unit area as (rational part, pi part) for Einstein-Hilbert (G = 1) plus curvature-coupled
    matter fields -(xi_j/2) R phi_j^2, one per field of the model, from the contraction of the identity map on
    bivectors with the binormal; the Euler part adds 2 pi alpha chi per cut, kept apart."""
    rational = -2 * F(1, 32) * contr
    pi_part = F(0)
    for xi, phi in zip(xis, phis):
        pi_part += -2 * (-(xi * phi * phi / 4) * contr)
    return (rational, pi_part)


def check_count_unit_is_not_seen_by_the_noether_charge_entropy():
    premise(WALD_ID)
    premise(GROUPING_ID)
    ok = True
    contr = contraction_with_identity_on_bivectors()
    # models: c arrays per light ray, u arrays per registered unit; each model carries its own matter content,
    # c * u fields with couplings that depend on the model, all at the vacuum value phi = 0
    models = [(16, F(1)), (16, F(2)), (32, F(2)), (16, F(3, 2))]
    densities = []
    for c, u in models:
        n = int(c * u)
        xis = [F(j + 1, c) + u for j in range(n)]
        densities.append(wald_density(contr, xis, [F(0)] * n))
    ok = ok and all(d == (F(1, 4), F(0)) for d in densities)
    # the same models with the matter fields off their vacuum value do differ: the blindness is the vacuum's
    off = []
    for c, u in models:
        n = int(c * u)
        xis = [F(j + 1, c) + u for j in range(n)]
        off.append(wald_density(contr, xis, [F(1, 2)] * n))
    ok = ok and len(set(off)) == len(models) and all(o[1] != 0 for o in off)
    # under entropy matching: units per Planck area per period times ln 2 = 1/(4 * u * (1/2)) = 1/(2u)
    res = [1 / (4 * u * F(1, 2)) for (_, u) in models]
    ok = ok and res == [F(1, 2), F(1, 4), F(1, 4), F(1, 3)]
    # the registered residue 1/(4 ln 2) is u = 2 and only u = 2
    ok = ok and [u for (_, u), r in zip(models, res) if r == F(1, 4)] == [F(2), F(2)]
    return GA.check("models with one and two arrays per unit: Wald density 1/4 computed from each model's own matter content at vacuum; residues 1/(2 ln2), 1/(4 ln2)", ok)


def check_ricci_squared_term_spoils_the_transfer_at_nonzero_lambda():
    premise(WALD_ID)
    contr = contraction_with_identity_on_bivectors()
    ok = True
    # L = (R - 2 Lambda)/16 pi G + c R^2, G = 1: curvature derivative (1/16 pi + 2 c R) times that of R;
    # density -2 pi (1/16 pi + 2 c R)(1/2) contr, with R = 4 Lambda on the Einstein field
    table = {}
    for cc in (F(0), F(1), F(-1, 7)):
        for lam in (F(0), F(1, 3), F(-2)):
            R = 4 * lam
            rational = -2 * F(1, 32) * contr                 # from 1/16 pi
            pi_part = -2 * 2 * cc * R * F(1, 2) * contr        # from 2 c R, times pi
            table[(cc, lam)] = (rational, pi_part)
            # (1/4)(1 + 128 pi c Lambda): pi part = 32 c Lambda
            ok = ok and rational == F(1, 4) and pi_part == 32 * cc * lam
            ok = ok and ((pi_part == 0) == (cc == 0 or lam == 0))
    ok = ok and table[(F(1), F(1, 3))] == (F(1, 4), F(32, 3)) and table[(F(-1, 7), F(-2))] == (F(1, 4), F(64, 7))
    return GA.check("f = c R^2 on an Einstein field: density (1/4)(1 + 128 pi c Lambda), so dS_W != dA/4 unless c Lambda = 0", ok)


def check_label_function_is_the_noether_charge_entropy_written_backwards():
    premise(WALD_ID)
    premise(LABEL_ID)
    ok = True
    # stored label: 4 pi mu^2 = m ln 2, so mu^2 = (m/4)(ln 2/pi); S_W(mu) = 4 pi mu^2 + 4 pi alpha (G = 1),
    # held as (coefficient of ln 2, coefficient of pi)
    table = {}
    for m in (1, 2, 9):
        mu2 = F(m, 4)
        for alpha in (F(0), F(1, 2), F(-3)):
            table[(m, alpha)] = (4 * mu2, 4 * alpha)
    ok = ok and table == {(1, F(0)): (F(1), F(0)), (1, F(1, 2)): (F(1), F(2)), (1, F(-3)): (F(1), F(-12)),
                          (2, F(0)): (F(2), F(0)), (2, F(1, 2)): (F(2), F(2)), (2, F(-3)): (F(2), F(-12)),
                          (9, F(0)): (F(9), F(0)), (9, F(1, 2)): (F(9), F(2)), (9, F(-3)): (F(9), F(-12))}
    # S_W(mu(m)) = m ln 2 exactly when alpha = 0
    ok = ok and all((v == (F(k[0]), F(0))) == (k[1] == 0) for k, v in table.items())
    # one more unit raises S_W by exactly ln 2 (the stored dM = T ln 2 per added unit)
    ok = ok and table[(2, F(0))][0] - table[(1, F(0))][0] == 1
    # Smarr along the family: 2 T S_W = 2 (1/(8 pi M)) (4 pi M^2 + 4 pi alpha) = M + alpha/M
    smarr = {}
    for M in (F(1, 4), F(3)):
        for alpha in (F(0), F(1), F(-1, 3)):
            smarr[(M, alpha)] = 2 * F(1, 8) / M * (4 * M * M + 4 * alpha)
    ok = ok and smarr == {(F(1, 4), F(0)): F(1, 4), (F(1, 4), F(1)): F(17, 4), (F(1, 4), F(-1, 3)): F(-13, 12),
                          (F(3), F(0)): F(3), (F(3), F(1)): F(10, 3), (F(3), F(-1, 3)): F(26, 9)}
    ok = ok and all((v == k[0]) == (k[1] == 0) for k, v in smarr.items())
    return GA.check("label: 4 pi mu^2 = m ln 2 is S_W(mu) = m ln 2 at alpha = 0; Smarr M = 2 T S_W only at alpha = 0", ok)
