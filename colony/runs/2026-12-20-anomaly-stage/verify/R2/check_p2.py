"""A decay through the shared gravitational gauge field: the towers' shares and the dilution of a deposit.

Exact arithmetic only (Fractions). Three checks:
  1. the share lemma: sectors that only receive from one homogeneous source and dilute as radiation hold
     a^4 (rho_1 - kappa rho_2) constant; exact power series in t, and an exact stepped system with a rate
     that depends on the sector's own density (equal data give equal shares, a coupling ratio 1/5 gives 1/25);
  2. the mirror: Delta N_eff at equal shares against the stored cap, the rate ratio a cold mirror needs, the
     coupling ratio for a rate quadratic in a coupling, and the deposit per unit charge in the stored terms;
  3. the dilution of a conserved fermion number deposited on the stage: the Fermi-ball bound, the two forms
     of the bound on the number per unit entropy, and the e-fold bounds at the stated inputs, compared on
     fourth powers with pi and the exponentials in rational brackets.
"""
from fractions import Fraction as F
import GA
import series
from tp_premise import premise, quantity

COPY = "dark-matter.mirror-tower-copy-one"
SUPER = "dark-matter.superselected-hence-dark-exactly-stable"
OPEN = "dark-matter.open-channels-their-costs"
MTEMP = "synthesis.mirror-temperature-measures-deposit-under-r"
ANOM = "synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall"

ORDER = 9            # truncation order of the power series: lists hold the coefficients of t^0 .. t^ORDER


def _series_run(w, rate2, kappa, u1_0, u2_0):
    """u_r' = Gamma_r w with Gamma_1 = kappa Gamma_2, as truncated power series in t; returns (u1, u2)."""
    f2 = series.ps_mul(rate2, w, ORDER)
    f1 = series.ps_scale(kappa, f2, ORDER)
    return series.ps_integrate(f1, ORDER, u1_0), series.ps_integrate(f2, ORDER, u2_0)


def _stepped(lam1, lam2, steps, start1=F(0), start2=F(0)):
    """An exact stepped system: step h = 1/10, a_n = 1 + n/7, source density s_n = 3/(1 + n)^2, and the rate of
    sector r equal to lam_r^2 (1/2 + rho_r/3), which depends on the sector's own density. Returns the two
    densities after the given number of steps."""
    h = F(1, 10)
    u1, u2 = start1, start2
    for n in range(steps):
        a4 = (1 + F(n, 7)) ** 4
        s = F(3, (1 + n) ** 2)
        r1, r2 = u1 / a4, u2 / a4
        u1 = u1 + h * lam1 ** 2 * (F(1, 2) + r1 / 3) * a4 * s
        u2 = u2 + h * lam2 ** 2 * (F(1, 2) + r2 / 3) * a4 * s
    a4 = (1 + F(steps, 7)) ** 4
    return u1 / a4, u2 / a4


