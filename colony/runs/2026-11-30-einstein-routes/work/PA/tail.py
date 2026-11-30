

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
    hz = on_vector(FIELD_H, ZETA)
    # scalar field: {E[N], S[M h]} - {E[M], S[N h]} = 2 P[h zeta], so that with the stored response
    # E_h = E - (1/2)<h, S> the bracket of two energy densities is P[(delta - h) zeta] to first order in h
    z = SCALAR_DATA
    lhs = response_cross_term(scalar_E, scalar_S, z, FIELD_H)
    ok = ok and znonzero(lhs) == 2 and zeq(lhs, lin((2, scalar_P(hz)))(z))
    ok = ok and not zeq(lhs, lin((-2, scalar_P(hz)))(z)) and not zeq(lhs, lin((1, scalar_P(hz)))(z))
    first = lin((1, scalar_P(ZETA)), (-1, scalar_P(hz)))(z)
    full = comm(lin((1, scalar_E(LAPSE_N)), (F(-1, 2), scalar_S(scaled(LAPSE_N, FIELD_H)))),
                lin((1, scalar_E(LAPSE_M)), (F(-1, 2), scalar_S(scaled(LAPSE_M, FIELD_H)))))(z)
    second = lin((F(1, 4), comm(scalar_S(scaled(LAPSE_N, FIELD_H)), scalar_S(scaled(LAPSE_M, FIELD_H)))))(z)
    ok = ok and zeq(minus(full, first), second)
    # the Maxwell field of the stored stress map: the same relation, on and off the fields without divergence
    for zm in (MAXWELL_DATA, MAXWELL_OFF):
        lm = response_cross_term(maxwell_E, maxwell_S, zm, FIELD_H)
        ok = ok and znonzero(lm) == 6 and zeq(lm, lin((2, maxwell_P(hz)))(zm))
        ok = ok and not zeq(lm, lin((-2, maxwell_P(hz)))(zm))
    ok = ok and div3(list(MAXWELL_DATA[:3])).is_zero() and not div3(list(MAXWELL_OFF[:3])).is_zero()
    # a response through the trace of the stress alone: the structure function is a multiple of the identity
    tau = tr3(FIELD_H)
    lt = response_cross_term(scalar_E, scalar_S, z, delta_times(tau))
    ok = ok and zeq(lt, lin((2, scalar_P([tau * x for x in ZETA])))(z)) and not zeq(lt, lhs)
    GA.check("matter in the first-order field with the stored response E - (1/2)<h, S>: "
             "{E[N], S[M h]} - {E[M], S[N h]} = 2 P[h(N dM - M dN)] for the scalar field and for the Maxwell "
             "field, so two energy densities bracket to P[(delta - h)(N dM - M dN)] to first order in h; the "
             "same identity with theta for h is the matter's part of the mismatch on pi[theta]", ok)
    return ok


