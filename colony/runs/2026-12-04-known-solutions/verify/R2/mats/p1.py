"""Every array has the Matsubara frequencies, and the weight clause is their real-time copy: exact checks.

One fermion mode is built in Cl(1,1) with GA.py: e^2 = +1, f^2 = -1, a = (e + f)/2, a* = (e - f)/2 satisfy the
canonical anticommutation relations and the scalar part is the normalised trace. Numbers of span{1, I_4} are
multivectors of Cl(1,3), I_4 = e0 e1 e2 e3, I_4^2 = -1. Units kappa = 1, so beta = 2 pi and a phase e^{-I_4 w beta}
is read in turns: it is -1 exactly when w is in Z + 1/2. Weights enter through q = e^{beta w}, rational. pi and
exponentials enter only through rigorous rational brackets.

(i)   the KMS relation on one mode gives n q = 1 - n, the imaginary-time function is beta-antiperiodic, and on the
      circle of length 2 beta the Fourier coefficient at mu = pi m/beta is 0 for even m and 2/(w - I_4 mu) for odd m;
(ii)  the arrays A(delta, r) all have that set; their flow at beta is the grading exactly when every weight lies in
      Z + 1/2 (1/r a positive integer and delta/r in Z + 1/2), and the real spectrum equals the Matsubara set,
      each once, exactly at (delta, r) = (1/2, 1);
(ii') A(0, 1) has entropy at least ln 2 and A(1/2, 1) less than 2/5 < ln 2, although both have the same Matsubara set;
(iv)  zeta(s, 1/2) = (2^s - 1) zeta(s) on partial sums, and the regularised product of nu_n^2 is 2 from the Fact's
      zeta(0, a) = 1/2 - a; the ratio prod (1 + y^2/(n + 1/2)^2) is bracketed against cosh(pi y).
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sc, sub
from tp_premise import premise

KMS_ID = "singularity.two-kms-functionals-sign"
HURWITZ_ID = "synthesis.imported-hurwitz-zeta-values-and-dirichlet-l-functions-as-hurwitz-sums"

S4 = GA.sig(1, 3)
I4 = mul(mul(gen(0), gen(1), S4), mul(gen(2), gen(3), S4), S4)


def num(re, im):
    """re + im I_4 in Cl(1,3)."""
    return add(sc(re), scal(im, I4))


def inv(z):
    re = z.get((), F(0))
    im = z.get((0, 1, 2, 3), F(0))
    d = re * re + im * im
    return num(re / d, -im / d)


def one_mode():
    squares = GA.sig(1, 1)
    a = scal(F(1, 2), add(gen(0), gen(1)))
    ad = scal(F(1, 2), sub(gen(0), gen(1)))
    return squares, a, ad


def expect(squares, rho, x):
    return mul(rho, x, squares).get((), F(0)) / rho.get((), F(0))


def check_kms_on_one_mode_gives_fermi_and_an_antiperiodic_imaginary_time_function():
    premise(KMS_ID)
    S, a, ad = one_mode()
    number = mul(ad, a, S)
    ok = GA.eq(add(mul(a, ad, S), mul(ad, a, S)), sc(1)) and GA.is_zero(mul(a, a, S))
    for q in (F(3), F(1, 2), F(23), F(7, 5), F(1)):
        rho = add(sub(sc(1), number), scal(1 / q, number))          # e^{-beta w a* a}, q = e^{beta w}
        n = expect(S, rho, number)
        m = expect(S, rho, mul(a, ad, S))
        ok = ok and n == 1 / (1 + q) and m == 1 - n
        # KMS: nu(a* alpha_{I_4 beta}(a)) = q nu(a* a) equals nu(a a*)
        ok = ok and q * n == m
        # imaginary-time function: G(tau) = (1 - n) E for 0 < tau < beta, -n E q at tau - beta (E = e^{-w tau})
        for E in (F(1, 3), F(5, 7), F(1)):
            ok = ok and -n * E * q == -((1 - n) * E)
        ok = ok and (1 - n) * (1 + 1 / q) == 1
    # pinned instance: q = 3 gives n = 1/4, nu(a a*) = 3/4; q = 1 (zero weight) gives 1/2
    rho3 = add(sub(sc(1), number), scal(F(1, 3), number))
    ok = ok and expect(S, rho3, number) == F(1, 4) and expect(S, rho3, mul(a, ad, S)) == F(3, 4)
    return GA.check("one mode: KMS gives n = 1/(1+q) and an imaginary-time function antiperiodic at beta", ok)


def check_only_matsubara_frequencies_occur_each_with_a_nonzero_coefficient():
    premise(KMS_ID)
    ok = GA.eq(mul(I4, I4, S4), sc(-1))
    for q in (F(3), F(1, 2), F(23)):
        n = 1 / (1 + q)
        E = 1 / q                                                   # e^{-w beta}
        for w in (F(1, 2), F(-3, 2), F(2), F(0)):
            for m in range(-7, 8):
                mu = F(m, 2)                                        # mu = pi m/beta in units kappa = 1: m/2
                s = 1 if m % 2 == 0 else -1                         # e^{I_4 mu beta} = e^{-I_4 mu beta}, exact
                if w == 0 and m == 0:
                    continue
                # (1 - e^{-I_4 mu beta}) (1 - n) (e^{I_4 mu beta} e^{-w beta} - 1)/(I_4 mu - w)
                c = scal((1 - s) * (1 - n) * (s * E - 1), inv(num(-w, mu)))
                ok = ok and all(isinstance(v, F) for v in c.values())
                if m % 2 == 0:
                    ok = ok and GA.is_zero(c)
                else:
                    target = scal(2, inv(num(w, -mu)))
                    ok = ok and GA.eq(c, target) and not GA.is_zero(c)
                    ok = ok and GA.eq(mul(c, num(w, -mu), S4), sc(2))
    # pinned instance: w = 1/2, mu = nu_0 = 1/2 (units kappa = 1): 2/(1/2 - I_4/2) = 2 + 2 I_4
    ok = ok and GA.eq(scal(2, inv(num(F(1, 2), F(-1, 2)))), num(2, 2))
    return GA.check("only the frequencies pi(2n+1)/beta occur, each with coefficient 2/(w - I_4 nu_n), never zero", ok)


def in_half_integers(x):
    return (x - F(1, 2)).denominator == 1


def check_every_array_has_the_matsubara_set_and_self_duality_holds_only_at_the_weight_clause():
    premise(KMS_ID)
    ok = True
    deltas = sorted({F(a, b) for b in range(1, 7) for a in range(0, b)})
    rs = sorted({F(a, b) for b in range(1, 5) for a in range(1, 9)})
    grading, equal = set(), set()
    matsubara = {F(2 * j + 1, 2) for j in range(-30, 30)}
    for d in deltas:
        for r in rs:
            weights = [(k + d) / r for k in range(-60, 60)]
            # the Matsubara set of the Gibbs state at beta does not depend on the weights (clause (i)):
            # every weight w has nonzero coefficients exactly at the half-integers
            if all(in_half_integers(w) for w in weights):
                grading.add((d, r))
            window = {w for w in weights if -30 < w < 30}
            if window == matsubara:
                equal.add((d, r))
    expected_grading = {(d, r) for d in deltas for r in rs
                        if (1 / r).denominator == 1 and in_half_integers(d / r)}
    ok = ok and grading == expected_grading
    ok = ok and (F(1, 2), F(1)) in grading and (F(1, 6), F(1, 3)) in grading and (F(0), F(1)) not in grading
    ok = ok and equal == {(F(1, 2), F(1))}
    # computed KMS quantities on arrays whose weights lie in (1/4)Z (phases at beta exact): r = 1/m,
    # delta in {0, 1/4, 1/2, 3/4}. For each mode: the Gibbs state on Cl(1,1), its real-time function
    # F(t) = e^{-I_4 w t} nu(c c*), the ratio F(t + beta)/F(t) = e^{-2 pi I_4 w}, and the Matsubara coefficients.
    S, a, ad = one_mode()
    number = mul(ad, a, S)
    quarter = {0: num(1, 0), 1: num(0, -1), 2: num(-1, 0), 3: num(0, 1)}   # e^{-2 pi I_4 j/4}
    computed_grading = set()
    for d in (F(0), F(1, 4), F(1, 2), F(3, 4)):
        for m in (1, 2, 3):
            r = F(1, m)
            sign_ok = True
            for k in range(-6, 6):
                w = (k + d) / r
                q = F(3) ** int(4 * w) if w >= 0 else 1 / F(3) ** int(-4 * w)   # a stand-in for e^{beta w}, monotone in w
                rho = add(sub(sc(1), number), scal(1 / q, number))
                cc = expect(S, rho, mul(a, ad, S))
                ok = ok and 0 < cc < 1 and cc == 1 - 1 / (1 + q)
                phase = quarter[int((4 * w) % 4)]
                ratio = mul(scal(cc, phase), inv(sc(cc)), S4)          # F(t + beta)/F(t), nu(cc*) != 0
                sign_ok = sign_ok and GA.eq(ratio, sc(-1))
                # Matsubara coefficients of this mode: nonzero at every odd m', zero at even m'
                for mm in (-3, -1, 1, 2, 3):
                    s_ = 1 if mm % 2 == 0 else -1
                    E = 1 / q
                    c = scal((1 - s_) * (1 - 1 / (1 + q)) * (s_ * E - 1), inv(num(-w, F(mm, 2))))
                    ok = ok and all(isinstance(v, F) for v in c.values())
                    ok = ok and (GA.is_zero(c) if mm % 2 == 0 else GA.eq(c, scal(2, inv(num(w, F(-mm, 2))))))
            if sign_ok:
                computed_grading.add((d, r))
    ok = ok and computed_grading == {(F(1, 2), F(1)), (F(1, 2), F(1, 3)), (F(1, 4), F(1, 2)), (F(3, 4), F(1, 2))}
    # the flow at beta on a mode of weight w is e^{-2 pi I_4 w}: -1 at half-integers, +1 at integers
    for w in (F(1, 2), F(-5, 2), F(3, 2)):
        ok = ok and in_half_integers(w)
    for w in (F(0), F(1), F(1, 3)):
        ok = ok and not in_half_integers(w)
    return GA.check("all arrays share the Matsubara set; the flow at beta is the grading iff weights in Z+1/2; equality only at (1/2, 1)", ok)


def arctan_inverse_bounds(n, terms):
    partial = F(0)
    for j in range(terms):
        partial += F((-1) ** j, (2 * j + 1) * n ** (2 * j + 1))
    nxt = F((-1) ** terms, (2 * terms + 1) * n ** (2 * terms + 1))
    return min(partial, partial + nxt), max(partial, partial + nxt)


def pi_bounds():
    lo5, hi5 = arctan_inverse_bounds(5, 12)
    lo239, hi239 = arctan_inverse_bounds(239, 6)
    return 16 * lo5 - 4 * hi239, 16 * hi5 - 4 * lo239


def factorial(j):
    out = 1
    for i in range(2, j + 1):
        out *= i
    return out


def exp_bounds(lo, hi, terms):
    """Rational bounds for e^x, 0 < lo <= x <= hi < terms."""
    lower = sum(lo ** j / F(factorial(j)) for j in range(terms))
    upper = sum(hi ** j / F(factorial(j)) for j in range(terms))
    upper += hi ** terms / F(factorial(terms)) / (1 - hi / terms)
    return lower, upper


def check_the_entropy_separates_two_arrays_with_one_matsubara_set():
    premise(KMS_ID)
    pi_lo, pi_hi = pi_bounds()
    ok = F(314159, 100000) < pi_lo < pi_hi < F(314160, 100000)
    e_lo, e_hi = exp_bounds(pi_lo, pi_hi, 30)
    ok = ok and 23 < e_lo < e_hi < 24
    X = 1 / e_lo                                                     # e^{-pi} < X < 1/23
    ok = ok and X < F(1, 23)
    # S(A(1/2, 1)) = 2 sum_k s((2k+1) pi) <= 2 (1 + pi) sum (2k+1) X^{2k+1} = 2 (1 + pi) X (1 + X^2)/(1 - X^2)^2
    bound = 2 * (1 + pi_hi) * X * (1 + X * X) / (1 - X * X) ** 2
    ok = ok and bound < F(2, 5)
    # the closed form of the odd series, on partial sums: sum_{k<N} (2k+1) x^{2k+1} -> x(1+x^2)/(1-x^2)^2 from below
    for x in (F(1, 23), F(1, 5)):
        closed = x * (1 + x * x) / (1 - x * x) ** 2
        partial = sum((2 * k + 1) * x ** (2 * k + 1) for k in range(40))
        ok = ok and partial < closed and closed - partial < F(1, 10 ** 20)
    # ln 2 > 1/2 + 1/8 + 1/24 + 1/64 = 131/192 > 2/5 (the series sum 1/(k 2^k), all terms positive)
    ln2_lo = sum(F(1, k * 2 ** k) for k in range(1, 5))
    ok = ok and ln2_lo == F(131, 192) and F(2, 5) < ln2_lo
    # A(0, 1) has the zero-weight mode, s(0) = ln 2, and every s >= 0: S(A(0,1)) >= ln 2 > 2/5 > S(A(1/2,1))
    return GA.check("A(0,1) carries at least ln 2, A(1/2,1) less than 2/5, with the same Matsubara set", ok)


def check_regularised_matsubara_determinant_of_a_zero_weight_mode_is_two():
    premise(HURWITZ_ID)
    ok = True
    # zeta(s, 1/2) = (2^s - 1) zeta(s) on partial sums: sum_{k<N} (k + 1/2)^{-s} = 2^s (H_{2N}(s) - 2^{-s} H_N(s))
    for s in (2, 3, 4):
        for N in range(1, 13):
            lhs = sum(F(2, 2 * k + 1) ** s for k in range(N))
            H2N = sum(F(1, j) ** s for j in range(1, 2 * N + 1))
            HN = sum(F(1, j) ** s for j in range(1, N + 1))
            ok = ok and lhs == 2 ** s * (H2N - HN / 2 ** s)
    # the Fact's zeta(0, a) = 1/2 - a
    z0 = lambda a: F(1, 2) - a
    zeta0_half, zeta0 = z0(F(1, 2)), z0(F(1))
    ok = ok and zeta0_half == 0 and zeta0 == F(-1, 2) and (2 ** 0 - 1) * zeta0 == zeta0_half
    # Z(s) = sum_n nu_n^{-2s} = kappa^{-2s} (2^{2s} - 1) zeta(2s). Z'(0) as coefficients of (ln kappa, ln 2, zeta'(0)):
    c_ln_kappa = -2 * (2 ** 0 - 1) * zeta0
    c_ln_2 = 2 * 2 ** 0 * zeta0
    c_zeta_prime = 2 * (2 ** 0 - 1)
    ok = ok and (c_ln_kappa, c_ln_2, c_zeta_prime) == (0, -1, 0)
    # ln D = -Z'(0) = ln 2: D = 2^{-c_ln_2}, independent of kappa; one zero-weight mode has Tr 1 = 2
    D = F(2) ** (-c_ln_2)
    # Tr 1 on one mode, counted: the number of nonzero orthogonal idempotents summing to 1 in Cl(1,1)
    S, a, ad = one_mode()
    P1 = mul(ad, a, S)
    P0 = sub(sc(1), P1)
    projections = [P for P in (P0, P1) if not GA.is_zero(P)]
    ok = ok and all(GA.eq(mul(P, P, S), P) for P in projections) and GA.is_zero(mul(P0, P1, S))
    ok = ok and GA.eq(add(*projections), sc(1))
    trace_one = len(projections)                                      # zero weight: every Boltzmann factor is 1
    ok = ok and D == 2 and D == trace_one
    # the periodic (bosonic) tower has kappa-dependence: zeta(0, 1) != 0, so no such scale-free value
    ok = ok and zeta0 != 0
    return GA.check("the zeta-regularised product of the squared Matsubara frequencies is 2, for every beta", ok)


def check_euclidean_determinant_ratio_against_cosh_within_brackets():
    premise(HURWITZ_ID)
    pi_lo, pi_hi = pi_bounds()
    ok = True
    N = 160
    for y in (F(1, 2), F(1), F(1, 3)):
        P = F(1)
        for n in range(N):
            P *= 1 + y * y / (F(2 * n + 1, 2)) ** 2
        # tail: prod_{n >= N} (1 + y^2/(n + 1/2)^2) <= exp(y^2/N) <= 1 + 2 y^2/N
        tail = 1 + 2 * y * y / N
        up_lo, up_hi = exp_bounds(pi_lo * y, pi_hi * y, 40)
        cosh_lo = (up_lo + 1 / up_hi) / 2
        cosh_hi = (up_hi + 1 / up_lo) / 2
        ok = ok and P < cosh_lo and cosh_hi < P * tail
        # and the product is not cosh at another scale: cosh(pi y) with pi replaced by 3 lies below P
        e3_lo, e3_hi = exp_bounds(3 * y, 3 * y, 40)
        ok = ok and (e3_hi + 1 / e3_lo) / 2 < P
    return GA.check("prod (1 + y^2/(n+1/2)^2) lies within the brackets of cosh(pi y)", ok)


def check_binomial_coefficients_give_no_multiplicative_anomaly():
    premise(HURWITZ_ID)
    ok = True
    # binom(-s, j) = (-1)^j s (s+1) ... (s+j-1)/j! as a polynomial in s: constant term 0, linear term (-1)^j/j
    for j in range(1, 9):
        poly = [F(1)]                                                  # coefficients in s, low to high
        for i in range(j):
            # multiply by (s + i)
            new = [F(0)] * (len(poly) + 1)
            for e, c in enumerate(poly):
                new[e] += c * i
                new[e + 1] += c
            poly = new
        poly = [c * (-1) ** j / factorial(j - 1) for c in poly]   # R2 perturbation: drop the 1/j (anomalous weighting)
        ok = ok and poly[0] == 0 and poly[1] == F((-1) ** j, j)
        # and the linear terms sum to -ln(1 + x): coefficient of x^j in -ln(1 + x) is (-1)^j/j
    # the log series: sum_{j<=J} (-1)^{j+1} x^j/j brackets ln(1 + x) at x = 1/4 alternately
    x = F(1, 4)
    partial = [sum(F((-1) ** (j + 1), j) * x ** j for j in range(1, J + 1)) for J in range(1, 12)]
    ok = ok and all(partial[i] > partial[i + 1] if i % 2 == 0 else partial[i] < partial[i + 1] for i in range(10))
    return GA.check("binom(-s, j) = (-1)^j s/j + O(s^2): the regularised determinant has no multiplicative anomaly", ok)
