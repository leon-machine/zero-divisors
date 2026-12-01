"""Path independence with one generator: exact checks.

Space is the plane e_0 . x = const of Cl(1,3), signature (+,-,-,-). The first-order field in the gauge
h(e_0) = 0 is a symmetric map h of the three space directions with momentum pi, and the matter enters through
its energy density E, momentum density P_a and stress S_ab, as in the stored closure result, whose polynomial
and flow engines are reused here (same conventions, same sample data).

Part B (flows). For fields with quadratic generators every flow is a linear map A_F(z) = {z, F} of the field
data, and the flow of a bracket is the commutator of the flows; relations between generators are checked as
identities between such maps on polynomial data (the three space labels are the first three variables).
Part T (three test objects). A local functional linear in pi, in a test field theta of symmetric maps and
bilinear in two lapses N, M is a polynomial in three momenta: N ~ e^{p.x}, M ~ e^{q.x}, theta ~ e^{r.x} and
pi ~ e^{k.x} with k = -(p + q + r); equality modulo total derivatives is equality of polynomials. Variables
3..5 are q and 6..8 are r.

Units: gamma = g = s = 1 in Part T (the general case follows by the scaling h -> s h, pi -> s pi of the
stored result).
"""
from fractions import Fraction as F

import GA
from GA import gen
from tp_premise import premise

CLOSURE_ID = "synthesis.closure-of-the-first-order-gravitational-constraints-with-matter-at-second-order"
MODELS_ID = "synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models"
WEYL_FLAT_ID = ("synthesis.weyl-flat-variations-carry-only-the-stress-trace-and-the-whole-stress-clause-"
                "is-the-trace-free-channel")
MAXWELL_ID = "synthesis.imported-maxwell-stress-spacetime-algebra"

SP = (0, 1, 2)
NVAR = 9


class Poly(object):
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = {} if d is None else {k: v for k, v in d.items() if v != 0}

    @staticmethod
    def const(c):
        return Poly({(0,) * NVAR: F(c)})

    @staticmethod
    def var(i):
        e = [0] * NVAR
        e[i] = 1
        return Poly({tuple(e): F(1)})

    def __add__(self, o):
        if not isinstance(o, Poly):
            o = Poly.const(o)
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, 0) + v
        return Poly(d)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        if not isinstance(o, Poly):
            o = Poly.const(o)
        return self + (-o)

    def __mul__(self, o):
        if not isinstance(o, Poly):
            o = F(o)
            return Poly({k: v * o for k, v in self.d.items()})
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                d[k] = d.get(k, 0) + v1 * v2
        return Poly(d)

    __rmul__ = __mul__

    def is_zero(self):
        return not self.d

    def diff(self, i):
        out = {}
        for e, c in self.d.items():
            if e[i]:
                ee = list(e)
                ee[i] -= 1
                out[tuple(ee)] = out.get(tuple(ee), 0) + c * e[i]
        return Poly(out)


ZERO = Poly()
ONE = Poly.const(1)
P = [Poly.var(i) for i in SP]
Q = [Poly.var(len(SP) + i) for i in SP]
K = [-(P[i] + Q[i]) for i in SP]

X = P


def xmono(a, b, c):
    r = ONE
    for i, n in zip(SP, (a, b, c)):
        for _ in range(n):
            r = r * X[i]
    return r


def sample_poly(seed, deg):
    n, f = seed, ZERO
    for a in range(deg + 1):
        for b in range(deg + 1 - a):
            for c in range(deg + 1 - a - b):
                n = (n * 37 + 11) % 103
                co = F((n % 9) - 4, 1 + (n % 5))
                if co:
                    f = f + xmono(a, b, c) * co
    return f


def curl(V):
    return [V[2].diff(1) - V[1].diff(2), V[0].diff(2) - V[2].diff(0), V[1].diff(0) - V[0].diff(1)]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def div3(V):
    return V[0].diff(0) + V[1].diff(1) + V[2].diff(2)


def comm(A, B):
    def C(z):
        return tuple(x - y for x, y in zip(A(B(z)), B(A(z))))
    return C


