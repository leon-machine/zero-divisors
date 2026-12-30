"""The lightest neutrino mass on the real texture with no 120: exact checks.

Family matrices are real symmetric 3 x 3 matrices over the rationals. J is the all-ones matrix, Pi = 1 - J/3,
E = e3 e3^T, O1 = diag(1, -1, 0), O2 = e1 e3^T + e3 e1^T - e2 e3^T - e3 e2^T (the two symmetric matrices odd under
the exchange of the first two families). The texture is

    M_e = c (J + a0 E + a1 O1 + a2 O2),  M_D = d (J + b0 E + b1 O1 + b2 O2),  M_R = alpha Pi + M3 J/3,

and the light matrix in units d^2/alpha is N = G (Pi + J/(3 rho)) G with G = J + B and rho = M3/alpha.

Eigenvalues are enclosed exactly: the number of eigenvalues of a rational symmetric matrix M below a rational x is
the negative index of M - x (GA.congruence_signature, Sylvester's law of inertia), so bisection gives rational
brackets of any width. The squared mixing elements are traces of products of the eigenprojectors
adj(lambda - M)/p'(lambda), evaluated in rational interval arithmetic on those brackets. No floating point is used.
"""
from fractions import Fraction as F

import GA
from GA import congruence_signature, mat_mul
from tp_premise import premise

BREAKING = "neutrino.breaking-relation"
THETA23 = "synthesis.theta23-at-s3-s2-direction"
NUFIT = "synthesis.imported-nufit-6-oscillation-parameter-ranges"
RANK1 = "neutrino.rank-one-seesaw-ordering-sum-double"
NO120 = "synthesis.no-120-excludes-hierarchical-second-stage"
SUMRULE = "synthesis.solar-angle-light-plane-sum-rule"

# the stored windows (not perturbed by the mutation test: the checks pin the computed observables instead)
WIN = {
    "D21": (F(73, 10**6), F(77, 10**6)),           # eV^2, neutrino.rank-one-seesaw-ordering-sum-double
    "D31": (F(245, 10**5), F(255, 10**5)),         # eV^2, same
    "s12": (F(275, 1000), F(345, 1000)),           # NuFIT 6.0 three-sigma, the same in all four analyses
    "mt": (F(594, 10**4), F(596, 10**4)),          # m_mu/m_tau, synthesis.theta23-at-s3-s2-direction
    "em": (F(483, 10**5), F(484, 10**5)),          # m_e/m_mu, the stored 0.06955^2 lies inside
}
# the four analyses of the imported Fact, each with its own windows of sin^2 theta_23 and sin^2 theta_13; a point
# fits an ordering only if it lies inside every window of ONE analysis of that ordering (never their union)
ANALYSES = {
    "normal_19": ((F(430, 1000), F(596, 1000)), (F(2023, 10**5), F(2376, 10**5))),
    "normal_24": ((F(435, 1000), F(585, 1000)), (F(2030, 10**5), F(2388, 10**5))),
    "inverted_19": ((F(437, 1000), F(597, 1000)), (F(2053, 10**5), F(2397, 10**5))),
    "inverted_24": ((F(440, 1000), F(584, 1000)), (F(2060, 10**5), F(2409, 10**5))),
}

