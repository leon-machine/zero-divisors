"""No exact ladder for (R) inside the continuum mode space: exact checks.

A normalisable mode f of the continuum mode space has a spectral measure mu for the one-particle Killing
generator h, and in the quasi-free state with symbol s(h) its occupation is n = int s dmu. The checks take
the Killing frequencies in a lattice delta * Z and write q = exp(-beta delta), a rational number in (0, 1),
so that the Fermi-Dirac symbol at period c beta is m_c(j delta) = q^(c j) / (1 + q^(c j)), exactly. Discrete
measures on the lattice stand for packets concentrated near the lattice points (the proof passes from one to
the other by the convexity of the set of packets); every inequality pinned here is strict.

(ii)   on the ladder of the radial atom, v = (e_0 + e_1)/2, v* = (e_0 - e_1)/2 in Cl(1,3), the flow
       Ad(exp(J theta K)), J = e_2 e_3, K = v* v - 1/2, multiplies v* by cos theta + J sin theta, and the
       condition of (R) on that ladder is the one scalar equation n = 1 / (1 + e^(p w));
(iii)  a measure that meets the ladder wording at its mean frequency at one period fails it at the doubled
       period, while measures symmetric about zero meet it at every period with weight zero; the strict
       convexity instance used in (v)(c);
(iv)   packets of the state at period 2 beta, of the state at period beta / 2 and of the ground state of
       the boost that meet the ladder wording at period beta exactly;
(v)    the dyadic shells of a kernel homogeneous of degree -1 on a quadrant carry equal integrals.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
ISTATE = "hawking.i-state-continuum"
LOCNORM = "synthesis.local-normality-at-the-edge-gives-the-null-ground-state"
VAC = "synthesis.null-vacuum-on-a-horizon-generator"
EDGE = "synthesis.stationary-generator-states-and-the-edge-scaling"


def _m(*xs):
    out = xs[0]
    for x in xs[1:]:
        out = mul(out, x, S)
    return out


def fd(q, j, c=1):
    """Fermi-Dirac symbol at period c beta, at Killing frequency j delta, with q = exp(-beta delta)."""
    x = F(q) ** (c * j)
    return x / (1 + x)


def occupation(q, measure, c=1):
    return sum(wt * fd(q, j, c) for (j, wt) in measure)


def mean(measure):
    return sum(wt * j for (j, wt) in measure)


def is_probability(measure):
    return sum(wt for (_, wt) in measure) == 1 and all(wt > 0 for (_, wt) in measure)


def solve3(rows, rhs):
    """Exact solution of a 3 x 3 linear system by Cramer's rule."""
    def det(a):
        return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
                - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
                + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    d = det(rows)
    out = []
    for k in range(3):
        a = [list(r) for r in rows]
        for i in range(3):
            a[i][k] = rhs[i]
        out.append(F(det(a)) / F(d))
    return out


def check_ladder_flow_is_a_phase_and_the_ladder_condition_is_one_scalar_equation():
    premise(ISTATE)
    e0, e1, e2, e3 = gen(0), gen(1), gen(2), gen(3)
    J = _m(e2, e3)
    v = scal(F(1, 2), add(e0, e1))
    vs = scal(F(1, 2), sub(e0, e1))
    N = _m(vs, v)
    K = sub(N, GA.sc(F(1, 2)))
    GA.check("J squares to -1", GA.eq(_m(J, J), GA.sc(-1)))
    GA.check("J commutes with the ladder", GA.commutes(J, v, S) and GA.commutes(J, vs, S))
    GA.check("v v = 0 and v v* + v* v = 1",
                   GA.is_zero(_m(v, v)) and GA.eq(add(_m(v, vs), _m(vs, v)), GA.sc(1)))
    GA.check("K K = 1/4", GA.eq(_m(K, K), GA.sc(F(1, 4))))
    # exp(J theta K) = cos(theta/2) + 2 J K sin(theta/2); rational half-angles
    for (ch, sh) in [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(-8, 17), F(15, 17))]:
        U = add(GA.sc(ch), scal(2 * sh, _m(J, K)))
        Ut = sub(GA.sc(ch), scal(2 * sh, _m(J, K)))
        ct, st = ch * ch - sh * sh, 2 * ch * sh
        phase = add(GA.sc(ct), scal(st, J))
        phase_bar = sub(GA.sc(ct), scal(st, J))
        GA.check("U U^-1 = 1", GA.eq(_m(U, Ut), GA.sc(1)))
        GA.check("the flow multiplies v* by the phase", GA.eq(_m(U, vs, Ut), _m(phase, vs)))
        GA.check("and v by the conjugate phase", GA.eq(_m(U, v, Ut), _m(phase_bar, v)))
        GA.check("the ladder is not fixed", not GA.eq(_m(U, vs, Ut), vs))
    # the condition of (R) on the ladder, with x = e^(-p w) rational: F(t + J p) carries (1 - n) x, the
    # other ordering carries n, so the condition is (1 - n) x = n, solved by n = x / (1 + x) alone
    for x in (F(1, 2), F(1, 8), F(3, 7), F(5, 2)):
        sols = [n for n in [F(k, 630) for k in range(0, 631)] if (1 - n) * x == n]
        GA.check("one occupation meets the condition", sols == [x / (1 + x)])
    return True


