"""The stage of slowly decreasing Hubble rate of the anomaly-corrected equation at negative free coefficient:
exact checks.

The stored equation on gamma_0, 3 Mbar^2 H^2 = C/a^4 + 6 alpha H^4 + b (H R' - R^2/12 + H^2 R) with
R = 6(H' + 2 H^2) in the store's sign (lib/gtg.py), is written in H, in the variable w with w^2 = H, and in
u = H' + M^2/6 for b = -Mbar^2/M^2. Identities are checked as identities of truncated power series with
arbitrary rational coefficients and on exact series solutions of the stored equation; the barrier inequalities
at rational points; the means of the oscillating phase as exact means of trigonometric polynomials; the
numbers through rational enclosures (pi, logarithms from lib/series.py). Exact arithmetic only (Fractions).
Units Mbar = 1 in the series; alpha and C then stand for alpha/Mbar^2 and C/Mbar^2.
"""
from fractions import Fraction as F
import GA
import gtg
import series
from tp_premise import premise, quantity

ANOM = "synthesis.trace-anomaly-leaves-no-exact-radiation-field-at-a-tame-wall"
CRIT = "synthesis.red-tilt-criterion-on-power-law-stages-and-the-index-ledger-of-the-stored-sources"
PLANCK = "synthesis.imported-planck-2018-lcdm-parameters"

N = 9          # truncation order of the series


def _d(x):
    return [x[k + 1] * (k + 1) for k in range(len(x) - 1)] + [F(0)]


def _m(*xs):
    out = xs[0]
    for y in xs[1:]:
        out = GA.ps_mul(out, y, N)
    return out


def _sub(x, y):
    return [u - v for u, v in zip(x, y)]


def _add(*xs):
    return [sum(c) for c in zip(*xs)]


def _sc(s, x):
    return [s * u for u in x]


def _pad(x):
    return GA.ps_trunc([F(c) for c in x], N)


def _zero(x, upto):
    return all(c == 0 for c in x[:upto + 1])


def _scale_factor(H, a0):
    """a with a' = a H, a(0) = a0, to order N."""
    a = [F(a0)]
    for k in range(N):
        a.append(sum(a[j] * H[k - j] for j in range(k + 1)) / (k + 1))
    return a


def _scalar(H):
    """R = 6(H' + 2 H^2), the stored scalar of the Robertson-Walker gauge field."""
    return _sc(6, _add(_d(H), _sc(2, _m(H, H))))


def _free_term(H):
    """H R' - R^2/12 + H^2 R, the bracket of the stored density that multiplies b."""
    R = _scalar(H)
    return _add(_m(H, _d(R)), _sc(F(-1, 12), _m(R, R)), _m(H, H, R))


def _stored_residual(H, a, M2, al, c):
    """3 H^2 - C/a^4 - 6 alpha H^4 - b (H R' - R^2/12 + H^2 R) with b = -1/M^2 (units Mbar = 1)."""
    a4inv = GA.ps_inv(_m(a, a, a, a), N)
    return _add(_sc(3, _m(H, H)), _sc(-c, a4inv), _sc(-6 * al, _m(H, H, H, H)), _sc(1 / F(M2), _free_term(H)))


def solve_stage(h0, hd0, M2, al, c, a0=1):
    """Series solution to order N of the stored equation in the form
    2 H H'' + 6 H^2 H' - H'^2 + M^2 H^2 (1 - 2 alpha H^2) - M^2 C/(3 a^4) = 0 from H(0), H'(0), a(0)."""
    H = [F(h0), F(hd0)]
    while len(H) <= N:
        K = len(H) - 2                                   # the right side is known to order K
        Hp = _pad(H)
        a = _scale_factor(Hp, a0)
        Hd = _d(Hp)
        a4inv = GA.ps_inv(_m(a, a, a, a), N)
        H2 = _m(Hp, Hp)
        num = _add(_m(Hd, Hd), _sc(-6, _m(H2, Hd)), _sc(-F(M2), H2), _sc(2 * al * F(M2), _m(H2, H2)),
                   _sc(F(M2) * c / 3, a4inv))
        Hdd = _m(num, GA.ps_inv(_sc(2, Hp), N))
        H.append(Hdd[K] / ((K + 2) * (K + 1)))
    Hp = _pad(H)
    return Hp, _scale_factor(Hp, a0)