# the instances: (a0, a1, a2), (b0, b1, b2), rho
INST = {
    "massless": ((F(-48939, 200000), F(-92249, 10**6), F(-35593, 500000)), (F(-66049, 160000), F(4, 5), F(143, 1000)),
                 F(-489, 25)),
    "h_minus_small_b0": ((F(-117, 500000), F(-642267, 10**6), F(-6167, 20000)), (F(-7, 100), F(363, 400), F(7161, 25000)),
                         F(-4691, 1000)),
    "h_minus_small_norm": ((F(-123099, 500000), F(-80181, 10**6), F(-62509, 10**6)),
                           (F(-13251, 50000), F(25481, 50000), F(5957, 50000)), F(-20299, 500)),
    "h_plus_ten_thousand": ((F(-141941, 10**6), F(366129, 10**6), F(252897, 10**6)),
                            (F(-1, 4), F(5567, 50000), F(4379, 20000)), F(10000)),
    "h_plus_thousand": ((F(-142321, 10**6), F(365381, 10**6), F(126237, 500000)),
                        (F(-18, 25), F(31611, 100000), F(62497, 100000)), F(1000)),
    "h_positive_b0": ((F(-1787, 12500), F(-72961, 200000), F(-31529, 125000)),
                      (F(94053, 10**6), F(40741, 10**6), F(79837, 10**6)), F(158991)),
    "heavy_unit": ((F(-33001, 156250), F(-583413, 2000000), F(-779997, 10**7)),
                   (F(675633, 2000000), F(1657793, 5000000), F(-1347787, 2500000)), F(144788387, 10**7)),
    "heavy_wide": ((F(-315899, 1250000), F(62663, 10**7), F(67937, 5000000)),
                   (F(94417, 125000), F(2587089, 2000000), F(592227, 10**7)), F(-17629327, 2000000)),
    "stored_branch": ((F(286223, 10**6), F(-169, 4000), F(-5217, 250000)),
                      (F(-13289, 500000), F(-3321, 62500), F(-13861, 500000)), F(-41659, 20)),
    "inverted": ((F(-27917, 500000), F(-514519, 10**6), F(-319117, 10**6)),
                 (F(-41939, 100000), F(47057, 100000), F(4617, 25000)), F(-22383, 1000)),
    "h_stored_branch_wide": ((F(35821, 125000), F(-21127, 500000), F(-20587, 10**6)),
                             (F(-1921469, 500000), F(390047, 500000), F(94019, 100000)), F(-3)),
    "h_ratio_sixty_six": ((F(-252843, 10**6), F(-7087, 500000), F(769, 200000)),
                          (F(-95441, 100000), F(18813, 50000), F(471707, 10**6)), F(66)),
}

ONE = [[F(int(i == j)) for j in range(3)] for i in range(3)]
JM = [[F(1)] * 3 for _ in range(3)]
PI = [[ONE[i][j] - F(1, 3) for j in range(3)] for i in range(3)]


# --------------------------------------------------------------------------------------------------
# rational intervals
# --------------------------------------------------------------------------------------------------

class Iv(object):
    """A closed interval with rational ends."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = self.lo if hi is None else F(hi)
        assert self.lo <= self.hi

    def __add__(self, o):
        o = iv(o)
        return Iv(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return Iv(-self.hi, -self.lo)

    def __sub__(self, o):
        return self + (-iv(o))

    def __rsub__(self, o):
        return iv(o) - self

    def __mul__(self, o):
        o = iv(o)
        p = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return Iv(min(p), max(p))

    __rmul__ = __mul__

    def inv(self):
        assert self.lo > 0 or self.hi < 0
        return Iv(1 / self.hi, 1 / self.lo)

    def over(self, o):
        return self * iv(o).inv()

    def sq(self):
        if self.lo >= 0:
            return Iv(self.lo ** 2, self.hi ** 2)
        if self.hi <= 0:
            return Iv(self.hi ** 2, self.lo ** 2)
        return Iv(0, max(self.lo ** 2, self.hi ** 2))

    def mod(self):
        if self.lo >= 0:
            return self
        if self.hi <= 0:
            return -self
        return Iv(0, max(-self.lo, self.hi))

    def inside(self, w):
        return w[0] <= self.lo and self.hi <= w[1]


def iv(x):
    return x if isinstance(x, Iv) else Iv(x)


def outward(x, k):
    """The interval rounded outward to denominators 10^k."""
    s = 10 ** k
    return Iv(F((x.lo * s).__floor__(), s), F((x.hi * s).__ceil__(), s))


# --------------------------------------------------------------------------------------------------
# the texture, its light matrix, exact eigenvalue brackets and eigenprojectors
# --------------------------------------------------------------------------------------------------

def texture(c0, c1, c2):
    """J + c0 E + c1 O1 + c2 O2."""
    return [[1 + c1, F(1), 1 + c2], [F(1), 1 - c1, 1 - c2], [1 + c2, 1 - c2, 1 + c0]]


def light_matrix(b, rho):
    """G (Pi + J/(3 rho)) G with G = J + B: the light matrix in units d^2/alpha."""
    G = texture(*b)
    K = [[PI[i][j] + 1 / (3 * rho) for j in range(3)] for i in range(3)]
    return mat_mul(mat_mul(G, K), G)


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def adj3(M):
    c = [[F(0)] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [k for k in range(3) if k != i]
            s = [k for k in range(3) if k != j]
            c[j][i] = (-1) ** (i + j) * (M[r[0]][s[0]] * M[r[1]][s[1]] - M[r[0]][s[1]] * M[r[1]][s[0]])
    return c


def below(M, x):
    """The number of eigenvalues of the symmetric matrix M that are less than x (law of inertia)."""
    return congruence_signature([[M[i][j] - x * ONE[i][j] for j in range(3)] for i in range(3)])[1]


def brackets(M, digits=28):
    """Rational brackets [lo, hi] of the three eigenvalues in increasing order, lo <= lambda_k < hi."""
    R = 1 + max(sum(abs(x) for x in row) for row in M)
    width = F(1, 10 ** digits)
    out = []
    for k in range(3):
        lo, hi = -R, R
        while hi - lo > width:
            mid = (lo + hi) / 2
            if below(M, mid) <= k:
                lo = mid
            else:
                hi = mid
        out.append(Iv(lo, hi))
    return out


def projector(M, lam):
    """adj(lam - M)/p'(lam) in interval arithmetic: the projector on the eigenline of a simple eigenvalue."""
    tr = M[0][0] + M[1][1] + M[2][2]
    A = adj3(M)
    e2 = A[0][0] + A[1][1] + A[2][2]
    l2 = lam.sq()
    dp = 3 * l2 - 2 * tr * lam + e2
    return [[(l2 * ONE[i][j] + lam * (M[i][j] - tr * ONE[i][j]) + A[i][j]).over(dp) for j in range(3)]
            for i in range(3)]