def check_exact_ladder_wording_is_tuned_to_the_period():
    premise(ISTATE)
    q = F(1, 2)
    # strict convexity on positive frequencies: equal masses at 1 and 3 against the value at the mean 2
    pair = [(1, F(1, 2)), (3, F(1, 2))]
    GA.check("2/9 against 1/5", occupation(q, pair) == F(2, 9) and fd(q, 2) == F(1, 5) and mean(pair) == 2)
    # the three points -2, 1, 5 admit only the point mass at the mean
    pts = (-2, 1, 5)
    rows = [[F(1), F(1), F(1)], [F(p) for p in pts], [fd(q, p) for p in pts]]
    GA.check("only the point mass solves on -2, 1, 5", solve3(rows, [F(1), F(1), fd(q, 1)]) == [0, 1, 0])
    # a measure on -5, -1, 3 with mean 1 whose occupation is m(1) = 1/3 at q = 1/2
    pts = (-5, -1, 3)
    rows = [[F(1), F(1), F(1)], [F(p) for p in pts], [fd(q, p) for p in pts]]
    wts = solve3(rows, [F(1), F(1), fd(q, 1)])
    tuned = list(zip(pts, wts))
    GA.check("weights 11/50, 3/50, 18/25", wts == [F(11, 50), F(3, 50), F(18, 25)])
    GA.check("a probability measure, not a point mass, not symmetric", is_probability(tuned))
    GA.check("mean frequency 1", mean(tuned) == 1)
    GA.check("ladder wording exact at period beta", occupation(q, tuned) == fd(q, 1) == F(1, 3))
    # the same measure at the doubled period (q -> q^2) fails
    GA.check("and fails at period 2 beta: 92896/333125 against 1/5",
                   occupation(q * q, tuned) != fd(q * q, 1) and occupation(q, tuned) != fd(q, 1))
    # the obstruction behind it: the odd moments are not those of a point mass
    third = sum(wt * j ** 3 for (j, wt) in tuned)
    GA.check("third moment -203/25 is not the cube of the mean", third == F(-203, 25))
    # measures symmetric about zero: occupation 1/2 at every period, weight zero
    for qq in (F(1, 2), F(1, 3), F(4, 7), F(1, 4)):
        sym = [(-3, F(1, 5)), (3, F(1, 5)), (-1, F(3, 10)), (1, F(3, 10))]
        GA.check("symmetric measure has occupation 1/2", occupation(qq, sym) == F(1, 2))
        GA.check("and mean zero", mean(sym) == 0)
    return True