def check_structure_function_of_scalar_matter_is_the_product_of_its_two_coefficient_fields():
    premise(CLOSURE_ID)
    ok = True
    z = SCALAR_DATA
    A = sample_poly(50, 1)
    B = sym_field(51, 1)
    C = sample_poly(58, 1)
    f = sample_poly(59, 1)
    AB = on_vector(scaled(A, B), ZETA)
    lhs = comm(scalar_general(LAPSE_N, A, B, C), scalar_general(LAPSE_M, A, B, C))(z)
    ok = ok and znonzero(lhs) == 2 and zeq(lhs, scalar_P(AB)(z))
    ok = ok and not zeq(lhs, scalar_P(on_vector(B, ZETA))(z))
    # two generators with the same product: (A f, B, C) and (A, f B, f f C)
    fAB = on_vector(scaled(f * A, B), ZETA)
    g1 = comm(scalar_general(LAPSE_N, f * A, B, C), scalar_general(LAPSE_M, f * A, B, C))(z)
    g2 = comm(scalar_general(LAPSE_N, A, scaled(f, B), f * f * C),
              scalar_general(LAPSE_M, A, scaled(f, B), f * f * C))(z)
    ok = ok and zeq(g1, scalar_P(fAB)(z)) and zeq(g2, scalar_P(fAB)(z))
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
    # they are the terms of first order in h of (1 - tau/2)(pi g pi g - (tr pi g)^2 / 2), g = delta + h,
    # with the sign of the kinetic term: K - Y = <pi,pi> - (tr pi)^2/2 + 2 h pi pi - <h,pi> tr pi
    # - (tau/2)<pi,pi> + (tau/4)(tr pi)^2, checked on rational matrices
    hm = [[F(2), F(-1), F(1, 2)], [F(-1), F(3), F(1, 3)], [F(1, 2), F(1, 3), F(-5)]]
    pm = [[F(1), F(4), F(-2)], [F(4), F(-1, 2), F(3)], [F(-2), F(3), F(2, 3)]]
    if sol is not None:
        y_value = (sol[0] * tr3(mat_mul(hm, mat_mul(pm, pm))) + sol[1] * tr3(hm) * pair3(pm, pm)
                   + sol[2] * pair3(hm, pm) * tr3(pm) + sol[3] * tr3(hm) * tr3(pm) * tr3(pm))
        kin = pair3(pm, pm) - tr3(pm) * tr3(pm) * F(1, 2)
        expansion = (2 * tr3(mat_mul(hm, mat_mul(pm, pm))) - pair3(hm, pm) * tr3(pm)
                     - tr3(hm) * kin * F(1, 2))
        ok = ok and y_value == -expansion and y_value != 0
    # the identity is sharp: another multiple of the momentum generator, no compensating tangential
    # deformation, another vector term or any change of one coefficient of the potential leaves no solution
    ok = ok and cubic_solution(target_scale=2) is None and cubic_solution(target_scale=0) is None
    ok = ok and cubic_solution(target_scale=F(1, 2)) is None and cubic_solution(target_scale=-1) is None
    ok = ok and cubic_solution(compensate=False) is None
    ok = ok and cubic_solution(vector=(F(2), F(2), F(1))) is None
    for i in range(10):
        pot = list(POTENTIAL)
        pot[i] = pot[i] + 1
        ok = ok and cubic_solution(potential=tuple(pot)) is None
    GA.check("with the forced quadratic terms of the stored closure result, the field part of the mismatch "
             "on pi[theta] is -(D pi)[theta(N dM - M dN)] for exactly one choice of the four cubic terms "
             "h pi pi, (-2, 1/2, 1, -1/4), the first-order terms of (det g)^(-1/2)(pi g pi g - (tr pi g)^2/2); "
             "no other multiple, and no solution without the compensating deformation or with a changed "
             "potential", ok)
    return ok


def check_unit_lapse_evolution_keeps_the_momentum_generator_without_forcing_it_to_vanish():
    premise(CLOSURE_ID)
    ok = True
    xi = [sample_poly(3 + i, 2) for i in SP]
    grad = [[xi[j].diff(i) for j in SP] for i in SP]
    # matter: {E[1], P[xi]} = S[d_a xi_b], the rate of change of the momentum is the divergence of the stress
    for E_flow, P_flow, S_flow, z, n in ((scalar_E, scalar_P, scalar_S, SCALAR_DATA, 2),
                                         (maxwell_E, maxwell_P, maxwell_S, MAXWELL_DATA, 6)):
        lhs = comm(E_flow(ONE), P_flow(xi))(z)
        ok = ok and znonzero(lhs) == n and zeq(lhs, S_flow(grad)(z))
    # field: the potential at unit lapse is unchanged by a first-order displacement theta_ab = d_a xi_b + d_b xi_a,
    # so the divergence of its gradient vanishes: the second variation along (r xi + xi r) and any X is zero
    count = 0
    for a in SP:
        for c in SP:
            for d in range(c, 3):
                th = [[(RM[i] if j == a else ZERO) + (RM[j] if i == a else ZERO) for j in SP] for i in SP]
                val = potential_bilinear(th, unit_sym(c, d), RM, [-x for x in RM], POTENTIAL)
                ok = ok and val.is_zero()
                count += 1
    ok = ok and count == 18
    # and that is a property of this potential: a changed coefficient breaks it
    pot = list(POTENTIAL)
    pot[0] = pot[0] + 1
    th = [[(RM[i] if j == 0 else ZERO) + (RM[j] if i == 0 else ZERO) for j in SP] for i in SP]
    ok = ok and not potential_bilinear(th, unit_sym(0, 1), RM, [-x for x in RM], tuple(pot)).is_zero()
    GA.check("at unit lapse the matter's momentum changes by the divergence of its stress, {E[1], P[xi]} = "
             "S[d xi], and the gradient of the forced potential has no divergence (18 components): the "
             "momentum generator D pi - g P is constant in time, zero or not", ok)
    return ok


