"""Tree rules of a scalar line with two gauge quanta, from the stored Lagrangian: exact checks.

The stored density (two-doublet BRST result, clauses (iii) to (v)) at one doublet and with no potential but a
mass term:
    L = (1/2) kappa_ab <F^a F^b>_0 - (1/(2 xi)) kappa_ab (div A^a)(div A^b) + (1/2)<D phi, D phi> - (m^2/2)<phi, phi>,
F^a = grad ^ A^a + (g/2) f_bc^a A^b ^ A^c, D_mu phi = d_mu phi + g A^a_mu X_a phi, X_a = rho(T_a) antisymmetric for
<phi, psi> = <phi~ psi>_0 on the even subalgebra of Cl(3,0) (basis 1, e12, e02, e01, orthonormal for that form).
Gauge algebra: su(2) + u(1) as in the store, T_1, T_2, T_3 = e12/2, e20/2, e01/2, hypercharge acting on the
right by y e12, kappa_ab = -<T_a T_b>_0 (the hypercharge entry 3/4, its value in the stored realisation).

Plane waves exp(I4 k.x) with the field theory's unit I4 (U1): numbers are elements of span{1, I4} of Cl(1,3),
here the class Num, and every derivative of a wave gives I4 times its momentum as a coefficient. The vertex
forms are the multilinear parts of the terms of L on distinct waves; the Born series solves the field
equations order by order: for each field X, Bil_X(X_n, probe) = -(sum of vertex forms with the probe), the
probe carrying minus the total momentum. The amputated source of the outgoing scalar, s, is defined by
<s, z> = (sum of the vertex forms with the probe z at the outgoing momentum).
Exact arithmetic only.
"""
from fractions import Fraction as Fr

import GA
from tp_premise import premise

S4 = (1, -1, -1, -1)
G4 = [GA.gen(i) for i in range(4)]
I4 = GA.mul(GA.mul(G4[0], G4[1], S4), GA.mul(G4[2], G4[3], S4), S4)
S3 = (1, 1, 1)

TWO_DOUBLETS = "synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge"
YM_BRST = "synthesis.field-level-brst-differential-of-the-derived-gauge-fields-is-nilpotent"
GHOSTS = "synthesis.ghost-quanta-are-unnecessary-for-free-gauge-fields-and-forced-with-odd-parity-at-second-order"


class Num(object):
    """A number of the field theory: an element a + b I4 of span{1, I4} in Cl(1,3)."""

    def __init__(self, mv):
        self.mv = {b: c for b, c in mv.items() if c != 0}
        assert set(self.mv) <= {(), (0, 1, 2, 3)}

    @staticmethod
    def of(a, b=0):
        return Num(GA.add(GA.sc(Fr(a)), GA.scal(Fr(b), I4)))

    def _c(o):
        return o if isinstance(o, Num) else Num.of(o)

    def __add__(self, o):
        return Num(GA.add(self.mv, Num._c(o).mv))

    __radd__ = __add__

    def __sub__(self, o):
        return Num(GA.sub(self.mv, Num._c(o).mv))

    def __rsub__(self, o):
        return Num._c(o) - self

    def __neg__(self):
        return Num(GA.neg(self.mv))

    def __mul__(self, o):
        return Num(GA.mul(self.mv, Num._c(o).mv, S4))

    __rmul__ = __mul__

    def inv(self):
        a, b = self.mv.get((), Fr(0)), self.mv.get((0, 1, 2, 3), Fr(0))
        n = a * a + b * b
        return Num.of(a / n, -b / n)

    def __truediv__(self, o):
        return self * Num._c(o).inv()

    def __rtruediv__(self, o):
        return Num._c(o) * self.inv()

    def __eq__(self, o):
        return GA.eq(self.mv, Num._c(o).mv)

    def __ne__(self, o):
        return not self == o

    def __bool__(self):
        return bool(self.mv)

    def re(self):
        return self.mv.get((), Fr(0))

    def im(self):
        return self.mv.get((0, 1, 2, 3), Fr(0))


UNIT = Num.of(0, 1)              # I4, the unit a derivative of a wave brings
ZERO = Num.of(0)


def dot(a, b):
    return sum((Fr(a[i]) * Fr(b[i]) * S4[i] for i in range(4)), Fr(0))


def vec(c):
    return GA.add(*[GA.scal(Fr(c[i]), G4[i]) for i in range(4)])


