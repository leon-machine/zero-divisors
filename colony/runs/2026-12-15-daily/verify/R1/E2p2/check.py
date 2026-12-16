"""Delay maps across a plane-fronted first-order field: exact checks.

Cl(1,3) with e_0 (square +1) and e_1, e_2, e_3 (square -1); k = e_0 + e_3 is null, m_1 = e_1, m_2 = e_2 span
the transverse plane P with bivector B_P = m_1 m_2; labels x^mu with u = k.x = x^0 - x^3 and transverse
coordinates y_i = -m_i.x = x^i.  A plane-fronted first-order field is h(a) = f(y) chi(u) (a.k) k.  The two free
directions are n_+(a) = (a.m_1) m_1 - (a.m_2) m_2 and n_x(a) = (a.m_1) m_2 + (a.m_2) m_1.  A rotation of P by
the angle of the triple (3, 4, 5) is conjugation by 2 + B_P.  Polynomials and jets are lib/gtg.py's exact Jet;
Fraction arithmetic only.

(i)    a displacement changes the profile by an affine function of the transverse coordinates;
(ii)   rotations of P turn n_+, n_x by twice the angle and the symmetric trace-free maps of their span by four
       times; the trace-free symmetric maps anticommute with the generator J_N;
(iii)  covariant linear maps from harmonic polynomials of degree m to the linear maps of span{n_+, n_x} form a
       space of dimension 2 for m = 0 and m = 4 and of dimension 0 for the other m <= 8;
(iv)   the fourth-derivative map is covariant, symmetric and trace-free on harmonic polynomials;
(v)    the logarithmic profile has a fourth-derivative map with eigenvalues +-48/|b|^4.
"""
from fractions import Fraction as F

import GA
import gtg
from tp_premise import premise

Jet = gtg.Jet
SQ = GA.sig(1, 3)
ONE = GA.sc(F(1))
ETA = [1, -1, -1, -1]
K_UP = [1, 0, 0, 1]          # components of k = e_0 + e_3
K_DOWN = [1, 0, 0, -1]       # e_nu . k
ORDER = 12                   # jets are used as polynomials of degree at most 12
COS, SIN = F(3, 5), F(4, 5)  # the rotation of P
MAX_DEGREE = 8
# displacement samples: (alpha, b_1, b_2) with beta = b_1 m_1 + b_2 m_2, and chi as coefficients in u
AFFINE = [(F(2), F(3), F(-5)), (F(0), F(1), F(1)), (F(7), F(0), F(0))]
CHI = [F(1), F(0), F(3)]     # chi(u) = 1 + 3 u^2
# rational impact points for the logarithmic profile
POINTS = [(F(2), F(1)), (F(1), F(1)), (F(3), F(-2)), (F(1, 2), F(2))]


# ---------------------------------------------------------------------------------------------------------
# polynomials in the four labels and the first-order displacement
# ---------------------------------------------------------------------------------------------------------
def label(i, count):
    return Jet.var(i, 0, count, ORDER)


def polynomial(coeffs, x):
    out = Jet.const(0, x.nv)
    for power, c in enumerate(coeffs):
        term = Jet.const(c, x.nv)
        for _ in range(power):
            term = term * x
        out = out + term
    return out


def primitive(coeffs):
    """coefficients of the primitive without constant term."""
    return [F(0)] + [F(c) / (n + 1) for n, c in enumerate(coeffs)]


def displacement(xi):
    """Delta[xi](e_nu) = (e_nu . grad) xi + grad (e_nu . xi): the matrix [mu][nu] of components."""
    return [[xi[mu].d(nu) + (xi[nu] * ETA[nu]).d(mu) * ETA[mu] for nu in range(4)] for mu in range(4)]


def plane_fronted(profile_times_chi):
    return [[profile_times_chi * (K_UP[mu] * K_DOWN[nu]) for nu in range(4)] for mu in range(4)]


def same_field(a, b):
    return all(a[mu][nu] == b[mu][nu] for mu in range(4) for nu in range(4))


def displacement_data(alpha, b1, b2, with_second_term):
    x = [label(i, 4) for i in range(4)]
    u = x[0] - x[3]
    # beta = b1 m_1 + b2 m_2 and beta . x = -(b1 x^1 + b2 x^2)
    g = Jet.const(alpha, 4) - x[1] * b1 - x[2] * b2
    chi = polynomial(CHI, u)
    big = polynomial(primitive(CHI), u)
    bigger = polynomial(primitive(primitive(CHI)), u)
    beta_up = [F(0), b1, b2, F(0)]
    xi = [g * big * K_UP[mu] - (bigger * beta_up[mu] if with_second_term else Jet.const(0, 4))
          for mu in range(4)]
    return displacement(xi), plane_fronted(g * chi * 2)