def overlap(P, Q):
    t = Iv(0)
    for i in range(3):
        for j in range(3):
            t = t + P[i][j] * Q[j][i]
    return t


def by_modulus(lams):
    """Brackets sorted by modulus; the moduli must be separated."""
    s = sorted(lams, key=lambda t: t.mod().lo)
    assert s[0].mod().hi < s[1].mod().lo and s[1].mod().hi < s[2].mod().lo
    return s


def observe(name, inverted=False):
    """Enclosures of every observable of an instance.

    em, mt: the charged-lepton mass ratios; s12, s23, s13: the squared sines of the mixing angles in the standard
    parametrisation, read from the squared mixing elements; D21, D31: the splittings in units (d^2/alpha)^2
    (for inverted ordering D31 is the modulus of the splitting of the third from the second); light: the
    lightest mass in units d^2/alpha; total: the sum of the three; signs: the signs of the three light
    eigenvalues in the order nu1, nu2, nu3; lo2, hi2: bounds on the square of the scale d^2/alpha in eV, namely
    every scale that puts both splittings inside their windows has its square in [lo2.lo, hi2.hi], and every
    square in [lo2.hi, hi2.lo] is such a scale."""
    a, b, rho = INST[name]
    Me = texture(*a)
    N = light_matrix(b, rho)
    le = by_modulus(brackets(Me))
    ln = by_modulus(brackets(N))
    if inverted:
        ln = [ln[1], ln[2], ln[0]]
    Pe = [projector(Me, x) for x in le]
    Pn = [projector(N, x) for x in ln]
    U2 = [[outward(overlap(Pe[i], Pn[j]), 24) for j in range(3)] for i in range(3)]
    me = [x.mod() for x in le]
    m = [x.mod() for x in ln]
    s13 = U2[0][2]
    D21 = m[1].sq() - m[0].sq()
    D31 = (m[1].sq() - m[2].sq()) if inverted else (m[2].sq() - m[0].sq())
    lo2 = Iv(max(WIN["D21"][0] / D21.hi, WIN["D31"][0] / D31.hi), max(WIN["D21"][0] / D21.lo, WIN["D31"][0] / D31.lo))
    hi2 = Iv(min(WIN["D21"][1] / D21.hi, WIN["D31"][1] / D31.hi), min(WIN["D21"][1] / D21.lo, WIN["D31"][1] / D31.lo))
    return {"em": me[0].over(me[1]), "mt": me[1].over(me[2]), "s12": U2[0][1].over(1 - s13),
            "s23": U2[1][2].over(1 - s13), "s13": s13, "D21": D21, "D31": D31,
            "light": m[2] if inverted else m[0], "total": m[0] + m[1] + m[2], "lo2": lo2, "hi2": hi2,
            "signs": [1 if x.lo > 0 else (-1 if x.hi < 0 else 0) for x in ln],
            "esigns": [1 if x.lo > 0 else -1 for x in le], "rows": [U2[i][0] + U2[i][1] + U2[i][2] for i in range(3)]}


