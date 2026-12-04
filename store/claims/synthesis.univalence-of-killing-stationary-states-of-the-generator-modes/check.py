"""Univalence of Killing-stationary states of the generator modes: exact checks.

Real Clifford algebras built with GA.py. A window of N modes is Cl(2N, 0): mode k has the Majorana
generators e_{2k}, e_{2k+1} (square +1, self-adjoint), the adjoint is the reverse, the grading is the grade
involution, and the normalised trace is the scalar part. A state is x -> <rho x>_0 with rho self-adjoint,
positive, <rho>_0 = 1. The discrete boost at a step that separates the supports acts on a lattice of modes
as the shift e_j -> e_{j + 2s}.

(i)    the boost of the wedge: the rotor (5 + 4B)/3 dilates the null generators by 9 and 1/9 (two-sided
       action) and the one-sided action on the ideal of 1 + B by 3: boost weight one half; step functions
       on [9^n, 9^{n+1}) scaled with weight one half are orthogonal with equal norms, and for the wider
       support [1, 81) the translates overlap at one step and separate at two;
(ii)   odd elements on disjoint mode sets anticommute, so the mean X of N separated translates of an odd A
       has {X*, X} = N^{-2} sum {A_n*, A_n}; translates that are not separated do not anticommute; the
       count of pairs of times closer than the separation time;
(iii)  the bound is attained: on N = 4 and N = 9 modes rho = 1 + N^{-1/2} sum_n e_{2n} satisfies
       rho^2 = 2 rho, is shift invariant, not even, and gives every Majorana e_{2n} the value N^{-1/2};
       beyond the bound the functional takes a negative value on a projection;
(iv)   the rotation by 2 pi: R(2 pi) = -1 in the spin group, the identity on vectors (two-sided action), the
       sign -1 on values acted on from one side; on a window of modes Ad(-1) is the identity and the grading
       is conjugation by the volume element;
(v)    localised elements on disjoint mode sets: [X, Y] = 2 X_o Y_o, <(X_o Y_o)~ X_o Y_o>_0 =
       <X_o~ X_o>_0 <Y_o~ Y_o>_0, so they commute only if one of them is even; the unique even extension.
"""
from fractions import Fraction as F
from itertools import product

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

STATIONARY_ID = "synthesis.univalence-from-even-stationary-dynamics"
SPLIT_ID = "synthesis.univalence-even-extension-split"


def one(c=1):
    return GA.sc(c)


def blade(*idx):
    return {tuple(idx): F(1)}


def scalar_part(x):
    return x.get((), F(0))


def acomm(x, y, sq):
    return add(mul(x, y, sq), mul(y, x, sq))


def comm(x, y, sq):
    return sub(mul(x, y, sq), mul(y, x, sq))


def shift(x, modes, total=None):
    """The Bogoliubov automorphism e_j -> e_{j + 2 modes} (cyclic if total, the number of modes, is given)."""
    out = {}
    for b, c in x.items():
        nb = tuple((j + 2 * modes) % (2 * total) if total else j + 2 * modes for j in b)
        s, nb = GA.blade_mul(nb, (), GA.sig(2 * (total or 64), 0))
        out[nb] = out.get(nb, F(0)) + s * c
    return {b: c for b, c in out.items() if c != 0}


def odd_part(x):
    return scal(F(1, 2), sub(x, GA.grade_inv(x)))


def even_part(x):
    return scal(F(1, 2), add(x, GA.grade_inv(x)))


# --------------------------------------------------------------------------------------------------
# (i) the boost: weight one for the generators, one half for one-sided values; supports separate
# --------------------------------------------------------------------------------------------------

def step_inner(f, g):
    """<f, g> for step functions {(lo, hi): value} with exact endpoints."""
    tot = F(0)
    for (a, b), x in f.items():
        for (c, d), y in g.items():
            lo, hi = max(a, c), min(b, d)
            if hi > lo:
                tot += (hi - lo) * x * y
    return tot


def dilate(f, n):
    """(U^n f)(u) = 3^{-n} f(9^{-n} u): the boost at rapidity n ln 9 on a field of boost weight one half."""
    lam, root = F(9) ** n, F(3) ** n
    return {(a * lam, b * lam): x * (1 / root) for (a, b), x in f.items()}


