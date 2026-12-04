"""(R), regularity at the fixed locus: the displayed relation on exact instances.

The derivation runs: the edge-regularity premise makes the state of the generators' modes the null
vacuum, whose exterior restriction is the Fermi state at rapidity period 2 pi (the result on the
eternal hole); a window mode of that state has an occupation n and an effective weight inside its
window (the window theorem); the window reading carries the ladder, the unit and the weight to the
radial atom. The checks follow that chain on finite exact models.

Continuum side. Fermion modes in Cl(n,n) (GA.py): a_j = (e_j + f_j)/2, a_j^* = (e_j - f_j)/2. A
spectral point of Killing weight x is recorded by q = e^{p x}, p = 2 pi / kappa the period, chosen
rational; the Fermi state at the period r p has occupations 1/(1 + q^r), and r = 1 is the state the
premises give. A window mode is a unit combination of the spectral points of one window.

Atom side. In Cl(1,3), e_0^2 = 1, e_k^2 = -1: v = (e_0 + e_1)/2, v^* = (e_0 - e_1)/2, the unit
J = e_2 e_3 commutes with the ladder, K = v^* v - 1/2. A state with occupation n is
omega(x) = T(rho x), rho = n v^* v + (1 - n) v v^*, T(x) = 2<x>_0 - 2 J <J x>_0, with values in
span{1, J}, kept as pairs (real part, J part). The flow alpha_t = Ad(e^{J t w K}) is Ad of the rotor
c + s J (v^* v - v v^*), (c, s) a rational point of the circle (the half angle); it multiplies v by
(c^2 - s^2) - 2 c s J and v^* by the conjugate phase. The step t -> t + J p
is Ad(e^{-p w K}), which multiplies v by Q = e^{p w} and v^* by 1/Q: with g = Q v v^* + v^* v it is
b -> g b g^{-1}, and no square root is needed. The displayed relation of (R) is then, for a, b in
{v, v^*},  omega(a alpha_t(g b g^{-1})) = omega(alpha_t(b) a).
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sc, sub
from tp_premise import premise

EDGE_PREMISE_ID = "synthesis.premise-boundary-state-regular-at-the-edge"
READING_ID = "synthesis.premise-window-reading-of-the-atom-ladders"
ETERNAL_ID = "synthesis.r-on-the-eternal-hole-from-boost-stationarity-and-a-local-condition-at-the-edge"
WINDOW_ID = "synthesis.ladder-wording-of-r-on-window-modes-of-the-continuum-i-state"
ALL_STATES_ID = "synthesis.stationary-states-regular-at-the-edge-are-the-null-vacuum-among-all-states"

# rational points (cos, sin) of the unit circle: the half angles t w / 2 of the flow at sample times
PHASES = ((F(1), F(0)), (F(3, 5), F(4, 5)), (F(5, 13), F(-12, 13)), (F(-7, 25), F(24, 25)))


def scalar_part(x):
    return x.get((), F(0))


def prod(squares, *xs):
    out = sc(1)
    for x in xs:
        out = mul(out, x, squares)
    return out


# ---------------------------------------------------------------- continuum side

def modes(n):
    squares = GA.sig(n, n)
    a = [scal(F(1, 2), add(gen(j), gen(n + j))) for j in range(n)]
    ad = [scal(F(1, 2), sub(gen(j), gen(n + j))) for j in range(n)]
    return squares, a, ad


def fermi_density(squares, a, ad, qs, r):
    """The product density of the Fermi state at the period r p on spectral points q_j = e^{p x_j}."""
    rho = sc(1)
    for lo, ra, q in zip(a, ad, qs):
        n = 1 / (1 + F(q) ** r)
        rho = mul(rho, add(sc(1 - n), scal(2 * n - 1, mul(ra, lo, squares))), squares)
    return rho


def expect(squares, rho, x):
    return scalar_part(mul(rho, x, squares)) / scalar_part(rho)


WINDOW_POINTS = ((F(2), F(3)), (F(5), F(7)))                  # q = e^{p x} at the spectral points
WINDOW_COEFFS = ((F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)))    # the two window modes


def window_occupations(r):
    """Occupations of the two window modes, and their correlation, in the Fermi state at period r p."""
    S, a, ad = modes(4)
    qs = [q for pts in WINDOW_POINTS for q in pts]
    rho = fermi_density(S, a, ad, qs, r)
    lows, rais = [], []
    for w, (c0, c1) in enumerate(WINDOW_COEFFS):
        lows.append(add(scal(c0, a[2 * w]), scal(c1, a[2 * w + 1])))
        rais.append(add(scal(c0, ad[2 * w]), scal(c1, ad[2 * w + 1])))
    ok = True
    for lo, ra in zip(lows, rais):
        ok = ok and GA.is_zero(mul(lo, lo, S)) and GA.eq(add(mul(lo, ra, S), mul(ra, lo, S)), sc(1))
        ok = ok and expect(S, rho, lo) == 0
    ok = ok and GA.anticommutes(lows[0], lows[1], S) and GA.anticommutes(lows[0], rais[1], S)
    occ = [expect(S, rho, mul(ra, lo, S)) for lo, ra in zip(lows, rais)]
    cross = expect(S, rho, mul(rais[0], lows[1], S))
    joint = expect(S, rho, prod(S, rais[0], lows[0], rais[1], lows[1]))
    return ok, occ, cross, joint


# ---------------------------------------------------------------- atom side

S13 = GA.sig(1, 3)
E0, E1, E2, E3 = [gen(i) for i in range(4)]
V = scal(F(1, 2), add(E0, E1))
VS = scal(F(1, 2), sub(E0, E1))
J = mul(E2, E3, S13)
NUM = mul(VS, V, S13)       # v^* v
EMP = mul(V, VS, S13)       # v v^*


def atom_state(n):
    rho = add(scal(n, NUM), scal(1 - n, EMP))

    def omega(x):
        y = mul(rho, x, S13)
        return (2 * scalar_part(y), -2 * scalar_part(mul(J, y, S13)))
    return omega


def flow(x, c, s, unit=J):
    """alpha_t = Ad(e^{unit t w K}), K = (v^* v - v v^*)/2, as Ad of the rotor c + s unit (v^* v - v v^*)
    with half-angle point (c, s)."""
    rot = add(scal(c, sc(1)), scal(s, mul(unit, add(NUM, scal(-1, EMP)), S13)))
    inv = add(scal(c, sc(1)), scal(-s, mul(unit, add(NUM, scal(-1, EMP)), S13)))
    return prod(S13, rot, x, inv)


def step(x, Q):
    """t -> t + J p at weight w, Q = e^{p w}: Ad(e^{-p w K}) = Ad(Q v v^* + v^* v)."""
    g = add(scal(Q, EMP), NUM)
    g_inv = add(scal(1 / Q, EMP), NUM)
    return prod(S13, g, x, g_inv)


def relation_holds(n, Q, unit_flow=J):
    """The displayed relation F_{a,b}(t + J p) = omega(alpha_t(b) a) at all sample times, all a, b."""
    omega = atom_state(n)
    ok = True
    for c, s in PHASES:
        for a in (V, VS):
            for b in (V, VS):
                lhs = omega(mul(a, flow(step(b, Q), c, s, unit_flow), S13))
                rhs = omega(mul(flow(b, c, s, unit_flow), a, S13))
                ok = ok and lhs == rhs
    return ok


def atom_is_the_ladder_of_the_reading():
    ok = GA.is_zero(mul(V, V, S13)) and GA.is_zero(mul(VS, VS, S13))
    ok = ok and GA.eq(add(EMP, NUM), sc(1))
    ok = ok and GA.eq(mul(J, J, S13), sc(-1)) and GA.commutes(J, V, S13) and GA.commutes(J, VS, S13)
    # the flow multiplies v by a phase in span{1, J}: for the rotor with half-angle point
    # (c, s) = (3/5, 4/5), Ad doubles the angle, (c^2 - s^2, 2 c s) = (-7/25, 24/25)
    c, s = F(3, 5), F(4, 5)
    moved = flow(V, c, s)
    ok = ok and GA.eq(moved, mul(add(sc(c * c - s * s), scal(-2 * c * s, J)), V, S13))
    ok = ok and GA.eq(step(V, F(5)), scal(F(5), V)) and GA.eq(step(VS, F(5)), scal(F(1, 5), VS))
    return ok


def check_displayed_relation_on_atom_ladders_from_the_edge_premise_and_the_window_reading():
    premise(EDGE_PREMISE_ID)
    premise(ALL_STATES_ID)
    premise(READING_ID)
    premise(ETERNAL_ID)
    premise(WINDOW_ID)
    # continuum side: the state the edge premise gives (r = 1), restricted to two window ladders
    ok, occ, cross, joint = window_occupations(1)
    ok = ok and occ == [F(7, 25), F(133, 1014)]
    # disjoint windows: the ladders are uncorrelated and the joint state is the product
    ok = ok and cross == 0 and joint == occ[0] * occ[1]
    # effective weights, read off the occupations: Q_k = e^{p w_k} = (1 - n_k)/n_k, inside the windows
    Q = [(1 - n) / n for n in occ]
    ok = ok and Q == [F(18, 7), F(881, 133)]
    for (lo, hi), q in zip(WINDOW_POINTS, Q):
        ok = ok and lo < q < hi
    # atom side: the reading carries ladder, unit and weight; the displayed relation holds exactly
    ok = ok and atom_is_the_ladder_of_the_reading()
    for n, q in zip(occ, Q):
        omega = atom_state(n)
        ok = ok and omega(NUM) == (n, 0) and omega(EMP) == (1 - n, 0) and omega(V) == (0, 0)
        ok = ok and relation_holds(n, q)
    return GA.check("window ladders of the Fermi state at rapidity period 2 pi: n = 7/25, 133/1014, weights "
                    "18/7 in (2,3) and 881/133 in (5,7); the displayed relation of (R) holds on the atom", ok)


def check_displayed_relation_fails_off_the_period_the_weight_and_the_orientation():
    premise(READING_ID)
    premise(WINDOW_ID)
    ok, occ, _, _ = window_occupations(1)
    n = occ[0]
    Q = (1 - n) / n
    ok = ok and n == F(7, 25) and Q == F(18, 7) and relation_holds(n, Q)
    # the one equation behind the relation, a = v^*, b = v at t = 0: omega(v^* (Q' v)) against
    # omega(v v^*) = 1 - n = 18/25, for the candidate values Q' = e^{p' w'}
    omega = atom_state(n)
    right = omega(EMP)
    left = {q: omega(mul(VS, step(V, q), S13)) for q in (Q, Q ** 2, 1 / Q, F(2), F(3), F(881, 133))}
    ok = ok and right == (F(18, 25), 0) and left[Q] == right
    ok = ok and left[Q ** 2] == (F(324, 175), 0) and left[1 / Q] == (F(49, 450), 0)
    ok = ok and left[F(2)] == (F(14, 25), 0) and left[F(3)] == (F(21, 25), 0)
    ok = ok and left[F(881, 133)] == (F(881, 475), 0)
    # another period at the same weight: twice the period is Q^2, the reversed period is 1/Q
    ok = ok and not relation_holds(n, Q ** 2) and not relation_holds(n, 1 / Q)
    # the weight is fixed by the occupation: the ends of the window, q = 2 and q = 3, fail
    ok = ok and not relation_holds(n, F(2)) and not relation_holds(n, F(3))
    # orientation clause: the ladder read the other way (occupation 1 - n) satisfies the reversed period only
    ok = ok and not relation_holds(1 - n, Q) and relation_holds(1 - n, 1 / Q)
    # reversing the unit in flow and continuation together changes nothing (the step contains no unit)
    ok = ok and relation_holds(n, Q, unit_flow=scal(-1, J))
    # the weight depends on the mode: the second window's weight fails on the first ladder
    ok = ok and not relation_holds(n, F(881, 133))
    return GA.check("the relation fails at twice and at minus the period, at the window's end weights and "
                    "with the ladder reversed; it is even in the unit J", ok)


def check_state_at_another_period_puts_the_weight_outside_the_window():
    premise(EDGE_PREMISE_ID)
    premise(ALL_STATES_ID)
    premise(ETERNAL_ID)
    premise(WINDOW_ID)
    # a stationary quasi-free state that is not the one the edge premise gives: the Fermi state at
    # three times the period. Its window occupations obey the displayed relation at period p only at
    # weights outside the windows, so the confinement of the weight is what the premise supplies.
    ok, occ3, cross3, _ = window_occupations(3)
    ok = ok and cross3 == 0
    ok = ok and occ3 == [F(9, 25) * F(1, 9) + F(16, 25) * F(1, 28), F(25, 169) * F(1, 126) + F(144, 169) * F(1, 344)]
    Q3 = [(1 - n) / n for n in occ3]
    for (lo, hi), q in zip(WINDOW_POINTS, Q3):
        ok = ok and not (lo <= q <= hi) and lo ** 3 < q < hi ** 3
        ok = ok and relation_holds(1 / (1 + q), q)      # one ladder alone: any period for one weight
    _, occ1, _, _ = window_occupations(1)
    ok = ok and occ3 != occ1
    return GA.check("the Fermi state at three times the period: the weights that fit the relation at the "
                    "period leave the windows (2,3) and (5,7)", ok)