def lin(*terms):
    def A(z):
        out = None
        for c, T in terms:
            v = tuple(x * c for x in T(z))
            out = v if out is None else tuple(x + y for x, y in zip(out, v))
        return out
    return A


def zeq(a, b):
    return all((x - y).is_zero() for x, y in zip(a, b))


def znonzero(a):
    return sum(1 for x in a if not x.is_zero())


MASS_SQ = F(3, 2)


def scalar_E(N):
    """flow of int N (w^2/2 + (d phi)^2/2 + m^2 phi^2/2) on z = (phi, w), {phi(x), w(y)} = delta."""
    def A(z):
        phi, w = z
        return (N * w, sum((((N * phi.diff(i)).diff(i)) for i in SP), ZERO) - N * phi * MASS_SQ)
    return A


def scalar_P(xi):
    """flow of int xi_a w d_a phi."""
    def A(z):
        phi, w = z
        return (sum((xi[i] * phi.diff(i) for i in SP), ZERO), sum(((xi[i] * w).diff(i) for i in SP), ZERO))
    return A


def scalar_S(Th):
    """flow of int Th_ab S_ab, S_ab = d_a phi d_b phi + delta_ab (w^2/2 - (d phi)^2/2 - m^2 phi^2/2)."""
    trc = Th[0][0] + Th[1][1] + Th[2][2]

    def A(z):
        phi, w = z
        dw = trc * phi * MASS_SQ
        for i in SP:
            for j in SP:
                dw = dw + ((Th[i][j] + Th[j][i]) * phi.diff(j)).diff(i)
            dw = dw - (trc * phi.diff(i)).diff(i)
        return (trc * w, dw)
    return A


def maxwell_flow(e, b):
    """flow of a functional with gradients e = dG/dE, b = dG/dB under {E_i(x), B_j(y)} = -eps_ijk d_k delta:
    dE = curl b, dB = -curl e."""
    return tuple(curl(b)) + tuple(-c for c in curl(e))


def maxwell_E(N):
    def A(z):
        return maxwell_flow([N * x for x in z[:3]], [N * x for x in z[3:]])
    return A


def maxwell_P(xi):
    """P_a = -(E x B)_a."""
    def A(z):
        Ev, Bv = list(z[:3]), list(z[3:])
        return maxwell_flow([-c for c in cross(Bv, xi)], [-c for c in cross(xi, Ev)])
    return A


def maxwell_S(Th):
    """S_ab = -E_a E_b - B_a B_b + delta_ab (E^2 + B^2)/2."""
    trc = Th[0][0] + Th[1][1] + Th[2][2]

    def A(z):
        Ev, Bv = list(z[:3]), list(z[3:])
        e = [sum((-(Th[i][j] + Th[j][i]) * Ev[j] for j in SP), ZERO) + trc * Ev[i] for i in SP]
        b = [sum((-(Th[i][j] + Th[j][i]) * Bv[j] for j in SP), ZERO) + trc * Bv[i] for i in SP]
        return maxwell_flow(e, b)
    return A



# ==================================================================================================
# sample data of Part B
# ==================================================================================================

def sym_field(seed, deg):
    m = [[None] * 3 for _ in SP]
    n = seed
    for i in SP:
        for j in SP:
            if j >= i:
                m[i][j] = sample_poly(n, deg)
                n += 1
            m[j][i] = m[i][j]
    return m


def scaled(f, T):
    return [[f * T[i][j] for j in SP] for i in SP]


def on_vector(T, v):
    return [sum((T[a][b] * v[b] for b in SP), ZERO) for a in SP]


def delta_times(f):
    return [[f if i == j else ZERO for j in SP] for i in SP]


def minus(a, b):
    return tuple(x - y for x, y in zip(a, b))