def check_boost_has_weight_one_half_on_values_and_separates_supports():
    premise(STATIONARY_ID)
    sq = GA.sig(1, 3)
    g0, g1 = gen(0), gen(1)
    B = mul(g0, g1, sq)
    R = scal(F(1, 3), add(one(5), scal(4, B)))
    Rrev = GA.reverse(R)
    ok = GA.eq(mul(B, B, sq), one()) and GA.eq(mul(R, Rrev, sq), one())
    npl, nmi = add(g0, g1), sub(g1, g0)
    two_sided = lambda x: mul(mul(R, x, sq), Rrev, sq)
    ok = ok and GA.eq(two_sided(npl), scal(F(1, 9), npl)) and GA.eq(two_sided(nmi), scal(9, nmi))
    # one-sided action on the ideals of 1 -+ B: the factor is 3 = 9^(1/2) and 1/3: boost weight one half
    ok = ok and GA.eq(mul(R, add(one(), B), sq), scal(3, add(one(), B)))
    ok = ok and GA.eq(mul(R, sub(one(), B), sq), scal(F(1, 3), sub(one(), B)))
    # step functions: f on [1, 9); U^n f are orthogonal with the same norm (the scaling is unitary)
    f = {(F(1), F(9)): F(1)}
    gram = [[step_inner(dilate(f, m), dilate(f, n)) for n in range(-2, 3)] for m in range(-2, 3)]
    ok = ok and gram == [[F(8) if m == n else F(0) for n in range(5)] for m in range(5)]
    # a wider support [1, 81) (ratio b/a = 81, two steps): overlap at one step, separation at two
    g = {(F(1), F(81)): F(1)}
    row = [step_inner(g, dilate(g, n)) for n in range(0, 4)]
    ok = ok and row == [F(80), F(24), F(0), F(0)]
    # a profile that is not constant, to see the weight: <g, U g> with g = 1 on [1, 9), 2 on [9, 81)
    h = {(F(1), F(9)): F(1), (F(9), F(81)): F(2)}
    ok = ok and [step_inner(h, dilate(h, n)) for n in range(0, 3)] == [F(296), F(48), F(0)]
    ok = ok and step_inner(dilate(h, 1), dilate(h, 1)) == F(296)
    GA.check("(i) the rotor (5 + 4B)/3 dilates the null generators by 1/9 and 9 and acts from one side on "
             "1 + B by 3 (boost weight one half); weight-one-half scalings of step functions are unitary, "
             "supports with b/a = 9 separate at one step and with b/a = 81 at two", ok)
    return ok


# --------------------------------------------------------------------------------------------------
# (ii) the mean of separated translates of an odd element
# --------------------------------------------------------------------------------------------------

def sample_odd_two_modes():
    """An odd element on modes 0 and 1 (generators 0..3) that is neither self-adjoint nor of scalar square."""
    return add(blade(0), scal(2, blade(1)), scal(3, blade(0, 1, 2)), scal(F(-1, 2), blade(3)),
               scal(5, blade(1, 2, 3)))


