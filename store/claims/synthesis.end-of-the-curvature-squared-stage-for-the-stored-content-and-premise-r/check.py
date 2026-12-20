"""The end of the curvature-squared stage for the stored content: exact checks.

Rates of the decay of the oscillating scalar curvature under (DR), the temperature T_r defined by
(pi^2/30) g T_r^4 = 3 Mbar^2 Gamma^2, the matching equation that fixes N0 = 3 H_k^2/M^2 at the pivot, the
predicted numbers, and the comparison with the stored cap on the lower heavy neutrino scale. Exact arithmetic
only (Fractions); pi, logarithms and roots enter through certified rational brackets (lib/series.py). Two
constants of the matching are numerical inputs from floating-point integration (the proof says so) and enter
as rational brackets: c in [-1.1440, -1.1430] and c_R in [1.105, 1.108].
"""
from fractions import Fraction as F
import GA
import series
from tp_premise import premise, quantity

STAGE = "synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient"
ANOM = "synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall"
PLANCK = "synthesis.imported-planck-2018-lcdm-parameters"

AS = F(2100, 10 ** 12)                       # stored A_s at the pivot 0.05/Mpc
N_SCAL, G_STAR = 8, 116                      # stored content: eight real scalar components, g = 116
CAP = F(73, 10) * 10 ** 8                    # stored cap on the lower heavy neutrino scale, GeV (literal)
PI_LO, PI_HI = F(314159, 100000), F(314160, 100000)
C_LO, C_HI = F(-11440, 10000), F(-11430, 10000)
CR_LO, CR_HI = F(1105, 1000), F(1108, 1000)
N0_LO, N0_HI = F(535, 10), F(543, 10)        # the bracket of N0 for the stored content
S_LO, S_HI = F(70, 10000), F(290, 10000)     # bracket of the anomaly factor s of (DR2)
N0C_LO, N0C_HI = F(524, 10), F(532, 10)      # the bracket of N0 for the conformal reading


def _pi_ok():
    lo, hi = series.pi_bounds()
    return PI_LO < lo and hi < PI_HI


def tr4_over_mbar4(n2_over_g, N0, pi):
    """(T_r/Mbar)^4 = (135/4) (n^2/g) pi^2 A_s^3 / N0^6, from (pi^2/30) g T^4 = 3 Mbar^2 Gamma^2,
    Gamma = n M^3/(192 pi Mbar^2), M^2/Mbar^2 = 24 pi^2 A_s/N0^2."""
    return F(135, 4) * n2_over_g * pi * pi * AS ** 3 / N0 ** 6


# ---------------------------------------------------------------- check 1
def check_decay_rate_of_the_stored_content_under_dr():
    """(i): Gamma_1 = M^3/(192 pi Mbar^2) per real scalar component at xi = 0; 192 = 6 x 32 (squared amplitude
    M^4/(6 Mbar^2), two-body factor 1/(32 pi M) for identical particles); eight components: Gamma =
    M^3/(24 pi Mbar^2) = M/(24 pi |b|); factor (1 - 6 xi)^2 vanishes at xi = 1/6; fermion channel relative to one
    scalar 4 (m/M)^2; Gamma in GeV at the bracket of N0."""
    premise(STAGE)
    premise(ANOM)
    ok = _pi_ok()
    ok = ok and 6 * 32 == 192 and F(1, 6) * F(1, 2) * F(1, 8) * F(1, 2) == F(1, 192)
    ok = ok and F(N_SCAL, 192) == F(1, 24)
    ok = ok and 8 + 2 * 12 + F(7, 8) * 2 * 48 == G_STAR
    for xi, val in ((F(0), 1), (F(1, 6), 0), (F(1, 12), F(1, 4))):
        ok = ok and (1 - 6 * xi) ** 2 == val
    ok = ok and F(1, 48) / F(1, 192) == 4            # M m^2/(48 pi) against M^3/(192 pi): 4 (m/M)^2
    # Gamma/Mbar = n (M/Mbar)^3/(192 pi), (M/Mbar)^2 = 24 pi^2 A_s/N0^2: (Gamma/Mbar)^2 = n^2 (24 A_s)^3 pi^4/(192^2 N0^6)
    Mbar = quantity("quantity.reduced-planck-mass")

    def gamma2(N0, pi):
        return F(N_SCAL) ** 2 * (24 * AS) ** 3 * pi ** 4 / (192 ** 2 * N0 ** 6) * Mbar ** 2
    ok = ok and F(70) ** 2 < gamma2(N0_HI, PI_LO) and gamma2(N0_LO, PI_HI) < F(75) ** 2
    # M/Gamma = 24 pi |b| = N0^2/(pi A_s): the number of radians of oscillation in one lifetime
    ok = ok and F(43, 10) * 10 ** 11 < N0_LO ** 2 / (PI_HI * AS) and N0_HI ** 2 / (PI_LO * AS) < F(45, 10) * 10 ** 11
    # what is neglected during the stage: (Gamma/H_k)^2 = (3/N0) (pi A_s/N0^2)^2, Gamma/H_k about 5e-13
    r2_hi = (3 / N0_LO) * (PI_HI * AS / N0_LO ** 2) ** 2
    r2_lo = (3 / N0_HI) * (PI_LO * AS / N0_HI ** 2) ** 2
    ok = ok and (F(5, 10 ** 13)) ** 2 < r2_lo and r2_hi < (F(6, 10 ** 13)) ** 2
    GA.check("decay under (DR): Gamma = 8 M^3/(192 pi Mbar^2) = M/(24 pi |b|), between 70 and 75 GeV for the "
             "stored content", ok)
    return ok