LAPSE_N, LAPSE_M = sample_poly(1, 2), sample_poly(2, 2)
ZETA = [LAPSE_N * LAPSE_M.diff(i) - LAPSE_M * LAPSE_N.diff(i) for i in SP]
FIELD_H = sym_field(40, 1)
SCALAR_DATA = (sample_poly(9, 3), sample_poly(10, 3))
MAXWELL_POT = [sample_poly(30 + i, 4) for i in range(6)]
MAXWELL_DATA = tuple(curl(MAXWELL_POT[:3])) + tuple(curl(MAXWELL_POT[3:]))
MAXWELL_OFF = tuple(sample_poly(20 + i, 3) for i in range(6))
OFF_HAS_DIVERGENCE = not div3(list(MAXWELL_OFF[:3])).is_zero()
ON_HAS_NONE = div3(list(MAXWELL_DATA[:3])).is_zero() and div3(list(MAXWELL_DATA[3:])).is_zero()
HZ = on_vector(FIELD_H, ZETA)
TAU = FIELD_H[0][0] + FIELD_H[1][1] + FIELD_H[2][2]
COEFF_A = sample_poly(50, 1)
COEFF_B = sym_field(51, 1)
COEFF_C = sample_poly(58, 1)
COEFF_F = sample_poly(59, 1)
SECOND = sample_poly(60, 1)
SHIFT = [sample_poly(3 + i, 2) for i in SP]
SHIFT_GRAD = [[SHIFT[j].diff(i) for j in SP] for i in SP]
MATTER = ((scalar_E, scalar_P, scalar_S, SCALAR_DATA), (maxwell_E, maxwell_P, maxwell_S, MAXWELL_DATA))
WRONG_MULTIPLES = (F(-2), F(1), F(0), F(3))
H_SAMPLE = [[F(2), F(-1), F(1, 2)], [F(-1), F(3), F(1, 3)], [F(1, 2), F(1, 3), F(-5)]]
PI_SAMPLE = [[F(1), F(4), F(-2)], [F(4), F(-1, 2), F(3)], [F(-2), F(3), F(2, 3)]]
OTHER_TARGETS = (F(0), F(1, 2), F(-1), F(2))
# U with its five terms h dd h integrated by parts at unit lapse: first derivatives only
FIRST_DERIVATIVE_FORM = (F(-1, 4), F(-1, 2), F(1), F(-1, 2), F(1, 4), F(0), F(0), F(0), F(0), F(0))
WRONG_VECTOR = (F(2), F(2), F(1))
REST = gen(0)
NULL = GA.add(gen(0), gen(1))


def degree(f):
    return max(sum(e) for e in f.d) if f.d else -1


def response_cross_term(E_flow, S_flow, z, T):
    """the flow of {E[N], S[M T]} - {E[M], S[N T]} at the data z."""
    return minus(comm(E_flow(LAPSE_N), S_flow(scaled(LAPSE_M, T)))(z),
                 comm(E_flow(LAPSE_M), S_flow(scaled(LAPSE_N, T)))(z))


def scalar_general(N, A, B, C):
    """flow of int N (A w^2/2 + B_ab d_a phi d_b phi/2 + C m^2 phi^2/2)."""
    def flow(z):
        phi, w = z
        dw = -(N * C * phi * MASS_SQ)
        for a in SP:
            for b in SP:
                dw = dw + (N * B[a][b] * phi.diff(b)).diff(a)
        return (N * A * w, dw)
    return flow


# ==================================================================================================
# Part T: three test objects
# ==================================================================================================

QM = [Poly.var(3 + i) for i in SP]
RM = [Poly.var(6 + i) for i in SP]
KM = [-(P[i] + QM[i] + RM[i]) for i in SP]
# the ten coefficients of the forced potential U(h) of the stored closure result, in its order:
# d_k h_ij d_k h_ij, d_k h_ij d_i h_kj, d_i h_ij d_k h_kj, d_i h_ij d_j tau, d_k tau d_k tau,
# h_ij Lap h_ij, h_ij d_i d_k h_kj, h_ij d_i d_j tau, tau d_i d_j h_ij, tau Lap tau
POTENTIAL = (F(3, 4), F(-1, 2), F(-1), F(1), F(-1, 4), F(1), F(-2), F(1), F(1, 2), F(-1, 2))
# the three coefficients of the forced vector term V_a = 2 h_aj d_k pi_jk + 2 pi_jk d_j h_ka - pi_jk d_a h_jk
VECTOR = (F(2), F(2), F(-1))