ORD3, ORD5 = N - 3, N - 5                      # orders to which identities with three or five derivatives hold
INSTANTS = ((F(2), F(3), F(5)), (F(1), F(1, 2), F(-1, 4)), (F(7, 3), F(-2), F(11, 5)))
SCALARS = (F(57, 2), F(0), F(2466, 245))       # 6(addot/a + adot^2/a^2) at the three instants
TRACE_CASES = ((F(-4), F(1, 7), F(3, 5)), (F(5, 2), F(2, 9), F(0)))      # (b, alpha, C)
FREQ = F(3, 2)
FIRST_PIN = [F(-633, 16), F(-3643, 48)]    # the free term at t = 0 for the two sample scale factors

SAMPLES = ([F(2), F(3), F(5, 2), F(-1, 3), F(7, 4), F(1, 5), F(-2, 7), F(3, 11), F(1, 2), F(-5, 3)],
           [F(1), F(-1, 2), F(2, 3), F(4), F(-3, 5), F(1, 7), F(5, 11), F(-1, 9), F(2), F(1, 13)])


# ---------------------------------------------------------------- check 1
def check_free_term_in_the_hubble_rate_and_the_stable_sign():
    """(i): the stored scalar R = 6(addot/a + H^2) on the gauge field; H R' - R^2/12 + H^2 R =
    6 H H'' + 18 H^2 H' - 3 H'^2 identically; the derivative of the stored equation along a solution is H times
    its trace, Mbar^2 R = alpha E + b Box R; about the flat field b R'' = Mbar^2 R, solved by cos(M t) exactly
    when b M^2 = -Mbar^2 and by cosh(mu t) when b mu^2 = +Mbar^2; b < 0 lies in the first range of the stored
    clause (iv), with the balancing exponent between 1/2 + alpha/(12 b) and 1/2."""
    premise(ANOM)
    ok = True
    got = []
    for (a, ad, add) in INSTANTS:
        Rc = gtg.flrw_flat(a, ad, add).curvature()
        ok = ok and gtg.ricci_scalar(Rc) == 6 * (add / a + (ad / a) ** 2)
        got.append(gtg.ricci_scalar(Rc))
    ok = ok and tuple(got) == SCALARS
    first = []
    for a in SAMPLES:
        ainv = GA.ps_inv(a, N)
        H = _m(_d(a), ainv)
        q = _m(_d(_d(a)), ainv)
        R = _sc(6, _add(q, _m(H, H)))
        Hd, Hdd = _d(H), _d(_d(H))
        ok = ok and R[:ORD3] == _scalar(H)[:ORD3]
        lhs = _free_term(H)
        rhs = _add(_sc(6, _m(H, Hdd)), _sc(18, _m(H, H, Hd)), _sc(-3, _m(Hd, Hd)))
        ok = ok and lhs[:ORD3] == rhs[:ORD3]
        first.append(lhs[0])
        # Phi' + 4 H Phi = H (R - alpha E - b Box R) for Phi = 3 H^2 - C/a^4 - 6 alpha H^4 - b (free term)
        for (b, al, c) in TRACE_CASES:
            a4inv = GA.ps_inv(_m(a, a, a, a), N)
            Phi = _add(_sc(3, _m(H, H)), _sc(-c, a4inv), _sc(-6 * al, _m(H, H, H, H)), _sc(-b, lhs))
            E = _sc(24, _m(H, H, q))
            box = _add(_d(_d(R)), _sc(3, _m(H, _d(R))))
            tr = _add(R, _sc(-al, E), _sc(-b, box))
            ok = ok and _zero(_sub(_add(_d(Phi), _sc(4, _m(H, Phi))), _m(H, tr)), ORD5)
    ok = ok and first == FIRST_PIN
    # linearised about the flat field: b R'' = R (units Mbar = 1)
    cosM = [F(0)] * (N + 1)
    coshm = [F(0)] * (N + 1)
    Mm = FREQ
    tc = series.taylor_cos(N)
    for k in range(N + 1):
        cosM[k] = tc[k] * Mm ** k
        coshm[k] = abs(tc[k]) * Mm ** k
    bneg, bpos = -1 / Mm ** 2, 1 / Mm ** 2
    ok = ok and bneg == F(-4, 9) and cosM[2] == F(-9, 8) and coshm[4] == F(27, 128) and cosM[1] == coshm[3]
    ok = ok and _zero(_sub(_sc(bneg, _d(_d(cosM))), cosM), ORD3)
    ok = ok and _zero(_sub(_sc(bpos, _d(_d(coshm))), coshm), ORD3)
    ok = ok and not _zero(_sub(_sc(bpos, _d(_d(cosM))), cosM), ORD3)
    # stored clause (iv): q(p) = 2 alpha p^2 - 6 b p + 3 b; for b < 0 its root in (0, 1/2)
    def qq(p, al, b):
        return 2 * al * p * p - 6 * b * p + 3 * b
    al, b = F(1), F(-1000)
    p1 = F(1, 2) + al / (12 * b)
    ok = ok and p1 == F(5999, 12000) and qq(p1, al, b) == F(-11999, 72000000) and qq(F(1, 2), al, b) == F(1, 2)
    ok = ok and qq(F(0), al, b) == -3000 and qq(F(1, 3), F(1), F(-2, 9)) == 0
    GA.check("free term 6 H H'' + 18 H^2 H' - 3 H'^2; trace from the derivative of the equation; flat field "
             "oscillates exactly for b < 0, the first range of the stored clause (iv)", ok)
    return ok