# ---------------------------------------------------------------------------------------------------------
# the transverse plane, the two free directions and their rotation
# ---------------------------------------------------------------------------------------------------------
def conj(r, rinv, a):
    return GA.mul(GA.mul(r, a, SQ), rinv, SQ)


def rotor():
    bp = GA.mul(GA.gen(1), GA.gen(2), SQ)
    r = GA.add(GA.scal(F(2), ONE), bp)
    rinv = GA.scal(F(1, 5), GA.sub(GA.scal(F(2), ONE), bp))
    return bp, r, rinv


def free_directions():
    m1, m2 = GA.gen(1), GA.gen(2)

    def n_plus(a):
        return GA.sub(GA.scal(GA.dot(a, m1, SQ), m1), GA.scal(GA.dot(a, m2, SQ), m2))

    def n_cross(a):
        return GA.add(GA.scal(GA.dot(a, m1, SQ), m2), GA.scal(GA.dot(a, m2, SQ), m1))

    return n_plus, n_cross


def pairing(h1, h2):
    """<h1, h2> = sum_a h1(e_a) . h2(e^a)."""
    return sum(ETA[a] * GA.dot(h1(GA.gen(a)), h2(GA.gen(a)), SQ) for a in range(4))


def rotation_on_free_directions():
    """matrix, in the basis (n_+, n_x), of n -> rho n rho^-1, columns the images."""
    bp, r, rinv = rotor()
    n_plus, n_cross = free_directions()
    cols = []
    for n in (n_plus, n_cross):
        def moved(a, n=n):
            return conj(r, rinv, n(conj(rinv, r, a)))
        cols.append([pairing(moved, n_plus) / 2, pairing(moved, n_cross) / 2])
    return [[cols[0][0], cols[1][0]], [cols[0][1], cols[1][1]]]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def transpose(a):
    return [[a[j][i] for j in range(2)] for i in range(2)]


IDENTITY = [[F(1), F(0)], [F(0), F(1)]]
J_N = [[F(0), F(-1)], [F(1), F(0)]]
S_PLUS = [[F(1), F(0)], [F(0), F(-1)]]
S_CROSS = [[F(0), F(1)], [F(1), F(0)]]


# ---------------------------------------------------------------------------------------------------------
# harmonic polynomials on P and the action of the rotation
# ---------------------------------------------------------------------------------------------------------
def harmonic(m, y1, y2):
    """the scalar part and the B_P part of (y1 + B_P y2)^m, as polynomials."""
    p, q = Jet.const(1, 2), Jet.const(0, 2)
    for _ in range(m):
        p, q = p * y1 - q * y2, p * y2 + q * y1
    return p, q


def rotated_arguments():
    """the labels composed with the inverse rotation: (r f)(y) = f(r^-1 y)."""
    y1, y2 = label(0, 2), label(1, 2)
    return y1 * COS + y2 * SIN, y2 * COS - y1 * SIN


def harmonic_basis(m, rotated=False):
    y1, y2 = rotated_arguments() if rotated else (label(0, 2), label(1, 2))
    p, q = harmonic(m, y1, y2)
    return [p] if m == 0 else [p, q]


def rotation_on_harmonics(m):
    """matrix of f -> r f on the basis of degree m, columns the images."""
    if m == 0:
        return [[F(1)]]
    cols = []
    for f in harmonic_basis(m, rotated=True):
        e_first = tuple([m, 0])
        e_second = tuple([m - 1, 1])
        cols.append([f.coeff(e_first), f.coeff(e_second) / m])
    basis = harmonic_basis(m)
    for f, col in zip(harmonic_basis(m, rotated=True), cols):
        if not (f == basis[0] * col[0] + basis[1] * col[1]):
            raise ValueError("the rotated polynomial is not in the span")
    return [[cols[j][i] for j in range(len(cols))] for i in range(2)]


def laplacian(f):
    return f.d(0).d(0) + f.d(1).d(1)


def fourth_derivative_matrix(f):
    """matrix in the basis (n_+, n_x) of D^4 f at the point of the jet: entries n(d) n'(d) f with
    n_+(d) = d_1^2 - d_2^2 and n_x(d) = 2 d_1 d_2."""
    def plus(g):
        return g.d(0).d(0) - g.d(1).d(1)

    def cross(g):
        return g.d(0).d(1) * 2

    return [[plus(plus(f)).v, plus(cross(f)).v], [cross(plus(f)).v, cross(cross(f)).v]]