def in_windows(o, analysis):
    """Every dimensionless observable inside its stored window, the two angles with analysis-dependent windows
    inside those of the named analysis, and a scale exists that puts both splittings inside theirs."""
    w23, w13 = ANALYSES[analysis]
    return (o["em"].inside(WIN["em"]) and o["mt"].inside(WIN["mt"]) and o["s12"].inside(WIN["s12"])
            and o["s23"].inside(w23) and o["s13"].inside(w13)
            and o["D21"].lo > 0 and o["D31"].lo > 0 and o["lo2"].hi < o["hi2"].lo)


def analyses_met(o, ordering):
    """The analyses of the ordering whose windows of the two angles the point lies inside."""
    return sorted(a for a in ANALYSES if a.startswith(ordering) and in_windows(o, a))


def millionths(x):
    """floor(10^6 x.lo) and floor(10^6 x.hi): equal when the enclosure pins six decimals."""
    return ((x.lo * 10 ** 6).__floor__(), (x.hi * 10 ** 6).__floor__())


def mev2(tenths):
    """The square, in eV^2, of a mass given in tenths of a meV."""
    return F(tenths, 10 ** 4) ** 2


def discriminant(b):
    """D = b0 b1^2 + (b1 - 2 b2)^2."""
    return b[0] * b[1] ** 2 + (b[1] - 2 * b[2]) ** 2


def breaking(b):
    return [[b[1], F(0), b[2]], [F(0), -b[1], -b[2]], [b[2], -b[2], b[0]]]


def norm_bound(b):
    """A rational upper bound of the operator norm of B = b0 E + b1 O1 + b2 O2."""
    lam = brackets(breaking(b), 12)
    return max(-lam[0].lo, lam[2].hi)


def norm_floor(b):
    """A rational lower bound of the operator norm of B."""
    lam = brackets(breaking(b), 12)
    return max(-lam[0].hi, lam[2].lo)


def lemma_order_ratio(b):
    """m1/m2 at the order of the breaking lemma: the squared ratio of the two nonzero eigenvalues of the
    compression Pi B Pi (an interval)."""
    C = mat_mul(mat_mul(PI, breaking(b)), PI)
    zero, small, large = by_modulus(brackets(C))
    return (small.mod().over(large.mod())).sq()


# --------------------------------------------------------------------------------------------------
# the checks
# --------------------------------------------------------------------------------------------------

# sample data of the first and third checks (inputs, not asserted values)
GRID = [(F(b0, 2), F(b1, 3), F(b2, 5)) for b0 in range(-2, 3) for b1 in range(-3, 4) for b2 in range(-3, 4)]
RHOS = (F(7, 2), F(-66), F(1000))
TOL = F(1, 10 ** 19)
BOUND_CASES = [INST[n][1:] for n in ("h_plus_ten_thousand", "h_plus_thousand", "h_positive_b0", "heavy_unit")] + [
    ((F(1, 4), F(-1, 5), F(1, 3)), F(40)), ((F(-1, 2), F(1, 10), F(-1, 7)), F(3)),
    ((F(286, 1000), F(0), F(0)), F(66)), ((F(-1), F(1, 2), F(1, 2)), F(1, 2))]


def check_determinant_of_the_texture_and_product_of_the_light_masses():
    """(i): det(J + B) = -D on a grid that determines the polynomial (degree one in b0, two in b1 and in b2),
    the lemma's form of the light matrix, and det N = D^2/rho."""
    premise(BREAKING)
    ok = True
    total = F(0)
    for b in GRID:
        D = discriminant(b)
        G = texture(*b)
        ok = ok and det3(G) == -D
        total += D
        for rho in RHOS:
            N = light_matrix(b, rho)
            # the lemma's form: B Pi B + q q^T/(3 rho), q = (J + B) u'
            B = [[G[i][j] - JM[i][j] for j in range(len(G))] for i in range(len(G))]
            q = [sum(row) for row in G]
            L = mat_mul(mat_mul(B, PI), B)
            L = [[L[i][j] + q[i] * q[j] / (rho + rho + rho) for j in range(len(G))] for i in range(len(G))]
            ok = ok and N == L and det3(N) * rho == D * D
    # the grid has 245 points, enough for degrees (1, 2, 2); the sum of D over it is pinned
    ok = ok and len(GRID) == 245 and total == F(11956, 45)
    # pinned values at one point: b = (2, 3, 5) has D = 2 * 9 + 49 = 67, det(J + B) = -67, det N = 67^2/rho
    b = (F(2), F(3), F(5))
    ok = ok and discriminant(b) == 67 and det3(texture(*b)) == -67 and det3(light_matrix(b, F(67))) == 67
    GA.check("det(J + B) = -(b0 b1^2 + (b1 - 2 b2)^2), the light matrix is the lemma's, and det N = D^2/rho", ok)
    return ok


