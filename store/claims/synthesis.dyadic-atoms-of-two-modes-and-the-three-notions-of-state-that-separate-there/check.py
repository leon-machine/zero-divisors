"""synthesis.dyadic-atoms-of-two-modes-and-the-three-notions-of-state-that-separate-there: exact checks.

Cl(l,l) of l modes: e_k (square +1, index 2k), f_k (square -1, index 2k+1); the dagger sends a blade to its
inverse; v_k = (e_k + f_k)/2, w_k = (e_k - f_k)/2; P_0 = w_1 v_1 ... w_l v_l; s_I = v_{i1} ... v_{im} P_0 for
I = {i1 < ... < im}, numbered by the binary number of I (mode k is bit k-1), so for two modes s_0 = P_0,
s_1 = v_1 P_0, s_2 = v_2 P_0, s_3 = v_1 v_2 P_0 as in the stored results.  A ray of Q^n is written as its
primitive integer vector with first nonzero entry positive.  Everything is integer or Fraction arithmetic.
"""
from fractions import Fraction as F
from itertools import combinations, product

import GA
from tp_premise import premise

ONE = GA.sc(F(1))
BOX4 = 4            # rays of Q^4 are searched among primitive integer vectors with entries up to this bound
BOX2 = 12           # the same for Q^2, and for the sector vectors a(x, y)
GRID = 40           # the stored family is sampled at r = j/64 for |j| up to this bound
POWERS = 14         # five coordinates: one primitive vector of square 2^k for every k below this bound
EIGHTEEN = [
    [(0, 0, 0, 1), (0, 0, 1, 0), (1, 1, 0, 0), (1, -1, 0, 0)],
    [(0, 0, 0, 1), (0, 1, 0, 0), (1, 0, 1, 0), (1, 0, -1, 0)],
    [(1, -1, 1, -1), (1, -1, -1, 1), (1, 1, 0, 0), (0, 0, 1, 1)],
    [(1, -1, 1, -1), (1, 1, 1, 1), (1, 0, -1, 0), (0, 1, 0, -1)],
    [(0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 1), (1, 0, 0, -1)],
    [(1, -1, -1, 1), (1, 1, 1, 1), (1, 0, 0, -1), (0, 1, -1, 0)],
    [(1, 1, -1, 1), (1, 1, 1, -1), (1, -1, 0, 0), (0, 0, 1, 1)],
    [(1, 1, -1, 1), (-1, 1, 1, 1), (1, 0, 1, 0), (0, 1, 0, -1)],
    [(1, 1, 1, -1), (-1, 1, 1, 1), (1, 0, 0, 1), (0, 1, -1, 0)],
]       # the nine contexts of the stored result on two-valued weights
STORED_VALUES = [F(2), F(14, 5), F(82, 29), F(478, 169), F(2786, 985)]     # the stored values S_0 .. S_4, for comparison


# ------------------------------------------------------------------ the algebra of l modes
def clean(x):
    return {b: c for b, c in x.items() if c != 0}


