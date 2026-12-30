"""The outcome selector on two spacelike records: exact checks.

Cl_Q(2,2): generators e_1, f_1, e_2, f_2 (squares +1, -1, +1, -1), parities p_k = f_k e_k, adjoint = linear
extension of the blade inverse. Stored settings A_1 = e_1, A_2 = p_1, B_1 = e_2 p_1, B_2 = p_2 and the stored
pure states rho_u = (1 + u I) rho_0 (1 + u I)^dagger / (1 + u^2), I = B_1 B_2. The state of the statement is
rho_u at u = -1/2, where the CHSH element has the value 14/5.

A reading is a pair (x, y) of numbers of [0, 1): the numbers sum 2^-k s_k of two disjoint sequences of rungs.
The uniform weight on strings is the uniform weight on the unit square, and on n rungs each the equal weight
on the 4^n pairs (k / 2^n, l / 2^n). Every set used below is a union of rectangles with rational corners, and
its weight is computed exactly as a sum of areas.

(i)   the weights of the two records: marginals, correlators 3/5, 4/5, 4/5, -3/5, commuting projectors, the
      weight of the pair in either order of conditioning;
(ii)  the selector applied event by event, second threshold the conditional weight: on the unit square it
      gives the weights of (i) in both orders and both assignments of rungs to events; on n rungs each pair
      has its weight to within 1/(2N), N = 2^n, and the second event's first outcome has frequency
      1/2 + 1/(2N) against 1/2 for the first event's; the declared pair depends on the order on a set of
      readings of weight |E|(2 - |E|)/2 (each event its own rungs) or (1 - E)/2 (one shared sequence);
      counts on n rungs;
(iii) local rules have CHSH value +-2 at each reading; the sequential rule depends on the distant setting on
      weight 7/10, above the bound (S - 2)/2 = 2/5; the one-event rule at each event gives S = 0 or S = 2;
(iv)  in Cl_Q(1,3) every spacelike vector is reversed by a rotation of the restricted Lorentz group; two
      unit timelike vectors order one spacelike pair oppositely; with each event second in its own frame the
      thresholds have two solutions on weight E^2;
(v)   the exchange of the parties is a symmetry of the state; with one shared reading a rule covariant under
      it declares equal outcomes, against the weights; a rule on one shared reading that uses the names of
      the parties has the exact weights and is not covariant; with a reading per event a covariant rule
      exists, at every pair of settings;
(vi)  given a record of an event's own reading, the weight of its outcome depends on the distant setting.
"""
from fractions import Fraction as F
from functools import reduce
from itertools import product

import GA
from tp_premise import premise

STATE_ID = "synthesis.chsh-over-the-rationals-pure-states-on-a-circle-and-the-pell-records"
RULE_ID = "synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not"
LOCAL_ID = "synthesis.local-records-give-the-chsh-bound-without-positivity-and-reversal-on-one-party-keeps-them"
FRAME_ID = "one-relation.schr-odinger-slow-shadow"
CURIE_ID = "synthesis.indifference-is-curie-plus-single-valuedness"

ONE = GA.sc(F(1))
SQ = (1, -1, 1, -1)
E_GEN = [GA.gen(0), GA.gen(2)]
F_GEN = [GA.gen(1), GA.gen(3)]
SIGNS = (1, -1)
PAIRS = [(i, j) for i in range(2) for j in range(2)]


def mul(*xs):
    return reduce(lambda a, b: GA.mul(a, b, SQ), xs)


def dagger(x):
    r = GA.reverse(x)
    return {b: (c if sum(1 for i in b if i % 2 == 1) % 2 == 0 else -c) for b, c in r.items()}


def s0(x):
    return x.get((), F(0))