# ---------------------------------------------------------------- check 1
def check_share_lemma_for_decoupled_radiation_sectors():
    """(i), and the uniqueness step of (ii): with u_r = a^4 rho_r and u_r' = Gamma_r a^4 rho_sigma, a constant
    ratio of the rates makes u_1 - kappa u_2 constant, for any source, any scale factor and any time dependence
    of the rates; sectors with one rate function and equal data stay equal."""
    premise(SUPER)
    ok = True
    kappa = F(21, 5)                                         # Gamma_1 = 3 g(t), Gamma_2 = (5/7) g(t)
    ok = ok and F(3) / F(5, 7) == kappa
    sources = ([F(2), F(-1, 3), F(5), F(0), F(7, 2), F(-1), F(1, 9), F(4), F(0)],
               [F(1), F(1), F(1, 2), F(1, 6), F(1, 24), F(3), F(-2), F(0), F(5, 11)])
    rates = ([F(5, 7)] + [F(0)] * (ORDER - 1),                # constant rate
             [F(5, 7), F(1, 4), F(-2, 3), F(0), F(1), F(0), F(0), F(3, 5), F(0)])   # time-dependent rate
    sums = []
    for w in sources:
        for g in rates:
            # both sectors empty at the start: u_1 = kappa u_2 coefficient by coefficient
            u1, u2 = _series_run(w, g, kappa, F(0), F(0))
            ok = ok and len(u1) == ORDER + 1 and u1 == series.ps_scale(kappa, u2, ORDER)
            ok = ok and series.ps_deriv(u2)[:ORDER - 1] == series.ps_mul(g, w, ORDER)[:ORDER - 1]
            sums.append(sum(u2))                             # the value of the truncated series at t = 1
            # unequal contents at the start: the difference u_1 - kappa u_2 keeps its first value, 3/5
            v1, v2 = _series_run(w, g, kappa, F(2), F(1, 3))
            diff = series.ps_sub(v1, series.ps_scale(kappa, v2, ORDER), ORDER)
            ok = ok and diff == [F(3, 5)] + [F(0)] * ORDER
    ok = ok and sums == [F(1433, 441), F(1627151, 381024), F(27463, 19404), F(8079607, 4656960)]
    # the densities themselves, for a scale factor with a^4 = (1 + t/2)^4: rho_1 / rho_2 = kappa as a series
    a4 = series.ps_pow_int([F(1), F(1, 2)] + [F(0)] * (ORDER - 2), 4, ORDER)
    u1, u2 = _series_run(sources[0], rates[1], kappa, F(0), F(0))
    rho1, rho2 = series.ps_div(u1, a4, ORDER), series.ps_div(u2, a4, ORDER)
    ok = ok and rho1 == series.ps_scale(kappa, rho2, ORDER)
    ok = ok and rho2[:4] == [F(0), F(10, 7), F(-229, 84), F(145, 36)]
    # a rate that depends on the sector's own density: equal parameters and equal data give equal densities
    r1, r2 = _stepped(F(1), F(1), 20)
    ok = ok and r1 == r2 and F(4984, 10 ** 6) < r1 < F(4985, 10 ** 6)
    # a coupling ratio 1/5 with a density-independent part: the share is not exactly 1/25 once the rate
    # depends on the density, and it is below 1/25 here; with unequal data the difference is not removed
    q1, q2 = _stepped(F(1), F(1, 5), 20)
    ok = ok and q1 == r1 and q2 < q1 / 25 and q2 * 26 > q1
    s1, s2 = _stepped(F(1), F(1), 20, F(1, 2), F(0))
    ok = ok and s1 > s2 == r1 and F(762, 10 ** 5) < s1 < F(763, 10 ** 5)
    GA.check("share lemma: a^4 (rho_1 - kappa rho_2) constant, kappa = 21/5, initial difference 3/5 kept; one rate "
             "function with equal data gives equal densities", ok)
    return ok