def dot3(a, b):
    return sum((a[i] * b[i] for i in SP), ZERO)


def tr3(A):
    return A[0][0] + A[1][1] + A[2][2]


def pair3(A, B):
    return sum(A[i][j] * B[i][j] for i in SP for j in SP)


def mat_vec(A, v):
    return [sum((v[j] * A[i][j] for j in SP), ZERO) for i in SP]


def quad3(u, A, v):
    return dot3(u, mat_vec(A, v))


def mat_mul(A, B):
    return [[sum(A[i][l] * B[l][j] for l in SP) for j in SP] for i in SP]


def unit_sym(a, b):
    """the symmetric unit map with entries 1/2 at (a, b) and (b, a), or 1 at (a, a)."""
    half = F(1, 2)
    return [[(half if (i, j) == (a, b) else F(0)) + (half if (i, j) == (b, a) else F(0)) for j in SP] for i in SP]


def potential_bilinear(th, X, dt, dx, c):
    """second variation of int N U(h) along theta (derivative vector dt) and a second field X (dx)."""
    tt, tx = tr3(th), tr3(X)
    out = dot3(dt, dx) * (2 * c[0] * pair3(th, X))
    out = out + (dot3(mat_vec(th, dx), mat_vec(X, dt)) * 2) * c[1]
    out = out + (dot3(mat_vec(th, dt), mat_vec(X, dx)) * 2) * c[2]
    out = out + (quad3(dt, th, dx) * tx + quad3(dx, X, dt) * tt) * c[3]
    out = out + dot3(dt, dx) * (2 * c[4] * tt * tx)
    out = out + (dot3(dx, dx) + dot3(dt, dt)) * (c[5] * pair3(th, X))
    out = out + (dot3(mat_vec(th, dx), mat_vec(X, dx)) + dot3(mat_vec(X, dt), mat_vec(th, dt))) * c[6]
    out = out + (quad3(dx, th, dx) * tx + quad3(dt, X, dt) * tt) * c[7]
    out = out + (quad3(dx, X, dx) * tt + quad3(dt, th, dt) * tx) * c[8]
    out = out + (dot3(dx, dx) + dot3(dt, dt)) * (c[9] * tt * tx)
    return out


def cubic_terms(th, Pi, m):
    """for the four cubic densities h_ab pi_ac pi_cb, tau pi_ab pi_ab, h_ab pi_ab tr pi, tau (tr pi)^2:
    the derivative along theta, then the bracket with R of a lapse of momentum m,
    that is dY/dpi_ab (m_a m_b - delta_ab m.m)."""
    m2 = dot3(m, m)

    def against(A):
        return quad3(m, A, m) - m2 * tr3(A)
    trace_z = m2 - 3 * m2
    return [against(mat_mul(th, Pi)) + against(mat_mul(Pi, th)),
            against(Pi) * (2 * tr3(th)),
            against(th) * tr3(Pi) + trace_z * pair3(th, Pi),
            trace_z * (2 * tr3(th) * tr3(Pi))]


def mismatch_system(potential, vector, target_scale, compensate):
    """rows [b_1, b_2, b_3, b_4, residual]: the field part of the mismatch on pi[theta] minus
    target_scale times -(D pi)[theta zeta], as a combination of the four cubic terms and the rest."""
    rows = []
    zeta = [QM[i] - P[i] for i in SP]
    for a in SP:
        for b in range(a, 3):
            for c in SP:
                for d in range(c, 3):
                    th, Pi = unit_sym(a, b), unit_sym(c, d)
                    X = [[2 * Pi[i][j] - (tr3(Pi) if i == j else 0) for j in SP] for i in SP]
                    kin = (potential_bilinear(th, X, RM, [-(P[i] + RM[i]) for i in SP], potential)
                           - potential_bilinear(th, X, RM, [-(QM[i] + RM[i]) for i in SP], potential))
                    cub = [x - y for x, y in zip(cubic_terms(th, Pi, QM), cubic_terms(th, Pi, P))]
                    comp = -(vector[0] * dot3(mat_vec(th, zeta), mat_vec(Pi, KM))
                             + vector[1] * dot3(mat_vec(Pi, RM), mat_vec(th, zeta))
                             + vector[2] * dot3(zeta, RM) * pair3(th, Pi))
                    target = -2 * dot3(mat_vec(th, zeta), mat_vec(Pi, KM))
                    res = kin - target * target_scale
                    if compensate:
                        res = res + comp
                    keys = set(res.d)
                    for t in cub:
                        keys |= set(t.d)
                    for key in sorted(keys):
                        rows.append([t.d.get(key, F(0)) for t in cub] + [res.d.get(key, F(0))])
    return rows