def check_mean_of_separated_translates_of_an_odd_element():
    premise(STATIONARY_ID)
    n_modes, n_tr = 6, 3
    sq = GA.sig(2 * n_modes, 0)
    A = sample_odd_two_modes()
    ok = GA.eq(GA.grade_inv(A), GA.neg(A)) and not GA.eq(GA.reverse(A), A)
    tr = [shift(A, 2 * n) for n in range(n_tr)]
    star = [GA.reverse(x) for x in tr]
    # separated translates: A_m* and A_n anticommute, and so do A_m and A_n, for m != n
    for m in range(n_tr):
        for n in range(n_tr):
            if m != n:
                ok = ok and GA.is_zero(acomm(star[m], tr[n], sq)) and GA.is_zero(acomm(tr[m], tr[n], sq))
    X = scal(F(1, n_tr), add(*tr))
    Xs = GA.reverse(X)
    lhs = acomm(Xs, X, sq)
    rhs = scal(F(1, n_tr * n_tr), add(*[acomm(star[n], tr[n], sq) for n in range(n_tr)]))
    ok = ok and GA.eq(lhs, rhs) and not GA.is_zero(lhs)
    # the diagonal terms are the translates of {A*, A}, whose scalar part is twice the sum of squares
    d0 = acomm(star[0], tr[0], sq)
    ok = ok and scalar_part(d0) == 2 * (1 + 4 + 9 + F(1, 4) + 25)
    ok = ok and all(GA.eq(acomm(star[n], tr[n], sq), shift(d0, 2 * n)) for n in range(n_tr))
    ok = ok and scalar_part(lhs) == F(157, 6)
    # translates by one mode share mode 1 with A and do not anticommute with it
    near = shift(A, 1)
    ok = ok and not GA.is_zero(acomm(GA.reverse(A), near, sq)) and not GA.is_zero(acomm(A, near, sq))
    # a Majorana: X^2 = 1/N exactly
    for N in (4, 9):
        S = add(*[blade(2 * n) for n in range(N)])
        ok = ok and GA.eq(mul(S, S, GA.sig(2 * N, 0)), one(N))
    # pairs of times in a run of T steps closer than r steps: (2r - 1) T - r (r - 1)
    for T, r, want in ((10, 3, 44), (7, 1, 7), (12, 5, 88)):
        cnt = sum(1 for s in range(T) for t in range(T) if abs(s - t) < r)
        ok = ok and cnt == want == (2 * r - 1) * T - r * (r - 1)
    GA.check("(ii) for an odd A on two modes the translates by two modes anticommute with A and with A*, "
             "the mean X of three of them has {X*, X} = (1/9) sum {A_n*, A_n} with scalar part 157/6, "
             "translates by one mode do not anticommute, (sum of N Majoranas)^2 = N, and the pair counts",
             ok)
    return ok


# --------------------------------------------------------------------------------------------------
# (iii) the bound is attained on a finite chain: shift-invariant states that are not even
# --------------------------------------------------------------------------------------------------

def check_bound_is_attained_by_a_shift_invariant_state_that_is_not_even():
    premise(STATIONARY_ID)
    premise(SPLIT_ID)
    ok = True
    for N, root in ((4, 2), (9, 3)):
        sq = GA.sig(2 * N, 0)
        S = add(*[blade(2 * n) for n in range(N)])
        rho = add(one(), scal(F(1, root), S))
        # rho^2 = 2 rho: rho/2 is a self-adjoint idempotent, so rho is positive; <rho>_0 = 1
        ok = ok and GA.eq(mul(rho, rho, sq), scal(2, rho)) and GA.eq(GA.reverse(rho), rho)
        ok = ok and scalar_part(rho) == 1
        # invariant under the cyclic shift by one mode, and not even
        ok = ok and GA.eq(shift(rho, 1, N), rho) and not GA.eq(GA.grade_inv(rho), rho)
        vals = [scalar_part(mul(rho, blade(2 * n), sq)) for n in range(N)]
        ok = ok and vals == [F(1, root)] * N and vals[0] * vals[0] * N == 1
        # the mean over the N translates of the Majorana e_0 has the value N^{-1/2}: equality in the bound
        ok = ok and sum(vals) * F(1, N) == F(1, root)
        # its even part is the tracial state: no even element tells the two apart
        ok = ok and GA.eq(even_part(rho), one())
    # beyond the bound, N = 4: the functional of 1 + c S, c = 3/5, is negative on the projection (2 - S)/4
    sq = GA.sig(8, 0)
    S = add(*[blade(2 * n) for n in range(4)])
    proj = scal(F(1, 4), sub(one(2), S))
    ok = ok and GA.eq(mul(proj, proj, sq), proj) and GA.eq(GA.reverse(proj), proj)
    bad = add(one(), scal(F(3, 5), S))
    ok = ok and scalar_part(mul(bad, proj, sq)) == F(-1, 10)
    ok = ok and scalar_part(mul(add(one(), scal(F(1, 2), S)), proj, sq)) == 0
    # one mode with the phase flow of weight w != 0: the flow turns e_0 into e_1 (no invariant odd element),
    # the rotor (3 - 4 e_0 e_1)/5 being one instance; an invariant density has no odd part
    sq1 = GA.sig(2, 0)
    Rr = scal(F(1, 5), sub(one(3), scal(4, blade(0, 1))))
    turned = mul(mul(Rr, blade(0), sq1), GA.reverse(Rr), sq1)
    ok = ok and GA.eq(turned, add(scal(F(-7, 25), blade(0)), scal(F(24, 25), blade(1))))
    GA.check("(iii) on 4 and on 9 modes 1 + N^(-1/2) sum e_{2n} is a shift-invariant state (rho^2 = 2 rho) "
             "that is not even and gives each Majorana N^(-1/2), with tracial even part; at c = 3/5 on 4 "
             "modes the functional is -1/10 on a projection", ok)
    return ok


