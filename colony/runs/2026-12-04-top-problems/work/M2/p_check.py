"""(P), univalence of the stationary and late-time states of the boundary modes: exact instances.

The derivation runs: clauses (H0), (H2) of the edge premise make the state of the generators' modes
invariant under the Killing flow, acting as the boost; the boost carries a local odd element off
itself, so an invariant state, a time mean and a late-time limit are even (the univalence theorem for
the generator modes); clauses (W1), (W3) of the window reading carry the state to the atom's ladders by
restriction. The checks follow that chain on finite exact models.

Continuum side. Fermion modes in Cl(n,n) (GA.py): a_j = (e_j + f_j)/2, a_j^* = (e_j - f_j)/2, with
e_j^2 = 1, f_j^2 = -1; the grading is the grade involution. A state is x -> 2^n <rho x>_0. Four
spectral points; a window mode is a unit combination of the spectral points of one window.

(1) an even state restricted to window ladders gives zero to every odd product of ladder operators,
    of one mode or of two; a chain-invariant state that is not even does not (the finite control);
(2) separated translates of an odd element anticommute, so their mean X over N of them has X^2 = 1/N,
    and every state gives the mean a square of at most 1/N, with equality for the control state;
(3) atom side: on the ladder v = (e_0 + e_1)/2 of Cl(1,3) the grading is conjugation by the volume
    element I_4 = J sigma, and the state the reading carries has no odd expectation.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sc, sub
from tp_premise import premise

THEOREM_ID = "synthesis.univalence-of-killing-stationary-states-of-the-generator-modes"
EDGE_PREMISE_ID = "synthesis.premise-boundary-state-regular-at-the-edge"
READING_ID = "synthesis.premise-window-reading-of-the-atom-ladders"

N_MODES = 4
SQ = GA.sig(N_MODES, N_MODES)
A = [scal(F(1, 2), add(gen(j), gen(N_MODES + j))) for j in range(N_MODES)]
AD = [scal(F(1, 2), sub(gen(j), gen(N_MODES + j))) for j in range(N_MODES)]


def prod(*xs):
    out = sc(1)
    for x in xs:
        out = mul(out, x, SQ)
    return out


def scalar_part(x):
    return x.get((), F(0))


def state(rho):
    """x -> tr(rho x), tr the trace with tr(1) = 2^n; rho is normalised so that the value on 1 is 1."""
    return lambda x: 2 ** N_MODES * scalar_part(mul(rho, x, SQ))


def fermi_density(occupations):
    rho = sc(1)
    for j, n in enumerate(occupations):
        number = prod(AD[j], A[j])
        rho = mul(rho, add(scal(n, number), scal(1 - n, sub(sc(1), number))), SQ)
    return rho


def window_ladders():
    """Two window ladders: unit combinations of the spectral points of two disjoint windows."""
    b = scal(F(1, 5), add(scal(3, A[0]), scal(4, A[1])))
    bd = scal(F(1, 5), add(scal(3, AD[0]), scal(4, AD[1])))
    c = scal(F(1, 13), add(scal(5, A[2]), scal(12, A[3])))
    cd = scal(F(1, 13), add(scal(5, AD[2]), scal(12, AD[3])))
    return b, bd, c, cd


def check_even_state_restricted_to_window_ladders_has_no_odd_expectation():
    premise(THEOREM_ID)
    premise(EDGE_PREMISE_ID)
    premise(READING_ID)
    b, bd, c, cd = window_ladders()
    # the ladders satisfy the anticommutation relations and are odd
    ok = GA.is_zero(prod(b, b)) and GA.eq(add(prod(b, bd), prod(bd, b)), sc(1))
    ok = ok and GA.is_zero(add(prod(b, cd), prod(cd, b))) and GA.eq(GA.grade_inv(b), scal(-1, b))
    # an even state of the spectral points: the Fermi product state with occupations 1/3, 1/4, 1/6, 1/8
    rho = fermi_density([F(1, 3), F(1, 4), F(1, 6), F(1, 8)])
    omega = state(rho)
    ok = ok and omega(sc(1)) == 1 and GA.eq(GA.grade_inv(rho), rho)
    # every product of an odd number of ladder operators, of one window or of both, has expectation zero
    odd = [b, bd, c, cd, prod(bd, b, c), prod(b, cd, c), prod(bd, cd, c), prod(b, bd, cd), prod(bd, b, b)]
    ok = ok and all(omega(x) == 0 for x in odd)
    # the even data survive the restriction: occupations of the two window modes, and their product
    ok = ok and omega(prod(bd, b)) == F(7, 25) and omega(prod(cd, c)) == F(133, 1014)
    ok = ok and omega(prod(bd, b, cd, c)) == F(7, 25) * F(133, 1014)
    # control: on four Majorana elements e_j = a_j + a_j^* the density 1 + (1/2) sum e_j is a state
    # (its square is twice itself), invariant under every permutation of the modes, and not even;
    # its restriction to the first window ladder has omega(b) + omega(b^*) = (3 + 4)/10
    S = add(*[gen(j) for j in range(N_MODES)])
    rho_odd = scal(F(1, 16), add(sc(1), scal(F(1, 2), S)))
    ok = ok and GA.eq(prod(scal(16, rho_odd), scal(16, rho_odd)), scal(32, rho_odd))
    ok = ok and not GA.eq(GA.grade_inv(rho_odd), rho_odd)
    omega_odd = state(rho_odd)
    ok = ok and omega_odd(sc(1)) == 1 and [omega_odd(gen(j)) for j in range(N_MODES)] == [F(1, 2)] * 4
    ok = ok and omega_odd(add(b, bd)) == F(7, 10) and omega_odd(add(c, cd)) == F(17, 26)
    return GA.check("an even state of four spectral points gives zero to nine odd products of two window "
                    "ladders and keeps the occupations 7/25, 133/1014; the permutation-invariant state "
                    "1 + (1/2) sum e_j is not even and gives the ladders 7/10 and 17/26", ok)


def check_mean_of_separated_translates_of_an_odd_element_is_small_in_every_state():
    premise(THEOREM_ID)
    # separated translates of the Majorana element of a mode: e_0, ..., e_3, mutually anticommuting
    mus = [gen(j) for j in range(N_MODES)]
    ok = all(GA.is_zero(add(prod(mus[i], mus[j]), prod(mus[j], mus[i])))
             for i in range(N_MODES) for j in range(i))
    X = scal(F(1, 4), add(*mus))
    # X is self-adjoint with X^2 = 1/N, so omega(X)^2 <= omega(X^2) = 1/4 in every state
    ok = ok and GA.eq(prod(X, X), sc(F(1, 4)))
    S = add(*mus)
    samples = {
        "even": fermi_density([F(1, 3), F(1, 4), F(1, 6), F(1, 8)]),
        "extremal": scal(F(1, 16), add(sc(1), scal(F(1, 2), S))),
        "one mode": scal(F(1, 16), add(sc(1), scal(F(3, 5), mus[0]))),
    }
    means = {name: state(rho)(X) for name, rho in samples.items()}
    ok = ok and means == {"even": F(0), "extremal": F(1, 2), "one mode": F(3, 20)}
    ok = ok and all(m * m <= F(1, 4) for m in means.values()) and means["extremal"] ** 2 == F(1, 4)
    # a translate that is not separated (the same mode) does not anticommute with the element
    ok = ok and not GA.is_zero(add(prod(mus[0], mus[0]), prod(mus[0], mus[0])))
    return GA.check("the mean X of four separated translates of a Majorana element has X^2 = 1/4; the "
                    "sample states give it 0, 1/2 (equality) and 3/20", ok)


def check_grading_of_the_atom_ladder_is_conjugation_by_the_volume_element():
    premise(READING_ID)
    s13 = GA.sig(1, 3)
    m = lambda *xs: _prod13(s13, *xs)
    v = scal(F(1, 2), add(gen(0), gen(1)))
    vs = scal(F(1, 2), sub(gen(0), gen(1)))
    J = m(gen(2), gen(3))
    sigma = m(gen(0), gen(1))
    I4 = m(J, sigma)
    ok = GA.is_zero(m(v, v)) and GA.eq(add(m(v, vs), m(vs, v)), sc(1))
    ok = ok and GA.eq(I4, m(gen(0), gen(1), gen(2), gen(3))) and GA.eq(m(I4, I4), sc(-1))
    # conjugation by I_4 (its inverse is -I_4) is the grading on the ladder; J commutes with the ladder
    conj = lambda x: m(I4, x, scal(-1, I4))
    ok = ok and GA.eq(conj(v), scal(-1, v)) and GA.eq(conj(vs), scal(-1, vs))
    ok = ok and GA.eq(conj(m(vs, v)), m(vs, v)) and GA.commutes(J, v, s13)
    # the state carried by the reading, occupation 7/25: values in span{1, J} as (real part, J part)
    n = F(7, 25)
    rho = add(scal(n, m(vs, v)), scal(1 - n, m(v, vs)))
    value = lambda x: (2 * scalar_part(m(rho, x)), -2 * scalar_part(m(J, rho, x)))
    ok = ok and value(sc(1)) == (1, 0) and value(m(vs, v)) == (n, 0)
    ok = ok and value(v) == (0, 0) and value(vs) == (0, 0) and GA.eq(conj(rho), rho)
    # control: a density with an odd part, rho + (3/10) e_0, is not fixed by the grading and has omega(v) != 0
    rho_bad = add(rho, scal(F(3, 10), gen(0)))
    ok = ok and not GA.eq(conj(rho_bad), rho_bad)
    ok = ok and 2 * scalar_part(m(rho_bad, v)) == F(3, 10)
    return GA.check("on the atom's ladder the grading is conjugation by I_4 = J sigma; the even state at "
                    "occupation 7/25 has omega(v) = omega(v^*) = 0, and a density with odd part 3/10 e_0 "
                    "has omega(v) = 3/10", ok)


def _prod13(squares, *xs):
    out = sc(1)
    for x in xs:
        out = mul(out, x, squares)
    return out