def check_packets_of_other_states_meet_the_ladder_wording_at_the_hawking_period():
    premise(ISTATE)
    premise(EDGE)
    q = F(1, 2)
    # the state at period 2 beta (symbol m_2), packet on 0, 1, 3 with mean frequency 1 and occupation m_1(1)
    pts = (0, 1, 3)
    rows = [[F(1), F(1), F(1)], [F(p) for p in pts], [fd(q, p, 2) for p in pts]]
    wts = solve3(rows, [F(1), F(1), fd(q, 1)])
    GA.check("weights 52/81, 1/27, 26/81", wts == [F(52, 81), F(1, 27), F(26, 81)])
    colder = list(zip(pts, wts))
    GA.check("probability measure", is_probability(colder))
    GA.check("mean 1 and occupation 1/3", mean(colder) == 1 and occupation(q, colder, 2) == F(1, 3))
    GA.check("the state's own value at the mean is 1/5", fd(q, 1, 2) == F(1, 5))
    # the state at period beta / 2: take q = 1/4 for beta, so that the hotter state has q_hot = 1/2; packet
    # on -17, 1, 3 with mean 1 and occupation m_beta(1) = 1/5, below the hotter state's own value 1/3
    qb, qh = F(1, 4), F(1, 2)
    pts = (-17, 1, 3)
    rows = [[F(1), F(1), F(1)], [F(p) for p in pts], [fd(qh, p) for p in pts]]
    wts = solve3(rows, [F(1), F(1), fd(qb, 1)])
    hotter = list(zip(pts, wts))
    GA.check("weights of the hotter state's packet",
                   wts == [F(87382, 873825), F(1, 174765), F(262146, 291275)])
    GA.check("probability measure (hotter state)", is_probability(hotter))
    GA.check("mean 1, occupation 1/5 in the state at half the period",
                   mean(hotter) == 1 and occupation(qh, hotter) == F(1, 5) == fd(qb, 1))
    GA.check("the state's own value at the mean is 1/3", fd(qh, 1) == F(1, 3))
    # the ground state of the boost: symbol 1 on negative frequencies, 0 on positive ones
    ground = [(-1, F(1, 3)), (2, F(2, 3))]
    n = sum(wt for (j, wt) in ground if j < 0)
    GA.check("ground state packet: mean 1, occupation 1/3", mean(ground) == 1 and n == fd(q, 1))
    return True


def check_homogeneous_kernels_on_a_quadrant_have_equal_dyadic_shells():
    premise(EDGE)
    premise(VAC)
    premise(LOCNORM)
    # for D homogeneous of degree -1 the integral of D^2 over the shell (0, 2s)^2 minus (0, s)^2 does not
    # depend on s; exact form: midpoint sums on scaled grids agree, since the summand scales by lambda^-2
    # and the cell area by lambda^2
    def shell_sum(s, n, kern):
        h = F(s, n)
        tot = F(0)
        for a in range(0, 2 * n):
            for b in range(0, 2 * n):
                if a < n and b < n:
                    continue
                u, v = (a + F(1, 2)) * h, (b + F(1, 2)) * h
                tot += kern(u, v) ** 2 * h * h
        return tot

    def raw_sum(s, n, kern):
        h = F(s, n)
        return shell_sum(s, n, kern) / (h * h)

    k1 = lambda u, v: 1 / (u + v)
    k2 = lambda u, v: (u - 2 * v) / (u * u + v * v)
    c1 = F(43639201, 64033200)
    c2 = shell_sum(F(1), 3, k2)
    GA.check("pinned shell sum for 1/(u+v), three cells a side", shell_sum(F(1), 3, k1) == c1)
    GA.check("second kernel has a positive shell sum, other than the first", c2 > 0 and c2 != c1)
    # the sums of squares without the cell area scale as s^-2: 9 c / s^2 with three cells a side
    scales = {F(1): 9, F(1, 2): 36, F(1, 8): 576, F(3): 1}
    for s, factor in scales.items():
        GA.check("raw sums scale as s^-2 (first kernel)", raw_sum(s, 3, k1) == factor * c1)
        GA.check("raw sums scale as s^-2 (second kernel)", raw_sum(s, 3, k2) == factor * c2)
        GA.check("shell sums equal at every scale",
                 shell_sum(s, 3, k1) == c1 and shell_sum(s, 3, k2) == c2)
    # a kernel of degree -2 does not have the property: its shell sums scale as s^-2
    k3 = lambda u, v: 1 / (u + v) ** 2
    GA.check("degree -2 fails: the shell sum at half the scale is four times larger",
             shell_sum(F(1, 2), 3, k3) == 4 * shell_sum(F(1), 3, k3) and shell_sum(F(1), 3, k3) > 0)
    return True

