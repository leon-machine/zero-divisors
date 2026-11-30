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
        ok = ok and y_value == -first_order_kinetic(H_SAMPLE, PI_SAMPLE) and y_value == F(5119, 54)
    # the identity is sharp: another multiple of the momentum generator, no compensating tangential
    # deformation, another vector term or a change of any one coefficient of the potential leaves no solution
    ok = ok and all(cubic_solution(target_scale=w) is None for w in OTHER_TARGETS)
    ok = ok and cubic_solution(compensate=False) is None and cubic_solution(vector=WRONG_VECTOR) is None
    ok = ok and [cubic_solution(potential=raised(i)) for i in range(10)] == [None] * 10
    GA.check("with the forced quadratic terms of the stored closure result, the field part of the mismatch "
             "on pi[theta] is -(D pi)[theta(N dM - M dN)] for exactly one choice of the four cubic terms "
             "h pi pi, (-2, 1/2, 1, -1/4), the first-order terms of (det g)^(-1/2)(pi g pi g - (tr pi g)^2/2); "
             "no other multiple, and no solution without the compensating deformation or with a changed "
             "potential", ok)
    return ok


def check_unit_lapse_evolution_keeps_the_momentum_generator_without_forcing_it_to_vanish():
    premise(CLOSURE_ID)
    ok = True
    # matter: {E[1], P[xi]} = S[d_a xi_b], the rate of change of the momentum is the divergence of the stress
    for E_flow, P_flow, S_flow, z in MATTER:
        lhs = comm(E_flow(ONE), P_flow(SHIFT))(z)
        ok = ok and znonzero(lhs) == len(z) and zeq(lhs, S_flow(SHIFT_GRAD)(z))
        ok = ok and not zeq(lhs, lin((2, S_flow(SHIFT_GRAD)))(z))
    # field: the potential at unit lapse is unchanged by a first-order displacement
    # theta_ab = d_a xi_b + d_b xi_a, so the second variation along it and any second field is zero
    values = [potential_bilinear(displacement_symbol(a), unit_sym(c, d), RM, minus_r(), POTENTIAL)
              for a in SP for c in SP for d in SP if d >= c]
    ok = ok and len(values) == 18 and all(v.is_zero() for v in values)
    # and that is a property of this potential: with any one coefficient raised, some component is not zero
    broken = [sum(1 for a in SP for c in SP for d in SP if d >= c and not potential_bilinear(
        displacement_symbol(a), unit_sym(c, d), RM, minus_r(), raised(i)).is_zero()) for i in range(10)]
    ok = ok and broken == BROKEN_COUNTS and min(broken) > 0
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