def reduce_rows(rows):
    """row reduction; returns the pivot columns and the reduced rows."""
    M = [list(x) for x in rows]
    piv, r = [], 0
    for c in range(len(M[0])):
        pr = None
        for rr in range(r, len(M)):
            if M[rr][c] != 0:
                pr = rr
                break
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for rr in range(len(M)):
            if rr != r and M[rr][c] != 0:
                f = M[rr][c]
                M[rr] = [x - f * y for x, y in zip(M[rr], M[r])]
        piv.append(c)
        r += 1
    return piv, M[:r]


def raised(i):
    """the potential with its i-th coefficient raised by one."""
    pot = list(POTENTIAL)
    pot[i] = pot[i] + 1
    return tuple(pot)


def displacement_symbol(a):
    """theta_ab = r_a xi_b + r_b xi_a for xi along the a-th direction."""
    return [[(RM[i] if j == a else ZERO) + (RM[j] if i == a else ZERO) for j in SP] for i in SP]


def minus_r():
    return [-x for x in RM]


def first_order_kinetic(hm, pm):
    """the terms of first order in h of (det g)^(-1/2)(tr(pi g pi g) - (tr pi g)^2 / 2), g = id + h."""
    kin = pair3(pm, pm) - tr3(pm) * tr3(pm) * F(1, 2)
    return 2 * tr3(mat_mul(hm, mat_mul(pm, pm))) - pair3(hm, pm) * tr3(pm) - tr3(hm) * kin * F(1, 2)


def cubic_value(y, hm, pm):
    return (y[0] * tr3(mat_mul(hm, mat_mul(pm, pm))) + y[1] * tr3(hm) * pair3(pm, pm)
            + y[2] * pair3(hm, pm) * tr3(pm) + y[3] * tr3(hm) * tr3(pm) * tr3(pm))


def exchange(a, b, sigma):
    """<T, T'> - (1/2) tr T tr T' + sigma tr T tr T' for T(x) = (x.a) a, T'(x) = (x.b) b in Cl(1,3)."""
    sq = GA.sig(1, 3)
    ab = GA.dot(a, b, sq)
    ta, tb = GA.dot(a, a, sq), GA.dot(b, b, sq)
    return ab * ab - ta * tb * F(1, 2) + sigma * ta * tb


BROKEN_COUNTS = [9, 18, 18, 18, 9, 9, 18, 18, 18, 9]


def cubic_solution(potential=POTENTIAL, vector=VECTOR, target_scale=1, compensate=True):
    """the coefficients of the four cubic terms for which the field part of the mismatch is
    target_scale times -(D pi)[theta zeta]; None if there are none."""
    piv, M = reduce_rows(mismatch_system(potential, vector, target_scale, compensate))
    if piv != [0, 1, 2, 3]:
        return None
    return tuple(-M[i][4] for i in range(4))


# ==================================================================================================
# the checks
# ==================================================================================================

