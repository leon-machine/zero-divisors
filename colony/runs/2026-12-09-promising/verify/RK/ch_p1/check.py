"""Chiral couplings at first order of the free BRST differential: exact checks.

Cl(2,3) = Cl(1,3) with the vector e of the odd extension, squares (+,-,-,-,+): g0..g3 spacetime, e = chirality
(Q(e) = 1, anticommutes with g0..g3), I4 = g0 g1 g2 g3, I5 = I4 e central with square -1; the extended scalars are
span{1, I5}.  Dirac line: incoming (p, m), outgoing (p', m'); a bilinear with insertion X has symbol
Pi(X) = (p' + m') X (p + m).  Chiral current: insertion u (V + A e); Goldstone coupling: insertion S + P e.
Free differential on a massive vector with its Goldstone mode: s0 A = grad c, s0 phi = -mu c, s0 psi = 0.
Symbol of the Dirac sector of s0 L1 on a ghost leg k and the Dirac line:  V Pi(k) + A Pi(k e) - mu (S Pi(1) + P Pi(e)).

(1) off shell:  Pi((p - p')(V + A e)) = (m - m') V Pi(1) - (m + m') A Pi(e)
                 + (Q(p) - m^2)(p' + m')(V - A e) - (Q(p') - m'^2)(V + A e)(p + m).
(2) on shell at total momentum zero (k = p' - p), at points over span{1, I5} for every mass pattern:
    symbol = -[(m - m') V + mu S] Pi(1) + [(m + m') A - mu P] Pi(e), with Pi(1), Pi(e) independent over span{1, I5}.
(3) it vanishes exactly at mu S = -(m - m') V, mu P = (m + m') A; for mu = 0 exactly at (m - m') V = 0 = (m + m') A.
(4) the stored particle half (five modes, Y = (3n - 2k)/6, n + k even): one invariant symmetric form (the neutral
    singlet's square); eight colour-invariant Dirac forms, weak doublets of hypercharge +-1/2.
(5) the generators annihilating a mass form: 9 for an aligned form (colour and T3 + Y), 8 for a misaligned one; the
    three other directions give independent Goldstone forms.
(6) the Dirac loop with insertions u(v + a e): numerator = (v^2 + a^2) N_V - 8 a^2 m^2 (u.w) - 8 v a lambda I5, and the
    contraction with the external momentum is a difference of one-line terms minus 8 a^2 m^2 (k.w).
"""
from fractions import Fraction as F
from itertools import combinations

import GA
from tp_premise import premise

TREE_ID = "synthesis.yang-mills-with-dirac-fermions-gauge-invariance-at-first-order-and-at-second-order-tree-level"
HOOFT_ID = "synthesis.field-level-brst-of-the-two-doublets-and-the-thooft-feynman-gauge"
CONTENT_ID = "synthesis.anomaly-freedom-forces-slot-content"
TRIANGLE_ID = ("synthesis.triangle-anomaly-in-the-spacetime-algebra-is-the-pseudoscalar-part-of-the-field-square-and-"
               "cancels-per-generation")

SQ = (1, -1, -1, -1, 1)
G = [GA.gen(i) for i in range(4)]
EX = GA.gen(4)
ONE = GA.sc(1)