def check_a_scalar_second_variable_passes_and_changes_the_exchange():
    premise(CLOSURE_ID)
    premise(MODELS_ID)
    ok = True
    phi = sample_poly(60, 1)
    # coupling (c/2) phi (E - S_kk): its cross terms with the energy density cancel in the bracket
    for E_flow, S_flow, P_flow, z, n in ((scalar_E, scalar_S, scalar_P, SCALAR_DATA, 2),
                                         (maxwell_E, maxwell_S, maxwell_P, MAXWELL_DATA, 6)):
        e_part = minus(comm(E_flow(LAPSE_N), E_flow(LAPSE_M * phi))(z), comm(E_flow(LAPSE_M), E_flow(LAPSE_N * phi))(z))
        s_part = response_cross_term(E_flow, S_flow, z, delta_times(phi))
        ok = ok and znonzero(e_part) == n and zeq(e_part, s_part)
        ok = ok and zeq(e_part, lin((2, P_flow([phi * x for x in ZETA])))(z))
    # the Maxwell stress has no trace: E - S_kk generates nothing
    zm = MAXWELL_DATA
    ok = ok and zeq(maxwell_E(phi)(zm), maxwell_S(delta_times(phi))(zm)) and znonzero(maxwell_E(phi)(zm)) == 6
    ok = ok and not zeq(scalar_E(phi)(SCALAR_DATA), scalar_S(delta_times(phi))(SCALAR_DATA))
    # exchange between two conserved sources in Cl(1,3): <T, T'> - (1/2) tr T tr T' + sigma tr T tr T'
    sq = GA.sig(1, 3)
    e0, e1 = gen(0), gen(1)
    u = e0
    kn = GA.add(e0, e1)
    ok = ok and GA.dot(kn, kn, sq) == 0 and GA.dot(u, u, sq) == 1

    def bilinear(a, b, sigma):
        """sources T(x) = (x.a) a and T'(x) = (x.b) b."""
        ab = GA.dot(a, b, sq)
        ta, tb = GA.dot(a, a, sq), GA.dot(b, b, sq)
        return ab * ab - ta * tb * F(1, 2) + sigma * ta * tb
    sigma = F(1, 8)
    ok = ok and bilinear(u, u, 0) == F(1, 2) and bilinear(u, u, sigma) == F(5, 8)
    ok = ok and bilinear(kn, u, sigma) == bilinear(kn, u, 0) == 1
    # ratio of the coupling of a null source to a body at rest, against that of two bodies at rest
    ok = ok and bilinear(kn, u, sigma) * bilinear(u, u, 0) == F(4, 5) * bilinear(u, u, sigma) * bilinear(kn, u, 0)
    # it is the stored scalar admixture with beta = -6 sigma: static factor 1 - beta/3
    beta = -6 * sigma
    ok = ok and 1 - beta * F(1, 3) == bilinear(u, u, sigma) * 2 and beta == F(-3, 4)
    GA.check("a scalar second variable phi coupled through (c/2) phi (E - S_kk): the cross terms cancel in the "
             "bracket of two energy densities for the scalar and the Maxwell field (for which the coupling "
             "generates nothing), and the exchange gains sigma tr T tr T': at sigma = 1/8 two bodies at rest "
             "couple with 5/8 against 1/2 and a null source as before, the stored admixture at beta = -3/4", ok)
    return ok