def check_matter_in_the_field_has_the_inverse_derived_metric_as_structure_function():
    premise(CLOSURE_ID)
    premise(WEYL_FLAT_ID)
    premise(MAXWELL_ID)
    ok = True
    # {E[N], S[M h]} - {E[M], S[N h]} = 2 P[h zeta] for the scalar field and for the Maxwell field of the
    # stored stress map; no other multiple
    for E_flow, P_flow, S_flow, z in MATTER:
        lhs = response_cross_term(E_flow, S_flow, z, FIELD_H)
        ok = ok and znonzero(lhs) == len(z) and zeq(lhs, lin((2, P_flow(HZ)))(z))
        ok = ok and all(not zeq(lhs, lin((w, P_flow(HZ)))(z)) for w in WRONG_MULTIPLES)
    # the Maxwell relation holds off the fields without divergence too
    lm = response_cross_term(maxwell_E, maxwell_S, MAXWELL_OFF, FIELD_H)
    ok = ok and zeq(lm, lin((2, maxwell_P(HZ)))(MAXWELL_OFF)) and OFF_HAS_DIVERGENCE and ON_HAS_NONE
    # so with the stored response E_h = E - (1/2)<h, S> two energy densities bracket to
    # P[(delta - h) zeta], up to the bracket of the two response terms, which is of second order in h
    z = SCALAR_DATA
    full = comm(lin((1, scalar_E(LAPSE_N)), (F(-1, 2), scalar_S(scaled(LAPSE_N, FIELD_H)))),
                lin((1, scalar_E(LAPSE_M)), (F(-1, 2), scalar_S(scaled(LAPSE_M, FIELD_H)))))(z)
    first = lin((1, scalar_P(ZETA)), (-1, scalar_P(HZ)))(z)
    second = lin((F(1, 4), comm(scalar_S(scaled(LAPSE_N, FIELD_H)), scalar_S(scaled(LAPSE_M, FIELD_H)))))(z)
    ok = ok and zeq(minus(full, first), second) and znonzero(second) == len(z)
    # a response through the trace of the stress alone: the structure function is a multiple of the identity
    lt = response_cross_term(scalar_E, scalar_S, z, delta_times(TAU))
    ok = ok and zeq(lt, lin((2, scalar_P([TAU * x for x in ZETA])))(z)) and not zeq(lt, response_cross_term(
        scalar_E, scalar_S, z, FIELD_H))
    GA.check("matter in the first-order field with the stored response E - (1/2)<h, S>: "
             "{E[N], S[M h]} - {E[M], S[N h]} = 2 P[h(N dM - M dN)] for the scalar field and for the Maxwell "
             "field, so two energy densities bracket to P[(delta - h)(N dM - M dN)] to first order in h; the "
             "same identity with theta for h is the matter's part of the mismatch on pi[theta]", ok)
    return ok


def check_structure_function_of_scalar_matter_is_the_product_of_its_two_coefficient_fields():
    premise(CLOSURE_ID)
    ok = True
    z = SCALAR_DATA
    A, B, C, f = COEFF_A, COEFF_B, COEFF_C, COEFF_F
    lhs = comm(scalar_general(LAPSE_N, A, B, C), scalar_general(LAPSE_M, A, B, C))(z)
    ok = ok and znonzero(lhs) == len(z) and zeq(lhs, scalar_P(on_vector(scaled(A, B), ZETA))(z))
    ok = ok and not zeq(lhs, scalar_P(on_vector(B, ZETA))(z)) and not zeq(lhs, scalar_P(ZETA)(z))
    # the sample: degrees of the two components of the bracket's flow (data of degree 3, lapses of degree 2,
    # coefficient fields of degree 1)
    ok = ok and [degree(x) for x in lhs] == [7, 7]
    # two generators with the same product: (A f, B, C) and (A, f B, f f C)
    target = scalar_P(on_vector(scaled(f * A, B), ZETA))(z)
    g1 = comm(scalar_general(LAPSE_N, f * A, B, C), scalar_general(LAPSE_M, f * A, B, C))(z)
    g2 = comm(scalar_general(LAPSE_N, A, scaled(f, B), f * f * C),
              scalar_general(LAPSE_M, A, scaled(f, B), f * f * C))(z)
    ok = ok and zeq(g1, target) and zeq(g2, target) and [degree(x) for x in target] == [8, 8]
    ok = ok and not zeq(scalar_general(LAPSE_N, f * A, B, C)(z), scalar_general(LAPSE_N, A, scaled(f, B), f * f * C)(z))
    # the flat generator is the case A = 1, B = delta, C = 1
    ok = ok and zeq(scalar_general(LAPSE_N, ONE, delta_times(ONE), ONE)(z), scalar_E(LAPSE_N)(z))
    GA.check("scalar matter with generator N (A w^2 + B_ab d_a phi d_b phi + C m^2 phi^2)/2: two such bracket "
             "to P[A B (N dM - M dN)] exactly, for polynomial A, B, C; the generators (A f, B, C) and "
             "(A, f B, f^2 C) differ and have the same structure function", ok)
    return ok