# ---------------------------------------------------------------- check 2
def check_square_root_variable_and_the_lyapunov_function():
    """(ii): with H = w^2 and b = -Mbar^2/M^2 the stored equation times M^2/(3 Mbar^2) is
    4 w^3 [w'' + 3 w^2 w' + (M^2/4) w (1 - 2 alpha w^4)] - M^2 C/(3 a^4); for b = +Mbar^2/mu^2 the linear term
    is -(mu^2/4) w; L = w'^2/2 + M^2 w^2/8 has L' + 3 w^2 w'^2 = w' (w'' + 3 w^2 w' + M^2 w/4), and with alpha
    L - alpha M^2 w^6/(12 Mbar^2) has the same derivative, its potential turning over at the root; along an exact
    series solution at alpha = C = 0, L = H'^2/(8H) + M^2 H/8 and L' = -(3/4) H'^2."""
    premise(ANOM)
    ok = True
    for w in SAMPLES:
        H = _m(w, w)
        a = _scale_factor(H, F(3, 2))
        wd, wdd = _d(w), _d(_d(w))
        for (M2, al, c) in ((F(1), F(0), F(0)), (F(9, 4), F(1, 7), F(2, 3))):
            # M^2/(3 Mbar^2) times the stored residual, b = -1/M^2
            lhs = _sc(F(M2) / 3, _stored_residual(H, a, M2, al, c))
            a4inv = GA.ps_inv(_m(a, a, a, a), N)
            osc = _add(wdd, _sc(3, _m(w, w, wd)), _sc(F(M2) / 4, _sub(w, _sc(2 * al, _m(w, w, w, w, w)))))
            rhs = _sub(_sc(4, _m(w, w, w, osc)), _sc(F(M2) * c / 3, a4inv))
            ok = ok and _zero(_sub(lhs, rhs), ORD3) and any(x != 0 for x in rhs[:2])
            # the same with b = +1/mu^2: the linear term changes sign
            mu2 = F(M2)
            lhs_p = _sc(-mu2 / 3, _add(_sc(3, _m(H, H)), _sc(-1 / mu2, _free_term(H))))
            osc_p = _add(wdd, _sc(3, _m(w, w, wd)), _sc(-mu2 / 4, w))
            ok = ok and _zero(_sub(lhs_p, _sc(4, _m(w, w, w, osc_p))), ORD3)
        M2 = F(9, 4)
        L = _add(_sc(F(1, 2), _m(wd, wd)), _sc(M2 / 8, _m(w, w)))
        osc0 = _add(wdd, _sc(3, _m(w, w, wd)), _sc(M2 / 4, w))
        ok = ok and _zero(_sub(_add(_d(L), _sc(3, _m(w, w, wd, wd))), _m(wd, osc0)), ORD3)
        # with alpha: L_alpha = L - alpha M^2 w^6/12 has L_alpha' + 3 w^2 w'^2 = w' (oscillator equation with alpha)
        al = F(1, 7)
        w6 = _m(w, w, w, w, w, w)
        La = _sub(L, _sc(al * M2 / 12, w6))
        osca = _add(osc0, _sc(-al * M2 / 2, _m(w, w, w, w, w)))
        ok = ok and _zero(_sub(_add(_d(La), _sc(3, _m(w, w, wd, wd))), _m(wd, osca)), ORD3)
    # the potential (1/8) w^2 - alpha w^6/12 (M = Mbar = 1) turns over at w^4 = 1/(2 alpha), where it is w^2/12
    for (al, wm) in ((F(1, 32), F(2)), (F(8), F(1, 2))):
        ok = ok and wm ** 4 == 1 / (2 * al)
        ok = ok and F(1, 4) * wm - al * wm ** 5 / 2 == 0
        ok = ok and F(1, 8) * wm ** 2 - al * wm ** 6 / 12 == wm ** 2 / 12
    # growth about the flat field for b > 0: w = exp(lam t) solves w'' = (mu^2/4) w exactly at lam = mu/2
    mu, lam = F(3), F(3, 2)
    ok = ok and lam * lam == mu * mu / 4
    # along an exact solution (alpha = C = 0, M = 1), in H: L = H'^2/(8H) + H/8, L' = -(3/4) H'^2
    for (h0, hd0) in ((F(4), F(-1, 6) + F(1, 3456)), (F(25, 4), F(-1, 5)), (F(1, 2), F(1, 3))):
        H, a = solve_stage(h0, hd0, 1, 0, 0)
        Hd = _d(H)
        ok = ok and _zero(_stored_residual(H, a, 1, 0, 0), ORD3)
        L = _add(_sc(F(1, 8), _m(Hd, Hd, GA.ps_inv(H, N))), _sc(F(1, 8), H))
        ok = ok and _zero(_add(_d(L), _sc(F(3, 4), _m(Hd, Hd))), ORD3)
    H, a = solve_stage(F(4), F(-1, 6) + F(1, 3456), 1, 0, 0)
    L0 = H[1] ** 2 / (8 * H[0]) + H[0] / 8
    ok = ok and H[1] == F(-575, 3456) and L0 == F(191433601, 382205952)
    GA.check("square-root variable: w'' + 3 w^2 w' + (M^2/4) w (1 - 2 alpha w^4) = M^2 C/(12 a^4 w^3); "
             "Lyapunov function with derivative -3 w^2 w'^2; saddle for b > 0", ok)
    return ok