def wedge_dot(k1, e1, k2, e2):
    """<(k1 ^ e1)(k2 ^ e2)>_0 in Cl(1,3), real."""
    b1 = GA.sub(GA.mul(vec(k1), vec(e1), S4), GA.sc(dot(k1, e1)))
    b2 = GA.sub(GA.mul(vec(k2), vec(e2), S4), GA.sc(dot(k2, e2)))
    return GA.mul(b1, b2, S4).get((), Fr(0))


def kadd(*ks):
    return tuple(sum((Fr(k[i]) for k in ks), Fr(0)) for i in range(4))


def kneg(k):
    return tuple(-Fr(x) for x in k)


# ----- the gauge algebra and the doublet, from Cl(3,0) ------------------------------------------------
E3 = [GA.gen(i) for i in range(3)]
E12, E20, E01 = GA.mul(E3[1], E3[2], S3), GA.mul(E3[2], E3[0], S3), GA.mul(E3[0], E3[1], S3)
BASIS = [GA.sc(Fr(1)), E12, GA.mul(E3[0], E3[2], S3), E01]          # 1, e12, e02, e01


def coords(x):
    """components of an even element of Cl(3,0) on BASIS (orthonormal for <phi~ psi>_0)."""
    return [GA.mul(GA.reverse(b), x, S3).get((), Fr(0)) for b in BASIS]


def module_generators(y):
    gens = [GA.scal(Fr(1, 2), E12), GA.scal(Fr(1, 2), E20), GA.scal(Fr(1, 2), E01)]
    mats = []
    for t in gens:
        cols = [coords(GA.mul(t, b, S3)) for b in BASIS]
        mats.append([[cols[j][i] for j in range(4)] for i in range(4)])
    cols = [coords(GA.scal(Fr(y), GA.mul(b, E12, S3))) for b in BASIS]
    mats.append([[cols[j][i] for j in range(4)] for i in range(4)])
    return gens, mats


def mmul(A, B):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), Fr(0)) for j in range(len(B[0]))]
            for i in range(len(A))]


def msub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def apply(A, v):
    return [sum((A[i][j] * v[j] for j in range(len(v))), ZERO) for i in range(len(A))]


def ip(v, w):
    return sum((v[i] * w[i] for i in range(len(v))), ZERO)