class Modes(object):
    def __init__(self, l):
        self.l, self.n = l, 2 ** l
        self.sq = tuple([1, -1] * l)
        self.e = [GA.gen(2 * j) for j in range(l)]
        self.f = [GA.gen(2 * j + 1) for j in range(l)]
        self.p = [self.prod(self.f[j], self.e[j]) for j in range(l)]
        h = F(1, 2)
        self.v = [self.lin((h, self.e[j]), (h, self.f[j])) for j in range(l)]
        self.w = [self.lin((h, self.e[j]), (-h, self.f[j])) for j in range(l)]
        self.p0 = ONE
        for j in range(l):
            self.p0 = self.prod(self.p0, self.w[j], self.v[j])
        self.s = []
        for idx in range(self.n):
            x = self.p0
            for j in reversed(range(l)):
                if (idx >> j) % 2:
                    x = self.prod(self.v[j], x)
            self.s.append(x)
        self.sd = [self.dagger(x) for x in self.s]
        self.blades = [ONE] + [{tuple(c): F(1)} for r in range(1, 2 * l + 1) for c in combinations(range(2 * l), r)]

    def prod(self, *xs):
        r = ONE
        for x in xs:
            r = GA.mul(r, x, self.sq)
        return clean(r)

    def lin(self, *terms):
        r = {}
        for c, x in terms:
            r = GA.add(r, GA.scal(F(c), x))
        return clean(r)

    def dagger(self, x):
        out = {}
        for b, c in x.items():
            g = len(b)
            s = (-1) ** (g * (g - 1) // 2)
            for i in b:
                s *= self.sq[i]
            out[b] = c * s
        return out

    def mat(self, x):
        """m(x): s_i^dagger x s_j = m(x)_ij P_0."""
        c0 = self.p0[()]
        out = []
        for i in range(self.n):
            row = []
            for j in range(self.n):
                y = self.prod(self.sd[i], x, self.s[j])
                m = y.get((), F(0)) / c0
                assert y == clean(GA.scal(m, self.p0))
                row.append(m)
            out.append(row)
        return out

    def atom(self, r):
        y = self.lin(*[(r[i], self.s[i]) for i in range(self.n)])
        return clean(GA.scal(F(1, dot(r, r)), self.prod(y, self.dagger(y))))

    def chsh(self):
        a1, a2, b1, b2 = self.e[0], self.p[0], self.prod(self.e[1], self.p[0]), self.p[1]
        c = self.lin((1, self.prod(a1, b1)), (1, self.prod(a1, b2)), (1, self.prod(a2, b1)), (-1, self.prod(a2, b2)))
        return (a1, a2, b1, b2), c, self.prod(self.e[0], self.f[1])


def s0(x):
    return x.get((), F(0))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def ray(r):
    g = 0
    for c in r:
        g = gcd(g, c)
    s = next(c for c in r if c)
    s = g if s > 0 else -g
    return tuple(c // s for c in r)


def is_power_of_two(n):
    while n % 2 == 0:
        n //= 2
    return n == 1


def dyadic(x):
    return is_power_of_two(F(x).denominator)


def projector_is_dyadic(r):
    n = dot(r, r)
    return all(dyadic(F(a * b, n)) for a in r for b in r)


def dyadic_rays(dim, box):
    out = set()
    for r in product(range(-box, box + 1), repeat=dim):
        if any(r) and ray(r) == r and projector_is_dyadic(r):
            out.add(r)
    return sorted(out)


def quad(m, r, t=None):
    t = r if t is None else t
    return sum(r[i] * m[i][j] * t[j] for i in range(len(r)) for j in range(len(t)))


def transpose(m):
    return [[m[j][i] for j in range(len(m))] for i in range(len(m))]


def isqrt(n):
    x = 0
    while (x + 1) * (x + 1) <= n:
        x += 1
    return x


def isqrt_big(n):
    lo, hi = 0, 1
    while hi * hi <= n:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid
    return lo


def four_squares(n):
    """Integers (a, b, c, d) with a^2 + b^2 + c^2 + d^2 = n, by search, largest term first."""
    a = isqrt_big(n)
    while a >= 0:
        r1 = n - a * a
        b = min(a, isqrt_big(r1))
        while b >= 0:
            r2 = r1 - b * b
            c = min(b, isqrt_big(r2))
            while c >= 0:
                d = isqrt_big(r2 - c * c)
                if d * d == r2 - c * c:
                    return (a, b, c, d)
                c -= 1
            b -= 1
        a -= 1
    return None


def det(m):
    m = [[F(c) for c in row] for row in m]
    n, d = len(m), F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            m[r] = [a - f * b for a, b in zip(m[r], m[c])]
    return d


def next_sector_pair(x, y):
    """T(x, y) = (-y, 2y - x): it changes the sign of D' = y^2 - x^2 + 2xy."""
    return (-y, 2 * y - x)


def sector_vector(x, y):
    """a(x, y) = x u_1 + y u_2 with u_1 = (1,0,0,1), u_2 = (0,1,-1,0): the vectors with K a = a."""
    return (x, y, -y, x)


def off_sector_vector(z, w):
    """b(z, w) = z u_3 + w u_4 with u_3 = (1,0,0,-1), u_4 = (0,1,1,0): the vectors with K b = -b."""
    return (z, w, w, -z)


def dyadic_orthogonal_group():
    """Orthogonal matrices with entries in Z[1/2] of size four, as tuples of columns with doubled entries."""
    units = []
    for i in range(4):
        for s in (2, -2):
            u = [0, 0, 0, 0]
            u[i] = s
            units.append(tuple(u))
    units += list(product((1, -1), repeat=4))
    group = []

    def extend(cols):
        if len(cols) == 4:
            group.append(tuple(tuple(cols[j][i] for j in range(4)) for i in range(4)))
            return
        for u in units:
            if all(dot(u, c) == 0 for c in cols):
                extend(cols + [u])
    extend([])
    return units, group


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)) for i in range(4))