def covariant_dimension(m, r2):
    """dimension of the space of linear maps M from the harmonic polynomials of degree m to the 2 x 2 matrices
    with M[r f] = R M[f] R^T, R the rotation of span{n_+, n_x}."""
    rm = rotation_on_harmonics(m)
    size = len(rm)
    unknowns = 4 * size
    rows = []
    for j in range(size):
        for a in range(2):
            for b in range(2):
                row = [F(0)] * unknowns
                # sum_k rm[k][j] M_k[a][b]
                for k in range(size):
                    row[4 * k + 2 * a + b] += rm[k][j]
                # - (R M_j R^T)[a][b] = - sum_{c,d} R[a][c] M_j[c][d] R[b][d]
                for c in range(2):
                    for d in range(2):
                        row[4 * j + 2 * c + d] -= r2[a][c] * (1 if b == d else 0)
                rows.append(row)
    return unknowns - GA.mat_rank(rows)


# ---------------------------------------------------------------------------------------------------------
# the checks
# ---------------------------------------------------------------------------------------------------------
def check_a_displacement_changes_the_profile_by_an_affine_function():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    good, incomplete_good = 0, 0
    for alpha, b1, b2 in AFFINE:
        delta, target = displacement_data(alpha, b1, b2, True)
        good += 1 if same_field(delta, target) else 0
        delta, target = displacement_data(alpha, b1, b2, False)
        incomplete_good += 1 if same_field(delta, target) else 0
    # the symmetry of the displacement as a map: e_mu . Delta(e_nu) = e_nu . Delta(e_mu)
    delta, target = displacement_data(*AFFINE[0], True)
    symmetric = all(delta[mu][nu] * ETA[mu] == delta[nu][mu] * ETA[nu] for mu in range(4) for nu in range(4))
    nonzero = sum(1 for mu in range(4) for nu in range(4) if bool(target[mu][nu]))
    ok = good == 3 and incomplete_good == 1 and symmetric and nonzero == 4
    GA.check("(i) for three affine functions g = alpha + beta.x and chi(u) = 1 + 3 u^2 the displacement of "
             "xi = g X(u) k - X_2(u) beta is exactly 2 g chi(u) (a.k) k, a field with four nonzero components; "
             "without the term in X_2 this holds only for the one sample with beta = 0", ok)
    return ok


def check_rotations_turn_the_free_directions_twice_and_trace_free_maps_four_times():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    bp, r, rinv = rotor()
    m1, m2, k = GA.gen(1), GA.gen(2), GA.add(GA.gen(0), GA.gen(3))
    moved = GA.eq(conj(r, rinv, m1), GA.add(GA.scal(COS, m1), GA.scal(SIN, m2)))
    moved = moved and GA.eq(conj(r, rinv, m2), GA.sub(GA.scal(COS, m2), GA.scal(SIN, m1)))
    moved = moved and GA.eq(conj(r, rinv, k), k) and GA.eq(GA.mul(bp, bp, SQ), GA.scal(F(-1), ONE))
    n_plus, n_cross = free_directions()
    norms = (pairing(n_plus, n_plus), pairing(n_cross, n_cross), pairing(n_plus, n_cross))
    r2 = rotation_on_free_directions()
    r2t = transpose(r2)
    turned_plus = mm(mm(r2, S_PLUS), r2t)
    turned_cross = mm(mm(r2, S_CROSS), r2t)
    fixed = mm(mm(r2, J_N), r2t) == J_N and mm(r2, r2t) == IDENTITY
    anti = all(mm(s, J_N) == [[-x for x in row] for row in mm(J_N, s)] for s in (S_PLUS, S_CROSS))
    ok = (moved and norms == (2, 2, 0) and r2 == [[F(-7, 25), F(-24, 25)], [F(24, 25), F(-7, 25)]]
          and turned_plus == [[F(-527, 625), F(-336, 625)], [F(-336, 625), F(527, 625)]]
          and turned_cross == [[F(336, 625), F(-527, 625)], [F(-527, 625), F(-336, 625)]] and fixed and anti)
    GA.check("(ii) conjugation by 2 + m_1 m_2 fixes k and turns m_1, m_2 by the angle with cosine 3/5 and sine "
             "4/5; it turns n_+, n_x by the angle with cosine -7/25 and sine 24/25, fixes the identity and J_N "
             "and turns the symmetric trace-free maps by the angle with cosine -527/625 and sine -336/625; "
             "these anticommute with J_N", ok)
    return ok