def check_zero_locus_and_the_massless_state():
    """(ii): for a prescribed massless state v the texture is fixed, with b0 = -(v.u')^2/(v.e3)^2; on the locus the
    kernel is the stated vector; for b0 > 0 the discriminant is positive unless the second stage vanishes."""
    premise(BREAKING)
    premise(SUMRULE)
    ok = True
    count = 0
    for v1 in range(-3, 4):
        for v2 in range(-3, 4):
            for v3 in (-2, -1, 1, 3):
                if v1 == v2:
                    continue
                s = F(v1 + v2 + v3)
                b = (-s ** 2 / F(v3) ** 2, -2 * s / (v1 - v2), s * (v1 + v2) / (F(v3) * (v1 - v2)))
                G = texture(*b)
                Gv = [G[i][0] * v1 + G[i][1] * v2 + G[i][2] * v3 for i in range(3)]
                N = light_matrix(b, F(-7))
                Nv = [N[i][0] * v1 + N[i][1] * v2 + N[i][2] * v3 for i in range(3)]
                ok = ok and Gv == [0, 0, 0] and Nv == [0, 0, 0] and discriminant(b) == 0
                # the kernel read from the coefficients is parallel to v
                k = (b[1] * b[2] + b[1] - 2 * b[2], b[1] * b[2] - b[1] + 2 * b[2], -b[1] ** 2)
                ok = ok and k[0] * v2 == k[1] * v1 and k[1] * v3 == k[2] * v2 and k[0] * v3 == k[2] * v1
                count += 1
    ok = ok and count == 168
    # the sign of the stored perturbative instance: D = b0 b1^2 + (b1 - 2 b2)^2 > 0 for b0 > 0 unless b1 = b2 = 0
    for b0 in (F(1, 100), F(286, 1000), F(1)):
        for b1 in range(-4, 5):
            for b2 in range(-4, 5):
                D = discriminant((b0, F(b1, 7), F(b2, 7)))
                ok = ok and ((D > 0) if (b1, b2) != (0, 0) else D == 0)
    # the certified massless instance lies on the locus and its light matrix has a null direction
    a, b, rho = INST["massless"]
    ok = ok and discriminant(b) == 0 and b[0] == -(1 - 2 * b[2] / b[1]) ** 2
    ok = ok and congruence_signature(light_matrix(b, rho)) == (2, 0, 1)
    GA.check("the lightest mass vanishes exactly on b0 b1^2 + (b1 - 2 b2)^2 = 0, with the stated massless state", ok)
    return ok


def check_hierarchy_bound_for_positive_ratio():
    """(iii): for rho > 0 the two largest light masses obey m_mid/m_max <= rho s^2/(3 - s)^2 for every s >= ||B||,
    s < 3; and the stored splittings force m2/m3 > 0.169 in normal ordering."""
    premise(BREAKING)
    premise(RANK1)
    ok = True
    for b, rho in BOUND_CASES:
        s = norm_bound(b)
        low, mid, top = brackets(light_matrix(b, rho))
        ok = ok and rho > 0 and s < 3 and low.lo > -TOL
        # m_mid <= s^2 and m_max >= (3 - s)^2/rho, so m_mid (3 - s)^2 <= rho s^2 m_max
        ok = ok and mid.hi <= s * s + TOL and top.hi >= (3 - s) * (3 - s) / rho
        ok = ok and mid.lo * (3 - s) * (3 - s) <= rho * s * s * top.hi
    ok = ok and len(BOUND_CASES) == 8
    # normal ordering with the stored splittings: (m2/m3)^2 >= Dm21/Dm31 >= 73/2550, between 0.169^2 and 0.170^2
    r = F(73, 2550)
    k = F(169, 1000)
    ok = ok and k * k < r < (k + F(1, 1000)) * (k + F(1, 1000))
    # so rho s^2 > 0.169 (3 - s)^2: at s = 1 the right side is 0.676, and at rho = 1000 the inequality
    # fails at s = 0.038 and holds at s = 0.039
    ok = ok and k * (3 - 1) * (3 - 1) == F(676, 1000)
    lo = F(38, 1000)
    hi = lo + F(1, 1000)
    ok = ok and 1000 * lo * lo < k * (3 - lo) * (3 - lo) and 1000 * hi * hi > k * (3 - hi) * (3 - hi)
    GA.check("for rho > 0 the hierarchy of the two largest masses is bounded by rho ||B||^2/(3 - ||B||)^2", ok)
    return ok


