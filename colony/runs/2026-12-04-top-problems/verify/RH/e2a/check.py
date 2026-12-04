"""Stationary states regular at the edge are the null vacuum among all states: exact checks.

Fermion modes are built in real Clifford algebras with GA.py: in Cl(n,n), with e_j^2 = +1 and
f_j^2 = -1, the elements a_j = (e_j + f_j)/2 and a_j^* = (e_j - f_j)/2 satisfy the canonical
anticommutation relations, and the scalar part is the normalised trace, so a density element rho
gives the functional x -> <rho x>_0 / <rho>_0. All arithmetic is in Fractions.

Lemma A  a functional with the two-point function of a Fock state (mode 1 filled, mode 2 empty) and a
         coherence is negative on a projection: among states the two-point function fixes the Fock state;
(ii)     the graded commutant of all the modes is the scalars, and that of the modes away from one mode
         is the algebra of that mode (finite form of the triviality of the algebra at the edge);
(iv)(a)  two window modes, symbols m +- m(1-m): the mixture has the thermal occupations exactly, no
         pairing and no odd values, and the truncated four-point function d_f d_g;
(iv)(b)  two modes on opposite sides of the edge: a pure state with cross correlation against the
         product state with the same marginals; the mixture's truncated four-point function is
         -lambda(1-lambda)|z|^2;
(i)      the remainder of the product of half-thermal states across the edge, 1/(u+v) up to a
         constant, is homogeneous of degree -1 and carries the weight ln(9/8) on every dyadic square.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sc, sub
from tp_premise import premise

VAC_ID = "synthesis.null-vacuum-on-a-horizon-generator"
STAT_ID = "synthesis.stationary-generator-states-and-the-edge-scaling"
LOCN_ID = "synthesis.local-normality-at-the-edge-gives-the-null-ground-state"


def scalar_part(x):
    return x.get((), F(0))


def prod(squares, *xs):
    out = sc(1)
    for x in xs:
        out = mul(out, x, squares)
    return out


def modes(n):
    """n fermion modes in Cl(n,n): generators 0..n-1 square to +1, n..2n-1 to -1."""
    squares = GA.sig(n, n)
    a = [scal(F(1, 2), add(gen(j), gen(n + j))) for j in range(n)]
    ad = [scal(F(1, 2), sub(gen(j), gen(n + j))) for j in range(n)]
    return squares, a, ad


def expect(squares, rho, x):
    return scalar_part(mul(rho, x, squares)) / scalar_part(rho)


def product_density(squares, lowers, raises, occupations):
    rho = sc(1)
    for lo, ra, n in zip(lowers, raises, occupations):
        number = mul(ra, lo, squares)
        rho = mul(rho, add(sc(1 - n), scal(2 * n - 1, number)), squares)
    return rho


def check_two_point_function_of_a_fock_state_fixes_the_state():
    premise(VAC_ID)
    S, a, ad = modes(2)
    ok = True
    for j in range(2):
        for k in range(2):
            anti = add(mul(a[j], ad[k], S), mul(ad[k], a[j], S))
            ok = ok and GA.eq(anti, sc(1 if j == k else 0))
            ok = ok and GA.is_zero(add(mul(a[j], a[k], S), mul(a[k], a[j], S)))
    n1 = mul(ad[0], a[0], S)
    n2 = mul(ad[1], a[1], S)
    one = sc(1)
    p10 = mul(n1, sub(one, n2), S)          # mode 1 filled, mode 2 empty: the Fock state
    p01 = mul(sub(one, n1), n2, S)
    tau = mul(ad[1], a[0], S)               # moves the particle from mode 1 to mode 2
    taus = mul(ad[0], a[1], S)
    # the Fock state: symbol the projection diag(1, 0)
    ok = ok and expect(S, p10, n1) == 1 and expect(S, p10, n2) == 0
    ok = ok and expect(S, p10, tau) == 0 and expect(S, p10, taus) == 0
    # the lowering elements a_2 and a_1^* kill it on the right, as in Lemma A
    ok = ok and GA.is_zero(mul(p10, ad[1], S)) and GA.is_zero(mul(p10, a[0], S))
    # a functional with the same diagonal two-point values and a coherence c between the two sectors
    for c in (F(1, 3), F(-2, 5), F(7, 4)):
        rho = add(p10, scal(c, add(tau, taus)))
        ok = ok and scalar_part(rho) == scalar_part(p10)
        ok = ok and expect(S, rho, n1) == 1 and expect(S, rho, n2) == 0
        # it is not a state: negative on the projection onto (|10> - t|01>)/sqrt(1 + t^2), t = 1/c
        t = 1 / c
        proj = scal(1 / (1 + t * t), add(p10, scal(-t, add(tau, taus)), scal(t * t, p01)))
        ok = ok and GA.eq(mul(proj, proj, S), proj)
        ok = ok and expect(S, rho, proj) == (1 - 2 * t * c) / (1 + t * t)
        ok = ok and expect(S, rho, proj) < 0
    # weight on the other sectors is excluded by the two-point values themselves
    p11 = mul(n1, n2, S)
    p00 = mul(sub(one, n1), sub(one, n2), S)
    for w in (F(1, 4), F(1, 2)):
        ok = ok and expect(S, add(scal(1 - w, p10), scal(w, p11)), n2) == w
        ok = ok and expect(S, add(scal(1 - w, p10), scal(w, p00)), n1) == 1 - w
        ok = ok and expect(S, add(scal(1 - w, p10), scal(w, p01)), n2) == w
    ok = ok and expect(S, rho, proj) == F(-1 * 49, 49 + 16)
    return GA.check("a functional with a Fock state's two-point function and a coherence is negative on a projection", ok)


def graded_commutant_dimension(n, vectors):
    """Number of blades of Cl(n,n) that commute (even blades) or anticommute (odd blades) with the vectors."""
    squares = GA.sig(n, n)
    count = 0
    for blade in GA.all_blades(2 * n):
        x = {blade: F(1)}
        even = len(blade) % 2 == 0
        good = True
        for v in vectors:
            if even:
                good = good and GA.commutes(x, v, squares)
            else:
                good = good and GA.anticommutes(x, v, squares)
        if good:
            count += 1
    return count


def check_graded_commutant_of_all_modes_is_the_scalars():
    premise(VAC_ID)
    ok = True
    # two modes: generators 0, 1 (square +1) and 2, 3 (square -1); mode j is spanned by gen(j), gen(2 + j)
    ok = ok and graded_commutant_dimension(2, [gen(0), gen(1), gen(2), gen(3)]) == 1
    ok = ok and graded_commutant_dimension(2, [gen(1), gen(3)]) == 4
    ok = ok and graded_commutant_dimension(2, []) == 16
    # three modes: away from mode 0 the graded commutant is the algebra of mode 0, of dimension 4
    ok = ok and graded_commutant_dimension(3, [gen(j) for j in range(6)]) == 1
    ok = ok and graded_commutant_dimension(3, [gen(1), gen(2), gen(4), gen(5)]) == 4
    ok = ok and graded_commutant_dimension(3, [gen(2), gen(5)]) == 16
    # the grading element is even and anticommutes with every vector: it is excluded as an even element,
    # and it is what an odd element anticommuting with all modes would have to be a multiple of
    S = GA.sig(2, 2)
    gamma = prod(S, gen(0), gen(2), gen(1), gen(3))
    ok = ok and all(GA.anticommutes(gamma, gen(j), S) for j in range(4))
    ok = ok and GA.eq(mul(gamma, gamma, S), sc(1)) and GA.eq(GA.grade_inv(gamma), gamma)
    return GA.check("the graded commutant of all modes is the scalars; away from one mode it is that mode's algebra", ok)


def check_thermal_two_point_function_does_not_give_quasi_freeness_on_the_half():
    premise(VAC_ID)
    S, a, ad = modes(2)
    n1 = mul(ad[0], a[0], S)
    n2 = mul(ad[1], a[1], S)
    ok = True
    for qf, qg in ((F(2), F(5)), (F(1, 3), F(7, 2)), (F(1), F(9))):
        nf, ng = 1 / (1 + qf), 1 / (1 + qg)          # thermal occupations at weights q = e^{beta x}
        df, dg = nf * (1 - nf), ng * (1 - ng)        # the perturbation m(1 - m)
        ok = ok and 0 <= nf - df and nf + df <= 1 and nf - df == nf * nf
        plus = product_density(S, a, ad, [nf + df, ng + dg])
        minus = product_density(S, a, ad, [nf - df, ng - dg])
        mix = add(scal(F(1, 3), plus), scal(F(2, 3), minus))
        thermal = product_density(S, a, ad, [nf, ng])
        # exactly the thermal two-point function, no pairing, no odd values
        ok = ok and expect(S, mix, n1) == nf and expect(S, mix, n2) == ng
        ok = ok and expect(S, mix, mul(ad[0], a[1], S)) == 0 and expect(S, mix, mul(a[0], a[1], S)) == 0
        ok = ok and expect(S, mix, a[0]) == 0 and expect(S, mix, ad[1]) == 0
        # the gluing relation of each marginal holds at the thermal weight
        ok = ok and expect(S, mix, n1) * qf == expect(S, mix, mul(a[0], ad[0], S))
        # not quasi-free: the truncated four-point function is d_f d_g
        four = expect(S, mix, mul(n1, n2, S))
        ok = ok and four - nf * ng == df * dg and df * dg > 0
        ok = ok and expect(S, thermal, mul(n1, n2, S)) == nf * ng
        ok = ok and not GA.eq(mix, thermal)
    nf, ng = F(1, 3), F(1, 6)
    ok = ok and nf * (1 - nf) * ng * (1 - ng) == F(2, 9) * F(5, 36) == F(5, 162)
    return GA.check("on the half: a stationary even mixture with the thermal two-point function is not quasi-free", ok)


def check_mixture_across_the_edge_is_stationary_and_not_quasi_free():
    premise(STAT_ID)
    S, a, ad = modes(2)
    n1 = mul(ad[0], a[0], S)
    n2 = mul(ad[1], a[1], S)
    ok = True
    # mode f (index 0) on one side of the edge, mode g (index 1) on the other; a pure state with the
    # cross correlation z: the Fock state of the rotated mode b = c a_f + s a_g, c^2 + s^2 = 1
    for (c, s) in ((F(3, 5), F(4, 5)), (F(5, 13), F(12, 13))):
        b = add(scal(c, a[0]), scal(s, a[1]))
        bd = add(scal(c, ad[0]), scal(s, ad[1]))
        b2 = add(scal(-s, a[0]), scal(c, a[1]))
        b2d = add(scal(-s, ad[0]), scal(c, ad[1]))
        pure = product_density(S, [b, b2], [bd, b2d], [1, 0])
        x, y = expect(S, pure, n1), expect(S, pure, n2)
        z = expect(S, pure, mul(ad[0], a[1], S))
        ok = ok and x == c * c and y == s * s and z == c * s
        ok = ok and expect(S, pure, mul(n1, n2, S)) == x * y - z * z == 0
        product = product_density(S, a, ad, [x, y])       # same marginals, no cross correlation
        ok = ok and expect(S, product, mul(ad[0], a[1], S)) == 0
        ok = ok and expect(S, product, mul(n1, n2, S)) == x * y
        for lam in (F(1, 2), F(1, 3)):
            mix = add(scal(lam, pure), scal(1 - lam, product))
            xm, ym = expect(S, mix, n1), expect(S, mix, n2)
            zm = expect(S, mix, mul(ad[0], a[1], S))
            ok = ok and xm == x and ym == y and zm == lam * z
            truncated = expect(S, mix, mul(n1, n2, S)) - (xm * ym - zm * zm)
            ok = ok and truncated == -lam * (1 - lam) * z * z and truncated < 0
            ok = ok and expect(S, mix, a[0]) == 0 and expect(S, mix, mul(a[0], a[1], S)) == 0
    ok = ok and -F(1, 2) * F(1, 2) * F(12, 25) ** 2 == F(-36, 625)
    return GA.check("across the edge: the mixture of the correlated state and the product is not quasi-free", ok)


def log_argument_of_square(lo, hi):
    """int_lo^hi int_lo^hi du dv/(u + v)^2 = ln of the returned rational."""
    return F((lo + hi) * (lo + hi), (lo + lo) * (hi + hi))


def check_homogeneous_remainder_has_the_same_weight_on_every_dyadic_square():
    premise(STAT_ID)
    premise(LOCN_ID)
    ok = True
    # the cross-edge kernel 1/(u - v), u > 0 > v, scaled with weight p per leg: lambda^{2p} W(lambda u, lambda v).
    # Pinned values at (lambda, u, v): weight 1/2 returns W(u, v); weight 1 returns lambda W(u, v).
    table = [
        (F(2), F(1), F(-2), F(1, 3), F(2, 3)),
        (F(1, 3), F(3, 2), F(-1, 4), F(4, 7), F(4, 21)),
        (F(7, 5), F(5), F(-9), F(1, 14), F(1, 10)),
    ]
    for lam, u, v, half, full in table:
        ok = ok and lam * (1 / (lam * u - lam * v)) == half == 1 / (u - v)
        ok = ok and lam ** 2 * (1 / (lam * u - lam * v)) == full != half
    # the integral of 1/(u + v)^2 over [lo, hi]^2 is the logarithm of a rational; pinned values
    squares = [
        (F(1), F(2), F(9, 8)), (F(1, 2), F(1), F(9, 8)), (F(5, 3), F(10, 3), F(9, 8)),
        (F(1, 1024), F(1, 512), F(9, 8)), (F(1), F(3), F(4, 3)), (F(2), F(3), F(25, 24)),
        (F(1), F(4), F(25, 16)),
    ]
    for lo, hi, value in squares:
        ok = ok and log_argument_of_square(lo, hi) == value
    # twelve dyadic squares inside (0, 1]^2 carry (9/8)^12 in the argument: the weight grows without bound
    total = F(1)
    for k in range(12):
        total = total * log_argument_of_square(F(1, 2 ** (k + 1)), F(1, 2 ** k))
    ok = ok and total == F(9, 8) ** 12 == F(282429536481, 68719476736)
    return GA.check("a homogeneous remainder of degree -1 has weight ln(9/8) on every dyadic square", ok)