def check_covariant_maps_exist_only_from_degrees_zero_and_four():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    r2 = rotation_on_free_directions()
    dims = [covariant_dimension(m, r2) for m in range(MAX_DEGREE + 1)]
    r4 = rotation_on_harmonics(4)
    harmonic_ok = all(not bool(laplacian(f)) for m in range(MAX_DEGREE + 1) for f in harmonic_basis(m))
    ok = (dims == [2, 0, 0, 0, 2, 0, 0, 0, 0] and harmonic_ok
          and r4 == [[F(-527, 625), F(336, 625)], [F(-336, 625), F(-527, 625)]])
    GA.check("(iii) for the rotation of the triple (3, 4, 5): the linear maps from the harmonic polynomials of "
             "degree m to the linear maps of span{n_+, n_x} that commute with it form spaces of dimensions "
             "2, 0, 0, 0, 2, 0, 0, 0, 0 for m = 0, ..., 8; on degree 4 the rotation has cosine -527/625", ok)
    return ok


def check_the_fourth_derivative_map_is_covariant_symmetric_and_trace_free():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    r2 = rotation_on_free_directions()
    r2t = transpose(r2)
    values, covariant, vanish = [], 0, 0
    for f, rf in zip(harmonic_basis(4), harmonic_basis(4, rotated=True)):
        d = fourth_derivative_matrix(f)
        values.append(d)
        covariant += 1 if fourth_derivative_matrix(rf) == mm(mm(r2, d), r2t) else 0
    for m in (0, 1, 2, 3, 5, 6):
        for f in harmonic_basis(m):
            vanish += 1 if fourth_derivative_matrix(f) == [[0, 0], [0, 0]] else 0
    # a polynomial that is not harmonic has a trace
    y1 = label(0, 2)
    trace_of_y1_fourth = sum(fourth_derivative_matrix(y1 * y1 * y1 * y1)[i][i] for i in range(2))
    ok = (values == [[[F(96), F(0)], [F(0), F(-96)]], [[F(0), F(96)], [F(96), F(0)]]] and covariant == 2
          and vanish == 11 and trace_of_y1_fourth == 24)
    GA.check("(iv) the fourth-derivative map of the scalar part and of the bivector part of (y_1 + B_P y_2)^4 "
             "is 96 S_+ and 96 S_x; it is carried by the rotation of the polynomial to the rotated map; it "
             "vanishes at the origin on the harmonic polynomials of degrees 0, 1, 2, 3, 5, 6; on y_1^4, which "
             "is not harmonic, its trace is 24", ok)
    return ok


def check_the_logarithmic_profile_has_eigenvalues_of_both_signs_at_every_sampled_point():
    premise("synthesis.first-order-gravitational-field-has-two-free-directions-at-null-momentum-and-four-constraints")
    results, bad = [], 0
    for b1, b2 in POINTS:
        y1, y2 = Jet.var(0, b1, 2, 3), Jet.var(1, b2, 2, 3)
        r2 = y1 * y1 + y2 * y2
        # the first derivatives of f = -log(y_1^2 + y_2^2)
        f1, f2 = (y1 * -2) / r2, (y2 * -2) / r2
        if bool((f1.d(0) + f2.d(1)).trunc(0)) or f1.d(1).trunc(0) != f2.d(0).trunc(0):
            bad += 1
        d1111, d1112 = f1.d(0).d(0).d(0).v, f1.d(0).d(0).d(1).v
        d1122, d1222, d2222 = f1.d(0).d(1).d(1).v, f1.d(1).d(1).d(1).v, f2.d(1).d(1).d(1).v
        plus_plus = d1111 - 2 * d1122 + d2222
        plus_cross = 2 * (d1112 - d1222)
        cross_cross = 4 * d1122
        size = (b1 * b1 + b2 * b2) ** 2
        if plus_plus + cross_cross != 0 or (plus_plus ** 2 + plus_cross ** 2) * size ** 2 != 48 ** 2:
            bad += 1
        results.append((plus_plus, plus_cross))
    ok = (bad == 0 and results[0] == (F(-336, 625), F(1152, 625)) and results[1] == (F(-12), F(0))
          and len(results) == 4)
    GA.check("(v) for f = -log(y_1^2 + y_2^2) at four rational points b the fourth-derivative map is symmetric "
             "and trace-free with d_++^2 + d_+x^2 = (48/|b|^4)^2, so its eigenvalues are +-48/|b|^4; at "
             "b = (2, 1) its entries are -336/625 and 1152/625 and at b = (1, 1) they are -12 and 0", ok)
    return ok


if __name__ == "__main__":
    check_a_displacement_changes_the_profile_by_an_affine_function()
    check_rotations_turn_the_free_directions_twice_and_trace_free_maps_four_times()
    check_covariant_maps_exist_only_from_degrees_zero_and_four()
    check_the_fourth_derivative_map_is_covariant_symmetric_and_trace_free()
    check_the_logarithmic_profile_has_eigenvalues_of_both_signs_at_every_sampled_point()
    print("failures:", GA.FAILURES)
