"""No exact ladder for (R) on a mode space of absolutely continuous spectrum: exact checks.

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
       on the half line (frequencies >= 0) packets are never colder than their state and never above 1/2;
(i)    a finite instance of the odd-element step: in Cl(2,2) no odd element twists every generator.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
ISTATE = "hawking.i-state-continuum"
QF = "hawking.imported-quasi-free-states-car-algebra"
VAC = "synthesis.null-vacuum-on-a-horizon-generator"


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
                   occupation(q * q, tuned) == F(92896, 333125) and fd(q * q, 1) == F(1, 5))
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
    premise(QF)
    premise(VAC)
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


def check_half_line_packets_are_never_colder_than_their_state():
    premise(ISTATE)
    premise(QF)
    q = F(1, 2)
    # frequencies >= 0 only: every occupation is below 1/2, and at a positive mean it exceeds the
    # Fermi-Dirac value at the mean (pairs w0 - d, w0 + d with w0 - d >= 0)
    count = 0
    for w0 in (1, 2, 3, 4):
        vals = [(fd(q, w0 + d) + fd(q, w0 - d)) / 2 for d in range(0, w0 + 1)]
        GA.check("pair occupations increase with the half-width", all(a < b for a, b in zip(vals, vals[1:])))
        GA.check("and stay below 1/2", all(v < F(1, 2) for v in vals))
        count += len(vals)
    GA.check("fourteen pairs", count == 14)
    GA.check("pinned: w0 = 2, d = 2 gives 19/68 against 1/5",
             (fd(q, 4) + fd(q, 0)) / 2 == F(19, 68) and fd(q, 2) == F(1, 5))
    # so the period met at the mean is shorter than the state's: odds (1 - n)/n below q^-w0
    n = F(19, 68)
    GA.check("odds 49/19 below 4", (1 - n) / n == F(49, 19) and F(q) ** (-2) == 4)
    # the family with mean 1 tending to occupation 1/2: mass 1/L at L, the rest at 0
    occ = []
    for L in (2, 4, 8, 16):
        far = [(0, 1 - F(1, L)), (L, F(1, L))]
        GA.check("mean frequency 1", mean(far) == 1)
        occ.append(occupation(q, far))
    GA.check("occupations increase towards 1/2",
             all(a < b < F(1, 2) for a, b in zip(occ, occ[1:])) and occ[0] == F(7, 20)
             and occ[3] == F(983057, 2097184))
    # the target 2/3 of the whole-line clause is out of reach here, and so is a colder reading: no
    # three-point measure on 0, 1, 3 with mean 1 has occupation 1/5 in the state at period beta / 2
    # (q = 1/4 for beta, q_hot = 1/2), where the whole-line instance used the frequency -17
    pts = (-17, 1, 3)  # R2 perturbation: a negative frequency admitted on the half line
    rows = [[F(1), F(1), F(1)], [F(p) for p in pts], [fd(F(1, 2), p) for p in pts]]
    wts = solve3(rows, [F(1), F(1), fd(F(1, 4), 1)])
    GA.check("the solving weights are not all positive", wts == [F(-12, 5), F(23, 5), F(-6, 5)])
    return True


def check_odd_element_twisting_every_generator_is_zero():
    premise(ISTATE)
    # finite instance of the step of clause (i): in Cl(2,2), an odd x with x e = -e x for every generator e
    # is zero. Conjugation by a generator multiplies each blade by a sign, so it is enough to see that every
    # odd blade commutes with some generator, while the pseudoscalar (even) anticommutes with all four.
    S4 = GA.sig(2, 2)
    gens = [gen(i) for i in range(4)]

    def prod(idx):
        out = GA.sc(1)
        for i in idx:
            out = mul(out, gens[i], S4)
        return out

    odd, bad = 0, 0
    for mask in range(1, 16):
        idx = [i for i in range(4) if mask >> i & 1]
        if len(idx) % 2 == 1:
            odd += 1
            blade = prod(idx)
            if all(GA.anticommutes(blade, g, S4) for g in gens):
                bad += 1
            GA.check("an odd blade commutes with some generator",
                     any(GA.commutes(blade, g, S4) for g in gens))
    GA.check("eight odd blades, none twisting every generator", odd == 8 and bad == 0)
    ps = prod([0, 1, 2, 3])
    GA.check("the pseudoscalar anticommutes with all four generators, and is even",
             all(GA.anticommutes(ps, g, S4) for g in gens))
    return True