# --------------------------------------------------------------------------------------------------
# (iv) the rotation by 2 pi
# --------------------------------------------------------------------------------------------------

def check_rotation_by_two_pi_is_minus_one_from_one_side_and_the_identity_from_two():
    premise(STATIONARY_ID)
    sq = GA.sig(1, 3)
    D = blade(2, 3)
    ok = GA.eq(mul(D, D, sq), one(-1))
    # R(theta) = cos(theta/2) - D sin(theta/2): at theta = pi it is -D, and R(2 pi) = R(pi)^2 = -1
    Rpi = GA.neg(D)
    R2pi = mul(Rpi, Rpi, sq)
    ok = ok and GA.eq(R2pi, one(-1))
    # a rational rotor of the same plane: half angle with cosine 3/5 turns vectors by the angle of cosine -7/25
    R = scal(F(1, 5), sub(one(3), scal(4, D)))
    ok = ok and GA.eq(mul(R, GA.reverse(R), sq), one())
    v = mul(mul(R, gen(2), sq), GA.reverse(R), sq)
    ok = ok and GA.eq(v, add(scal(F(-7, 25), gen(2)), scal(F(-24, 25), gen(3))))
    ok = ok and F(-7, 25) == 2 * F(3, 5) * F(3, 5) - 1
    # two-sided action of R(2 pi) on every blade is the identity; the one-sided action is the sign
    for b in GA.all_blades(4):
        x = {b: F(1)}
        ok = ok and GA.eq(mul(mul(R2pi, x, sq), GA.reverse(R2pi), sq), x)
        ok = ok and GA.eq(mul(R2pi, x, sq), GA.neg(x))
    # the atom: J sigma = I_4 with sigma = e_0 e_1, J = e_2 e_3; I_4^2 = -1; conjugation by I_4 negates the
    # null vectors of the plane of sigma, on which sigma acts by the weights -1 and +1 from the left
    sig_, J = blade(0, 1), blade(2, 3)
    I4 = blade(0, 1, 2, 3)
    ok = ok and GA.eq(mul(J, sig_, sq), I4) and GA.eq(mul(sig_, J, sq), I4) and GA.eq(mul(I4, I4, sq), one(-1))
    for v, w in ((add(gen(0), gen(1)), -1), (sub(gen(0), gen(1)), 1)):
        ok = ok and GA.eq(mul(mul(I4, v, sq), GA.neg(I4), sq), GA.neg(v))
        ok = ok and GA.eq(mul(sig_, v, sq), scal(w, v)) and GA.eq(mul(v, sig_, sq), scal(-w, v))
        ok = ok and GA.is_zero(mul(v, v, sq)) and GA.commutes(J, v, sq)
    # on a window of 3 modes, Cl(6, 0): Ad(-1) is not the grading; conjugation by the volume element is
    sq6 = GA.sig(6, 0)
    vol = blade(0, 1, 2, 3, 4, 5)
    vinv = scal(scalar_part(mul(vol, vol, sq6)), vol)
    ok = ok and scalar_part(mul(vol, vol, sq6)) == -1
    for j in range(6):
        ok = ok and GA.eq(mul(mul(vol, gen(j), sq6), vinv, sq6), GA.neg(gen(j)))
    GA.check("(iv) R(pi) = -D, R(2 pi) = -1: the identity on all sixteen blades from two sides, the sign "
             "from one side; the rotor (3 - 4D)/5 turns gamma_2 to -(7 gamma_2 + 24 gamma_3)/25; on three "
             "modes the grading is conjugation by the volume element, of square -1", ok)
    return ok


