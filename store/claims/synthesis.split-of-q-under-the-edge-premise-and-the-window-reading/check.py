"""The split of (Q) under the edge premise and the window reading: exact checks.

Fermion modes are built in real Clifford algebras with GA.py: in Cl(n,n), with e_j^2 = +1 and
f_j^2 = -1, a_j = (e_j + f_j)/2 and a_j^* = (e_j - f_j)/2 satisfy the canonical anticommutation
relations and the scalar part is the normalised trace. Weights enter through q = e^{beta x}, rational.
All arithmetic is in Fractions; pi and exponentials enter only through rigorous rational brackets.

(i)    two spectral points per window, two windows, in Cl(4,4): window modes carry the quasi-free
       product; two orthonormal modes that straddle the windows are correlated and still obey Wick's rule;
(ii)   with X = e^{kappa sigma/2}: sum_{k<N} X^{-(2k+1)} = (1 - X^{-2N})/(X - 1/X), odd in X;
(ii')  (1 - q)^{-2s} has the coefficients binom(k + 2s - 1, k): offsets s, all coefficients 1 at s = 1/2;
(iii)  with Q = e^{-beta kappa}: the Gibbs occupations of the array are strictly between 0 and 1, the
       sea's are 0 and 1, and the Gibbs function is the alternating sum of the sea function over
       translates by the period (finite form with exact remainder);
(iii') the same elementary image form at twist 1/3; there the flow at one period is not the grading;
(v)    the two-band tuning formula, and a window mode of the window k = 0 whose weight is not kappa/2,
       with brackets 23 < e^pi < 24 and 535 < e^{2 pi} < 536.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sc, sub
from tp_premise import premise

EDGE_ID = "synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge"
WINDOW_ID = "synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state"
VAC_ID = "synthesis.null-vacuum-on-a-horizon-generator"


def scalar_part(x):
    return x.get((), F(0))


def modes(n):
    squares = GA.sig(n, n)
    a = [scal(F(1, 2), add(gen(j), gen(n + j))) for j in range(n)]
    ad = [scal(F(1, 2), sub(gen(j), gen(n + j))) for j in range(n)]
    return squares, a, ad


def expect(squares, rho, x):
    return scalar_part(mul(rho, x, squares)) / scalar_part(rho)


def product_density(squares, lowers, raises, occupations):
    rho = sc(1)
    for lo, ra, n in zip(lowers, raises, occupations):
        number = mul(ra, lo, squares)
        rho = mul(rho, add(sc(1 - n), scal(2 * n - 1, number)), squares)
    return rho


def fermi(q):
    return 1 / (1 + F(q))


def combine(coeffs, ops):
    return add(*[scal(c, x) for c, x in zip(coeffs, ops)])


def check_joint_state_on_window_ladders_is_the_quasi_free_product():
    premise(EDGE_ID)
    premise(WINDOW_ID)
    S, a, ad = modes(4)
    # spectral points with q = e^{beta x}: window 1 holds q = 2, 3; window 2 holds q = 7, 12
    qs = [F(2), F(3), F(7), F(12)]
    occ = [fermi(q) for q in qs]
    rho = product_density(S, a, ad, occ)          # the thermal state on the four spectral points
    c, s = F(3, 5), F(4, 5)
    # window modes: f in window 1, g in window 2
    f, fd = combine([c, s, 0, 0], a), combine([c, s, 0, 0], ad)
    g, gd = combine([0, 0, s, c], a), combine([0, 0, s, c], ad)
    nf = expect(S, rho, mul(fd, f, S))
    ng = expect(S, rho, mul(gd, g, S))
    ok = nf == c * c * occ[0] + s * s * occ[1] and ng == s * s * occ[2] + c * c * occ[3]
    ok = ok and expect(S, rho, mul(fd, g, S)) == 0 and expect(S, rho, mul(f, g, S)) == 0
    ok = ok and expect(S, rho, f) == 0 and expect(S, rho, gd) == 0
    four = expect(S, rho, mul(mul(fd, f, S), mul(gd, g, S), S))
    ok = ok and four == nf * ng
    # effective weights q_eff = (1 - n)/n lie strictly inside the windows
    qf, qg = (1 - nf) / nf, (1 - ng) / ng
    ok = ok and 2 < qf < 3 and 7 < qg < 12 and qf == F(18, 7)
    # two orthonormal modes straddling the windows: correlated, and Wick's rule still holds
    f2, f2d = combine([c, 0, s, 0], a), combine([c, 0, s, 0], ad)
    g2, g2d = combine([-s, 0, c, 0], a), combine([-s, 0, c, 0], ad)
    x = expect(S, rho, mul(f2d, f2, S))
    y = expect(S, rho, mul(g2d, g2, S))
    z = expect(S, rho, mul(f2d, g2, S))
    ok = ok and z == c * s * (occ[2] - occ[0]) and z != 0
    four2 = expect(S, rho, mul(mul(f2d, f2, S), mul(g2d, g2, S), S))
    ok = ok and four2 == x * y - z * z and four2 != x * y
    ok = ok and z == F(12, 25) * (F(1, 8) - F(1, 3)) == F(-1, 10)
    return GA.check("window ladders carry the quasi-free product; straddling modes are correlated but obey Wick's rule", ok)


def check_relaxation_rates_of_the_exterior_kernel_are_the_half_integers():
    premise(VAC_ID)
    ok = True
    for X in (F(2), F(3, 2), F(11, 10), F(7)):
        kernel = 1 / (X - 1 / X)                     # 1/(2 sinh(kappa sigma/2)), X = e^{kappa sigma/2}
        for N in (1, 2, 5, 9):
            partial = sum(X ** (-(2 * k + 1)) for k in range(N))
            ok = ok and partial == (1 - X ** (-2 * N)) * kernel
            ok = ok and 0 < kernel - partial == X ** (-2 * N) * kernel
        # the full turn sigma -> sigma + 2 pi I/kappa sends X to -X: the kernel changes sign
        ok = ok and 1 / ((-X) - 1 / (-X)) == -kernel
        # an offset other than one half does not reproduce the kernel: X^{-2k} or X^{-(2k+2)} in place of X^{-(2k+1)}
        ok = ok and 1 / (1 - X ** (-2)) != kernel and X ** (-2) / (1 - X ** (-2)) != kernel
        ok = ok and X ** (-1) / (1 - X ** (-2)) == kernel
    ok = ok and 1 / (F(2) - F(1, 2)) == F(2, 3)
    return GA.check("1/(2 sinh) is the sum of e^{-kappa(k+1/2) sigma}, k >= 0, each once, and odd under the full turn", ok)


def binom_rising(k, two_s):
    """binom(k + 2s - 1, k) for a positive integer 2s."""
    out = F(1)
    for j in range(1, k + 1):
        out = out * F(two_s - 1 + j, j)
    return out


def check_offset_of_the_rates_is_the_boost_weight():
    premise(VAC_ID)
    N = 8
    one_minus_q = [F(1), F(-1)]
    ok = True
    expected = {
        F(1, 2): [1, 1, 1, 1, 1, 1, 1, 1, 1],
        F(1): [1, 2, 3, 4, 5, 6, 7, 8, 9],
        F(3, 2): [1, 3, 6, 10, 15, 21, 28, 36, 45],
        F(2): [1, 4, 10, 20, 35, 56, 84, 120, 165],
    }
    for s, coeffs in expected.items():
        series = GA.ps_pow_rat(one_minus_q, -2 * s, N)
        ok = ok and series == [F(x) for x in coeffs]
        ok = ok and all(series[k] == binom_rising(k, int(2 * s)) for k in range(N + 1))
        # X^{-2s} (1 - X^{-2})^{-2s}: the k-th rate is kappa (k + s); the offset is s
        rates = [k + s for k in range(N + 1)]
        ok = ok and rates[0] == s and all(rates[k + 1] - rates[k] == 1 for k in range(N))
    # only the weight one half has every rate once
    ok = ok and [s for s, coeffs in expected.items() if all(x == 1 for x in coeffs)] == [F(1, 2)]
    # a weight that is not a half integer: s = 1/4, coefficients of (1 - q)^{-1/2}
    quarter = GA.ps_pow_rat(one_minus_q, F(-1, 2), 4)
    ok = ok and quarter == [F(1), F(1, 2), F(3, 8), F(5, 16), F(35, 128)]
    return GA.check("the rates of the weight-s kernel are kappa(k + s) with multiplicity binom(k + 2s - 1, k)", ok)


def check_rates_read_as_real_weights_give_the_filled_sea_and_not_the_gibbs_state():
    premise(EDGE_ID)
    premise(VAC_ID)
    ok = True
    # P = Q^{1/2} with Q = e^{-beta kappa}; x = e^{-kappa z/2} with 0 < z < beta, so P < x < 1
    for (P, x) in ((F(1, 3), F(1, 2)), (F(1, 4), F(2, 3)), (F(2, 5), F(3, 4))):
        ok = ok and P < x < 1
        sea = lambda y: y / (1 - y * y)             # sum_{k>=0} y^{2k+1}: the sea function at e^{-kappa z/2} = y
        # Gibbs emptiness 1 - n_k = 1/(1 + P^{2k+1}) for k >= 0 and P^{2j+1}/(1 + P^{2j+1}) for k = -1-j
        K = 40
        direct = sum(x ** (2 * k + 1) / (1 + P ** (2 * k + 1)) for k in range(K))
        direct += sum((P / x) ** (2 * j + 1) / (1 + P ** (2 * j + 1)) for j in range(K))
        tail = x ** (2 * K + 1) / (1 - x * x) + (P / x) ** (2 * K + 1) / (1 - (P / x) ** 2)
        # alternating sum over translates by the period: z -> z + m beta is x -> x P^m
        M = 40
        images = sum((-1) ** mm * sea(x * P ** mm) for mm in range(M))
        images += sum((-1) ** (mm - 1) * sea(P ** mm / x) for mm in range(1, M + 1))
        tail_images = sea(x * P ** M) + sea(P ** (M + 1) / x)
        ok = ok and abs(direct - images) <= tail + tail_images and tail + tail_images < F(1, 10 ** 6)
        # the sea function alone is not the Gibbs function
        ok = ok and abs(direct - sea(x)) > F(1, 100)
        # occupations: the sea's are 0 and 1, the Gibbs state's lie strictly between
        for k in range(4):
            empty = 1 / (1 + P ** (2 * k + 1))
            ok = ok and F(1, 2) < empty < 1 and 0 < 1 - empty < F(1, 2)
    # another twist, delta = 1/3 (weights k + 1/3): y = e^{-kappa z/3}, P3 = Q^{1/3}, P3 < y < 1 for 0 < z < beta.
    # Positive weights 3k + 1, negative weights -(3j + 2); the sea function is no longer particle-hole symmetric.
    for (P3, y) in ((F(1, 2), F(4, 5)), (F(1, 3), F(3, 4))):
        ok = ok and P3 < y < 1
        up = lambda t: t / (1 - t ** 3)             # sum_{k>=0} t^{3k+1}
        down = lambda t: t ** 2 / (1 - t ** 3)      # sum_{j>=0} t^{3j+2}
        K = 30
        direct = sum(y ** (3 * k + 1) / (1 + P3 ** (3 * k + 1)) for k in range(K))
        direct += sum((P3 / y) ** (3 * j + 2) / (1 + P3 ** (3 * j + 2)) for j in range(K))
        tail = up(y) * y ** (3 * K) + down(P3 / y) * (P3 / y) ** (3 * K)
        M = 60
        images = sum((-1) ** mm * up(y * P3 ** mm) for mm in range(M))
        images += sum((-1) ** (mm - 1) * down(P3 ** mm / y) for mm in range(1, M + 1))
        tail_images = up(y * P3 ** M) + down(P3 ** (M + 1) / y)
        ok = ok and abs(direct - images) <= tail + tail_images and tail + tail_images < F(1, 10 ** 6)
        ok = ok and abs(direct - up(y)) > F(1, 1000)
        # with the half-integer sea function in place of the twist-1/3 one the sum is missed
        wrong = sum((-1) ** mm * (y * P3 ** mm) / (1 - (y * P3 ** mm) ** 2) for mm in range(M))
        wrong += sum((-1) ** (mm - 1) * (P3 ** mm / y) / (1 - (P3 ** mm / y) ** 2) for mm in range(1, M + 1))
        ok = ok and abs(direct - wrong) > F(1, 100)
    # the flow at one period on the weights k + 1/3 is not the grading: 2(3k + 1)/3 is never an odd integer
    ok = ok and all((2 * (3 * k + 1)) % 3 != 0 for k in range(-5, 6))
    # the flow at one period on the weights k + 1/2: the phase e^{-2 pi I (k + 1/2)} = -1, i.e. (2k+1) is odd
    ok = ok and all((2 * k + 1) % 2 == 1 for k in range(-5, 6))
    ok = ok and 1 / (1 + F(1, 3)) == F(3, 4)
    return GA.check("rates as real weights: the sea function; the Gibbs function is its alternating sum over periods", ok)


def arctan_inverse_bounds(n, terms):
    """Rational bounds for arctan(1/n), from the alternating series."""
    partial = F(0)
    for j in range(terms):
        partial += F((-1) ** j, (2 * j + 1) * n ** (2 * j + 1))
    nxt = F((-1) ** terms, (2 * terms + 1) * n ** (2 * terms + 1))
    return min(partial, partial + nxt), max(partial, partial + nxt)


def pi_bounds():
    lo5, hi5 = arctan_inverse_bounds(5, 12)
    lo239, hi239 = arctan_inverse_bounds(239, 6)
    return 16 * lo5 - 4 * hi239, 16 * hi5 - 4 * lo239


def exp_bounds(lo, hi, terms):
    """Rational bounds for e^x, lo <= x <= hi, 0 < lo, by the Taylor series with a geometric tail."""
    lower = sum(lo ** j / F(GA_factorial(j)) for j in range(terms))
    upper = sum(hi ** j / F(GA_factorial(j)) for j in range(terms))
    ratio = hi / terms
    upper += hi ** terms / F(GA_factorial(terms)) / (1 - ratio)
    return lower, upper


def GA_factorial(j):
    out = 1
    for i in range(2, j + 1):
        out *= i
    return out


def check_tuned_two_band_modes_meet_any_weight_inside_a_window():
    premise(EDGE_ID)
    premise(WINDOW_ID)
    ok = True
    # the tuning formula: weight p at y = T a and 1 - p at y = T b has the occupation of y = T e
    for (a, e, b) in ((F(2), F(4), F(500)), (F(1), F(23), F(535)), (F(3, 2), F(40), F(81))):
        for T in (F(1), F(535), F(1, 536), F(600) ** 2, F(7, 3)):
            p = (b - e) * (1 + T * a) / ((b - a) * (1 + T * e))
            ok = ok and 0 < p < 1
            n = p * fermi(T * a) + (1 - p) * fermi(T * b)
            ok = ok and n == fermi(T * e)
            ok = ok and (1 - n) / n == T * e and T * a < (1 - n) / n < T * b
            # an untuned split misses: the even split gives another weight
            n_even = F(1, 2) * fermi(T * a) + F(1, 2) * fermi(T * b)
            ok = ok and (n_even != fermi(T * e) or p == F(1, 2))
    # brackets: 23 < e^pi < 24 and 535 < e^{2 pi} < 536
    pi_lo, pi_hi = pi_bounds()
    ok = ok and F(314159, 100000) < pi_lo < pi_hi < F(314160, 100000)
    e_pi_lo, e_pi_hi = exp_bounds(pi_lo, pi_hi, 30)
    e_2pi_lo, e_2pi_hi = exp_bounds(2 * pi_lo, 2 * pi_hi, 40)
    ok = ok and 23 < e_pi_lo < e_pi_hi < 24 and 535 < e_2pi_lo < e_2pi_hi < 536
    # the window k = 0 of spacing kappa is 1 <= y < e^{2 pi}; the weight of (Q) there is y = e^pi.
    # A window mode of that window with weight y = 4 (two bands at y = 2 and y = 500):
    a, e, b = F(2), F(4), F(500)
    p = (b - e) * (1 + a) / ((b - a) * (1 + e))
    n = p * fermi(a) + (1 - p) * fermi(b)
    ok = ok and p == F(248, 415) and n == F(1, 5) and 1 <= a and b < e_2pi_lo
    ok = ok and not (e_pi_lo <= (1 - n) / n <= e_pi_hi)
    # and one of the same window with another weight, y = 23.14: both satisfy every hypothesis; they differ
    e2 = F(2314, 100)
    p2 = (b - e2) * (1 + a) / ((b - a) * (1 + e2))
    n2 = p2 * fermi(a) + (1 - p2) * fermi(b)
    ok = ok and 0 < p2 < 1 and (1 - n2) / n2 == F(2314, 100) and 23 < (1 - n2) / n2 < e_pi_lo and n2 != n
    # the product state of two tuned window modes (windows k = 0 and k = 1): quasi-free, even, uncorrelated
    S, lo, ra = modes(2)
    T1 = F(536)
    p1 = (b - e) * (1 + T1 * a) / ((b - a) * (1 + T1 * e))
    n1 = p1 * fermi(T1 * a) + (1 - p1) * fermi(T1 * b)
    ok = ok and n1 == fermi(T1 * e) and e_2pi_hi <= T1 * a and T1 * b < e_2pi_lo ** 2
    rho = product_density(S, lo, ra, [n, n1])
    num0, num1 = mul(ra[0], lo[0], S), mul(ra[1], lo[1], S)
    ok = ok and expect(S, rho, mul(num0, num1, S)) == n * n1
    ok = ok and expect(S, rho, lo[0]) == 0 and expect(S, rho, mul(lo[0], lo[1], S)) == 0
    # the relation of (R) on each ladder at its weight: n q = 1 - n
    ok = ok and expect(S, rho, num0) * 4 == expect(S, rho, mul(lo[0], ra[0], S))
    ok = ok and expect(S, rho, num1) * (T1 * e) == expect(S, rho, mul(lo[1], ra[1], S))
    return GA.check("tuned window modes meet any weight inside a window; a window mode of window 0 with weight y = 4, not e^pi", ok)