# ---------------------------------------------------------------- check 3
def _udot(u, H, M2, al, rho):
    """u' from u' + 3 H u = H'^2/(2H) + alpha M^2 H^3 + M^2 rho/(6 H), H' = u - M^2/6 (rho = C/a^4)."""
    Hd = u - F(M2) / 6
    return -3 * H * u + Hd * Hd / (2 * H) + al * F(M2) * H ** 3 + F(M2) * rho / (6 * H)


def check_stage_identity_barriers_and_efold_bounds():
    """(iii): on exact series solutions of the stored equation with alpha and C, u = H' + M^2/6 obeys
    u' + 3 H u = H'^2/(2H) + alpha M^2 H^3 + M^2 C/(6 a^4 H); u' > 0 at u = 0 and u' < 0 at u = eps M^2 for
    eps above M^2/(216 H1^2) + alpha H0^2/3 + C/(18 a0^4 H1^2); the sharper barrier M^4/(200 H^2) at
    alpha = C = 0; e-fold bounds 3(H0^2 - H1^2)/M^2 <= N <= 3(H0^2 - H1^2)/M^2 + (9/100) ln(...)."""
    premise(ANOM)
    ok = True
    for (h0, hd0, M2, al, c, a0) in ((F(4), F(-1, 6) + F(1, 3456), F(1), F(0), F(0), F(1)),
                                     (F(4), F(-1, 6) + F(1, 3000), F(1), F(1, 10 ** 6), F(1, 1000), F(1)),
                                     (F(25, 4), F(-3, 8), F(9, 4), F(1, 7), F(2, 3), F(3, 2))):
        H, a = solve_stage(h0, hd0, M2, al, c, a0)
        ok = ok and _zero(_stored_residual(H, a, M2, al, c), ORD3)
        Hd = _d(H)
        u = _add(Hd, [M2 / 6] + [F(0)] * N)
        Hinv = GA.ps_inv(H, N)
        a4inv = GA.ps_inv(_m(a, a, a, a), N)
        rhs = _add(_sc(F(1, 2), _m(Hd, Hd, Hinv)), _sc(al * M2, _m(H, H, H)), _sc(M2 * c / 6, _m(a4inv, Hinv)))
        ok = ok and _zero(_sub(_add(_d(u), _sc(3, _m(H, u))), rhs), ORD3)
        ok = ok and _d(u)[0] == _udot(u[0], h0, M2, al, c / a0 ** 4)
    # the quasi-static value u = M^4/(216 H^2) to first order: u'(0) at H = 4, u = 1/3456
    H, a = solve_stage(F(4), F(-1, 6) + F(1, 3456), 1, 0, 0)
    ok = ok and 2 * H[2] == F(-1151, 95551488) and _udot(F(1, 3456), F(4), 1, 0, 0) == F(-1151, 95551488)
    # barriers (M = 1): lower u = 0, upper u = eps
    eps = F(1, 200)
    for Hh in (F(1), F(3, 2), F(2), F(3), F(9, 2), F(5)):
        ok = ok and _udot(F(0), Hh, 1, 0, 0) == 1 / (72 * Hh) and _udot(F(0), Hh, 1, F(1, 10 ** 9), F(1, 10 ** 4)) > 0
        ok = ok and _udot(eps, Hh, 1, 0, 0) < 0
        # with alpha and radiation inside the stated margin eps > 1/216 + alpha H0^2/3 + rho0/18 (H1 = 1, H0 = 5)
        al, rho0 = F(1, 10 ** 6), F(1, 1000)
        ok = ok and F(1, 216) + al * 25 / 3 + rho0 / 18 < eps and _udot(eps, Hh, 1, al, rho0) < 0
    ok = ok and _udot(eps, F(1), 1, 0, 0) == F(-1391, 720000)
    ok = ok and _udot(F(1, 250), F(1), 1, 0, 0) == F(173, 140625)          # below 1/216 the barrier fails
    ok = ok and F(1, 250) < F(1, 216) < F(1, 200)
    # sharper barrier at alpha = C = 0: g = kappa/H^2; (u - g)' at u = g
    def slope(kappa, Hh):
        g = kappa / Hh ** 2
        return _udot(g, Hh, 1, 0, 0) + 2 * kappa * (g - F(1, 6)) / Hh ** 3
    for Hh in (F(1, 2), F(1), F(2), F(5), F(10)):
        ok = ok and slope(F(1, 200), Hh) < 0 and F(1, 200) / Hh ** 2 < F(1, 6)
    ok = ok and slope(F(1, 250), F(10)) > 0 and slope(F(1, 200), F(1)) == F(-511, 144000)
    # e-folds: dN = H dH/(-H'); with -H' <= 1/6: N >= 3(H0^2 - H1^2); with -H' >= 1/6 - 1/(200 H^2):
    # N <= 3(H0^2 - H1^2) + (9/100) ln((H0^2 - 3/100)/(H1^2 - 3/100)); the antiderivative:
    for Hh in (F(1), F(2), F(9, 2)):
        ok = ok and 6 * Hh * (Hh * Hh - F(3, 100)) + F(9, 50) * Hh == 6 * Hh ** 3
        ok = ok and Hh / (F(1, 6) - F(1, 200) / Hh ** 2) == 6 * Hh ** 3 / (Hh * Hh - F(3, 100))
    H0sq, H1sq = F(21), F(1)
    lower = 3 * (H0sq - H1sq)
    lo, hi = series.log_bounds((H0sq - F(3, 100)) / (H1sq - F(3, 100)))
    upper = lower + F(9, 100) * hi
    ok = ok and lower == 60 and F(6027, 100) < lower + F(9, 100) * lo and upper < F(6028, 100)
    ok = ok and F(458, 100) ** 2 < H0sq < F(459, 100) ** 2
    ok = ok and lower / (1 - 6 * eps) == F(6000, 97)
    GA.check("stage: u' + 3 H u = H'^2/(2H) + alpha M^2 H^3 + M^2 C/(6 a^4 H); invariant band 0 <= u <= eps M^2; "
             "60 e-folds between H^2 = 21 M^2 and M^2, within 0.28", ok)
    return ok


