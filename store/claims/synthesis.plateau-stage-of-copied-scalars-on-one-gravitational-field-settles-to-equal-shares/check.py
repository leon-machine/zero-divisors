"""Two copied scalar fields on one gravitational gauge field: the mass of the direction between them.

Exact arithmetic only (Fractions). Second-order jets in two variables (value, two first and three second
derivatives) carry the potential U = V/F^2 and the field-space form G = 1/F + (3/2) dF dF/F^2 of the frame in
which the scalar curvature has a constant coefficient; the covariant second derivative across a ray is then
an exact rational number at every rational point, compared with the closed forms of the statement.
"""
from fractions import Fraction as F
import GA
import series
from tp_premise import premise

COPY = "dark-matter.mirror-tower-copy-one"
SHARE = "synthesis.decay-through-the-shared-metric-heats-a-mirror-copy-equally-and-the-stage-dilutes-earlier-deposits"
PLANCK = "synthesis.imported-planck-2018-lcdm-parameters"


class Jet:
    """c = (f, f_h, f_k, f_hh, f_hk, f_kk) at a point."""
    def __init__(self, *c):
        self.c = tuple(F(x) for x in c)

    def __add__(self, o):
        o = _jet(o)
        return Jet(*[a + b for a, b in zip(self.c, o.c)])
    __radd__ = __add__

    def __mul__(self, o):
        a, b = self.c, _jet(o).c
        return Jet(a[0] * b[0], a[1] * b[0] + a[0] * b[1], a[2] * b[0] + a[0] * b[2],
                   a[3] * b[0] + 2 * a[1] * b[1] + a[0] * b[3],
                   a[4] * b[0] + a[1] * b[2] + a[2] * b[1] + a[0] * b[4],
                   a[5] * b[0] + 2 * a[2] * b[2] + a[0] * b[5])
    __rmul__ = __mul__

    def inv(self):
        f, h, k, hh, hk, kk = self.c
        return Jet(1 / f, -h / f ** 2, -k / f ** 2, 2 * h * h / f ** 3 - hh / f ** 2,
                   2 * h * k / f ** 3 - hk / f ** 2, 2 * k * k / f ** 3 - kk / f ** 2)


def _jet(x):
    return x if isinstance(x, Jet) else Jet(x, 0, 0, 0, 0, 0)


def _mass(h, k, xi, sign, sigma, direction):
    """3 (Hess U)(e, e) / (G(e, e) U) at (h, k), F = 1 + xi (h^2 + sign k^2), U = (h^4 + k^4)/F^2 (the quartic's
    coefficient cancels), G = 1/F + (3/2) sigma dF dF/F^2; also returns the first derivatives of U, G(e, .), det G."""
    H, K = Jet(h, 1, 0, 0, 0, 0), Jet(k, 0, 1, 0, 0, 0)
    f = 1 + xi * (H * H + sign * (K * K))
    fi = f.inv()
    U = (H * H * H * H + K * K * K * K) * fi * fi
    dF = (2 * xi * H, 2 * xi * sign * K)
    G = [[(fi if i == j else _jet(0)) + F(3, 2) * sigma * (dF[i] * dF[j] * fi * fi) for j in range(2)]
         for i in range(2)]
    g = [[G[i][j].c[0] for j in range(2)] for i in range(2)]
    det = g[0][0] * g[1][1] - g[0][1] ** 2
    gi = [[g[1][1] / det, -g[0][1] / det], [-g[0][1] / det, g[0][0] / det]]

    def d(i, j, m):
        return G[i][j].c[1 + m]

    def gam(a, i, j):
        return sum(gi[a][m] * (d(m, i, j) + d(m, j, i) - d(i, j, m)) for m in range(2)) / 2

    second = [[U.c[3], U.c[4]], [U.c[4], U.c[5]]]
    first, e = U.c[1:3], direction
    hess = sum(e[i] * e[j] * (second[i][j] - sum(gam(a, i, j) * first[a] for a in range(2)))
               for i in range(2) for j in range(2))
    gee = sum(e[i] * e[j] * g[i][j] for i in range(2) for j in range(2))
    mixed = [e[0] * g[0][j] + e[1] * g[1][j] for j in range(2)]
    return 3 * hess / (gee * U.c[0]), first, mixed, det


# (h, xi, sigma): sigma = 1 with the rotation gauge field fixed by h-bar, sigma = 0 with it varied on its own
POINTS = [(F(h), F(x), s) for h in (F(1, 3), 1, F(7, 2), 11) for x in (F(1, 50), F(1, 6), 2, 10000)
          for s in (0, 1)]