PAR = [mul(F_GEN[k], E_GEN[k]) for k in range(2)]
A_SET = [E_GEN[0], PAR[0]]
B_SET = [mul(E_GEN[1], PAR[0]), PAR[1]]
I_B = mul(B_SET[0], B_SET[1])
RHO0 = GA.scal(F(1, 4), mul(GA.add(ONE, mul(A_SET[0], B_SET[0])), GA.sub(ONE, mul(A_SET[1], B_SET[1]))))


def rho_of(u):
    y = GA.add(ONE, GA.scal(F(u), I_B))
    return GA.scal(1 / (1 + F(u) * F(u)), mul(y, RHO0, dagger(y)))


RHO = rho_of(F(-1, 2))


def val(rho, x):
    return s0(mul(rho, x)) / s0(rho)


def proj(X, s):
    return GA.scal(F(1, 2), GA.add(ONE, GA.scal(F(s), X)))


def correlator(rho, i, j):
    return val(rho, mul(A_SET[i], B_SET[j]))


def weights(rho, i, j):
    return {(a, b): val(rho, mul(proj(A_SET[i], a), proj(B_SET[j], b))) for a in SIGNS for b in SIGNS}


def thresholds(w):
    """Marginal and conditional weights of the first outcome, from the joint weights w."""
    pa = w[(1, 1)] + w[(1, -1)]
    pb = w[(1, 1)] + w[(-1, 1)]
    b_given_a = {a: w[(a, 1)] / (w[(a, 1)] + w[(a, -1)]) for a in SIGNS}
    a_given_b = {b: w[(1, b)] / (w[(1, b)] + w[(-1, b)]) for b in SIGNS}
    return pa, pb, b_given_a, a_given_b


def sign(flag):
    return 1 if flag else -1


def rules(w):
    """The selector event by event. own: A reads x and B reads y in either order. shared: the first event
    reads x and the second y. Each rule maps a reading to the declared pair (a, b)."""
    pa, pb, bga, agb = thresholds(w)

    def own_ab(x, y):
        a = sign(x < pa)
        return a, sign(y < bga[a])

    def own_ba(x, y):
        b = sign(y < pb)
        return sign(x < agb[b]), b

    def shared_ba(x, y):
        b = sign(x < pb)
        return sign(y < agb[b]), b

    return {"own_ab": own_ab, "own_ba": own_ba, "shared_ab": own_ab, "shared_ba": shared_ba}


def cuts_of(ws):
    out = set()
    for w in ws:
        pa, pb, bga, agb = thresholds(w)
        out |= {pa, pb} | set(bga.values()) | set(agb.values())
    return sorted(out | {F(0), F(1)})


def area(fn, cuts):
    """Exact weight of {(x, y): fn(x, y)} for fn constant on the rectangles cut out by cuts."""
    tot = F(0)
    for x0, x1 in zip(cuts, cuts[1:]):
        for y0, y1 in zip(cuts, cuts[1:]):
            if fn((x0 + x1) / 2, (y0 + y1) / 2):
                tot += (x1 - x0) * (y1 - y0)
    return tot


def mean(fn, cuts):
    tot = F(0)
    for x0, x1 in zip(cuts, cuts[1:]):
        for y0, y1 in zip(cuts, cuts[1:]):
            tot += (x1 - x0) * (y1 - y0) * fn((x0 + x1) / 2, (y0 + y1) / 2)
    return tot