def apply(m, r):
    return tuple(sum(m[i][j] * r[j] for j in range(4)) for i in range(4))


# ------------------------------------------------------------------ checks
def check_blades_have_integer_matrices_and_matrix_units_have_dyadic_coefficients():
    premise("synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear")
    premise("synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    ok = True
    m2 = Modes(2)
    ok = ok and m2.s[1] == m2.prod(m2.v[0], m2.p0) and m2.s[3] == m2.prod(m2.v[0], m2.v[1], m2.p0)
    rows = []
    for b in m2.blades:
        mb = m2.mat(b)
        ok = ok and all(c.denominator == 1 for row in mb for c in row)
        ok = ok and m2.mat(m2.dagger(b)) == transpose(mb)
        rows.append([c for row in mb for c in row])
    ok = ok and len(rows) == 16 and abs(det(rows)) == 65536        # the index 2^16 of the blade order in M_4(Z)
    dens = set()
    for i in range(4):
        for j in range(4):
            unit = m2.prod(m2.s[i], m2.sd[j])
            dens |= {c.denominator for c in unit.values()}
            mu = m2.mat(unit)
            ok = ok and all(mu[a][b] == (1 if (a, b) == (i, j) else 0) for a in range(4) for b in range(4))
    ok = ok and dens == {4}
    m1 = Modes(1)
    ok = ok and abs(det([[c for row in m1.mat(b) for c in row] for b in m1.blades])) == 4      # stored index
    m3 = Modes(3)
    for g in m3.e + m3.f:
        mg = m3.mat(g)
        ok = ok and all(c in (0, 1, -1) for row in mg for c in row) and m3.mat(m3.dagger(g)) == transpose(mg)
    ok = ok and all(dyadic(c) for i in (0, 5, 7) for j in (2, 6) for c in m3.prod(m3.s[i], m3.sd[j]).values())
    GA.check("blades of one, two and three modes have integer matrices; matrix units have dyadic coefficients", ok)
    return ok


def check_atoms_with_dyadic_coefficients_are_four_twenty_four_and_unbounded_from_five_coordinates():
    premise("synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear")
    premise("synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three")
    ok = True
    # the tables of the descent: four squares with t odd entries are 0 modulo 8 only for t = 0
    sq8 = sorted({(a * a) % 8 for a in range(8)})
    ok = ok and sq8 == [0, 1, 4]
    for t in range(5):
        sums = {(t + sum(ev)) % 8 for ev in product((0, 4), repeat=4 - t)}
        ok = ok and ((0 in sums) == (t == 0))
    ok = ok and all((a * a + b * b) % 4 != 0 for a in range(4) for b in range(4) if a % 2 or b % 2)
    rays4 = dyadic_rays(4, BOX4)
    counts = {}
    for r in rays4:
        counts[dot(r, r)] = counts.get(dot(r, r), 0) + 1
    ok = ok and len(rays4) == 24 and counts == {1: 4, 2: 12, 4: 8}
    ok = ok and all(max(abs(c) for c in r) == 1 for r in rays4)
    rays2 = dyadic_rays(2, BOX2)
    ok = ok and rays2 == [(0, 1), (1, -1), (1, 0), (1, 1)]
    # five coordinates: 1 + four squares represents every power of two primitively
    found = set()
    for k in range(POWERS):
        r = (1,) + four_squares(2 ** k - 1)
        ok = ok and dot(r, r) == 2 ** k and projector_is_dyadic(r)
        found.add(ray(r))
    ok = ok and len(found) == POWERS
    # the atoms as elements of Cl(2,2)
    m2 = Modes(2)
    for r in rays4:
        q = m2.atom(r)
        ok = ok and m2.prod(q, q) == q and clean(m2.dagger(q)) == q and s0(q) == F(1, 4)
        ok = ok and all(dyadic(c) for c in q.values())
        ok = ok and all(m2.prod(q, g, q) == clean(GA.scal(4 * s0(m2.prod(q, g)), q)) for g in m2.e + m2.f)
    ok = ok and any(c.denominator % 3 == 0 for c in m2.atom((1, 1, 1, 0)).values())
    ok = ok and not projector_is_dyadic((1, 1, 1, 0)) and not projector_is_dyadic((2, 1, 0, 0))
    eighteen = sorted({ray(r) for ctx in EIGHTEEN for r in ctx})
    ok = ok and len(eighteen) == 18 and all(r in rays4 for r in eighteen)
    # nine contexts, every one of the eighteen rays in exactly two: 9 is odd, so no two-valued weight
    ok = ok and len(EIGHTEEN) == 9 and len(EIGHTEEN) % 2 == 1
    ok = ok and all(dot(ctx[i], ctx[j]) == 0 for ctx in EIGHTEEN for i in range(4) for j in range(i))
    ok = ok and all(sum(r in [ray(t) for t in ctx] for ctx in EIGHTEEN) == 2 for r in eighteen)
    others = sorted(r for r in rays4 if r not in eighteen)
    ok = ok and others == [(0, 0, 1, -1), (0, 1, 0, 1), (0, 1, 1, 0), (1, -1, 1, 1), (1, 0, 0, 0), (1, 1, -1, -1)]
    frames = [fr for fr in combinations(rays4, 4) if all(dot(fr[i], fr[j]) == 0 for i in range(4) for j in range(i))]
    ok = ok and len(frames) == 24 and all(sum(r in fr for fr in frames) == 4 for r in rays4)
    GA.check("dyadic atoms: 4 on one mode, 24 on two (norms 1, 2, 4), one for every power of two in five coordinates", ok)
    return ok


def check_dyadic_pure_states_have_chsh_value_at_most_two_at_every_dyadic_configuration():
    premise("synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear")
    ok = True
    m2 = Modes(2)
    (a1, a2, b1, b2), c, k = m2.chsh()
    mc, mk = m2.mat(c), m2.mat(k)
    ok = ok and mc == [[-1, -1, 1, -1], [-1, 1, -1, -1], [1, -1, 1, 1], [-1, -1, 1, -1]]
    ok = ok and m2.prod(c, c) == m2.lin((4, ONE), (4, k)) and m2.prod(k, c) == c and m2.prod(k, k) == ONE
    ok = ok and clean(m2.dagger(c)) == c and clean(m2.dagger(k)) == k and s0(c) == 0 and s0(k) == 0
    cperp = m2.mat(m2.prod(c, b1, b2))
    rays4 = dyadic_rays(4, BOX4)
    values = {}
    sector = set()
    for r in rays4:
        n = dot(r, r)
        x = F(quad(mc, r), n)
        ok = ok and x == 4 * s0(m2.prod(m2.atom(r), c))
        values[x] = values.get(x, 0) + 1
        if F(quad(mk, r), n) == 1:
            sector.add((x, F(quad(cperp, r), n)))
    ok = ok and values == {0: 4, 1: 8, -1: 8, 2: 2, -2: 2}
    ok = ok and sector == {(2, 2), (2, -2), (-2, 2), (-2, -2)}
    # every configuration of observables with dyadic coefficients
    units, group = dyadic_orthogonal_group()
    ok = ok and len(units) == 24 and len(group) == 1152
    obs = [g for g in group if all(g[i][j] == g[j][i] for i in range(4) for j in range(i))]
    ok = ok and len(obs) == 140
    idx = {g: i for i, g in enumerate(obs)}
    for x in (a1, a2, b1, b2):
        ok = ok and tuple(tuple(int(2 * t) for t in row) for row in m2.mat(x)) in idx
    refl = m2.lin((1, ONE), (-2, m2.atom((1, 1, 1, 1))))      # an observable that is not a blade
    ok = ok and m2.prod(refl, refl) == ONE and clean(m2.dagger(refl)) == refl and all(dyadic(t) for t in refl.values())
    ok = ok and len(refl) > 1 and tuple(tuple(int(2 * t) for t in row) for row in m2.mat(refl)) in idx
    # the group has two orbits on the 24 atoms, so two atoms suffice (conjugation carries configurations along)
    orbits = set()
    for r in rays4:
        orbits.add(frozenset(ray(apply(g, r)) for g in group))
    ok = ok and sorted(len(o) for o in orbits) == [12, 12]
    n_obs = len(obs)
    commute = [[mm(obs[i], obs[j]) == mm(obs[j], obs[i]) for j in range(n_obs)] for i in range(n_obs)]
    partners = {}
    configurations = 0
    best = F(0)
    for rep in sorted(min(o) for o in orbits):
        n = dot(rep, rep)
        img = [apply(g, rep) for g in obs]                     # twice the image of the atom's vector
        gram = [[dot(img[a], img[b]) for b in range(n_obs)] for a in range(n_obs)]
        for i in range(n_obs):
            for j in range(n_obs):
                if (i, j) not in partners:
                    partners[(i, j)] = [b for b in range(n_obs) if commute[i][b] and commute[j][b]]
                    configurations += len(partners[(i, j)]) ** 2
                cb = partners[(i, j)]
                top = max(gram[i][b] + gram[j][b] for b in cb) + max(gram[i][b] - gram[j][b] for b in cb)
                best = max(best, F(top, 4 * n))
    ok = ok and configurations == 2364736 and best == 2
    GA.check("the 24 atoms have values 0, +-1, +-2 at the stored settings and at most 2 at all 2364736 configurations", ok)
    return ok


def check_stored_family_separates_mixtures_states_and_non_negative_weights():
    premise("synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear")
    premise("synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three")
    ok = True
    m2 = Modes(2)
    (a1, a2, b1, b2), c, k = m2.chsh()
    pk = m2.lin((F(1, 2), ONE), (F(1, 2), k))

    def rho(r):
        return m2.lin((F(1, 2), pk), (F(r) * F(1, 2), c))

    def omega(r, x):
        return 4 * s0(m2.prod(rho(r), x))
    r0 = F(5, 16)
    stored = m2.prod(m2.lin((1, ONE), (1, k)), m2.lin((1, ONE), (r0, c)))
    ok = ok and all(omega(r0, b) == s0(m2.prod(stored, b)) for b in m2.blades)
    ok = ok and omega(r0, c) == 8 * r0 and all(dyadic(omega(r0, b)) for b in m2.blades)
    # (a) mixtures of dyadic atoms: the ends r = 1/4 and r = -1/4
    ok = ok and rho(F(1, 4)) == m2.lin((F(1, 2), m2.atom((0, 1, -1, 0))), (F(1, 2), m2.atom((1, -1, 1, 1))))
    ok = ok and rho(F(-1, 4)) == m2.lin((F(1, 2), m2.atom((1, 0, 0, 1))), (F(1, 2), m2.atom((1, 1, -1, 1))))
    ok = ok and rho(r0) == m2.lin((F(1, 2) + 2 * r0, rho(F(1, 4))), (F(1, 2) - 2 * r0, rho(F(-1, 4))))
    # (b) the states of (P): 16 rho_r is a square plus 4 (1 - 8 r^2) P_K, and for 8 r^2 > 1 a square has negative value
    h = m2.lin((2, pk), (2 * r0, c))
    ok = ok and GA.scal(F(16), rho(r0)) == m2.lin((1, m2.prod(h, h)), (4 * (1 - 8 * r0 * r0), pk))
    ok = ok and 8 * r0 * r0 < 1 and 8 * r0 > 2
    t = m2.lin((4, pk), (-1, c))
    ok = ok and clean(m2.dagger(t)) == t and omega(F(1, 2), m2.prod(t, t)) == -8
    # (c) weights on the 24 dyadic atoms are alpha + beta r
    rays4 = dyadic_rays(4, BOX4)
    lines = {}
    for r in rays4:
        q = m2.atom(r)
        alpha = omega(0, q)
        beta = omega(1, q) - alpha
        ok = ok and omega(F(1, 2), q) == alpha + beta * F(1, 2)
        lines[(alpha, beta)] = lines.get((alpha, beta), 0) + 1
    ok = ok and len(lines) == 5 and lines == {(F(1, 2), F(1)): 2, (F(1, 2), F(-1)): 2, (F(1, 4), F(1, 2)): 8, (F(1, 4), F(-1, 2)): 8,
                          (F(0), F(0)): 4}
    half = F(1, 2)
    ok = ok and omega(half, c) == 4 and rho(half) == m2.lin((F(1, 4), ONE), (F(1, 4), k), (F(1, 4), c))
    ok = ok and [omega(half, m2.prod(x, y)) for x in (a1, a2) for y in (b1, b2)] == [1, 1, 1, -1]
    ok = ok and omega(half, m2.atom((1, 0, -1, 1))) == F(-1, 6) and omega(half, m2.atom((0, 0, 1, -2))) == F(-1, 10)
    # the three conditions on a grid of dyadic r = j/64: (M) |r| <= 1/4 with dyadic weights, (S) 8 r^2 < 1, (W) |r| <= 1/2
    in_m = in_s = in_w = 0
    for j in range(-GRID, GRID + 1):
        r = F(j, 64)
        w_plus, w_minus = F(1, 2) + 2 * r, F(1, 2) - 2 * r        # weights of rho_{1/4}, rho_{-1/4} in rho_r
        mixture = w_plus >= 0 and w_minus >= 0 and dyadic(w_plus) and dyadic(w_minus)
        witness = 8 * (1 - 8 * r * r)                              # omega_r(t t^dagger) for t = 8r P_K - C
        ok = ok and witness != 0
        state = witness > 0 and all(dyadic(alpha + beta * r) for alpha, beta in lines)
        weight = all(alpha + beta * r >= 0 for alpha, beta in lines)
        ok = ok and (not mixture or state) and (not state or weight)
        in_m, in_s, in_w = in_m + mixture, in_s + state, in_w + weight
    ok = ok and (in_m, in_s, in_w) == (33, 45, 65)
    tw = m2.lin((F(11, 4), pk), (-1, c))                           # t at r = 11/32, where 8 r^2 = 121/128 < 1
    ok = ok and omega(F(11, 32), m2.prod(tw, tw)) == 8 * (1 - 8 * F(11, 32) * F(11, 32)) and 8 * F(11, 32) == F(11, 4)
    # with rational weights a mixture of dyadic atoms need not be a dyadic state: r = 1/12, weights 2/3 and 1/3
    third = F(1, 12)
    ok = ok and rho(third) == m2.lin((F(2, 3), rho(F(1, 4))), (F(1, 3), rho(F(-1, 4))))
    ok = ok and omega(third, c) == F(2, 3) and not dyadic(omega(third, c)) and 8 * third * third < 1
    # the bound 4 for every weight that is non-negative on the dyadic atoms
    for x in (a1, a2):
        for y in (b1, b2):
            z = m2.prod(x, y)
            plus = [r for r in rays4 if m2.prod(z, m2.atom(r)) == m2.atom(r)]
            minus = [r for r in rays4 if m2.prod(z, m2.atom(r)) == GA.neg(m2.atom(r))]
            pair_p = [(r, u) for r in plus for u in plus if dot(r, u) == 0]
            pair_m = [(r, u) for r in minus for u in minus if dot(r, u) == 0]
            ok = ok and len(pair_p) > 0 and len(pair_m) > 0
            (r, u), (r2, u2) = pair_p[0], pair_m[0]
            ok = ok and z == m2.lin((1, m2.atom(r)), (1, m2.atom(u)), (-1, m2.atom(r2)), (-1, m2.atom(u2)))
    # every dyadic projector of rank two is a sum of two orthogonal dyadic atoms
    units, group = dyadic_orthogonal_group()
    planes = [g for g in group if all(g[i][j] == g[j][i] for i in range(4) for j in range(i))
              and sum(g[i][i] for i in range(4)) == 0]
    ok = ok and len(planes) == 90
    for g in planes:
        inside = [r for r in rays4 if apply(g, r) == tuple(2 * t for t in r)]
        ok = ok and any(dot(r, u) == 0 for r in inside for u in inside)
    # additive weights on the dyadic projectors are linear: equal frame sums leave ten dimensions
    frames = [fr for fr in combinations(rays4, 4) if all(dot(fr[i], fr[j]) == 0 for i in range(4) for j in range(i))]
    inc = [[F(1) if r in fr else F(0) for r in rays4] for fr in frames]
    diff = [[x - y for x, y in zip(row, inc[0])] for row in inc[1:]]
    pairs = [(i, j) for i in range(4) for j in range(i, 4)]
    sym = [[F((1 if i == j else 2) * r[i] * r[j], dot(r, r)) for (i, j) in pairs] for r in rays4]
    ok = ok and GA.mat_rank(inc) == 15 and len(rays4) - GA.mat_rank(diff) == 10 and GA.mat_rank(sym) == 10
    GA.check("in the stored family: mixtures of dyadic atoms for |r| <= 1/4, non-negative on them for |r| <= 1/2", ok)
    return ok


def check_spectator_mode_gives_dyadic_atoms_with_values_above_two():
    premise("synthesis.additive-weights-on-the-rational-projectors-are-linear-in-every-size-from-four")
    premise("synthesis.positive-rationals-are-the-squares-of-the-even-subalgebra-of-cl-three")
    ok = True
    m2, m3 = Modes(2), Modes(3)
    mc = m2.mat(m2.chsh()[1])
    c3 = m3.chsh()[1]
    big = m3.mat(c3)
    ok = ok and all(big[i][j] == (mc[i % 4][j % 4] if i // 4 == j // 4 else 0) for i in range(8) for j in range(8))
    r = (0, 2, -1, -1, 0, 1, -1, 0)
    q = m3.atom(r)
    ok = ok and dot(r, r) == 8 and m3.prod(q, q) == q and clean(m3.dagger(q)) == q and s0(q) == F(1, 8)
    ok = ok and all(dyadic(t) for t in q.values())
    ok = ok and all(m3.prod(q, g, q) == clean(GA.scal(8 * s0(m3.prod(q, g)), q)) for g in m3.e + m3.f)
    ok = ok and 8 * s0(m3.prod(q, c3)) == F(9, 4)
    # sector and off-sector vectors: a.a = 2N, a^T C a = 4D, C b = 0, and D^2 + D'^2 = 2 N^2
    for x in range(-BOX4, BOX4 + 1):
        for y in range(-BOX4, BOX4 + 1):
            a, b = sector_vector(x, y), off_sector_vector(x, y)
            n, d, dp = x * x + y * y, y * y - x * x - 2 * x * y, y * y - x * x + 2 * x * y
            ok = ok and dot(a, a) == 2 * n and quad(mc, a) == 4 * d and d * d + dp * dp == 2 * n * n
            ok = ok and all(sum(mc[i][j] * b[j] for j in range(4)) == 0 for i in range(4)) and dot(a, b) == 0
    # the pairs (0, 1), T(0, 1), ...: D' = +-1 along the sequence, so 8 - (2D/N)^2 = 4/N^2
    pairs, xy = [], (0, 1)
    for _ in STORED_VALUES:
        x, y = xy
        n, d, dp = x * x + y * y, y * y - x * x - 2 * x * y, y * y - x * x + 2 * x * y
        ok = ok and dp * dp == 1 and 8 - F(2 * d, n) ** 2 == F(4, n * n)
        xn, yn = next_sector_pair(x, y)
        ok = ok and yn * yn - xn * xn + 2 * xn * yn == -dp and xn * xn + yn * yn > n
        pairs.append(xy)
        xy = (xn, yn)
    ok = ok and pairs == [(0, 1), (-1, 2), (-2, 5), (-5, 12), (-12, 29)]
    values = [F(2 * (y * y - x * x - 2 * x * y), x * x + y * y) for x, y in pairs]
    ok = ok and values == STORED_VALUES
    # the construction: a(m x, m y) + b(z, w) in the first block, b(z', w') in the second, of square 2^(k+1)
    best = F(0)
    for (x0, y0), k in ((pairs[1], 10), (pairs[2], 24), (pairs[3], 40)):
        n0 = x0 * x0 + y0 * y0
        m = isqrt_big(2 ** k // n0)
        z, w, z2, w2 = four_squares(2 ** k - m * m * n0)
        first = tuple(s + t for s, t in zip(sector_vector(m * x0, m * y0), off_sector_vector(z, w)))
        vec = first + off_sector_vector(z2, w2)
        ok = ok and dot(vec, vec) == 2 ** (k + 1)
        val = F(quad(mc, vec[:4]) + quad(mc, vec[4:]), dot(vec, vec))
        ok = ok and val == F(2 * (y0 * y0 - x0 * x0 - 2 * x0 * y0) * m * m, 2 ** k) and val * val < 8
        best = max(best, val)
    ok = ok and best > F(14, 5) and best > F(2828, 1000)
    # no linear functional on three modes that restricts to omega_{1/2} is non-negative on the dyadic atoms:
    # with density blocks D11 + D22 = m(rho_{1/2}), the four rays (v, w), (v, -w), (w, v), (w, -v) have weights of sum -1/4
    k2 = m2.chsh()[2]
    rho_half = m2.mat(m2.lin((F(1, 4), ONE), (F(1, 4), k2), (F(1, 4), m2.chsh()[1])))
    v, w = (1, 0, -1, 1), (1, 0, 0, 0)
    ok = ok and quad(rho_half, v) == F(-1, 2) and quad(rho_half, w) == 0 and dot(v, v) + dot(w, w) == 4
    natural = m3.lin((F(1, 8), ONE), (F(1, 8), m3.chsh()[2]), (F(1, 8), c3))
    four = [v + w, v + tuple(-t for t in w), w + v, w + tuple(-t for t in v)]
    ok = ok and all(projector_is_dyadic(u) for u in four)
    ok = ok and 8 * s0(m3.prod(natural, m3.atom(four[0]))) == F(-1, 16)
    for shift, cross in ((0, 0), (1, 2), (-3, 5)):
        d11 = [[F(1, 2) * rho_half[i][j] + (shift if i == j else 0) + (shift if i + j == 3 else 0) for j in range(4)] for i in range(4)]
        d22 = [[rho_half[i][j] - d11[i][j] for j in range(4)] for i in range(4)]
        d12 = [[F(cross * (i + 2 * j), 7) for j in range(4)] for i in range(4)]
        total = F(0)
        for u in four:
            a, b = u[:4], u[4:]
            total += F(quad(d11, a) + quad(d22, b) + 2 * quad(d12, a, b), dot(u, u))
        ok = ok and total == F(-1, 4)
    GA.check("three modes: a dyadic atom of value 9/4, and dyadic atoms with values above 14/5 and 2.828", ok)
    return ok


def check_odd_denominators_outside_the_sector_and_primes_one_modulo_four_inside():
    premise("synthesis.additive-weights-on-the-rational-projectors-of-two-modes-are-linear")
    ok = True
    m2 = Modes(2)
    (a1, a2, b1, b2), c, k = m2.chsh()
    mc = m2.mat(c)
    cperp = m2.prod(c, b1, b2)
    ok = ok and cperp == m2.lin((-1, m2.prod(a1, b1)), (1, m2.prod(a1, b2)), (1, m2.prod(a2, b1)), (1, m2.prod(a2, b2)))
    mp = m2.mat(cperp)
    for r, val in (((-1, 1, -1, 0), F(7, 3)), ((-1, 1, -2, -1), F(17, 7)), ((-1, 2, -2, -1), F(14, 5))):
        ok = ok and F(quad(mc, r), dot(r, r)) == val and 4 * s0(m2.prod(m2.atom(r), c)) == val
    ok = ok and dot((-1, 1, -1, 0), (-1, 1, -1, 0)) == 3
    # sector atoms a(x, y): every prime factor of the denominator of the value is 1 modulo 4
    seen = set()
    for x in range(-BOX2, BOX2 + 1):
        for y in range(-BOX2, BOX2 + 1):
            if gcd(x, y) != 1:
                continue
            val = F(2 * (y * y - x * x - 2 * x * y), x * x + y * y)
            a = sector_vector(x, y)
            other = F(quad(mp, a), dot(a, a))
            ok = ok and F(quad(mc, a), dot(a, a)) == val and val * val + other * other == 8
            ok = ok and other * (x * x + y * y) in (2 * (y * y - x * x + 2 * x * y), -2 * (y * y - x * x + 2 * x * y))
            den, p = val.denominator, 2
            while den > 1:
                if den % p == 0:
                    ok = ok and p % 4 == 1
                    den //= p
                else:
                    p += 1
            seen.add(val)
            if val.denominator == 1:
                ok = ok and val in (2, -2)
    ok = ok and F(14, 5) in seen and F(82, 29) in seen and len({v for v in seen if v.denominator == 5}) == 4
    GA.check("values 7/3 and 17/7 outside the sector; inside it the denominators have only primes 1 modulo 4", ok)
    return ok