# ---------------------------------------------------------------- check 4
class Trig:
    """Trigonometric polynomial sum_n c[n] cos(n th) + s[n] sin(n th) with rational coefficients."""

    def __init__(self, c=None, s=None):
        self.c = {k: F(v) for k, v in (c or {}).items() if v != 0}
        self.s = {k: F(v) for k, v in (s or {}).items() if v != 0 and k != 0}

    def __mul__(self, o):
        c, s = {}, {}

        def put(d, n, v):
            if n < 0:
                raise ValueError
            d[n] = d.get(n, F(0)) + v
        for m, x in self.c.items():
            for n, y in o.c.items():                    # cos m cos n = (cos(m-n) + cos(m+n))/2
                put(c, abs(m - n), x * y / 2)
                put(c, m + n, x * y / 2)
            for n, y in o.s.items():                    # cos m sin n = (sin(n+m) + sin(n-m))/2
                put(s, m + n, x * y / 2)
                if n != m:
                    put(s, abs(n - m), (x * y / 2) * (1 if n > m else -1))
        for m, x in self.s.items():
            for n, y in o.c.items():                    # sin m cos n
                put(s, m + n, x * y / 2)
                if n != m:
                    put(s, abs(m - n), (x * y / 2) * (1 if m > n else -1))
            for n, y in o.s.items():                    # sin m sin n = (cos(m-n) - cos(m+n))/2
                put(c, abs(m - n), x * y / 2)
                put(c, m + n, -x * y / 2)
        return Trig(c, s)

    def scale(self, k):
        return Trig({n: k * v for n, v in self.c.items()}, {n: k * v for n, v in self.s.items()})

    def d(self):
        """Derivative in th."""
        return Trig({n: n * v for n, v in self.s.items()}, {n: -n * v for n, v in self.c.items()})

    def cos(self, n):
        return self.c.get(n, F(0))

    def sin(self, n):
        return self.s.get(n, F(0))