# ---------------------------------------------------------------- check 2
def check_temperature_against_the_stored_cap_in_each_reading():
    """(ii), (v), (vi): (T_r/Mbar)^4 = (540/29) pi^2 A_s^3/N0^6 for eight components and g = 116; T_r between
    6.9e9 and 7.2e9 GeV on the bracket of N0, between 9.4 and 9.9 times the stored cap 7.3e8 GeV; the lowest
    reading at xi = 0 (four components, the published coefficient 0.045) is above 3.1e9 GeV, more than twice
    1.46e9; for every N0 from 50 to 60, T_r is between 5.9e9 and 7.9e9 GeV, 8.1 to 10.8 times the cap, and the
    lowest reading above 2.6e9 GeV; the scalar channel alone meets the cap for |xi - 1/6| below a bound between 0.0171 and 0.0176; with the doublets
    conformally coupled and the anomaly factor 0.0070 <= s <= 0.029, T_r is between 2.0e8 and 4.5e8 GeV; before
    H = Gamma the radiation has (T/T_r)^4 = 4/(15 Gamma t), above 300^4 at M t = 10 for xi = 0."""
    premise(STAGE)
    premise(ANOM)
    ok = _pi_ok()
    Mbar = quantity("quantity.reduced-planck-mass")
    ok = ok and F(135, 4) * F(N_SCAL ** 2, G_STAR) == F(540, 29)
    # derivation of 135/4: 90/(pi^2 g) * n^2/(192 pi)^2 * (24 pi^2 A_s)^3/N0^6
    ok = ok and F(90 * 24 ** 3, 192 ** 2) == F(135, 4)
    t_lo = tr4_over_mbar4(F(N_SCAL ** 2, G_STAR), N0_HI, PI_LO) * Mbar ** 4
    t_hi = tr4_over_mbar4(F(N_SCAL ** 2, G_STAR), N0_LO, PI_HI) * Mbar ** 4
    ok = ok and (F(69, 10) * 10 ** 9) ** 4 < t_lo and t_hi < (F(72, 10) * 10 ** 9) ** 4
    ok = ok and (F(94, 10) * CAP) ** 4 < t_lo and t_hi < (F(99, 10) * CAP) ** 4
    ok = ok and 2 * CAP == F(146, 100) * 10 ** 9 and t_lo > (4 * 2 * CAP) ** 4
    # independent of the matching: every N0 from 50 to 60
    w_lo = tr4_over_mbar4(F(N_SCAL ** 2, G_STAR), F(60), PI_LO) * Mbar ** 4
    w_hi = tr4_over_mbar4(F(N_SCAL ** 2, G_STAR), F(50), PI_HI) * Mbar ** 4
    ok = ok and (F(59, 10) * 10 ** 9) ** 4 < w_lo and w_hi < (F(79, 10) * 10 ** 9) ** 4
    ok = ok and (F(81, 10) * CAP) ** 4 < w_lo and w_hi < (F(108, 10) * CAP) ** 4
    # other conventions and counts at xi = 0
    mean_h = F(4, 9)                                   # T^4 factor of H = 2/(3t) at t = 1/Gamma: (2/3)^2
    four = F(4 ** 2, N_SCAL ** 2)                      # four components instead of eight: Gamma^2 by 1/4
    ok = ok and four == F(1, 4)

    def tgp4(n, N0, pi):                               # published coefficient: T = 0.045 g^(-1/4) (n M^3/Mbar)^(1/2)
        return F(45, 1000) ** 4 * F(n * n, G_STAR) * (24 * pi * pi * AS) ** 3 / N0 ** 6 * Mbar ** 4
    ratio_lo = tgp4(8, N0_HI, PI_LO) / tr4_over_mbar4(F(64, G_STAR), N0_HI, PI_LO) / Mbar ** 4
    ok = ok and F(63, 100) ** 4 < ratio_lo < F(64, 100) ** 4
    lowest = tgp4(4, N0_HI, PI_LO)
    ok = ok and lowest > (F(31, 10) * 10 ** 9) ** 4 and lowest > (2 * 2 * CAP) ** 4 and lowest > (F(42, 10) * CAP) ** 4
    ok = ok and t_lo * mean_h * four > (F(39, 10) * 10 ** 9) ** 4
    ok = ok and tgp4(4, F(60), PI_LO) > (F(26, 10) * 10 ** 9) ** 4 and tgp4(4, F(60), PI_LO) > (F(18, 10) * 2 * CAP) ** 4
    # the coupling window: T_r scales as |1 - 6 xi|; |xi - 1/6| <= CAP/(6 T_r)
    ok = ok and (6 * F(171, 10000)) ** 4 * t_hi < CAP ** 4 < (6 * F(176, 10000)) ** 4 * t_lo
    # the conformal reading: Gamma = s Gamma_1, so n -> s
    c_lo = tr4_over_mbar4(S_LO ** 2 / G_STAR, N0C_HI, PI_LO) * Mbar ** 4
    c_hi = tr4_over_mbar4(S_HI ** 2 / G_STAR, N0C_LO, PI_HI) * Mbar ** 4
    ok = ok and (F(20, 10) * 10 ** 8) ** 4 < c_lo and c_hi < (F(45, 10) * 10 ** 8) ** 4
    ok = ok and c_hi < (F(62, 100) * CAP) ** 4 and c_lo > (F(27, 100) * CAP) ** 4
    # the density of (DR): rho_o = 3 Mbar^2 Hbar^2 with Hbar = 2/(3t) is (4/3) Mbar^2/t^2, not the mean 2 Mbar^2/t^2
    ok = ok and 3 * F(2, 3) ** 2 == F(4, 3) and 3 * F(2, 3) != 3 * F(2, 3) ** 2
    # before H = Gamma: rho_o = (4/3) Mbar^2/t^2, a = K t^(2/3), (rho_r a^4)' = Gamma rho_o a^4 gives
    # rho_r = (3/5) Gamma t rho_o = (4/5) Gamma Mbar^2/t, so (T/T_r)^4 = (4/5)/(3 Gamma t) = 4/(15 Gamma t)
    ok = ok and F(3, 5) * F(4, 3) == F(4, 5) and F(4, 5) / 3 == F(4, 15)
    for t_ in (F(2), F(7, 3)):                         # rho_r a^4 = (4/5) t^(5/3): its t-derivative is (4/3) t^(2/3)
        ok = ok and F(4, 5) * F(5, 3) * t_ == F(4, 3) * t_
    # at M t = 10: (T/T_r)^4 = 4 M/(150 Gamma), M/Gamma = N0^2/(pi A_s) at xi = 0
    ok = ok and F(4, 150) * N0_LO ** 2 / (PI_HI * AS) > F(300) ** 4
    ok = ok and (300 * F(69, 10) * 10 ** 9) > 2 * 10 ** 12
    GA.check("T_r = 7.0e9 GeV for the stored content at xi = 0, 9.4 to 9.9 times the stored cap; every reading at "
             "xi = 0 above 3.1e9 GeV; conformal doublets: 2.0e8 to 4.5e8 GeV", ok)
    return ok