def check_mass_across_the_ray_of_one_tower_alone():
    """(ii): mu = -12 xi (1 + (1 + 6 sigma xi)/(F + 6 sigma xi^2 h^2)) < -12 xi on the ray k = 0, a gradient line."""
    premise(COPY)
    ok = True
    for h, xi, s in POINTS:
        m, grad, mixed, det = _mass(h, F(0), xi, 1, s, (0, 1))
        f = 1 + xi * h ** 2
        ok = ok and m == -12 * xi * (1 + (1 + 6 * s * xi) / (f + 6 * s * xi ** 2 * h ** 2)) and m < -12 * xi
        ok = ok and grad[1] == 0 and grad[0] > 0 and mixed[0] == 0 and det > 0
    vals = [_mass(F(1), F(0), F(2), 1, s, (0, 1))[0] for s in (0, 1)]
    ok = ok and vals == [F(-32), F(-320, 9)]
    # without a curvature coupling a lone quartic field gives the empty copy no mass
    ok = ok and [_mass(F(3), F(0), F(0), 1, s, (0, 1))[0] for s in (0, 1)] == [0, 0]
    GA.check("one tower alone: mu = -12 xi (1 + (1 + 6 sigma xi)/(F + 6 sigma xi^2 h^2)) at 32 points", ok)
    return ok


def check_mass_across_the_ray_of_equal_fields():
    """(iii): mu = (24 F + 12/(F + 6 sigma xi^2 R^2))/R^2 > 24 xi on the ray h = k, R^2 = 2 h^2, a gradient line."""
    premise(COPY)
    ok = True
    for h, xi, s in POINTS:
        m, grad, mixed, det = _mass(h, h, xi, 1, s, (1, -1))
        r2 = 2 * h ** 2
        f = 1 + xi * r2
        ok = ok and m == (24 * f + 12 / (f + 6 * s * xi ** 2 * r2)) / r2 and m > 24 * xi
        ok = ok and grad[0] == grad[1] > 0 and mixed[0] == -mixed[1] and det > 0
    ok = ok and [_mass(F(1), F(1), F(2), 1, s, (1, -1))[0] for s in (0, 1)] == [F(306, 5), F(3186, 53)]
    GA.check("equal fields: mu = (24 F + 12/(F + 6 sigma xi^2 R^2))/R^2 at 32 points", ok)
    return ok


def check_equal_fields_are_the_only_minimum_at_fixed_radius():
    """(i): (h^4 + k^4)/(h^2 + k^2)^2 = 1/2 + (1/2)((h^2 - k^2)/(h^2 + k^2))^2, least exactly at h^2 = k^2."""
    ok, least, total = True, [], 0
    for a in range(-6, 7):
        for b in range(-6, 7):
            if a == b == 0:
                continue
            total += 1
            q = F(a ** 4 + b ** 4, (a * a + b * b) ** 2)
            ok = ok and q == F(1, 2) + F((a * a - b * b) ** 2, 2 * (a * a + b * b) ** 2)
            if q == F(1, 2):
                least.append((a, b))
    ok = ok and (len(least), total) == (24, 168) and all(abs(a) == abs(b) for a, b in least)
    GA.check("the angular profile is least, at one half, exactly for equal squares (24 of 168 grid points)", ok)
    return ok


def check_opposite_sign_of_the_second_coupling():
    """(v): with F = 1 + xi (h^2 - k^2) the empty second field has
    mu = 12 xi^2 (h^2 + 6 sigma (1 + xi h^2))/(1 + xi h^2 + 6 sigma xi^2 h^2) > 0."""
    ok = True
    for h, xi, s in POINTS:
        m, grad, mixed, det = _mass(h, F(0), xi, -1, s, (0, 1))
        f = 1 + xi * h ** 2
        ok = ok and m == 12 * xi ** 2 * (h ** 2 + 6 * s * f) / (f + 6 * s * xi ** 2 * h ** 2)
        ok = ok and m > 0 and grad[1] == 0 and mixed[0] == 0 and det > 0
    ok = ok and [_mass(F(1), F(0), F(2), -1, s, (0, 1))[0] for s in (0, 1)] == [F(16), F(304, 9)]
    GA.check("opposite sign: the empty second field has a positive mass squared at 32 points", ok)
    return ok


def check_growth_rate_and_the_free_number_from_the_stored_amplitude():
    """(ii), (iv): s^2 + 3 s - 12 xi has its positive root between 344 and 346 at xi = 10^4; at N = 54 the stored
    amplitude asks xi^2/lambda in (9.76e8, 9.78e8) at sigma = 1 and xi/lambda in (5.86e9, 5.87e9) at sigma = 0."""
    premise(PLANCK)
    premise(SHARE)

    def poly(s, x):
        return s * s + 3 * s - 12 * x

    ok = poly(F(344), 10 ** 4) == -632 and poly(F(346), 10 ** 4) == 754
    lo, hi = series.pi_bracket()
    amp, n2 = F(21, 10 ** 10), F(54 ** 2)
    a, b = n2 / (144 * hi ** 2 * amp), n2 / (144 * lo ** 2 * amp)
    c, e = n2 / (24 * hi ** 2 * amp), n2 / (24 * lo ** 2 * amp)
    ok = ok and 976 * 10 ** 6 < a <= b < 978 * 10 ** 6 and 586 * 10 ** 7 < c <= e < 587 * 10 ** 7
    GA.check("growth exponent between 344 and 346 per e-fold at xi = 10^4; the free number from the amplitude", ok)
    return ok