def check_oscillating_phase_amplitude_law_and_mean_expansion():
    """Reading, after the stage (argued there; the coefficients are exact): for w = A cos th, th' = M/2 (units M = 1): the term 3 w^2 w' is -(3/8) A^3 (sin th + sin 3 th), so
    the resonance condition is A' = -(3/8) A^3, the same as the Lyapunov rate with mean(w^2 w'^2) = A^4/32;
    A^2 = 4/(3t); mean H = 2/(3t), mean H^2 = 2/(3 t^2), R = -(4/t) sin(2 th); first harmonic correction
    -(3/16) A^3 sin 3 th."""
    premise(ANOM)
    ok = True
    half = F(1, 2)
    w = Trig({1: 1})                                    # cos th, A = 1
    wt = w.d().scale(half)                              # time derivative at th' = 1/2
    fr = (w * w * wt).scale(3)                          # 3 w^2 w'
    ok = ok and fr.sin(1) == F(-3, 8) and fr.sin(3) == F(-3, 8) and fr.c == {} and set(fr.s) == {1, 3}
    # w'' + w/4 for w = A(t) cos th is -A' sin th + A'' cos th: resonance -A' - (3/8) A^3 = 0
    rate_res = F(-3, 8)
    # Lyapunov route: L = A^2/8, L' = -3 mean(w^2 w'^2) = -3 A^4/32, so A A'/4 = -3 A^4/32
    mean_w2wt2 = (w * w * wt * wt).cos(0)
    ok = ok and mean_w2wt2 == F(1, 32) and (wt * wt).cos(0) == F(1, 8) and (w * w).cos(0) == half
    rate_lyap = -3 * mean_w2wt2 * 4
    ok = ok and rate_lyap == rate_res
    # y = A^2: y' = 2 A A' = -(3/4) y^2, solved by y = 4/(3t)
    for t in (F(1), F(7, 2), F(40)):
        y, yd = F(4) / (3 * t), -F(4) / (3 * t * t)
        ok = ok and yd == 2 * rate_res * y * y
        ok = ok and y * (w * w).cos(0) == F(2) / (3 * t)                 # mean H
        ok = ok and y * y * (w * w * w * w).cos(0) == F(2) / (3 * t * t)  # mean H^2
        ok = ok and (y * (w * w).cos(0)) ** 2 == F(2, 3) * y * y * (w * w * w * w).cos(0)
    ok = ok and (w * w * w * w).cos(0) == F(3, 8)
    # mean H = p/t with p = 2/3; R = 6 H' to leading order = 6 y d/dt cos^2 th = -3 y sin 2 th = -(4/t) sin 2 th
    Hosc = (w * w)
    Rlead = Hosc.d().scale(half).scale(6)
    ok = ok and Rlead.sin(2) == -3 and set(Rlead.s) == {2} and Rlead.c == {} and -3 * F(4, 3) == -4
    # first correction: w1'' + w1/4 = +(3/8) A^3 sin 3 th, w1 = k sin 3 th: (1/4 - 9/4) k = 3/8
    k = F(3, 8) / (F(1, 4) - F(9, 4))
    w1 = Trig(None, {3: k})
    lhs = w1.d().d().scale(F(1, 4))
    ok = ok and k == F(-3, 16) and lhs.sin(3) + w1.sin(3) / 4 == F(3, 8) == -fr.sin(3)
    GA.check("oscillating phase: A' = -(3/8) A^3 by resonance and by the Lyapunov rate, A^2 = 4/(3t), "
             "mean H = 2/(3t), R = -(4M/t) sin(M t + phase)", ok)
    return ok