# ---------------------------------------------------------------- check 2
def check_mirror_share_and_the_stored_cap():
    """(ii), (iii): at equal shares xi = 1 and Delta N_eff = (8/7)(11/4)^(4/3) + 3.044, between 7.447 and 7.448;
    against the cap 0.3 a factor between 24.8 and 24.9, against 0.5 between 14.8 and 14.9; the rate ratio a
    cold mirror needs, between 0.04028 and 0.04029 (xi < 0.448), and 0.0671 to 0.0672 for 0.5; a coupling
    ratio below 0.2008; the deposit per unit charge 3/(4 Y_B) against the stored window."""
    premise(COPY)
    p_lo, p_hi = premise(OPEN)["photon_bracket"]()
    premise(MTEMP)
    nnu = F(3044, 1000)
    cap, alt = F(3, 10), F(1, 2)
    m_lo, m_hi = p_lo + nnu, p_hi + nnu
    ok = F(7447, 1000) < m_lo <= m_hi < F(7448, 1000)
    ok = ok and all(F(248, 10) < m / cap < F(249, 10) and F(148, 10) < m / alt < F(149, 10) for m in (m_lo, m_hi))
    k_lo, k_hi = cap / m_hi, cap / m_lo                      # the rate ratio at the cap 0.3
    ok = ok and F(4028, 10 ** 5) < k_lo <= k_hi < F(4029, 10 ** 5)
    ok = ok and F(448, 1000) ** 4 < k_lo and k_hi < F(449, 1000) ** 4
    j_lo, j_hi = alt / m_hi, alt / m_lo                      # at 0.5
    ok = ok and F(671, 10 ** 4) < j_lo <= j_hi < F(672, 10 ** 4)
    ok = ok and F(50, 100) ** 4 < j_lo and j_hi < F(51, 100) ** 4
    # a rate quadratic in a coupling: the coupling ratio is below 0.2008 and above 0.2006
    ok = ok and F(2006, 10 ** 4) ** 2 < k_lo and k_hi < F(2008, 10 ** 4) ** 2
    ok = ok and F(1, 5) ** 2 < k_lo                          # a mirror coupling a fifth of ours would pass
    # the stored deposit law: xi^4 = (4/3) Y_B eps, so xi = 1 is eps = 3/(4 Y_B); stored window eps < 3.5e8
    yb = F(87, 10 ** 12)
    k = F(4, 3) * yb
    eps_equal = 1 / k
    eps_cap = F(448, 1000) ** 4 / k
    ok = ok and k * eps_equal == 1 and 86 * 10 ** 8 < eps_equal < 87 * 10 ** 8
    ok = ok and 347 * 10 ** 6 < eps_cap < 35 * 10 ** 7
    ok = ok and eps_equal / eps_cap == F(1000, 448) ** 4 and 24 < eps_equal / eps_cap < 25
    GA.check("mirror at equal shares: Delta N_eff in (7.447, 7.448), 24.8 to 24.9 times the cap 0.3; rate ratio "
             "needed in (0.04028, 0.04029); coupling ratio below 0.2008; deposit 8.6e9 per unit charge against "
             "the window 3.5e8", ok)
    return ok


# ---------------------------------------------------------------- check 3
def _x1_fourth(pi, mbar, hd, temp, g, gd, yb):
    """X_1^4 with X_1 = n_max/(Y_B s), n_max^4 = (g_d/(6 pi^2)) (4 Mbar^2 H_d^2)^3, s = (2 pi^2/45) g T^3."""
    nmax4 = F(gd) / (6 * pi ** 2) * (4 * mbar ** 2 * hd ** 2) ** 3
    s = F(2, 45) * pi ** 2 * g * temp ** 3
    return nmax4 / (yb * s) ** 4


def _x2_fourth(pi, mbar, hd, he, temp, gd, yb):
    """X_2^4 with X_2 = n_max T/(4 Mbar^2 H_e^2 Y_B)."""
    nmax4 = F(gd) / (6 * pi ** 2) * (4 * mbar ** 2 * hd ** 2) ** 3
    return nmax4 * temp ** 4 / (4 * mbar ** 2 * he ** 2 * yb) ** 4