# ---------------------------------------------------------------- check 3
def _ln(x):
    return series.log_bounds(F(x))


def matching(N0, neff_lo, neff_hi):
    """Bracket (lo, hi) of Z(N0) = 12 N0 + ln(N0/3) + 12 c - ln(Y^3), where
    Y^3 = (N0/3)^6 N0^-10 (24 A_s)^5 pi^14 30^-3 g^-1 g_s0^4 n^2 192^-2 c_R^-3 (T_0/k_0)^12
    is the cube of the right side of the matching equation e^(4J) = Y; Z is zero at the pivot's N0."""
    T0 = quantity("quantity.cmb-temperature") * quantity("quantity.boltzmann-constant")       # GeV
    hbarc = quantity("quantity.reduced-planck-constant-times-c") * F(1, 10 ** 18)             # GeV m
    k0 = F(5, 100) * hbarc / quantity("quantity.megaparsec")                                  # GeV
    gs0 = F(43, 11)
    rat = (N0 / 3) ** 6 / N0 ** 10 * (24 * AS) ** 5 / 30 ** 3 / G_STAR * gs0 ** 4 / 192 ** 2 * (T0 / k0) ** 12
    lr = _ln(rat)
    lpi = (_ln(PI_LO)[0], _ln(PI_HI)[1])
    ln_lo, ln_hi = _ln(neff_lo * neff_lo)[0], _ln(neff_hi * neff_hi)[1]
    lcr = (_ln(CR_LO ** 3)[0], _ln(CR_HI ** 3)[1])
    lnY3 = (lr[0] + 14 * lpi[0] + ln_lo - lcr[1], lr[1] + 14 * lpi[1] + ln_hi - lcr[0])
    l3 = _ln(N0 / 3)
    return 12 * N0 + l3[0] + 12 * C_LO - lnY3[1], 12 * N0 + l3[1] + 12 * C_HI - lnY3[0]