# ---------------------------------------------------------------- check 5
def _weight_series(H):
    """F = 1 + R/(3 M^2) and Q/Mbar^2 = 3 F'^2/(2 F (H + F'/(2F))^2) for M = 1."""
    Fs = _add([F(1)] + [F(0)] * N, _sc(F(1, 3), _scalar(H)))
    Fd = _d(Fs)
    Finv = GA.ps_inv(Fs, N)
    den = _add(H, _sc(F(1, 2), _m(Fd, Finv)))
    Q = _sc(F(3, 2), _m(Fd, Fd, Finv, GA.ps_inv(_m(den, den), N)))
    return Fs, Q


def check_spectrum_under_sr_by_the_stored_criterion_and_the_coefficient_from_the_stored_amplitude():
    """(v): on an exact series solution inside the band, with N0 = 3 H^2/M^2: Q N0/(2 Mbar^2) and
    F M^2/(4 H^2) within 1/N0 of 1; the local friction excess f = -1 - (1 + eps_H)(2 + Q'/(H Q)) of the stored
    form (E) within 1/N0^2 of -3 - 2/N0, so the stored index 3 - 2 nu = 3 + f is -2/N0 and red (f^2 > 9);
    amplitude N0^2/(24 pi^2 |b|), tensor ratio 12/N0^2, running -2/N0^2; |b| from the stored A_s; the term in
    alpha at the exit of the pivot is (127/45) A_s/N0."""
    premise(ANOM)
    premise(CRIT)
    premise(PLANCK)
    ok = True
    pins = {}
    for h0 in (F(4), F(9, 2), F(6)):
        N0 = 3 * h0 * h0
        H, a = solve_stage(h0, F(-1, 6) + 1 / (216 * h0 * h0), 1, 0, 0)
        Fs, Q = _weight_series(H)
        epsH = -H[1] / (H[0] * H[0])
        qQ = _d(Q)[0] / (H[0] * Q[0])
        f = -1 - (1 + epsH) * (2 + qQ)
        ratio_Q = Q[0] * N0 / 2
        ratio_F = Fs[0] / (4 * h0 * h0)
        ok = ok and 1 < ratio_Q < 1 + 1 / N0 and 1 < ratio_F < 1 + 1 / N0
        ok = ok and abs(epsH - 1 / (2 * N0)) < 1 / N0 ** 2
        ok = ok and abs(f - (-3 - 2 / N0)) < 1 / N0 ** 2
        ok = ok and f * f > 9 and abs((3 + f) + 2 / N0) < 1 / N0 ** 2
        # amplitude and tensor ratio from the weights: Delta^2 pi^2 = H^2/(4Q), Delta_t^2 pi^2 = 2 H^2/F
        amp = h0 * h0 / (4 * Q[0])
        ten = 2 * h0 * h0 / Fs[0]
        ok = ok and abs(amp / (N0 * N0 / 24) - 1) < 1 / N0 and abs((ten / amp) / (12 / N0 ** 2) - 1) < 1 / N0
        pins[h0] = (ratio_Q, epsH)
    ok = ok and pins[F(4)] == (F(7229947214464702671745, 7180581348630501626892), F(575, 55296))
    # the stored form (E) with (f, kappa, P) = (-3 - 2/N0, 0, 0): q = 1, D = f^2, nu = |f|/2, index 3 - 2 nu
    for N0 in (F(50), F(54), F(60)):
        f = -3 - 2 / N0
        ok = ok and 3 - abs(f) == -2 / N0 and f * f > 9
        ok = ok and F(30225, 10000) <= abs(f) <= F(30477, 10000)        # inside the stored three-sigma window
    lo_w, hi_w = 2 / F(477, 10000), 2 / F(225, 10000)                   # the window in N0
    ok = ok and F(4192, 100) < lo_w < F(4193, 100) and F(8888, 100) < hi_w < F(8889, 100)
    ok = ok and [n for n in (41, 42, 88, 89) if lo_w <= n <= hi_w] == [42, 88]
    ok = ok and 1 - 2 / F(54) == F(26, 27) and 12 / F(54) ** 2 == F(1, 243) and -2 / F(54) ** 2 == F(-1, 1458)
    ok = ok and F(96296, 100000) < F(26, 27) < F(96297, 100000) and F(411, 100000) < F(1, 243) < F(412, 100000)
    # |b| = N0^2/(24 pi^2 A_s) with the stored A_s = (2.100 +- 0.030)e-9
    As, dAs = F(2100, 10 ** 12), F(30, 10 ** 12)
    plo, phi = series.pi_bounds()
    ok = ok and F(314159, 100000) < plo and phi < F(314160, 100000)

    def b_bounds(N0, A):
        return N0 * N0 / (24 * phi * phi * A), N0 * N0 / (24 * plo * plo * A)
    for (N0, lo, hi) in ((F(50), F(5025), F(5026)), (F(54), F(5862), F(5863)), (F(60), F(7237), F(7238))):
        bl, bh = b_bounds(N0, As)
        ok = ok and lo * 10 ** 6 < bl and bh < hi * 10 ** 6
    ok = ok and 54 * 54 / (24 * As) == F(405, 7) * 10 ** 9
    ok = ok and F(142, 10000) < dAs / As < F(143, 10000)
    # mass of the scalar mode M = Mbar/sqrt|b| and the Hubble rate at the exit, in GeV, at N0 = 54
    Mbar = quantity("quantity.reduced-planck-mass")
    bl, bh = b_bounds(F(54), As)
    ok = ok and (F(317, 100) * 10 ** 13) ** 2 * bh < Mbar ** 2 and Mbar ** 2 < (F(319, 100) * 10 ** 13) ** 2 * bl
    ok = ok and (F(134, 100) * 10 ** 14) ** 2 * bh < 18 * Mbar ** 2 < (F(136, 100) * 10 ** 14) ** 2 * bl
    # the term in alpha at the exit: x = 2 alpha H^2/Mbar^2 = 2 alpha N0/(3 |b|) = (127/45) A_s/N0
    alpha_pi2 = F(127, 720)
    for N0 in (F(50), F(54), F(60)):
        x = 2 * alpha_pi2 * N0 * 24 * As / (3 * N0 * N0)
        ok = ok and x == F(127, 45) * As / N0
    x54 = F(127, 45) * As / 54
    ok = ok and F(109, 10 ** 12) < x54 < F(110, 10 ** 12)
    # 60 e-folds start at H0^2 = 21 M^2 (check 3): x0 = 2 alpha 21 M^2/Mbar^2 = 42 alpha/|b| at N0 = 54
    x0 = 2 * alpha_pi2 * 21 * 24 * As / F(54) ** 2
    ok = ok and x0 == F(889, 14580) * As and F(128, 10 ** 12) < x0 < F(129, 10 ** 12)
    GA.check("spectrum under (SR): Q = 2 Mbar^2/N0, stored form (E) with f = -3 - 2/N0, index -2/N0, amplitude "
             "N0^2/(24 pi^2 |b|), ratio 12/N0^2; |b| = 5.862e9 at N0 = 54 from the stored amplitude", ok)
    return ok