def check_instances_with_lightest_mass_at_most_a_tenth_of_a_millielectronvolt():
    """(iv): six instances inside every stored window whose lightest mass is at most 0.1 meV at every admissible
    scale: one exactly massless, on each sign of M3/alpha, and one with b0 > 0."""
    premise(BREAKING)
    premise(THETA23)
    premise(NUFIT)
    premise(RANK1)
    premise(NO120)
    ok = True
    pins = {"massless": (276890, 435519, 22385, 4834, 59499),
            "h_minus_small_b0": (280728, 443658, 23777, 4839, 59583),
            "h_minus_small_norm": (279238, 440143, 23853, 4830, 59412),
            "h_plus_ten_thousand": (283404, 567035, 20693, 4839, 59424),
            "h_plus_thousand": (281078, 569739, 20565, 4838, 59417),
            "h_positive_b0": (280776, 572555, 20281, 4832, 59499)}
    met = {"massless": ["normal_19", "normal_24"], "h_minus_small_b0": ["normal_24"],
           "h_minus_small_norm": ["normal_24"], "h_plus_ten_thousand": ["normal_19", "normal_24"],
           "h_plus_thousand": ["normal_19", "normal_24"], "h_positive_b0": ["normal_19"]}
    for name in sorted(pins):
        o = observe(name)
        ok = ok and analyses_met(o, "normal") == met[name]
        # outside the order of the breaking lemma: ||B||^2 |M3/alpha| above 4 at every one of the six points
        ok = ok and norm_floor(INST[name][1]) ** 2 * abs(INST[name][2]) > 4
        got = tuple(millionths(o[k]) for k in ("s12", "s23", "s13", "em", "mt"))
        ok = ok and got == tuple((p, p) for p in pins[name])
        # the lightest mass squared, in eV^2, at the largest admissible scale
        ok = ok and o["light"].sq().hi * o["hi2"].hi <= mev2(1)
        a, b, rho = INST[name]
        if name == "massless":
            ok = ok and o["signs"] == [0, 1, 1] and o["light"].hi < F(1, 10 ** 20) and rho == F(-489, 25)
        else:
            ok = ok and discriminant(b) != 0 and 0 not in o["signs"]
    # signs of M3/alpha and of b0, and the sizes quoted in the statement
    ok = ok and INST["h_minus_small_b0"][2] < 0 and INST["h_minus_small_b0"][1][0] == F(-7, 100)
    ok = ok and INST["h_minus_small_norm"][2] < 0 and norm_bound(INST["h_minus_small_norm"][1]) < F(57, 100)
    ok = ok and INST["h_plus_ten_thousand"][2] == 10000 and INST["h_plus_ten_thousand"][1][0] == F(-1, 4)
    ok = ok and norm_bound(INST["h_plus_ten_thousand"][1]) < F(47, 100)
    ok = ok and INST["h_plus_thousand"][2] == 1000 and INST["h_plus_thousand"][1][0] == F(-18, 25)
    ok = ok and INST["h_positive_b0"][1][0] > 0 and INST["h_positive_b0"][2] == 158991
    ok = ok and norm_bound(INST["massless"][1]) < F(85, 100)
    # at the massless point the lemma's order would give m1/m2 between 0.166 and 0.167, where the exact value is 0
    r = lemma_order_ratio(INST["massless"][1])
    ok = ok and F(166, 1000) < r.lo and r.hi < F(167, 1000)
    # the smallest of the six values of ||B||^2 |M3/alpha| is at the point with |b0| = 0.07: between 4.69 and 4.70
    b, rho = INST["h_minus_small_b0"][1:]
    ok = ok and F(469, 100) < norm_floor(b) ** 2 * abs(rho) and norm_bound(b) ** 2 * abs(rho) < F(470, 100)
    # the sum of the masses of the massless instance at every admissible scale: between 58.0 and 59.3 meV
    o = observe("massless")
    ok = ok and o["total"].sq().lo * o["lo2"].lo >= mev2(580)
    ok = ok and o["total"].sq().hi * o["hi2"].hi <= mev2(593)
    GA.check("six instances inside every stored window have lightest mass at most 0.1 meV, one of them zero", ok)
    return ok