POINTS = (F(535, 10), F(538, 10), F(5395, 100), F(543, 10))      # N0 at which Z is bracketed, eight components
POINTS_C = (F(524, 10), F(532, 10))                             # the same for the conformal reading
RATIO_BRACKET = (F(734, 100) * 10 ** 26, F(735, 100) * 10 ** 26)
K0_BRACKET = (F(319, 100) / 10 ** 40, F(320, 100) / 10 ** 40)
SHIFT_BRACKET = (F(1155, 10000), F(1156, 10000))
Z_FLOORS = [(-46, -46), (-9, -9), (9, 9), (51, 51)]                # floors of 10 Z (lower end, upper end) at POINTS
Z_FLOORS_C = [(-66, -38), (30, 59)]             # the same at POINTS_C over the bracket of s
RATIO_EXACT = F(362359477581205355064532304506500000, 493317451)


TOL = F(1, 10)


def _neg(x):
    return x < 0


def _pos(x):
    return x > 0


def _floor10(x):
    x = 10 * F(x)
    return x.numerator // x.denominator


def check_pivot_value_of_n0_from_the_matching_equation():
    """(iii): the matching function Z is negative at N0 = 53.5 and 53.8 and positive at 53.95 and 54.3 for eight
    components over the brackets of the two numerical constants (so 53.8 < N0 < 53.95), and negative at 52.4
    and positive at 53.2 over the bracket of s (conformal reading); T_0/k_0 from the stored quantities; four
    components lower N0 by ln(4)/12 = 0.1155."""
    premise(STAGE)
    ok = True
    T0 = quantity("quantity.cmb-temperature") * quantity("quantity.boltzmann-constant")
    hbarc = quantity("quantity.reduced-planck-constant-times-c") * F(1, 10 ** 18)
    k0 = F(5, 100) * hbarc / quantity("quantity.megaparsec")
    ok = ok and T0 / k0 == RATIO_EXACT and RATIO_BRACKET[0] < T0 / k0 < RATIO_BRACKET[1]
    ok = ok and K0_BRACKET[0] < k0 < K0_BRACKET[1]
    zs = [matching(x, F(N_SCAL), F(N_SCAL)) for x in POINTS]
    ok = ok and [(_floor10(lo), _floor10(hi)) for (lo, hi) in zs] == Z_FLOORS
    (a_lo, a_hi), (b_lo, b_hi), (c_lo, c_hi), (d_lo, d_hi) = zs
    ok = ok and _neg(a_hi) and _neg(b_hi) and _pos(c_lo) and _pos(d_lo)
    ok = ok and a_hi < b_lo and b_hi < c_lo and c_hi < d_lo                # increasing across the points
    zc = [matching(x, S_LO, S_HI) for x in POINTS_C]
    ok = ok and [(_floor10(lo), _floor10(hi)) for (lo, hi) in zc] == Z_FLOORS_C
    (e_lo, e_hi), (f_lo, f_hi) = zc
    ok = ok and _neg(e_hi) and _pos(f_lo)
    # dependence on the count: Z contains -ln(n^2), so Z(n = 4) - Z(n = 8) = ln 4 and N0 shifts by ln(4)/12
    l4_lo, l4_hi = series.ln_bounds(N_SCAL // 2)
    sh_lo, sh_hi = (x / 12 for x in (l4_lo, l4_hi))
    ok = ok and SHIFT_BRACKET == (F(1155, 10000), F(1156, 10000)) and SHIFT_BRACKET[0] < sh_lo and sh_hi < SHIFT_BRACKET[-1]
    g_lo, g_hi = matching(POINTS[1], F(N_SCAL // 2), F(N_SCAL // 2))
    ok = ok and g_lo - b_hi > l4_lo - TOL and g_hi - b_lo < l4_hi + TOL
    GA.check("matching equation: 53.8 < N0 < 53.95 at the pivot for the stored content at xi = 0; 52.4 < N0 < 53.2 "
             "for conformal doublets", ok)
    return ok


# ---------------------------------------------------------------- check 4
def check_predicted_numbers_against_the_stored_record():
    """(iv): on 53.5 < N0 < 54.3: n_s = 1 - 2/N0 between 0.9626 and 0.9632, r = 12/N0^2 between 0.0040 and
    0.0042, running between -0.00070 and -0.00067, |b| between 5.75e9 and 5.93e9 at the central amplitude;
    n_s is 0.40 to 0.56 stored standard deviations below 0.9649 and inside [0.9523, 0.9775]; r below 0.036;
    3.2 to 3.5 standard deviations below 0.9743 +- 0.0034 (not a stored value). Conformal reading: n_s between
    0.9618 and 0.9625."""
    premise(STAGE)
    premise(PLANCK)
    ok = _pi_ok()
    ns_lo, ns_hi = 1 - 2 / N0_LO, 1 - 2 / N0_HI
    ok = ok and ns_lo == F(103, 107) and ns_hi == F(523, 543)
    ok = ok and F(9626, 10000) < ns_lo and ns_hi < F(9632, 10000)
    r_lo, r_hi = 12 / N0_HI ** 2, 12 / N0_LO ** 2
    ok = ok and F(40, 10000) < r_lo and r_hi < F(42, 10000) and r_hi < F(36, 1000)
    ok = ok and F(-70, 100000) < -2 / N0_LO ** 2 and -2 / N0_HI ** 2 < F(-67, 100000)
    ns_obs, sig = F(9649, 10000), F(42, 10000)
    ok = ok and ns_obs - 3 * sig == F(9523, 10000) and ns_obs + 3 * sig == F(9775, 10000)
    ok = ok and ns_obs - 3 * sig < ns_lo and ns_hi < ns_obs + 3 * sig
    ok = ok and F(40, 100) < (ns_obs - ns_hi) / sig and (ns_obs - ns_lo) / sig < F(56, 100)
    ns_new, sig_new = F(9743, 10000), F(34, 10000)
    ok = ok and F(32, 10) < (ns_new - ns_hi) / sig_new and (ns_new - ns_lo) / sig_new < F(35, 10)
    b_lo = N0_LO ** 2 / (24 * PI_HI ** 2 * AS)
    b_hi = N0_HI ** 2 / (24 * PI_LO ** 2 * AS)
    ok = ok and F(575, 100) * 10 ** 9 < b_lo and b_hi < F(593, 100) * 10 ** 9
    dA = F(30, 2100)
    ok = ok and F(566, 100) * 10 ** 9 < b_lo / (1 + dA) and b_hi / (1 - dA) < F(602, 100) * 10 ** 9
    nc_lo, nc_hi = 1 - 2 / N0C_LO, 1 - 2 / N0C_HI
    ok = ok and F(9618, 10000) < nc_lo and nc_hi < F(9625, 10000)
    ok = ok and ns_obs - 3 * sig < nc_lo and (ns_obs - nc_lo) / sig < F(75, 100)
    GA.check("stored content at xi = 0: n_s between 0.9626 and 0.9632, r between 0.0040 and 0.0042, within "
             "0.56 stored standard deviations of the stored index", ok)
    return ok