def check_mismatch_on_the_momentum_fixes_the_cubic_terms_and_is_the_momentum_generator():
    premise(CLOSURE_ID)
    ok = True
    sol = cubic_solution()
    ok = ok and sol == (F(-2), F(1, 2), F(1), F(-1, 4))
    ok = ok and len(mismatch_system(POTENTIAL, VECTOR, 1, True)) == 120
    # they are the terms of first order in h of (det g)^(-1/2)(tr(pi g pi g) - (tr pi g)^2 / 2), g = id + h,
    # with the sign of the kinetic term: K - Y is that expansion; on a pair of rational maps
    if sol is not None:
        y_value = cubic_value(sol, H_SAMPLE, PI_SAMPLE)
        ok = ok and y_value == -first_order_kinetic(H_SAMPLE, PI_SAMPLE) and y_value == F(-4933, 36)
    # the identity is sharp: another multiple of the momentum generator, no compensating tangential
    # deformation or another vector term leaves no solution
    ok = ok and all(cubic_solution(target_scale=w) is None for w in OTHER_TARGETS)
    ok = ok and cubic_solution(compensate=False) is None and cubic_solution(vector=WRONG_VECTOR) is None
    GA.check("with the forced quadratic terms of the stored closure result, the field part of the mismatch "
             "on pi[theta] is -(D pi)[theta(N dM - M dN)] for exactly one choice of the four cubic terms "
             "h pi pi, (-2, 1/2, 1, -1/4), the first-order terms of (det g)^(-1/2)(pi g pi g - (tr pi g)^2/2); "
             "no other multiple, and no solution without the compensating deformation or with a changed "
             "vector term", ok)
    return ok


def check_mismatch_identity_tests_each_coefficient_of_the_potential_and_detects_a_divergence():
    premise(CLOSURE_ID)
    ok = cubic_solution() is not None
    # a change of any one coefficient of the potential leaves no solution
    ok = ok and [cubic_solution(potential=raised(i)) for i in range(10)] == [None] * 10
    # the identity is not blind to a divergence: the first-derivative form of U agrees with it as a functional
    # at unit lapse (36 pairs of components) and leaves no solution
    same = [(potential_bilinear(unit_sym(a, b), unit_sym(c, d), RM, minus_r(), FIRST_DERIVATIVE_FORM)
             - potential_bilinear(unit_sym(a, b), unit_sym(c, d), RM, minus_r(), POTENTIAL)).is_zero()
            for a in SP for b in SP for c in SP for d in SP if b >= a and d >= c]
    ok = ok and len(same) == 36 and all(same) and cubic_solution(potential=FIRST_DERIVATIVE_FORM) is None
    GA.check("the mismatch identity has no solution with any one of the ten coefficients of the forced "
             "potential raised by one, and none with the potential in its first-derivative form, which agrees "
             "with it as a functional at unit lapse (36 pairs of components): a change of U by that divergence is detected", ok)
    return ok