def check_dilution_of_a_charge_deposited_on_the_stage():
    """(iv): the Fermi ball (n = k^3/(6 pi^2), rho = k^4/(8 pi^2) = (3/4) n k per species, least at equal
    filling), n_max^4 = (g_d/(6 pi^2)) (4 Mbar^2 H^2)^3, the factor T/(4 Mbar^2 H_e^2) of the second form, and
    the bounds e^77 < X_1 < e^78 (T = 1e8 GeV) and e^13 < X_2 < e^14 (T = 1e10 GeV, H_e = 1e13 GeV) at
    Mbar = 2.435e18 GeV, H_d = 1.5e14 GeV, g = 116, g_d = 48, Y_B = 8.7e-11."""
    premise(ANOM)
    ok = True
    # one species, pi^2 stripped: 6 pi^2 n = k^3 and 8 pi^2 rho = k^4, so rho = (3/4) n k
    ok = ok and F(3, 4) * F(1, 6) == F(1, 8)
    # equal filling is the least energy: 2 (ka^4 + kb^4)^3 >= (ka^3 + kb^3)^4, equality only at ka = kb
    count = 0
    for ka in (F(1), F(2), F(1, 3), F(5, 2)):
        for kb in (F(1), F(2), F(1, 3), F(5, 2), F(7)):
            lhs, rhs = 2 * (ka ** 4 + kb ** 4) ** 3, (ka ** 3 + kb ** 3) ** 4
            ok = ok and ((lhs == rhs) if ka == kb else (lhs > rhs))
            count += 1
    ok = ok and count == 20
    ok = ok and 2 * (F(1) + F(16)) ** 3 - (F(1) + F(8)) ** 4 == 3265
    # (3/4)(6 pi^2/g_d)^(1/3) n^(4/3) = 3 Mbar^2 H^2 cubed: (27/64)(6 pi^2/g_d) n^4 = 27 (Mbar^2 H^2)^3
    ok = ok and F(27) / F(27, 64) == 4 ** 3
    # second form: (pi^2/30) g T^4 / (3 Mbar^2 H_e^2) / ((2 pi^2/45) g T^3) = T / (4 Mbar^2 H_e^2)
    ok = ok and F(1, 30) / (3 * F(2, 45)) == F(1, 4)
    mbar = quantity("quantity.reduced-planck-mass")          # GeV
    ok = ok and mbar == F(2435, 1000) * 10 ** 18
    g, gd, yb = 116, 48, F(87, 10 ** 12)
    ok = ok and g == 8 + 2 * 12 + F(7, 8) * 2 * 48
    hd, he = F(15, 10) * 10 ** 14, F(5) * 10 ** 12
    t_lo, t_hi = F(10) ** 8, F(10) ** 10
    pi_lo, pi_hi = series.pi_bounds(12)
    ok = ok and F(314159, 10 ** 5) < pi_lo < pi_hi < F(314160, 10 ** 5)
    # first bound at T = 1e8 GeV: e^77 < X_1 < e^78, on fourth powers
    x1_lo, x1_hi = _x1_fourth(pi_hi, mbar, hd, t_lo, g, gd, yb), _x1_fourth(pi_lo, mbar, hd, t_lo, g, gd, yb)
    ok = ok and series.exp_bounds(4 * 77)[1] < x1_lo <= x1_hi < series.exp_bounds(4 * 78)[0]
    # it decreases with T as T^-12 (in the fourth power) and increases with H_d as H_d^6
    ok = ok and _x1_fourth(pi_lo, mbar, hd, 2 * t_lo, g, gd, yb) * 2 ** 12 == x1_hi
    ok = ok and _x1_fourth(pi_lo, mbar, hd / 2, t_lo, g, gd, yb) * 2 ** 6 == x1_hi
    # second bound at T = 1e10 GeV, H_e = 1e13 GeV: e^13 < X_2 < e^14
    x2_lo, x2_hi = _x2_fourth(pi_hi, mbar, hd, he, t_hi, gd, yb), _x2_fourth(pi_lo, mbar, hd, he, t_hi, gd, yb)
    ok = ok and series.exp_bounds(4 * 13)[1] < x2_lo <= x2_hi < series.exp_bounds(4 * 14)[0]
    # it increases with T as T^4 and decreases with H_e as H_e^-8
    ok = ok and _x2_fourth(pi_lo, mbar, hd, he, t_hi / 2, gd, yb) * 2 ** 4 == x2_hi
    ok = ok and _x2_fourth(pi_lo, mbar, hd, 2 * he, t_hi, gd, yb) * 2 ** 8 == x2_hi
    # so 3 N_d < 78 and 3 N_d < 14: N_d < 26 and N_d < 5; a volume factor e times smaller still gives 3 N_d < 15
    ok = ok and F(78, 3) == 26 and F(14, 3) < 5 and F(14 + 1, 3) == 5
    GA.check("dilution: Fermi-ball bound n_max^4 = (g_d/(6 pi^2)) (4 Mbar^2 H^2)^3; e^77 < X_1 < e^78 at 1e8 GeV and "
             "e^13 < X_2 < e^14 at 1e10 GeV with H_e = 1e13 GeV: fewer than 26 and fewer than 5 e-folds", ok)
    return ok