class Model(object):
    def __init__(self, y=Fr(1, 2), cubic=Fr(1), contact=Fr(1), xi=Fr(1), ym=Fr(1)):
        gens, self.X = module_generators(y)
        self.n = len(self.X)
        # structure constants of su(2) + u(1): [T_a, T_b] = f_ab^c T_c, from the bivectors
        self.f = [[[Fr(0)] * self.n for _ in range(self.n)] for _ in range(self.n)]
        for a in range(3):
            for b in range(3):
                com = GA.sub(GA.mul(gens[a], gens[b], S3), GA.mul(gens[b], gens[a], S3))
                for c in range(3):
                    self.f[a][b][c] = GA.mul(GA.reverse(gens[c]), com, S3).get((), Fr(0)) * 4
        self.kappa = [[Fr(0)] * self.n for _ in range(self.n)]
        for a in range(3):
            for b in range(3):
                self.kappa[a][b] = -GA.mul(gens[a], gens[b], S3).get((), Fr(0))
        self.kappa[3][3] = Fr(3, 4)
        self.cubic, self.contact, self.xi, self.ym = Fr(cubic), Fr(contact), Fr(xi), Fr(ym)

    # vertex forms: phi waves (v, q), gauge waves (a, eps, k); all momenta incoming, summing to zero
    def emit(self, phA, phB, A):
        (vA, qA), (vB, qB), (a, e, k) = phA, phB, A
        X = self.X[a]
        return UNIT * (dot(qA, e) * ip(vA, apply(X, vB)) + dot(qB, e) * ip(vB, apply(X, vA)))

    def contact_form(self, phA, phB, A1, A2):
        (vA, _), (vB, _), (a, e1, _), (b, e2, _) = phA, phB, A1, A2
        Xa, Xb = self.X[a], self.X[b]
        tot = (ip(apply(Xa, vA), apply(Xb, vB)) + ip(apply(Xa, vB), apply(Xb, vA))
               + ip(apply(Xb, vA), apply(Xa, vB)) + ip(apply(Xb, vB), apply(Xa, vA)))
        return Num.of(self.contact * Fr(1, 2) * dot(e1, e2)) * tot

    def cubic_form(self, A1, A2, A3):
        """polarisation of kappa_ab <(grad ^ A^a)(g/2) f_cd^b A^c ^ A^d>_0 on three waves."""
        waves = [A1, A2, A3]
        tot = Fr(0)
        for i in range(3):
            j, l = [x for x in range(3) if x != i]
            (ai, ei, ki), (aj, ej, _), (al, el, _) = waves[i], waves[j], waves[l]
            coef = sum((self.kappa[ai][b] * self.f[aj][al][b] for b in range(self.n)), Fr(0))
            # (g/2) f (ej ^ el) + (g/2) f (el ^ ej), the two orders of the pair: g f (ej ^ el)
            tot += coef * wedge_dot(ki, ei, ej, el)
        return UNIT * (self.ym * self.cubic * tot)

    def gauge_bil(self, A1, A2):
        """bilinear part of the Yang-Mills term and the gauge fixing on two waves."""
        (a, e1, k1), (b, e2, k2) = A1, A2
        ym = -self.ym * self.kappa[a][b] * wedge_dot(k1, e1, k2, e2)              # (I4)^2 = -1 from the derivatives
        gf = self.kappa[a][b] * dot(k1, e1) * dot(k2, e2) / self.xi        # -(1/xi)(I4 k1.e1)(I4 k2.e2)
        return Num.of(ym + gf)

    @staticmethod
    def scalar_bil(phA, phB, m2):
        (vA, qA), (vB, qB) = phA, phB
        return Num.of(-dot(qA, qB) - m2) * ip(vA, vB)

    # the Born series
    def unit_phi(self, j):
        return [Num.of(1 if i == j else 0) for i in range(4)]

    def solve_phi(self, form, q, m2):
        """the scalar wave of momentum q with Bil(X, probe) = -form(probe) for every probe."""
        d = Num.of(dot(q, q) - m2)
        return [-form((self.unit_phi(j), kneg(q))) / d for j in range(4)]

    def solve_gauge(self, form, q):
        frame = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
        unknowns = [(c, nu) for c in range(self.n) for nu in range(4)]
        rows, rhs = [], []
        for (c2, nu2) in unknowns:
            probe = (c2, frame[nu2], kneg(q))
            rows.append([self.gauge_bil((c, frame[nu], q), probe) for (c, nu) in unknowns])
            rhs.append(-form(probe))
        sol = GA.field_solve(rows, rhs)
        return {u: s for u, s in zip(unknowns, sol)}

    def born(self, p, pp, k1, k2, a, b, u, w, phi0):
        m2 = dot(p, p)
        ph0 = (phi0, kneg(p))
        A1, A2 = (a, u, k1), (b, w, k2)
        q1, q2 = kadd(kneg(p), k1), kadd(kneg(p), k2)
        v1 = self.solve_phi(lambda z: self.emit(ph0, z, A1), q1, m2)
        v2 = self.solve_phi(lambda z: self.emit(ph0, z, A2), q2, m2)
        q12 = kadd(k1, k2)
        a2 = self.solve_gauge(lambda pr: self.cubic_form(A1, A2, pr), q12)
        out = []
        for j in range(4):
            z = (self.unit_phi(j), pp)
            tot = self.emit((v1, q1), z, A2) + self.emit((v2, q2), z, A1) + self.contact_form(ph0, z, A1, A2)
            for c in range(self.n):
                for nu in range(4):
                    amp = a2[(c, nu)]
                    if amp:
                        e = tuple(Fr(1) if i == nu else Fr(0) for i in range(4))
                        tot = tot + amp * self.emit(ph0, z, (c, e, q12))
            out.append(tot)
        return out

    def stored(self, p, pp, k1, k2, a, b, u, w, phi0, lam):
        """the tensor of clause (iv) of the ghost-quanta result."""
        P = kadd(p, pp)
        q2 = 2 * dot(k1, k2)

        def two(v):
            return tuple(2 * Fr(x) for x in v)

        tau1 = dot(kadd(two(p), kneg(k1)), u) * dot(kadd(two(pp), k2), w) / (-2 * dot(p, k1))
        tau2 = dot(kadd(two(pp), k1), u) * dot(kadd(two(p), kneg(k2)), w) / (-2 * dot(p, k2))
        sig = (-dot(P, u) * dot(kadd(two(k1), k2), w) + dot(P, kadd(k1, kneg(k2))) * dot(u, w)
               + dot(kadd(k1, two(k2)), u) * dot(P, w)) / q2
        Xa, Xb = self.X[a], self.X[b]
        ab, ba = mmul(Xa, Xb), mmul(Xb, Xa)
        tot = [[Fr(0)] * 4 for _ in range(4)]
        for c, mat in ((tau1, ba), (tau2, ab), (-dot(u, w), madd(ab, ba)), (Fr(lam) * sig, msub(ab, ba))):
            tot = madd(tot, [[c * mat[i][j] for j in range(4)] for i in range(4)])
        return apply(tot, phi0)