def check_unit_lapse_evolution_keeps_the_momentum_generator_without_forcing_it_to_vanish():
    premise(CLOSURE_ID)
    ok = True
    # matter: {E[1], P[xi]} = S[d_a xi_b], the rate of change of the momentum is the divergence of the stress
    for E_flow, P_flow, S_flow, z in MATTER:
        lhs = comm(E_flow(ONE), P_flow(SHIFT))(z)
        ok = ok and znonzero(lhs) == len(z) and zeq(lhs, S_flow(SHIFT_GRAD)(z))
    # field: the potential at unit lapse is unchanged by a first-order displacement
    # theta_ab = d_a xi_b + d_b xi_a, so the second variation along it and any second field is zero
    values = [potential_bilinear(displacement_symbol(a), unit_sym(c, d), RM, minus_r(), POTENTIAL)
              for a in SP for c in SP for d in SP if d >= c]
    ok = ok and len(values) == 18 and all(v.is_zero() for v in values)
    # and that is a property of this potential: with any one coefficient raised, some component is not zero
    broken = [sum(1 for a in SP for c in SP for d in SP if d >= c and not potential_bilinear(
        displacement_symbol(a), unit_sym(c, d), RM, minus_r(), raised(i)).is_zero()) for i in range(10)]
    ok = ok and broken == BROKEN_COUNTS
    GA.check("at unit lapse the matter's momentum changes by the divergence of its stress, {E[1], P[xi]} = "
             "S[d xi], and the gradient of the forced potential has no divergence (18 components): the "
             "momentum generator D pi - g P is constant in time, zero or not", ok)
    return ok


def check_a_scalar_second_variable_passes_and_changes_the_exchange():
    premise(CLOSURE_ID)
    premise(MODELS_ID)
    ok = True
    # coupling (c/2) phi (E - S_kk): its cross terms with the energy density cancel in the bracket
    for E_flow, P_flow, S_flow, z in MATTER:
        e_part = minus(comm(E_flow(LAPSE_N), E_flow(LAPSE_M * SECOND))(z),
                       comm(E_flow(LAPSE_M), E_flow(LAPSE_N * SECOND))(z))
        s_part = response_cross_term(E_flow, S_flow, z, delta_times(SECOND))
        ok = ok and znonzero(e_part) == len(z) and zeq(e_part, s_part)
        ok = ok and zeq(e_part, lin((2, P_flow([SECOND * x for x in ZETA])))(z))
    # the Maxwell stress has no trace: E - S_kk generates nothing; the scalar field's does
    zm = MAXWELL_DATA
    ok = ok and zeq(maxwell_E(SECOND)(zm), maxwell_S(delta_times(SECOND))(zm))
    ok = ok and znonzero(maxwell_E(SECOND)(zm)) == len(zm)
    ok = ok and not zeq(scalar_E(SECOND)(SCALAR_DATA), scalar_S(delta_times(SECOND))(SCALAR_DATA))
    # exchange between two sources in Cl(1,3): <T, T'> - (1/2) tr T tr T' + sigma tr T tr T'
    sq = GA.sig(1, 3)
    ok = ok and GA.dot(NULL, NULL, sq) == 0 and GA.dot(REST, REST, sq) == 1
    sigma = F(1, 8)
    ok = ok and exchange(REST, REST, 0) == F(1, 2) and exchange(REST, REST, sigma) == F(5, 8)
    ok = ok and exchange(NULL, REST, sigma) == exchange(NULL, REST, 0) == 1
    # the coupling of a null source to a body at rest, against that of two bodies at rest, falls by 4/5
    ok = ok and (exchange(NULL, REST, sigma) * exchange(REST, REST, 0)
                 == F(4, 5) * exchange(REST, REST, sigma) * exchange(NULL, REST, 0))
    # it is the stored scalar admixture with beta = -6 sigma: static factor 1 - beta/3
    beta = -6 * sigma
    ok = ok and 1 - beta * F(1, 3) == exchange(REST, REST, sigma) * 2 and beta == F(-3, 4)
    GA.check("a scalar second variable phi coupled through (c/2) phi (E - S_kk): the cross terms cancel in the "
             "bracket of two energy densities for the scalar and the Maxwell field (for which the coupling "
             "generates nothing), and the exchange gains sigma tr T tr T': at sigma = 1/8 two bodies at rest "
             "couple with 5/8 against 1/2 and a null source as before, the stored admixture at beta = -3/4", ok)
    return ok