def check_instances_without_the_hierarchy_and_on_the_stored_charged_branch():
    """(v): two instances inside the windows of the first normal-ordering analysis with a heavy lightest state
    (above 25.8 meV with both norms below 1; above 47.5 meV with ||B|| < 1.31), and an instance on the stored
    charged-lepton branch (a0 = 0.286223) with ||B|| < 0.073 and lightest mass between 2.7 and 2.9 meV."""
    premise(BREAKING)
    premise(THETA23)
    premise(NUFIT)
    premise(RANK1)
    ok = True
    o = observe("heavy_unit")
    ok = ok and analyses_met(o, "normal") == ["normal_19"]
    ok = ok and tuple(millionths(o[k]) for k in ("s12", "s23", "s13")) == ((343999,) * 2, (595500,) * 2, (20279,) * 2)
    ok = ok and o["light"].sq().lo * o["lo2"].lo >= mev2(258)
    ok = ok and o["light"].sq().hi * o["hi2"].hi <= mev2(260)
    ok = ok and o["total"].sq().lo * o["lo2"].lo >= mev2(1090)
    ok = ok and norm_bound(INST["heavy_unit"][1]) < 1 and norm_bound(INST["heavy_unit"][0]) < 1
    o = observe("heavy_wide")
    ok = ok and analyses_met(o, "normal") == ["normal_19"]
    ok = ok and tuple(millionths(o[k]) for k in ("s12", "s23", "s13")) == ((344000,) * 2, (595500,) * 2, (23710,) * 2)
    ok = ok and o["light"].sq().lo * o["lo2"].lo >= mev2(475)
    ok = ok and o["total"].sq().lo * o["lo2"].lo >= mev2(1650)
    ok = ok and 1 < norm_floor(INST["heavy_wide"][1]) and norm_bound(INST["heavy_wide"][1]) < F(131, 100)
    ok = ok and norm_bound(INST["heavy_wide"][0]) < 1
    o = observe("stored_branch")
    ok = ok and analyses_met(o, "normal") == ["normal_19", "normal_24"]
    ok = ok and tuple(millionths(o[k]) for k in ("s12", "s23", "s13")) == ((310045,) * 2, (513995,) * 2, (22165,) * 2)
    ok = ok and o["light"].sq().lo * o["lo2"].lo >= mev2(27)
    ok = ok and o["light"].sq().hi * o["hi2"].hi <= mev2(29)
    ok = ok and o["total"].sq().lo * o["lo2"].lo >= mev2(613)
    ok = ok and o["total"].sq().hi * o["hi2"].hi <= mev2(626)
    a, b, rho = INST["stored_branch"]
    ok = ok and a[0] == F(286223, 10 ** 6) and norm_bound(b) < F(73, 1000) and rho < -2082 and o["esigns"] == [-1, 1, 1]
    GA.check("without the hierarchy: lightest mass above 25.8 and 47.5 meV at two points, 2.8 meV on the stored branch", ok)
    return ok