# kinematics: the stored exact instance (annihilation channel) and a scattering channel
ANNIHILATION = ((5, 1, 2, 2), (-5, 1, 2, 2), (5, 3, 4, 0), (5, -3, -4, 0))
POLS = (((1, 2, 0, 3), (2, -1, 1, 1)), ((0, 1, 0, 0), (0, 0, 0, 1)), ((5, 3, 4, 0), (1, 1, 1, 1)))
PHI0 = [Num.of(1), Num.of(2), Num.of(-1), Num.of(3)]


def scattering_channel():
    """Compton-like: a quantum of momentum (4, 0, 0, 4) absorbed by the scalar at rest (k1 its negative) and one
    emitted at cos = 3/5, sin = 4/5 with the Compton energy 20/7; p, p' and k2 have positive energy."""
    p = (Fr(4), Fr(0), Fr(0), Fr(0))
    k1 = (Fr(-4), Fr(0), Fr(0), Fr(-4))
    k2 = (Fr(20, 7), Fr(16, 7), Fr(0), Fr(12, 7))
    pp = kadd(p, kneg(k1), kneg(k2))
    if dot(pp, pp) == dot(p, p) and dot(k1, k1) == 0 == dot(k2, k2) and dot(k1, k2) != 0:
        return (p, pp, k1, k2)
    return None


def agree(model, kin, lam, pairs):
    p, pp, k1, k2 = kin
    ok, nonzero = True, 0
    for a, b in pairs:
        for u, w in POLS:
            lhs = model.born(p, pp, k1, k2, a, b, u, w, PHI0)
            rhs = model.stored(p, pp, k1, k2, a, b, u, w, PHI0, lam)
            ok = ok and all(x == y for x, y in zip(lhs, rhs))
            ok = ok and all(x.im() == 0 for x in lhs)
            nonzero += 1 if any(x for x in lhs) else 0
    return ok, nonzero


def check_module_and_algebra_are_the_stored_ones():
    premise(TWO_DOUBLETS)
    premise(YM_BRST)
    ok = True
    for y in (Fr(1, 2), Fr(1, 3)):
        mod = Model(y=y)
        for a in range(4):
            X = mod.X[a]
            ok = ok and all(X[i][j] == -X[j][i] for i in range(4) for j in range(4))
            for b in range(4):
                com = msub(mmul(mod.X[a], mod.X[b]), mmul(mod.X[b], mod.X[a]))
                rhs = [[sum((mod.f[a][b][c] * mod.X[c][i][j] for c in range(4)), Fr(0)) for j in range(4)]
                       for i in range(4)]
                ok = ok and com == rhs
    mod = Model()
    ok = ok and mod.f[0][1][2] == -1 and mod.f[1][2][0] == -1 and mod.kappa[0][0] == Fr(1, 4)
    # ad-invariance of kappa: f_ab^d kappa_dc antisymmetric in b, c
    for a in range(4):
        for b in range(4):
            for c in range(4):
                lhs = sum((mod.f[a][b][d] * mod.kappa[d][c] for d in range(4)), Fr(0))
                rhs = sum((mod.f[a][c][d] * mod.kappa[d][b] for d in range(4)), Fr(0))
                ok = ok and lhs == -rhs
    GA.check("the doublet of the stored scalar sector carries su(2) + u(1) by antisymmetric generators with "
             "[X_a, X_b] = f_ab^c X_c, for y = 1/2 and 1/3, f_12^3 = -1 from the bivectors, kappa ad-invariant",
             ok)
    return ok