def mul(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = GA.mul(r, x, SQ)
    return r


I4 = mul(G[0], G[1], G[2], G[3])
I5 = mul(I4, EX)
BLADES = GA.all_blades(5)


def vec(c):
    return GA.add(*[GA.scal(F(c[i]), G[i]) for i in range(4)])


def lin(*terms):
    """Sum of coefficient * element."""
    return GA.add(*[GA.scal(F(c), x) for c, x in terms])


def Pi(pp, mp, X, p, m):
    return mul(GA.add(pp, GA.sc(mp)), X, GA.add(p, GA.sc(m)))


def square(x):
    return mul(x, x)


def is_scalar(x, value):
    return GA.eq(x, GA.sc(value))


# ------------------------------------------------------------------ (1) the divergence of a chiral current, off shell
def check_divergence_of_a_chiral_current_off_shell():
    premise(TREE_ID)
    ok = GA.eq(square(EX), ONE) and GA.eq(square(I5), GA.sc(-1))
    ok = ok and all(GA.anticommutes(EX, g, SQ) for g in G) and all(GA.commutes(I5, x, SQ) for x in G + [EX])
    ok = ok and GA.eq(EX, GA.neg(mul(I4, I5)))            # e = -I4 I5: I4 inside the product, the unit outside
    cases = [([5, 1, 2, 2], 4, [5, 4, 0, 0], 3, 2, 7), ([3, -1, 2, 5], 2, [1, 4, -2, 3], 5, -3, 1),
             ([F(7, 2), 0, 1, -1], 0, [2, 1, 1, F(1, 3)], F(3, 2), 1, -4), ([1, 2, 3, 4], 6, [4, 3, 2, 1], 6, 5, 2)]
    tot = F(0)
    for pc, m, ppc, mp, V, A in cases:
        p, pp = vec(pc), vec(ppc)
        ins = mul(GA.sub(p, pp), lin((V, ONE), (A, EX)))
        lhs = Pi(pp, mp, ins, p, m)
        dq = GA.dot(p, p, SQ) - F(m) ** 2
        dqp = GA.dot(pp, pp, SQ) - F(mp) ** 2
        rhs = GA.add(GA.scal((F(m) - mp) * V, Pi(pp, mp, ONE, p, m)), GA.scal(-(F(m) + mp) * A, Pi(pp, mp, EX, p, m)),
                     GA.scal(dq, mul(GA.add(pp, GA.sc(mp)), lin((V, ONE), (-A, EX)))),
                     GA.scal(-dqp, mul(lin((V, ONE), (A, EX)), GA.add(p, GA.sc(m)))))
        ok = ok and GA.eq(lhs, rhs)
        # the axial part alone has the SUM of the masses, the vector part the difference: the wrong sign fails
        wrong = GA.add(GA.scal((F(m) - mp) * V, Pi(pp, mp, ONE, p, m)), GA.scal(-(F(m) - mp) * A, Pi(pp, mp, EX, p, m)),
                       GA.scal(dq, mul(GA.add(pp, GA.sc(mp)), lin((V, ONE), (-A, EX)))),
                       GA.scal(-dqp, mul(lin((V, ONE), (A, EX)), GA.add(p, GA.sc(m)))))
        ok = ok and (GA.eq(lhs, wrong) == (mp == 0 or A == 0))
        tot += lhs.get((), F(0))
    GA.check("divergence of a chiral current off shell: (m-m')V Pi(1) - (m+m')A Pi(e) + two terms on the free "
             "equations; sum of scalar parts %s" % tot, ok and tot == F(-5737, 8))
    return ok and tot == F(-5737, 8)


# ------------------------------------------------------------------ (2), (3) total momentum zero, on shell
MASS_PATTERNS = [(4, 3, 0), (3, 3, 10), (2, 2, 0), (2, 2, 1), (1, 3, 2), (1, 2, 3), (0, 0, 2), (0, 3, 0), (0, 2, 1),
                 (5, 5, 0), (F(1, 2), F(7, 2), F(3, 2))]


def point(m, mp, mu):
    """A point with k + p - p' = 0, Q(p) = m^2, Q(p') = m'^2, Q(k) = mu^2, over span{1, I5}; p and k independent."""
    m, mp, mu = F(m), F(mp), F(mu)
    c = (mp * mp - m * m - mu * mu) / 2                    # p.k
    if m != 0:
        p = GA.scal(m, G[0])
        k0 = c / m
    else:
        p = GA.add(G[0], G[3])
        k0 = c
    sigma = k0 * k0 - mu * mu                              # x^2 - y^2
    x, y = (sigma + 1) / 2, (sigma - 1) / 2
    k = GA.add(GA.scal(k0, G[0]), GA.scal(x, G[1]), GA.scal(y, mul(I5, G[2])))
    return p, k, GA.add(p, k)


def independent_over_extended_scalars(x, y):
    rows = [GA.basis_vector_of(z, BLADES) for z in (x, mul(I5, x), y, mul(I5, y))]
    return GA.rank_of_vectors(rows) == 4


def symbol_of_s0L1(pp, mp, p, m, k, mu, V, A, S, P):
    """Dirac sector of s0 L1 on the ghost leg k and the Dirac line: s0 A = grad c, s0 phi = -mu c."""
    return GA.add(GA.scal(V, Pi(pp, mp, k, p, m)), GA.scal(A, Pi(pp, mp, mul(k, EX), p, m)),
                  GA.scal(-F(mu) * S, Pi(pp, mp, ONE, p, m)), GA.scal(-F(mu) * P, Pi(pp, mp, EX, p, m)))


def check_residual_at_total_momentum_zero_for_every_mass_pattern():
    premise(TREE_ID)
    premise(HOOFT_ID)
    ok = True
    extended = 0
    for m, mp, mu in MASS_PATTERNS:
        p, k, pp = point(m, mp, mu)
        ok = ok and is_scalar(square(p), F(m) ** 2) and is_scalar(square(pp), F(mp) ** 2)
        ok = ok and is_scalar(square(k), F(mu) ** 2)
        extended += 0 if all(len(b) == 1 for b in k) else 1
        P1, Pe = Pi(pp, mp, ONE, p, m), Pi(pp, mp, EX, p, m)
        ok = ok and independent_over_extended_scalars(P1, Pe)
        for V, A, S, P in ((1, 0, 0, 0), (0, 1, 0, 0), (2, -3, 5, 7), (0, 0, 1, 0), (0, 0, 0, 1)):
            res = symbol_of_s0L1(pp, mp, p, m, k, mu, V, A, S, P)
            form = GA.add(GA.scal(-((F(m) - mp) * V + F(mu) * S), P1), GA.scal((F(m) + mp) * A - F(mu) * P, Pe))
            ok = ok and GA.eq(res, form)
    # the stored real point of the vector-like result (masses 4 and 3, a null ghost momentum) and a real point with a
    # massive vector (equal masses 3, vector mass 10): scalar parts of Pi(1)
    p, pp = vec([F(25, 6), F(7, 6), 0, 0]), vec([3, 0, 0, 0])
    k = GA.sub(pp, p)
    a_stored = Pi(pp, 3, ONE, p, 4).get((), F(0))
    ok = ok and GA.dot(k, k, SQ) == 0
    p2, k2 = vec([3, 0, 0, 0]), vec([F(-50, 3), F(40, 3), 0, 0])
    pp2 = GA.add(p2, k2)
    ok = ok and GA.dot(k2, k2, SQ) == 100 and GA.dot(pp2, pp2, SQ) == 9
    a_massive = Pi(pp2, 3, ONE, p2, 3).get((), F(0))
    GA.check("residual at total momentum zero = -[(m-m')V + mu S]Pi(1) + [(m+m')A - mu P]Pi(e), Pi(1) and Pi(e) "
             "independent, on %d mass patterns (%d at points over span{1, I5}); scalar parts %s, %s"
             % (len(MASS_PATTERNS), extended, a_stored, a_massive),
             ok and extended == 11 and a_stored == F(49, 2) and a_massive == F(-32))
    return ok and extended == 11 and a_stored == F(49, 2) and a_massive == F(-32)


def check_goldstone_couplings_remove_the_residual_and_massless_fields_must_be_vector_like():
    premise(TREE_ID)
    premise(HOOFT_ID)
    ok = True
    forced = 0
    for m, mp, mu in MASS_PATTERNS:
        p, k, pp = point(m, mp, mu)
        m, mp, mu = F(m), F(mp), F(mu)
        for V, A in ((1, 0), (0, 1), (3, -2)):
            if mu != 0:
                S, P = -(m - mp) * V / mu, (mp - m) * A / mu
                ok = ok and GA.is_zero(symbol_of_s0L1(pp, mp, p, m, k, mu, V, A, S, P))
                ok = ok and not GA.is_zero(symbol_of_s0L1(pp, mp, p, m, k, mu, V, A, S + 1, P))
                ok = ok and not GA.is_zero(symbol_of_s0L1(pp, mp, p, m, k, mu, V, A, S, P - 1))
                # the opposite relative sign of the pseudoscalar coupling fails unless it is zero
                ok = ok and (GA.is_zero(symbol_of_s0L1(pp, mp, p, m, k, mu, V, A, S, -P)) == (P == 0))
                forced += 1
            else:
                res = symbol_of_s0L1(pp, mp, p, m, k, mu, V, A, 0, 0)
                ok = ok and (GA.is_zero(res) == ((m - mp) * V == 0 and (m + mp) * A == 0))
    # the case the vector-like theorem does not see: a massless gauge field, equal masses 2, an axial coupling
    p, k, pp = point(2, 2, 0)
    res = symbol_of_s0L1(pp, 2, p, 2, k, 0, 0, 1, 0, 0)
    ok = ok and GA.eq(res, GA.scal(4, Pi(pp, 2, EX, p, 2))) and not GA.is_zero(res)
    ok = ok and GA.is_zero(symbol_of_s0L1(pp, 2, p, 2, k, 0, 1, 0, 0, 0))
    GA.check("the Dirac sector vanishes exactly at mu S = -(m-m')V, mu P = (m+m')A (%d instances); a massless "
             "gauge field needs (m-m')V = 0 = (m+m')A; an axial coupling at equal masses 2 leaves 4 Pi(e)" % forced,
             ok and forced == 21)
    return ok and forced == 21


# ------------------------------------------------------------------ (4), (5) the stored particle half
MODES = range(5)                                           # 0, 1 the slots; 2, 3, 4 the pairs
STATES = [frozenset(c) for r in range(6) for c in combinations(MODES, r)]


def slot_pair(S):
    return (len([i for i in S if i < 2]), len([i for i in S if i >= 2]))


HALF = [S for S in STATES if sum(slot_pair(S)) % 2 == 0]   # the particle half: n + k even
IDX = {S: i for i, S in enumerate(HALF)}
N = len(HALF)


def bilinear(i, j):
    """a^dagger_i a_j on the particle half, in the basis of occupation states."""
    M = [[F(0)] * N for _ in range(N)]
    for S in HALF:
        if j in S:
            T = set(S)
            s = (-1) ** len([x for x in S if x < j])
            T.remove(j)
            if i in T:
                continue
            s *= (-1) ** len([x for x in T if x < i])
            T.add(i)
            M[IDX[frozenset(T)]][IDX[S]] += s
    return M


def comb(*terms):
    M = [[F(0)] * N for _ in range(N)]
    for c, A in terms:
        for r in range(N):
            for q in range(N):
                M[r][q] += F(c) * A[r][q]
    return M


def gauge_generators():
    """Real generators: antisymmetric ones X, and symmetric ones Y standing for the compact generators I4 Y."""
    E = {(i, j): bilinear(i, j) for i in MODES for j in MODES}
    anti = {"w12": comb((1, E[0, 1]), (-1, E[1, 0]))}
    sym = {"w12": comb((1, E[0, 1]), (1, E[1, 0])), "T3": comb((F(1, 2), E[0, 0]), (F(-1, 2), E[1, 1]))}
    for i, j in ((2, 3), (2, 4), (3, 4)):
        anti["c%d%d" % (i, j)] = comb((1, E[i, j]), (-1, E[j, i]))
        sym["c%d%d" % (i, j)] = comb((1, E[i, j]), (1, E[j, i]))
    sym["h1"] = comb((1, E[2, 2]), (-1, E[3, 3]))
    sym["h2"] = comb((1, E[3, 3]), (-1, E[4, 4]))
    sym["Y"] = comb((F(1, 2), E[0, 0]), (F(1, 2), E[1, 1]), *[(F(-1, 3), E[i, i]) for i in (2, 3, 4)])
    return anti, sym


PAIRS = [(i, j) for i in range(N) for j in range(i, N)]
PIDX = {pr: t for t, pr in enumerate(PAIRS)}


def on_forms(T):
    """Matrix of mu -> T.mu, (T.mu)(x, y) = -mu(Tx, y) - mu(x, Ty), on symmetric forms."""
    R = [[F(0)] * len(PAIRS) for _ in PAIRS]
    for (r, s) in PAIRS:
        row = PIDX[(r, s)]
        for t in range(N):
            if T[t][r] != 0:
                R[row][PIDX[(min(t, s), max(t, s))]] -= T[t][r]
            if T[t][s] != 0:
                R[row][PIDX[(min(r, t), max(r, t))]] -= T[t][s]
    return R


def apply(R, v):
    return [sum(R[r][c] * v[c] for c in range(len(v)) if R[r][c] != 0) for r in range(len(R))]


def stored_half():
    anti, sym = gauge_generators()
    acts_a = {k: on_forms(v) for k, v in anti.items()}
    acts_s = {k: on_forms(v) for k, v in sym.items()}
    return anti, sym, acts_a, acts_s


def colour_invariant_dirac_forms(acts_a, acts_s):
    """Symmetric forms pairing slot number one with even slot number, annihilated by the eight colour generators."""
    rows = []
    for k in ("c23", "c24", "c34"):
        rows += acts_a[k] + acts_s[k]
    rows += acts_s["h1"] + acts_s["h2"]
    for t, (i, j) in enumerate(PAIRS):
        if (slot_pair(HALF[i])[0] + slot_pair(HALF[j])[0]) % 2 == 0:
            rows.append([F(1) if c == t else F(0) for c in range(len(PAIRS))])
    return GA.field_kernel(rows)


def weight(R, v):
    w = apply(R, v)
    vals = {w[c] / v[c] for c in range(len(v)) if v[c] != 0}
    ok = all(w[c] == 0 for c in range(len(v)) if v[c] == 0) and len(vals) == 1
    return vals.pop() if ok else None


def check_stored_half_has_one_invariant_mass_form_and_eight_dirac_forms_in_doublets():
    premise(CONTENT_ID)
    premise(TRIANGLE_ID)
    anti, sym, acts_a, acts_s = stored_half()
    ok = N == 16 and len(anti) == 4 and len(sym) == 8
    # the stored charges: Y = (3n - 2k)/6 on every state, and the six components with their dimensions
    ok = ok and all(sym["Y"][IDX[S]][IDX[S]] == F(3 * slot_pair(S)[0] - 2 * slot_pair(S)[1], 6) for S in HALF)
    comps = {}
    for S in HALF:
        comps[slot_pair(S)] = comps.get(slot_pair(S), 0) + 1
    ok = ok and comps == {(0, 0): 1, (0, 2): 3, (1, 1): 6, (1, 3): 2, (2, 0): 1, (2, 2): 3}
    allrows = [r for k in acts_a for r in acts_a[k]] + [r for k in acts_s for r in acts_s[k]]
    inv = GA.field_kernel(allrows)
    vac = IDX[frozenset()]
    only_singlet = len(inv) == 1 and all((inv[0][t] != 0) == (PAIRS[t] == (vac, vac)) for t in range(len(PAIRS)))
    forms = colour_invariant_dirac_forms(acts_a, acts_s)
    wts = sorted((weight(acts_s["Y"], v), weight(acts_s["T3"], v)) for v in forms)
    target = sorted([(F(1, 2), F(1, 2)), (F(1, 2), F(-1, 2)), (F(-1, 2), F(1, 2)), (F(-1, 2), F(-1, 2))] * 2)
    GA.check("stored half: %d invariant symmetric form (the neutral singlet's square: %s); %d colour-invariant Dirac "
             "forms, weights (Y, T3) = all four (+-1/2, +-1/2), each twice" % (len(inv), only_singlet, len(forms)),
             ok and only_singlet and len(forms) == 8 and wts == target)
    return ok and only_singlet and len(forms) == 8 and wts == target


def annihilators(v, acts_a, acts_s):
    """Dimension of the compact gauge generators annihilating a real form: antisymmetric and symmetric parts apart."""
    def kernel_dim(acts):
        names = sorted(acts)
        cols = [apply(acts[k], v) for k in names]
        M = [[cols[c][r] for c in range(len(names))] for r in range(len(v))]
        return len(names) - GA.mat_rank(M)
    return kernel_dim(acts_a) + kernel_dim(acts_s)


def check_vector_like_generators_of_a_mass_form_nine_aligned_eight_misaligned():
    premise(CONTENT_ID)
    premise(HOOFT_ID)
    anti, sym, acts_a, acts_s = stored_half()
    forms = colour_invariant_dirac_forms(acts_a, acts_s)
    wt = [(weight(acts_s["Y"], v), weight(acts_s["T3"], v)) for v in forms]

    def total(sel, coeffs):
        v = [F(0)] * len(PAIRS)
        for c, t in zip(coeffs, sel):
            for q in range(len(v)):
                v[q] += F(c) * forms[t][q]
        return v
    # aligned: the four forms on which T3 + Y vanishes (weights (1/2, -1/2) and (-1/2, 1/2)), with four masses
    al = [t for t in range(8) if wt[t][0] + wt[t][1] == 0]
    aligned = total(al, (2, 3, 5, 7))
    charge = comb((1, sym["T3"]), (1, sym["Y"]))
    ok = len(al) == 4 and all(x == 0 for x in apply(on_forms(charge), aligned))
    charges = sorted({charge[i][i] for i in range(N)})
    ok = ok and charges == [F(-1), F(-2, 3), F(-1, 3), F(0), F(1, 3), F(2, 3), F(1)]
    d_al = annihilators(aligned, acts_a, acts_s)
    # one more form of the other alignment: no generator outside colour annihilates the sum
    other = [t for t in range(8) if t not in al]
    d_mis = annihilators(total(al + other[:1], (2, 3, 5, 7, 1)), acts_a, acts_s)
    d_one = annihilators(forms[al[0]], acts_a, acts_s)
    d_zero = annihilators([F(0)] * len(PAIRS), acts_a, acts_s)
    # Goldstone forms of the aligned form: the images under w12 (two compact generators) and T3 - Y span rank three
    broken = [apply(acts_a["w12"], aligned), apply(acts_s["w12"], aligned),
              apply(on_forms(comb((1, sym["T3"]), (-1, sym["Y"]))), aligned)]
    r = GA.rank_of_vectors(broken)
    GA.check("generators annihilating a mass form: %d with no mass, %d aligned (colour and T3 + Y, charges %s), "
             "%d for one form, %d misaligned; Goldstone forms of rank %d"
             % (d_zero, d_al, [str(c) for c in charges], d_one, d_mis, r),
             ok and d_zero == 12 and d_al == 9 and d_one == 9 and d_mis == 8 and r == 3)
    return ok and d_zero == 12 and d_al == 9 and d_one == 9 and d_mis == 8 and r == 3


# ------------------------------------------------------------------ (6) the Dirac loop with chiral insertions
def check_chiral_dirac_loop_numerator_and_its_contraction_with_the_external_momentum():
    premise(TRIANGLE_ID)
    premise(TREE_ID)
    ok = True
    pin = F(0)
    cases = [([3, 1, -2, 5], [1, 2, 0, -1], 2, 3, -2), ([2, 0, 7, 1], [4, -1, 1, 3], 5, 1, 4),
             ([1, 1, 1, 1], [0, 3, -2, 2], F(3, 2), -2, 5), ([6, -5, 2, 0], [2, 2, 2, 1], 0, 1, 1)]
    pols = [([1, 0, 2, -1], [0, 3, 1, 1]), ([2, -1, 0, 4], [1, 1, -3, 0])]
    for lc, kc, m, v, a in cases:
        l, k = vec(lc), vec(kc)
        lp = GA.sub(l, k)
        D, Dp = GA.dot(l, l, SQ) - F(m) ** 2, GA.dot(lp, lp, SQ) - F(m) ** 2
        ins = lin((v, ONE), (a, EX))

        def numerator(u, w, ins=ins, l=l, lp=lp, m=m):
            return GA.scal(4, mul(u, ins, GA.add(l, GA.sc(m)), w, ins, GA.add(lp, GA.sc(m))))

        def vector_numerator(u, w, l=l, lp=lp, m=m):
            return 4 * mul(u, GA.add(l, GA.sc(m)), w, GA.add(lp, GA.sc(m))).get((), F(0))
        for uc, wc in pols:
            u, w = vec(uc), vec(wc)
            Nc = numerator(u, w)
            lam = mul(u, l, w, lp).get((0, 1, 2, 3), F(0))            # u ^ l ^ w ^ l' = lam I4
            ok = ok and Nc.get((), F(0)) == (F(v) ** 2 + F(a) ** 2) * vector_numerator(u, w) \
                - 8 * F(a) ** 2 * F(m) ** 2 * GA.dot(u, w, SQ)
            ok = ok and Nc.get((0, 1, 2, 3, 4), F(0)) == -8 * F(v) * F(a) * lam
            # the pseudoscalar part is antisymmetric in the two vector slots and odd about the centre of the loop
            lam_swap = mul(w, l, u, lp).get((0, 1, 2, 3), F(0))
            lam_refl = mul(u, GA.sub(k, l), w, GA.neg(l)).get((0, 1, 2, 3), F(0))
            ok = ok and lam_swap == -lam and lam_refl == -lam
            # contraction with the external momentum: one-line terms and the mass defect
            con = numerator(k, w).get((), F(0))
            ok = ok and con == (F(v) ** 2 + F(a) ** 2) * 4 * (D * GA.dot(w, lp, SQ) - Dp * GA.dot(w, l, SQ)) \
                - 8 * F(a) ** 2 * F(m) ** 2 * GA.dot(k, w, SQ)
            pin += con
    GA.check("chiral Dirac loop: numerator (v^2+a^2)N_V - 8a^2m^2(u.w) - 8va lam I5; contracted with k it is "
             "(v^2+a^2)4(D w.l' - D' w.l) - 8a^2m^2(k.w); sum of contractions %s" % pin, ok and pin == F(-6454))
    return ok and pin == F(-6454)


if __name__ == "__main__":
    for name in sorted(n for n in dir() if n.startswith("check_")):
        print(name, globals()[name]())