def check_instances_at_most_a_tenth_of_a_millielectronvolt_beyond_norm_one():
    """(vii): two instances with lightest mass at most 0.1 meV at every admissible scale and ||B|| above 1: one on
    the stored charged-lepton branch (a0 = 0.286568, rho = -3, 4.27 < ||B|| < 4.28, inside both normal-ordering
    analyses) and one at rho = 66, the ratio of the stored perturbative instance (1.32 < ||B|| < 1.33, inside the
    first analysis)."""
    premise(BREAKING)
    premise(THETA23)
    premise(NUFIT)
    premise(RANK1)
    ok = True
    a, b, rho = INST["h_stored_branch_wide"]
    o = observe("h_stored_branch_wide")
    ok = ok and analyses_met(o, "normal") == ["normal_19", "normal_24"]
    got = tuple(millionths(o[k]) for k in ("s12", "s23", "s13", "em", "mt"))
    ok = ok and got == tuple((p, p) for p in (285500, 500091, 23241, 4838, 59570))
    # lightest mass at most 0.07 meV at the largest admissible scale; the sum between 58.2 and 58.7 meV
    ok = ok and o["light"].sq().hi * o["hi2"].hi <= F(7, 10 ** 5) ** 2
    ok = ok and o["total"].sq().lo * o["lo2"].lo >= mev2(582) and o["total"].sq().hi * o["hi2"].hi <= mev2(587)
    # the stored charged-lepton branch: a0 = 0.286568, the eigenvalue signs of the stored-branch instance of (v)
    ok = ok and a[0] == F(35821, 125000) and F(286, 1000) < a[0] < F(287, 1000) and norm_bound(a) < F(29, 100)
    ok = ok and o["esigns"] == [-1, 1, 1] and observe("stored_branch")["esigns"] == [-1, 1, 1]
    ok = ok and rho == -3 and F(427, 100) < norm_floor(b) and norm_bound(b) < F(428, 100)
    ok = ok and discriminant(b) != 0 and o["signs"] == [1, -1, 1]
    a, b, rho = INST["h_ratio_sixty_six"]
    o = observe("h_ratio_sixty_six")
    ok = ok and analyses_met(o, "normal") == ["normal_19"]
    got = tuple(millionths(o[k]) for k in ("s12", "s23", "s13", "em", "mt"))
    ok = ok and got == tuple((p, p) for p in (276321, 430808, 23609, 4830, 59591))
    # lightest mass at most 0.09 meV at the largest admissible scale; the sum between 58.9 and 59.2 meV
    ok = ok and o["light"].sq().hi * o["hi2"].hi <= F(9, 10 ** 5) ** 2
    ok = ok and o["total"].sq().lo * o["lo2"].lo >= mev2(589) and o["total"].sq().hi * o["hi2"].hi <= mev2(592)
    ok = ok and rho == 66 and a[0] < 0 and F(132, 100) < norm_floor(b) and norm_bound(b) < F(133, 100)
    ok = ok and discriminant(b) != 0 and o["signs"] == [1, 1, 1]
    GA.check("beyond norm one: lightest mass at most 0.1 meV on the stored charged branch and at M3/alpha = 66", ok)
    return ok


def check_inverted_ordering_instance_and_the_stored_phase_ranges():
    """(vi): an inverted-ordering instance inside the stored angle and splitting windows; the stored three-sigma
    ranges of delta_CP for inverted ordering contain neither 180 nor 360 degrees, those for normal ordering both."""
    premise(NUFIT)
    premise(RANK1)
    premise(BREAKING)
    ok = True
    o = observe("inverted", inverted=True)
    ok = ok and analyses_met(o, "inverted") == ["inverted_24"]
    ok = ok and tuple(millionths(o[k]) for k in ("s12", "s23", "s13")) == ((333954,) * 2, (504783,) * 2, (24051,) * 2)
    ok = ok and o["signs"] == [1, -1, 1]
    # the lightest mass (the third) between 16.7 and 17.1 meV, the sum above 120 meV
    ok = ok and o["light"].sq().lo * o["lo2"].lo >= mev2(167)
    ok = ok and o["light"].sq().hi * o["hi2"].hi <= mev2(171)
    ok = ok and o["total"].sq().lo * o["lo2"].lo >= mev2(1200)
    # the mixing matrix is real: the squared elements of each row sum to one (orthogonality of the real frames)
    ok = ok and all(r.lo <= 1 <= r.hi and r.hi - r.lo < F(1, 10 ** 20) for r in o["rows"])
    # stored ranges of delta_CP in degrees (the four analyses of the imported Fact)
    inverted = ((201, 348), (201, 335))
    normal = ((96, 422), (124, 364))
    ok = ok and sum(lo + hi for lo, hi in inverted) == 1085 and sum(lo + hi for lo, hi in normal) == 1006
    half_turn = 180
    ok = ok and all(not (lo <= half_turn <= hi) and not (lo <= half_turn + half_turn <= hi) for lo, hi in inverted)
    ok = ok and all(lo <= half_turn <= hi and lo <= half_turn + half_turn <= hi for lo, hi in normal)
    # the nearest ends: the inverted ranges start 21 degrees above the half turn and end 12 below the full turn
    ok = ok and min(lo for lo, hi in inverted) - half_turn == 21 and half_turn + half_turn - max(hi for lo, hi in inverted) == 12
    GA.check("an inverted-ordering instance fits the stored angles and splittings; its real phase is excluded", ok)
    return ok