def check_born_tensor_of_the_stored_lagrangian_is_the_stored_tree_tensor():
    premise(TWO_DOUBLETS)
    premise(YM_BRST)
    premise(GHOSTS)
    mod = Model()
    p, pp, k1, k2 = ANNIHILATION
    ok = dot(p, p) == 16 == dot(pp, pp) and dot(k1, k1) == 0 == dot(k2, k2) and kadd(pp, k1, k2) == p
    pairs = [(0, 1), (1, 0), (2, 2), (0, 3), (3, 1), (2, 0)]
    good, nonzero = agree(mod, ANNIHILATION, -1, pairs)
    ok = ok and good and nonzero == 15
    kin = scattering_channel()
    ok = ok and kin is not None
    good2, nonzero2 = agree(mod, kin, -1, [(0, 1), (1, 2), (3, 0)])
    ok = ok and good2 and nonzero2 == 9 and kin[0][0] > 0 and kin[1][0] > 0 and kin[3][0] > 0 > kin[2][0]
    # one component pinned: colours 1, 2, first polarisation pair, first component
    val = mod.born(p, pp, k1, k2, 0, 1, POLS[0][0], POLS[0][1], PHI0)[0]
    ok = ok and val.re() == Fr(-8721, 5600) and val.im() == 0
    GA.check("the second-order Born source of the scalar line from the stored Lagrangian equals the stored "
             "tree tensor with lambda = -1, on the annihilation instance (six colour pairs, three "
             "polarisation pairs, 15 of the 18 cases nonzero) and on a scattering channel (9 cases); it is real", ok)
    return ok


def check_coefficients_are_forced_by_the_lagrangian():
    premise(TWO_DOUBLETS)
    premise(GHOSTS)
    ok = True
    p, pp, k1, k2 = ANNIHILATION
    u, w = POLS[1]
    # pinned components: colours (1, 2) with the second polarisation pair, colours (3, 3) with the first;
    # the doubled cubic term moves the first, dropping the contact term moves the second, xi and the
    # normalisation move neither
    base = Model()
    first = base.born(p, pp, k1, k2, 0, 1, u, w, PHI0)[0]
    second = base.born(p, pp, k1, k2, 2, 2, POLS[0][0], POLS[0][1], PHI0)[0]
    ok = ok and first == Fr(-569, 4200) and second == Fr(199, 224)
    ok = ok and Model(cubic=2).born(p, pp, k1, k2, 0, 1, u, w, PHI0)[0] == Fr(187, 4200)
    ok = ok and Model(contact=0).born(p, pp, k1, k2, 2, 2, POLS[0][0], POLS[0][1], PHI0)[0] == Fr(87, 224)
    ok = ok and Model(xi=3).born(p, pp, k1, k2, 0, 1, u, w, PHI0)[0] == first
    ok = ok and Model(ym=2, xi=Fr(1, 2)).born(p, pp, k1, k2, 2, 2, POLS[0][0], POLS[0][1], PHI0)[0] == second
    # the cubic term doubled gives lambda = -2; the stored tensor at lambda = -1 then fails
    twice = Model(cubic=2)
    good, _ = agree(twice, ANNIHILATION, -2, [(0, 1)])
    bad, _ = agree(twice, ANNIHILATION, -1, [(0, 1)])
    ok = ok and good and not bad
    # without the contact term the stored tensor fails, in the symmetric part
    nocontact = Model(contact=0)
    bad2, _ = agree(nocontact, ANNIHILATION, -1, [(2, 2)])
    ok = ok and not bad2
    # the gauge parameter does not matter on shell: P.(k1 + k2) = Q(p) - Q(p') = 0
    for xi in (Fr(3), Fr(1, 2)):
        good3, _ = agree(Model(xi=xi), ANNIHILATION, -1, [(0, 1), (1, 2)])
        ok = ok and good3
    ok = ok and dot(kadd(p, pp), kadd(k1, k2)) == 0
    # the unhalved Yang-Mills term kappa <F F>_0 (ym = 2: both its quadratic and cubic parts doubled) gives the
    # same source, at xi = 1 and at its own Feynman-type value xi = 1/2
    for xi in (Fr(1), Fr(1, 2)):
        good4, _ = agree(Model(ym=2, xi=xi), ANNIHILATION, -1, [(0, 1), (2, 1)])
        ok = ok and good4
    # the hypercharge with an su(2) generator: commutator zero, the tensor is the symmetric part only
    mod = Model()
    com = msub(mmul(mod.X[3], mod.X[0]), mmul(mod.X[0], mod.X[3]))
    ok = ok and all(x == 0 for row in com for x in row)
    GA.check("doubling the cubic term gives lambda = -2 and breaks lambda = -1; dropping the contact term breaks "
             "the symmetric part; the gauge parameter xi = 3, 1/2 and the unhalved Yang-Mills term change nothing on shell; hypercharge "
             "commutes with su(2) on the doublet", ok)
    return ok