# --------------------------------------------------------------------------------------------------
# (v) local elements that commute, and the even extension
# --------------------------------------------------------------------------------------------------

def check_commuting_elements_on_disjoint_modes_have_an_even_member():
    premise(SPLIT_ID)
    sq = GA.sig(8, 0)
    xs = [
        add(one(2), blade(0, 1), sample_odd_two_modes()),
        # an odd nilpotent: e_0 (1 + e_0 e_1 e_2 e_3) = e_0 + e_1 e_2 e_3, with (e_0 e_1 e_2 e_3)^2 = 1
        add(blade(0, 3), mul(blade(0), add(one(), blade(0, 1, 2, 3)), sq)),
        add(one(), scal(F(1, 3), blade(2))),
    ]
    ok = GA.eq(mul(blade(0, 1, 2, 3), blade(0, 1, 2, 3), sq), one())
    zd = mul(blade(0), add(one(), blade(0, 1, 2, 3)), sq)
    # it is odd, not zero, and its square is zero (a nilpotent, the hardest case for the product)
    ok = ok and GA.eq(zd, add(blade(0), blade(1, 2, 3))) and GA.is_zero(mul(zd, zd, sq))
    norms = []
    for X in xs:
        for Xp in xs:
            Y = shift(Xp, 2)
            Xo, Yo = odd_part(X), odd_part(Y)
            # the commutator is twice the product of the odd parts
            prod_o = mul(Xo, Yo, sq)
            ok = ok and GA.eq(comm(X, Y, sq), scal(2, prod_o))
            # the trace of (Xo Yo)* (Xo Yo) factorises, so the product vanishes only if a factor does
            lhs = scalar_part(mul(GA.reverse(prod_o), prod_o, sq))
            nx = scalar_part(mul(GA.reverse(Xo), Xo, sq))
            ny = scalar_part(mul(GA.reverse(Yo), Yo, sq))
            ok = ok and lhs == nx * ny and nx > 0 and ny > 0 and not GA.is_zero(prod_o)
            norms.append(lhs)
    ok = ok and norms[0] == F(157, 4) * F(157, 4) and norms[4] == 4 and norms[8] == F(1, 81)
    # with an even member the two commute
    Xe = even_part(xs[0])
    ok = ok and GA.is_zero(comm(Xe, shift(xs[0], 2), sq)) and not GA.is_zero(Xe)
    # the even extension: omega o E is even, equals omega on even elements, and is the only such state
    rho = add(one(), scal(F(1, 2), add(*[blade(2 * n) for n in range(4)])))
    rho_e = even_part(rho)
    ok = ok and GA.eq(GA.grade_inv(rho_e), rho_e)
    for b in GA.all_blades(4):
        x = {b: F(1)}
        if len(b) % 2 == 0:
            ok = ok and scalar_part(mul(rho, x, sq)) == scalar_part(mul(rho_e, x, sq))
        else:
            ok = ok and scalar_part(mul(rho_e, x, sq)) == 0
    GA.check("(v) on disjoint mode sets [X, Y] = 2 X_o Y_o and <(X_o Y_o)~ X_o Y_o>_0 = <X_o~ X_o>_0 "
             "<Y_o~ Y_o>_0 (values (157/4)^2, 4, 1/81 on the diagonal of nine pairs, an odd zero divisor "
             "among them), so two such elements commute only if one is even; the even part of a state is "
             "its even extension", ok)
    return ok


if __name__ == "__main__":
    fns = [check_boost_has_weight_one_half_on_values_and_separates_supports,
           check_mean_of_separated_translates_of_an_odd_element,
           check_bound_is_attained_by_a_shift_invariant_state_that_is_not_even,
           check_rotation_by_two_pi_is_minus_one_from_one_side_and_the_identity_from_two,
           check_commuting_elements_on_disjoint_modes_have_an_even_member]
    print(all([f() for f in fns]))