def ceil_frac(q):
    return -((-q.numerator) // q.denominator)


W_ALL = {ij: weights(RHO, *ij) for ij in PAIRS}
CUTS = cuts_of(W_ALL.values())


def check_weights_of_the_two_records_in_the_stored_state():
    premise(STATE_ID)
    premise(LOCAL_ID)
    ok = GA.eq(dagger(RHO), RHO) and GA.eq(mul(RHO, RHO), RHO) and s0(RHO) == F(1, 4)
    chsh = GA.add(mul(A_SET[0], GA.add(B_SET[0], B_SET[1])), mul(A_SET[1], GA.sub(B_SET[0], B_SET[1])))
    ok = ok and val(RHO, chsh) == F(14, 5)
    ok = ok and all(val(RHO, X) == 0 for X in A_SET + B_SET)
    ok = ok and [correlator(RHO, i, j) for i, j in PAIRS] == [F(3, 5), F(4, 5), F(4, 5), F(-3, 5)]
    seen = set()
    for i, j in PAIRS:
        e_ij = correlator(RHO, i, j)
        ok = ok and GA.eq(mul(A_SET[i], B_SET[j]), mul(B_SET[j], A_SET[i]))
        total = GA.sc(F(0))
        for a in SIGNS:
            for b in SIGNS:
                fa, gb = proj(A_SET[i], a), proj(B_SET[j], b)
                e_ab = mul(fa, gb)
                ok = ok and GA.eq(dagger(e_ab), e_ab) and GA.eq(mul(e_ab, e_ab), e_ab)
                w = val(RHO, e_ab)
                ok = ok and w == (1 + a * b * e_ij) / 4
                # the weight of the pair of records does not depend on the order of conditioning
                ok = ok and val(RHO, mul(fa, gb, fa)) == w and val(RHO, mul(gb, fa, gb)) == w
                seen.add(w / val(RHO, fa))
                total = GA.add(total, e_ab)
        ok = ok and GA.eq(total, ONE)
    ok = ok and seen == {F(1, 10), F(1, 5), F(4, 5), F(9, 10)}
    GA.check("stored state at u = -1/2: marginals 0, correlators 3/5, 4/5, 4/5, -3/5, pair weights (1 + abE)/4 in either order", ok)
    return ok


def check_sequential_rule_gives_the_weights_in_both_orders():
    premise(RULE_ID)
    premise(STATE_ID)
    ok = True
    for ij in PAIRS:
        w = W_ALL[ij]
        for name, rule in rules(w).items():
            for ab in w:
                ok = ok and area(lambda x, y: rule(x, y) == ab, CUTS) == w[ab]
            # each party's record has weight 1/2, whatever the order and the other party's setting
            ok = ok and area(lambda x, y: rule(x, y)[0] == 1, CUTS) == F(1, 2)
            ok = ok and area(lambda x, y: rule(x, y)[1] == 1, CUTS) == F(1, 2)
    ok = ok and len(CUTS) == 7 and sum(CUTS) == F(7, 2)
    # n rungs per event: every pair within 1/(2N) of its weight, and not equal to it
    exact_somewhere = False
    for n in range(1, 6):
        size = 2 ** n
        grid = [F(k, size) for k in range(size)]
        for ij in PAIRS:
            w = W_ALL[ij]
            for name, rule in rules(w).items():
                for ab in w:
                    freq = F(sum(1 for x in grid for y in grid if rule(x, y) == ab), size * size)
                    ok = ok and abs(freq - w[ab]) < F(1, 2 * size)
                    exact_somewhere = exact_somewhere or freq == w[ab]
    ok = ok and not exact_somewhere
    # the frequency of B's first outcome: declared second it is 1/2 + 1/(2N), declared first it is 1/2
    r = rules(W_ALL[(0, 0)])
    second, first, pair_counts = [], [], {}
    for n in range(1, 6):
        size = 2 ** n
        grid = [F(k, size) for k in range(size)]
        second.append(sum(1 for x in grid for y in grid if r["own_ab"](x, y)[1] == 1))
        first.append(sum(1 for x in grid for y in grid if r["own_ba"](x, y)[1] == 1))
        ok = ok and F(second[-1], size * size) == F(1, 2) + F(1, 2 * size)
        if n == 4:
            pair_counts = {ab: sum(1 for x in grid for y in grid if r["own_ab"](x, y) == ab) for ab in W_ALL[(0, 0)]}
    ok = ok and second == [3, 10, 36, 136, 528] and first == [2, 8, 32, 128, 512]
    ok = ok and pair_counts == {(1, 1): 104, (1, -1): 24, (-1, 1): 32, (-1, -1): 96}
    GA.check("selector event by event: weights of (P) in both orders on the unit square; on n rungs within 1/(2N), second record 1/2 + 1/(2N)", ok)
    return ok


def check_declared_pair_depends_on_the_order():
    premise(RULE_ID)
    premise(STATE_ID)
    own, shared = [], []
    ok = True
    for ij in PAIRS:
        r = rules(W_ALL[ij])
        e_ij = correlator(RHO, *ij)
        d_own = area(lambda x, y: r["own_ab"](x, y) != r["own_ba"](x, y), CUTS)
        d_shared = area(lambda x, y: r["shared_ab"](x, y) != r["shared_ba"](x, y), CUTS)
        ok = ok and d_own == abs(e_ij) * (2 - abs(e_ij)) / 2 and d_shared == (1 - e_ij) / 2
        own.append(d_own)
        shared.append(d_shared)
    ok = ok and own == [F(21, 50), F(12, 25), F(12, 25), F(21, 50)]
    ok = ok and shared == [F(1, 5), F(1, 10), F(1, 10), F(4, 5)]
    # n rungs per event: the rule of the stored clause (v), first outcome iff k / 2^n is below the weight
    counts = {}
    for ij in ((0, 0), (1, 1)):
        r = rules(W_ALL[ij])
        e_abs = abs(correlator(RHO, *ij))
        row_own, row_shared = [], []
        for n in range(1, 6):
            size = 2 ** n
            grid = [F(k, size) for k in range(size)]
            d_own = sum(1 for x in grid for y in grid if r["own_ab"](x, y) != r["own_ba"](x, y))
            d_shared = sum(1 for x in grid for y in grid if r["shared_ab"](x, y) != r["shared_ba"](x, y))
            c = ceil_frac(size * (1 - e_abs) / 2)
            c_plus = ceil_frac(size * (1 + e_abs) / 2)
            if ij == (0, 0):
                ok = ok and d_own == size * size // 2 - 2 * c * (c - 1)
                ok = ok and d_shared == (size // 2) * (size - c_plus + c)
            else:
                ok = ok and d_own == size * size // 2 - c * c - (c - 1) * (c - 1)
                ok = ok and d_shared == (size // 2) * (size - c + c_plus)
            row_own.append(d_own)
            row_shared.append(d_shared)
        counts[ij] = (row_own, row_shared)
    ok = ok and counts[(0, 0)] == ([2, 8, 28, 104, 428], [1, 2, 12, 56, 208])
    ok = ok and counts[(1, 1)] == ([1, 7, 27, 103, 427], [3, 14, 52, 200, 816])
    GA.check("declared pair depends on the order: weights 21/50, 12/25 (own rungs) and 1/5, 1/10, 4/5 (shared); counts on n rungs", ok)
    return ok


def check_local_rules_and_dependence_on_the_distant_setting():
    premise(STATE_ID)
    premise(RULE_ID)
    # a rule in which each outcome is a function of the reading and of that event's own setting
    local_values = {a1 * (b1 + b2) + a2 * (b1 - b2) for a1, a2, b1, b2 in product(SIGNS, repeat=4)}
    ok = local_values == {2, -2}
    seq = {ij: rules(W_ALL[ij])["own_ab"] for ij in PAIRS}

    def chsh_at(x, y):
        o = {ij: seq[ij](x, y) for ij in PAIRS}
        return sum((-1 if ij == (1, 1) else 1) * o[ij][0] * o[ij][1] for ij in PAIRS)

    def depends_on_the_distant_setting(x, y):
        o = {ij: seq[ij](x, y) for ij in PAIRS}
        return any(o[(i, 0)][0] != o[(i, 1)][0] for i in range(2)) or any(o[(0, j)][1] != o[(1, j)][1] for j in range(2))

    s_value = mean(chsh_at, CUTS)
    ok = ok and s_value == F(14, 5)
    dist = {v: area(lambda x, y: chsh_at(x, y) == v, CUTS) for v in (4, 2, -2)}
    ok = ok and dist == {4: F(3, 5), 2: F(3, 10), -2: F(1, 10)}
    nonlocal_weight = area(depends_on_the_distant_setting, CUTS)
    ok = ok and nonlocal_weight == F(7, 10) and (s_value - 2) / 2 == F(2, 5) and nonlocal_weight >= F(2, 5)
    # where no outcome depends on the distant setting the value is +-2
    ok = ok and all(chsh_at(x, y) in (2, -2)
                    for x in [(p + q) / 2 for p, q in zip(CUTS, CUTS[1:])]
                    for y in [(p + q) / 2 for p, q in zip(CUTS, CUTS[1:])]
                    if not depends_on_the_distant_setting(x, y))
    # the one-event rule at each event, threshold the weight 1/2 of that event's record in the state
    half = F(1, 2)
    own_corr = mean(lambda x, y: sign(x < half) * sign(y < half), CUTS)
    shared_corr = mean(lambda x, y: sign(x < half) * sign(x < half), CUTS)
    ok = ok and own_corr == 0 and shared_corr == 1 and 2 * own_corr == 0 and 2 * shared_corr == 2
    GA.check("local rules have CHSH value +-2; the sequential rule depends on the distant setting on weight 7/10 >= 2/5", ok)
    return ok


S4 = GA.sig(1, 3)
G4 = [GA.gen(k) for k in range(4)]


def mul4(*xs):
    return reduce(lambda a, b: GA.mul(a, b, S4), xs)


def vec4(c):
    return GA.add(*[GA.scal(F(c[k]), G4[k]) for k in range(4)])


def q4(v):
    return s0(mul4(v, v))


def dot4(a, b):
    return s0(GA.scal(F(1, 2), GA.add(mul4(a, b), mul4(b, a))))


def reversing_bivector(c):
    """For a spacelike vector with components c: w = c_j g_i - c_i g_j on two spatial indices with
    (c_i, c_j) not zero, and B = v w."""
    i = [k for k in (1, 2, 3) if c[k] != 0][0]
    j = [k for k in (1, 2, 3) if k != i][0]
    w = GA.sub(GA.scal(F(c[j]), G4[i]), GA.scal(F(c[i]), G4[j]))
    return w, mul4(vec4(c), w)


def check_no_order_from_the_lorentz_group_or_from_each_events_frame():
    premise(FRAME_ID)
    ok = True
    squares = []
    for c in ((0, 1, 0, 0), (1, 2, 0, 0), (17, 10, 10, 10), (2, 3, -1, 5)):
        v = vec4(c)
        w, biv = reversing_bivector(c)
        ok = ok and q4(v) < 0 and q4(w) < 0 and dot4(v, w) == 0
        b2 = mul4(biv, biv)
        ok = ok and GA.eq(b2, GA.sc(-q4(v) * q4(w))) and s0(b2) < 0
        ok = ok and set(len(b) for b in biv) == {2}
        b_inv = GA.scal(1 / s0(b2), biv)
        ok = ok and GA.eq(mul4(biv, v, b_inv), GA.neg(v))
        # the path 1 + t B, t from 0 to infinity: invertible throughout, the identity at t = 0
        for t in (F(0), F(1, 3), F(7)):
            r = GA.add(GA.sc(F(1)), GA.scal(t, biv))
            norm = mul4(r, GA.sub(GA.sc(F(1)), GA.scal(t, biv)))
            ok = ok and GA.eq(norm, GA.sc(1 - t * t * s0(b2))) and s0(norm) > 0
            moved = mul4(r, v, GA.scal(1 / s0(norm), GA.sub(GA.sc(F(1)), GA.scal(t, biv))))
            ok = ok and q4(moved) == q4(v) and dot4(moved, v) == q4(v) * (1 + t * t * s0(b2)) / (1 - t * t * s0(b2))
        squares.append(s0(b2))
    ok = ok and squares == [-1, -12, -2200, -310]
    # two unit timelike vectors that order the pair x_B - x_A = g_1 oppositely
    v = vec4((0, 1, 0, 0))
    u_a = GA.scal(F(1, 4), vec4((5, -3, 0, 0)))
    u_b = GA.scal(F(1, 4), vec4((5, 3, 0, 0)))
    ok = ok and q4(u_a) == 1 and q4(u_b) == 1 and dot4(u_a, v) == F(3, 4) and dot4(u_b, v) == F(-3, 4)
    ok = ok and dot4(u_a, u_b) == F(17, 8)
    # each event second in its own frame: thresholds conditional on the other outcome; number of solutions
    two = []
    for ij in PAIRS:
        e_ij = correlator(RHO, *ij)

        def solutions(x, y):
            return sum(1 for a in SIGNS for b in SIGNS
                       if a == sign(x < (1 + b * e_ij) / 2) and b == sign(y < (1 + a * e_ij) / 2))

        ok = ok and area(lambda x, y: solutions(x, y) == 0, CUTS) == 0
        ok = ok and area(lambda x, y: solutions(x, y) == 1, CUTS) == 1 - e_ij * e_ij
        two.append(area(lambda x, y: solutions(x, y) == 2, CUTS))
    ok = ok and two == [F(9, 25), F(16, 25), F(16, 25), F(9, 25)]
    GA.check("every spacelike vector is reversed by a rotation connected to the identity; two frames order one pair oppositely", ok)
    return ok


def check_exchange_of_the_parties_and_rules_covariant_under_it():
    premise(CURIE_ID)
    premise(STATE_ID)
    premise(LOCAL_ID)
    y_a, y_b = mul(A_SET[0], A_SET[1]), mul(B_SET[0], B_SET[1])
    swap = GA.scal(F(1, 2), GA.add(ONE, mul(A_SET[0], B_SET[0]), GA.neg(mul(y_a, y_b)), mul(A_SET[1], B_SET[1])))
    ok = GA.eq(dagger(swap), swap) and GA.eq(mul(swap, swap), ONE)
    ok = ok and all(GA.eq(mul(swap, A_SET[i], swap), B_SET[i]) and GA.eq(mul(swap, B_SET[i], swap), A_SET[i])
                    for i in range(2))
    ok = ok and all(GA.eq(mul(swap, rho_of(u), swap), rho_of(u)) for u in (F(0), F(-1, 2), F(-2, 5), F(3)))
    # with one shared reading a covariant rule declares a = b; the weights give a != b this often
    unequal = [W_ALL[(i, i)][(1, -1)] + W_ALL[(i, i)][(-1, 1)] for i in range(2)]
    ok = ok and unequal == [F(1, 5), F(4, 5)]
    w0 = weights(RHO0, 1, 1)
    ok = ok and w0[(1, -1)] + w0[(-1, 1)] == 1 and correlator(RHO0, 1, 1) == -1
    # one shared reading z and the names of the parties: cuts (1 + E)/4, 1/2, (3 - E)/4 give the exact weights
    # at every pair of settings, with no order and no second sequence; the rule is not covariant
    not_covariant = []
    for ij in PAIRS:
        e_ij = correlator(RHO, *ij)
        w = W_ALL[ij]
        cuts = [F(0), (1 + e_ij) / 4, F(1, 2), (3 - e_ij) / 4, F(1)]
        labelled = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        ok = ok and cuts == sorted(cuts)
        ok = ok and all(z1 - z0 == w[ab] for z0, z1, ab in zip(cuts, cuts[1:], labelled))
        not_covariant.append(sum((z1 - z0 for z0, z1, ab in zip(cuts, cuts[1:], labelled) if ab != (ab[1], ab[0])), F(0)))
    ok = ok and not_covariant == [F(1, 5), F(1, 10), F(1, 10), F(4, 5)]
    # with a reading per event: t = x + y mod 1 decides equal against unequal, and x < y who has the first outcome
    tables = {}
    for (i, j), size in (((0, 0), 20), ((1, 1), 20), ((0, 0), 40), ((1, 1), 40), ((0, 1), 40), ((1, 0), 40)):
        e_ij = correlator(RHO, i, j)
        w = W_ALL[(i, j)]

        def rule(k, l):
            t = F((k + l) % size, size)
            if t < (1 + e_ij) / 4:
                return (1, 1)
            if t < (1 + e_ij) / 2:
                return (-1, -1)
            if k == l:
                return None
            return (1, -1) if k < l else (-1, 1)

        table = {(k, l): rule(k, l) for k in range(size) for l in range(size)}
        tables[(i, j, size)] = table
        ties = sum(1 for o in table.values() if o is None)
        ok = ok and sum(1 for o in table.values() if o == (1, 1)) == w[(1, 1)] * size * size
        ok = ok and sum(1 for o in table.values() if o == (-1, -1)) == w[(-1, -1)] * size * size
        ok = ok and sum(1 for o in table.values() if o == (1, -1)) == sum(1 for o in table.values() if o == (-1, 1))
        ok = ok and 2 * sum(1 for o in table.values() if o == (1, -1)) + ties == 2 * w[(1, -1)] * size * size
        ok = ok and ties == (1 - e_ij) * size / 2
    # covariance: exchanging the settings and the readings exchanges the declared outcomes
    for (i, j, size), table in tables.items():
        other = tables[(j, i, size)]
        ok = ok and all(other[(l, k)] == (None if o is None else (o[1], o[0])) for (k, l), o in table.items())
    ok = ok and correlator(RHO, 0, 1) == correlator(RHO, 1, 0)
    GA.check("exchange symmetry: a covariant rule on one shared reading declares equal outcomes against weights 1/5, 4/5, 1; a labelled one is exact; a reading per event allows a covariant rule", ok)
    return ok


def check_a_record_of_an_events_own_reading_makes_its_weight_depend_on_the_distant_setting():
    premise(RULE_ID)
    premise(STATE_ID)
    seq = {ij: rules(W_ALL[ij])["own_ab"] for ij in PAIRS}
    cells = list(zip(CUTS, CUTS[1:]))

    def weight_of_plus_given_y(i, j, y):
        return sum((x1 - x0) for x0, x1 in cells if seq[(i, j)]((x0 + x1) / 2, y)[1] == 1)

    found = {}
    ok = True
    for j in range(2):
        differing = F(0)
        for y0, y1 in cells:
            p = [weight_of_plus_given_y(i, j, (y0 + y1) / 2) for i in range(2)]
            if p[0] != p[1]:
                found[(j, y0, y1)] = (p[0], p[1])
                differing += y1 - y0
        ok = ok and differing == F(1, 5)
        # averaged over the event's own reading there is no dependence
        ok = ok and all(sum((y1 - y0) * weight_of_plus_given_y(i, j, (y0 + y1) / 2) for y0, y1 in cells) == F(1, 2)
                        for i in range(2))
    ok = ok and found == {
        (0, F(1, 10), F(1, 5)): (F(1), F(1, 2)),
        (0, F(4, 5), F(9, 10)): (F(0), F(1, 2)),
        (1, F(1, 10), F(1, 5)): (F(1, 2), F(1)),
        (1, F(4, 5), F(9, 10)): (F(1, 2), F(0)),
    }
    GA.check("given its own reading in [4/5, 9/10), the second event's first outcome has weight 0 or 1/2 according to the distant setting", ok)
    return ok
