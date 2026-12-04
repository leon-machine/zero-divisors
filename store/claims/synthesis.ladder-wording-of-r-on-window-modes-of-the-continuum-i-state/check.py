"""The ladder wording of (R) on window modes of the continuum I-state: exact checks.

Fermion modes are built in real Clifford algebras with GA.py: in Cl(n,n), with e_j^2 = +1 and
f_j^2 = -1, the elements a_j = (e_j + f_j)/2 and a_j^* = (e_j - f_j)/2 satisfy the canonical
anticommutation relations, and the scalar part is the normalised trace, so a density element rho
gives the state x -> <rho x>_0 / <rho>_0. A quasi-free state with diagonal symbol (occupations n_j)
is the product of the single-mode elements (1 - n_j) + (2 n_j - 1) a_j^* a_j.

The spectral measure of a window mode is modelled exactly by finitely many spectral points: a unit
vector f = sum_j c_j xi_j over eigenmodes of weights x_j has mu_f = sum_j c_j^2 delta_{x_j}, and with
q_j = e^{beta x_j} rational the Fermi value 1/(1 + q_j) is rational. All arithmetic is in Fractions.

(i)   one ladder in Cl(1,3): v = (e_0 + e_1)/2 in the radial plane, J = e_2 e_3 commutes with it; the
      Gibbs state of weight q obeys the gluing relation n q = 1 - n, and no other occupation does;
(ii)  two windows with two spectral points each, in Cl(4,4): the restriction of the Fermi state to
      the ladders of two window modes is the Gibbs product state at the same period, with effective
      weights strictly inside the windows; two modes that straddle the windows are correlated;
(iv)  the direction of the effective weight: towards 1/2 for one-signed and for symmetric measures,
      with the closed formula of the symmetric case, and no fixed direction otherwise;
(iv') the constant of the variance bound: t^2 (1 - t^2)^2 <= 4/27 as a polynomial identity;
(v)   the same ladder at another period: the weight leaves the window;
(vi)  an invariant state at another period fails the confinement of the weight on a window mode.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sc, sub
from tp_premise import premise

ISTATE_ID = "hawking.i-state-continuum"
QF_ID = "hawking.imported-quasi-free-states-car-algebra"
UNIQ_ID = "hawking.imported-ideal-fermi-gas-uniqueness"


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


def fermi(q):
    return 1 / (1 + F(q))


def product_density(squares, lowers, raises, occupations):
    rho = sc(1)
    for lo, ra, n in zip(lowers, raises, occupations):
        number = mul(ra, lo, squares)
        rho = mul(rho, add(sc(1 - n), scal(2 * n - 1, number)), squares)
    return rho


def expect(squares, rho, x):
    return scalar_part(mul(rho, x, squares)) / scalar_part(rho)


def monomials(squares, lowers, raises):
    """A basis of the algebra of the given ladders: products of 1, v, v^*, v^* v per mode."""
    out = [sc(1)]
    for lo, ra in zip(lowers, raises):
        factors = [sc(1), lo, ra, mul(ra, lo, squares)]
        out = [mul(x, y, squares) for x in out for y in factors]
    return out


def check_one_ladder_gluing_relation_is_the_fermi_value():
    premise(ISTATE_ID)
    S = GA.sig(1, 3)
    e0, e1, e2, e3 = [gen(i) for i in range(4)]
    v = scal(F(1, 2), add(e0, e1))
    vs = scal(F(1, 2), sub(e0, e1))
    J = mul(e2, e3, S)
    ok = GA.is_zero(mul(v, v, S)) and GA.is_zero(mul(vs, vs, S))
    ok = ok and GA.eq(add(mul(v, vs, S), mul(vs, v, S)), sc(1))
    ok = ok and GA.eq(mul(J, J, S), sc(-1)) and GA.commutes(J, v, S) and GA.commutes(J, vs, S)
    number = mul(vs, v, S)
    for q in (F(9, 4), F(1, 3), F(7), F(1)):
        n = fermi(q)
        rho = add(sc(1 - n), scal(2 * n - 1, number))
        occ = expect(S, rho, number)
        emp = expect(S, rho, mul(v, vs, S))
        # the gluing relation of the ladder at the weight q = e^{p w}: n q = 1 - n
        ok = ok and occ == n and emp == 1 - n and occ * q == emp
        ok = ok and expect(S, rho, v) == 0 and expect(S, rho, vs) == 0
        # the imaginary-time flow multiplies v by q and v^* by 1/q: rho v rho^{-1} = q v
        rho_inv = add(sc(1 / (1 - n)), scal(1 / n - 1 / (1 - n), number))
        ok = ok and GA.eq(mul(rho, rho_inv, S), sc(1))
        ok = ok and GA.eq(prod(S, rho, v, rho_inv), scal(q, v))
        ok = ok and GA.eq(prod(S, rho, vs, rho_inv), scal(1 / q, vs))
        # no other occupation obeys the relation at this weight
        for other in (F(1, 5), F(2, 3), F(1, 7)):
            if other != n:
                ok = ok and other * q != 1 - other
    ok = ok and fermi(F(9, 4)) == F(4, 13) and fermi(F(1)) == F(1, 2)
    return GA.check("one ladder: the gluing relation at weight q holds exactly at n = 1/(1+q)", ok)


def check_window_ladders_restrict_to_the_gibbs_product_at_the_same_period():
    premise(ISTATE_ID)
    premise(QF_ID)
    premise(UNIQ_ID)
    S, a, ad = modes(4)
    # window 1 holds the spectral points q = 2, 3; window 2 holds q = 5, 7
    qs = [F(2), F(3), F(5), F(7)]
    occ = [fermi(q) for q in qs]
    rho = product_density(S, a, ad, occ)
    c1, s1 = F(3, 5), F(4, 5)
    c2, s2 = F(5, 13), F(12, 13)
    b1 = add(scal(c1, a[0]), scal(s1, a[1]))
    b1s = add(scal(c1, ad[0]), scal(s1, ad[1]))
    b2 = add(scal(c2, a[2]), scal(s2, a[3]))
    b2s = add(scal(c2, ad[2]), scal(s2, ad[3]))
    ok = GA.is_zero(mul(b1, b1, S)) and GA.eq(add(mul(b1, b1s, S), mul(b1s, b1, S)), sc(1))
    ok = ok and GA.eq(add(mul(b2, b2s, S), mul(b2s, b2, S)), sc(1))
    ok = ok and GA.anticommutes(b1, b2, S) and GA.anticommutes(b1, b2s, S)
    n1 = expect(S, rho, mul(b1s, b1, S))
    n2 = expect(S, rho, mul(b2s, b2, S))
    ok = ok and n1 == c1 * c1 * occ[0] + s1 * s1 * occ[1] == F(7, 25)
    ok = ok and n2 == c2 * c2 * occ[2] + s2 * s2 * occ[3]
    ok = ok and n2 == F(25, 169) * F(1, 6) + F(144, 169) * F(1, 8) == F(133, 1014)
    # the effective weights lie strictly inside the windows
    q1 = (1 - n1) / n1
    q2 = (1 - n2) / n2
    ok = ok and q1 == F(18, 7) and 2 < q1 < 3
    ok = ok and q2 == F(881, 133) and 5 < q2 < 7
    # the restricted state is the Gibbs product state of the two ladders with these weights
    gibbs = product_density(S, [b1, b2], [b1s, b2s], [fermi(q1), fermi(q2)])
    basis = monomials(S, [b1, b2], [b1s, b2s])
    ok = ok and len(basis) == 16
    for x in basis:
        ok = ok and expect(S, rho, x) == expect(S, gibbs, x)
    ok = ok and expect(S, rho, mul(b1s, b2, S)) == 0
    ok = ok and expect(S, rho, prod(S, b1s, b1, b2s, b2)) == n1 * n2 == F(7, 25) * F(133, 1014)
    # modes that straddle the two windows are correlated: the window hypothesis is used
    g1 = add(scal(c1, a[0]), scal(s1, a[2]))
    g2s = sub(scal(s1, ad[0]), scal(c1, ad[2]))
    ok = ok and GA.anticommutes(g1, g2s, S)
    ok = ok and expect(S, rho, mul(g2s, g1, S)) == c1 * s1 * (occ[0] - occ[2]) == F(2, 25)
    return GA.check("two windows: the restriction to window ladders is the Gibbs product, weights 18/7 and 881/133 inside (2,3) and (5,7)", ok)


def effective(points):
    """points: list of (probability, q). Returns the occupation and the effective weight q_eff."""
    n = sum(p * fermi(q) for p, q in points)
    return n, (1 - n) / n


def check_direction_of_the_effective_weight():
    premise(ISTATE_ID)
    half = F(1, 2)
    # one-signed support, weights 2 ln 2 and 4 ln 2 with mean 3 ln 2 (q = 8): closer to 1/2
    n, qe = effective([(half, 4), (half, 16)])
    ok = n == F(11, 85) and qe == F(74, 11) and 1 < qe < 8 and n > fermi(8)
    n, qe = effective([(half, F(1, 4)), (half, F(1, 16))])
    ok = ok and n == F(74, 85) and qe == F(11, 74) and F(1, 8) < qe < 1
    # symmetric about weight zero: exactly one half
    n, qe = effective([(half, F(1, 4)), (half, 4)])
    ok = ok and n == half and qe == 1
    # symmetric about the mean q, spread y: n - 1/(1+q) = q (q-1) (y-1)^2 / (2 (1+q)(1+q y)(y+q))
    for q in (F(2), F(1, 3), F(5, 2), F(1), F(9)):
        for y in (F(2), F(3, 2), F(7), F(1, 4)):
            n, qe = effective([(half, q * y), (half, q / y)])
            shift = q * (q - 1) * (y - 1) ** 2 / (2 * (1 + q) * (1 + q * y) * (y + q))
            ok = ok and n - fermi(q) == shift
            # the occupation stays on the side of 1/2 of the mean: 1/2 - n = y (q^2 - 1) / (2 (1+q y)(y+q))
            ok = ok and F(1, 2) - n == y * (q * q - 1) / (2 * (1 + q * y) * (y + q))
            if q > 1:
                ok = ok and shift > 0 and 1 < qe < q
            if q < 1:
                ok = ok and shift < 0 and q < qe < 1
            if q == 1:
                ok = ok and shift == 0 and qe == 1
    # support of both signs, not symmetric: mean weight ln 2 (q = 2) in both cases, opposite directions
    n, qe = effective([(F(1, 4), 128), (F(3, 4), half)])
    ok = ok and n == F(259, 516) and qe == F(257, 259) and qe < 2
    n, qe = effective([(F(1, 4), F(1, 32)), (F(3, 4), 8)])
    ok = ok and n == F(43, 132) and qe == F(89, 43) and qe > 2
    return GA.check("effective weight: towards 1/2 for one-signed and symmetric measures (closed formula), either way otherwise", ok)


def check_constant_of_the_variance_bound():
    premise(ISTATE_ID)
    # m'' is (beta^2/4) t (1 - t^2) with t = tanh(beta x / 2); with s = t^2:
    # 4/27 - s (1 - s)^2 = (s - 1/3)^2 (4/3 - s), so |t| (1 - t^2) <= 2/(3 sqrt 3), equality at s = 1/3
    s = [F(0), F(1)]
    one_minus_s = [F(1), F(-1)]
    lhs = GA.padd([F(4, 27)], GA.pneg(GA.pmul(s, GA.pmul(one_minus_s, one_minus_s))))
    s_third = [F(-1, 3), F(1)]
    rhs = GA.pmul(GA.pmul(s_third, s_third), [F(4, 3), F(-1)])
    ok = GA.ptrim(lhs) == GA.ptrim(rhs)
    ok = ok and GA.peval(lhs, F(1, 3)) == 0 and GA.peval(GA.pderiv(lhs), F(1, 3)) == 0
    for val in (F(0), F(1, 5), F(1, 2), F(9, 10), F(1)):
        ok = ok and GA.peval(lhs, val) > 0
    # (2/(3 sqrt 3))^2 = 4/27, and half of sup|m''| = beta^2/(6 sqrt 3) is beta^2/(12 sqrt 3): 12^2 * 3 = 432
    ok = ok and F(2, 3) ** 2 / 3 == F(4, 27) and (F(1, 4) * F(2, 3)) ** 2 / 3 == F(1, 108)
    ok = ok and (F(1, 2) * F(1, 4) * F(2, 3)) ** 2 / 3 == F(1, 432)
    return GA.check("variance bound: t^2 (1 - t^2)^2 <= 4/27 with equality at t^2 = 1/3, so the constant is 1/(12 sqrt 3)", ok)


def check_another_period_moves_the_weight_out_of_the_window():
    premise(ISTATE_ID)
    premise(UNIQ_ID)
    # the window mode of the second check: occupation 7/25, window q in [2, 3] at the period beta.
    # At the period s beta the gluing relation needs the weight w/s, that is q_eff = q^s for a spectral
    # point q of the window: the window in the variable of the new period is [2^s, 3^s].
    q1 = F(18, 7)
    ok = 2 < q1 < 3
    ok = ok and not (2 ** 2 <= q1 <= 3 ** 2)          # twice the period: excluded
    ok = ok and not (2 ** 3 <= q1 <= 3 ** 3)          # three times: excluded
    # half the period: the window is [sqrt 2, sqrt 3], compared through squares
    ok = ok and not (2 <= q1 ** 2 <= 3) and q1 ** 2 == F(324, 49)
    # a period 6/5 times beta is still admitted by this wide window: 2^6 <= q1^5 <= 3^6
    ok = ok and 2 ** 6 <= q1 ** 5 <= 3 ** 6
    # a narrower window around the same weight excludes it: window [5/2, 8/3], (5/2)^6 > q1^5
    ok = ok and F(5, 2) < q1 < F(8, 3) and F(5, 2) ** 6 > q1 ** 5
    return GA.check("another period: the weight leaves the window unless the period ratio is within the window's relative width", ok)


def check_invariant_state_at_another_period_fails_on_a_window():
    premise(ISTATE_ID)
    premise(QF_ID)
    # the invariant quasi-free state with the Fermi symbol at the period 2 beta: occupations 1/(1 + q^2)
    S, a, ad = modes(2)
    qs = [F(2), F(3)]
    occ = [fermi(q * q) for q in qs]
    rho = product_density(S, a, ad, occ)
    c1, s1 = F(3, 5), F(4, 5)
    b = add(scal(c1, a[0]), scal(s1, a[1]))
    bs = add(scal(c1, ad[0]), scal(s1, ad[1]))
    n = expect(S, rho, mul(bs, b, S))
    ok = occ == [F(1, 5), F(1, 10)] and n == F(17, 125)
    weight = (1 - n) / n
    # at the period beta the gluing relation needs e^{beta w} = 108/17, outside the window [2, 3]
    ok = ok and weight == F(108, 17) and not (2 <= weight <= 3)
    # at its own period 2 beta the weight is inside: e^{2 beta w} = 108/17 lies in [2^2, 3^2]
    ok = ok and 2 ** 2 < weight < 3 ** 2
    # the block bound of the converse: |m_p(a) - m_p(b)| on the window, here 1/5 - 1/10 against 1/3 - 1/4
    ok = ok and occ[0] - occ[1] == F(1, 10) and fermi(2) - fermi(3) == F(1, 12)
    ok = ok and not (fermi(3) <= n <= fermi(2))
    return GA.check("converse: the invariant state at twice the period has the window mode's weight 108/17 outside [2,3]", ok)
