"""synthesis.reading-rules-with-the-sign-rules-weights-signed-permutations-and-rules-outside-them: exact checks.

A reading rule on n data rungs assigns to each weight p of the first outcome the set R(p) of strings on which the
first outcome is declared. The stored sign rule is R(p) = {s : y(s) < p}, y(s) = sum_k 2^-k s_k, with frequency
ceil(2^n p) / 2^n. Everything is exact: Fractions, and lib/GA.py for the elements of Cl_Q(m,m) (generators
e_1, f_1, e_2, f_2, ... of squares +1, -1; v_j = (e_j + f_j)/2, w_j = (e_j - f_j)/2, on_j = v_j w_j,
off_j = w_j v_j; the adjoint of (P)).
"""
from fractions import Fraction as F
from itertools import combinations, permutations, product

import GA
from GA import add, sub, scal, mul, gen, sc
from tp_premise import premise

WEIGHTS = (F(9, 25), F(16, 25), F(25, 169), F(64, 289))            # the four stored weights a^2
AMPLITUDES = ((F(3, 5), F(4, 5)), (F(4, 5), F(3, 5)), (F(5, 13), F(12, 13)), (F(8, 17), F(15, 17)))


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def strings(n):
    return list(product((0, 1), repeat=n))


def y(s):
    """The number whose binary digits are the string: sum_k 2^-k s_k, first rung the most significant."""
    return sum(F(b, 2 ** (k + 1)) for k, b in enumerate(s))


def dyadic(n):
    return [F(m, 2 ** n) for m in range(2 ** n)]


def threshold(Fmap, p):
    return frozenset(s for s, val in Fmap.items() if val < p)


def exact_at(Fmap, n, grid):
    return all(len(threshold(Fmap, p)) == ceil_frac(p * 2 ** n) for p in grid)


def grid(n, extra=()):
    """Every cell (m/2^n, (m+1)/2^n] is met at an interior point and at its right end; p = 0 is included."""
    return [F(m, 2 ** (n + 2)) for m in range(2 ** (n + 2) + 1)] + list(extra)


def is_affine(Fmap, n):
    """F(s) = c_0 + sum_k c_k s_k exactly when every second difference vanishes."""
    for s in strings(n):
        for i, j in combinations(range(n), 2):
            if s[i] or s[j]:
                continue
            si = tuple(1 if k == i else b for k, b in enumerate(s))
            sj = tuple(1 if k == j else b for k, b in enumerate(s))
            sij = tuple(1 if k in (i, j) else b for k, b in enumerate(s))
            if Fmap[sij] - Fmap[si] - Fmap[sj] + Fmap[s] != 0:
                return False
    return True


def gray(s):
    """G(s) = sum_k 2^-k (s_1 + ... + s_k mod 2): the rank of s in the reflected order."""
    acc, out = 0, F(0)
    for k, b in enumerate(s):
        acc ^= b
        out += F(acc, 2 ** (k + 1))
    return out


# ---------------------------------------------------------------- Clifford side
def sq(m):
    return tuple([1, -1] * m)


def e(j):
    return gen(2 * j)


def f(j):
    return gen(2 * j + 1)


def v(j):
    return scal(F(1, 2), add(e(j), f(j)))


def w(j):
    return scal(F(1, 2), sub(e(j), f(j)))


def on(j, S):
    return mul(v(j), w(j), S)


def off(j, S):
    return mul(w(j), v(j), S)


def dagger(x):
    out = {}
    for b, c in x.items():
        g = len(b)
        out[b] = c * F(-1) ** (g * (g - 1) // 2) * F(-1) ** sum(1 for i in b if i % 2 == 1)
    return out


def flip(x, which):
    """The sign change of the generators with indices in `which`."""
    return {b: c * F(-1) ** sum(1 for i in b if i in which) for b, c in x.items()}


def relabel(x, perm, S):
    """The automorphism sending generator i to generator perm[i]."""
    out = {}
    for blade, coef in x.items():
        prod = sc(coef)
        for i in blade:
            prod = mul(prod, gen(perm[i]), S)
        out = add(out, prod)
    return out


def s0(x):
    return x.get((), F(0))


def proj(bits, rungs, S):
    P = sc(1)
    for j, b in zip(rungs, bits):
        P = mul(P, on(j, S) if b else off(j, S), S)
    return P


def val(rho, x, S):
    return s0(mul(rho, x, S)) / s0(rho)


def joint_states(a, b, S, data=(2, 3)):
    """System: one quantum on rungs 0, 1 with amplitudes a, b. Data: a string on the rungs `data`."""
    P0 = proj((0, 0), (0, 1), S)
    yv = mul(add(scal(a, v(0)), scal(b, v(1))), P0, S)
    rho_sys = mul(yv, dagger(yv), S)
    return {s: mul(rho_sys, proj(s, data, S), S) for s in strings(len(data))}


def element_of(Fmap, data, S):
    """Z_F = sum_s F(s) P_s, an element of the diagonal algebra of the data rungs."""
    return add(*[scal(c, proj(s, data, S)) for s, c in Fmap.items() if c != 0]) if any(Fmap.values()) else {}


# ---------------------------------------------------------------- checks
def check_exact_threshold_rules_are_the_bijections_onto_the_dyadic_fractions():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    n = 2
    st = strings(n)
    values = dyadic(n) + [F(-1, 4), F(1, 8), F(1)]             # the four dyadic fractions and three others
    g = grid(n, WEIGHTS)
    exact = bij = 0
    ok = True
    for image in product(values, repeat=len(st)):
        Fmap = dict(zip(st, image))
        is_bij = sorted(image) == dyadic(n)
        is_exact = exact_at(Fmap, n, g)
        ok = ok and (is_exact == is_bij)
        exact += 1 if is_exact else 0
        bij += 1 if is_bij else 0
    ok = ok and exact == 24 and bij == 24 and len(values) ** len(st) == 2401
    # the stored rule is one of them, with the stored frequencies at four rungs
    Y4 = {s: y(s) for s in strings(4)}
    stored = (F(3, 8), F(11, 16), F(3, 16), F(1, 4))
    ok = ok and [F(len(threshold(Y4, p)), 16) for p in WEIGHTS] == list(stored)
    ok = ok and exact_at(Y4, 4, grid(4, WEIGHTS))
    GA.check("on two rungs, of 2401 threshold functions exactly the 24 bijections onto 0, 1/4, 1/2, 3/4 are exact", ok)
    return ok


def check_affine_exact_rules_are_one_orbit_of_the_signed_permutations():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    ok = True
    counts = {}
    for n in (1, 2, 3):
        st = strings(n)
        zero = tuple([0] * n)
        units = [tuple(1 if k == i else 0 for k in range(n)) for i in range(n)]
        total = 0
        affine = set()
        for image in permutations(dyadic(n)):
            Fmap = dict(zip(st, image))
            total += 1
            if is_affine(Fmap, n):
                c0 = Fmap[zero]
                cs = tuple(Fmap[u] - c0 for u in units)
                # coefficients: a signed permutation of 2^-1, ..., 2^-n; constant: the sum of the negated ones
                ok = ok and sorted(abs(c) for c in cs) == sorted(F(1, 2 ** k) for k in range(1, n + 1))
                ok = ok and c0 == sum(-c for c in cs if c < 0)
                affine.add((c0, cs))
        counts[n] = (total, len(affine))
        # the orbit of y under permutations of the rungs and exchanges of on with off, computed directly
        orbit = set()
        for perm in permutations(range(n)):
            for signs in product((0, 1), repeat=n):
                Fmap = {s: y(tuple(s[perm[k]] ^ signs[k] for k in range(n))) for s in st}
                ok = ok and is_affine(Fmap, n) and sorted(Fmap.values()) == dyadic(n)
                orbit.add((Fmap[zero], tuple(Fmap[u] - Fmap[zero] for u in units)))
        ok = ok and orbit == affine
    ok = ok and counts == {1: (2, 2), 2: (24, 8), 3: (40320, 48)}
    GA.check("exact affine rules: 2, 8, 48 of the 2, 24, 40320 exact threshold rules on 1, 2, 3 rungs, one orbit", ok)
    return ok


def check_signed_permutations_act_by_automorphisms_and_carry_the_rule_with_the_string():
    premise("tower.ladder-pairs-satisfy-car-vectors")
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    m = 4
    S = sq(m)
    data = (2, 3)
    st = strings(2)
    Y = add(scal(F(1, 2), on(2, S)), scal(F(1, 4), on(3, S)))          # the stored element on two data rungs
    P = {s: proj(s, data, S) for s in st}
    swap = {0: 0, 1: 1, 2: 2, 3: 3, 4: 6, 5: 7, 6: 4, 7: 5}            # exchange the data rungs 2 and 3
    ident = {i: i for i in range(8)}
    ok = True
    images = set()
    for perm, sw in ((ident, 0), (swap, 1)):
        for signs in product((0, 1), repeat=2):
            which = {2 * r + 1 for r, sg in zip(data, signs) if sg}    # sign changes of f on chosen data rungs

            def g(x):
                return flip(relabel(x, perm, S), which)

            # an automorphism commuting with the adjoint, permuting the string projectors
            ok = ok and all(dagger(g(P[s])) == g(P[s]) and mul(g(P[s]), g(P[s]), S) == g(P[s]) for s in st)
            image_of = {s: next(t for t in st if P[t] == g(P[s])) for s in st}
            ok = ok and sorted(image_of.values()) == st
            Z = g(Y)
            # g(Y) is again 1/2, 1/4 on the two rungs, up to order and the exchange of on with off
            Fg = {t: s0(mul(Z, P[t], S)) / s0(P[t]) for t in st}
            ok = ok and Z == element_of(Fg, data, S) and is_affine(Fg, 2) and sorted(Fg.values()) == dyadic(2)
            # covariance: the value of g(Y) on the string g(s) is the value of Y on s
            ok = ok and all(Fg[image_of[s]] == y(s) for s in st)
            images.add(tuple(Fg[s] for s in st))
            # so the rule g(Y) on the string g(s) declares what the stored rule declares on s, for each weight
            for p in WEIGHTS:
                ok = ok and all((Fg[image_of[s]] < p) == (y(s) < p) for s in st)
    ok = ok and len(images) == 8
    # in the joint state with the system the two values the rule compares are y(s) and a^2
    a, b = AMPLITUDES[0]
    rho = joint_states(a, b, S)
    ok = ok and all(val(rho[s], Y, S) == y(s) and val(rho[s], on(0, S), S) == F(9, 25) for s in st)
    GA.check("the 8 signed permutations of two data rungs are automorphisms; rule and string move together", ok)
    return ok


def check_reflected_order_rule_is_exact_not_affine_and_declares_other_outcomes():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    premise("synthesis.state-of-a-new-rung-unique-symmetric-extension-is-the-half-weight")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    ok = True
    n = 4
    st = strings(n)
    G4 = {s: gray(s) for s in st}
    Y4 = {s: y(s) for s in st}
    ok = ok and sorted(G4.values()) == dyadic(n) and not is_affine(G4, n) and is_affine(Y4, n)
    ok = ok and exact_at(G4, n, grid(n, WEIGHTS))
    differ = [len(threshold(G4, p) ^ threshold(Y4, p)) for p in WEIGHTS]
    freq = [F(len(threshold(G4, p)), 2 ** n) for p in WEIGHTS]
    ok = ok and differ == [4, 6, 2, 0] and freq == [F(3, 8), F(11, 16), F(3, 16), F(1, 4)]
    # on two data rungs, in the algebra: Z_G = 1/2 on_a + 1/4 (on_a off_b + off_a on_b), a polynomial of degree two
    m = 4
    S = sq(m)
    data = (2, 3)
    G2 = {s: gray(s) for s in strings(2)}
    Z = element_of(G2, data, S)
    parity = add(mul(on(2, S), off(3, S), S), mul(off(2, S), on(3, S), S))
    ok = ok and Z == add(scal(F(1, 2), on(2, S)), scal(F(1, 4), parity))
    # the digits are the class bits of the floors: Z_G = 1/2 (1 - G_1)/2 + 1/4 (1 - G_2)/2, G_k = prod e f
    G1 = mul(e(2), f(2), S)
    G2 = mul(G1, mul(e(3), f(3), S), S)
    ok = ok and Z == add(scal(F(1, 4), sub(sc(1), G1)), scal(F(1, 8), sub(sc(1), G2)))
    P2 = {s: proj(s, data, S) for s in strings(2)}
    ok = ok and all(mul(G2, P2[s], S) == scal(F(-1) ** (s[0] + s[1]), P2[s]) for s in strings(2))
    ok = ok and dagger(Z) == Z
    # it is not in the span of 1, on_a, on_b: it has a component on the blade of all four data generators
    ok = ok and Z.get((4, 5, 6, 7), F(0)) == F(-1, 8)
    Y = add(scal(F(1, 2), on(2, S)), scal(F(1, 4), on(3, S)))
    ok = ok and Y.get((4, 5, 6, 7), F(0)) == 0
    out = []
    for (a, b), p in zip(AMPLITUDES, WEIGHTS):
        rho = joint_states(a, b, S)
        first_G = [s for s in strings(2) if val(rho[s], sub(Z, on(0, S)), S) < 0]
        first_Y = [s for s in strings(2) if val(rho[s], sub(Y, on(0, S)), S) < 0]
        ok = ok and len(first_G) == len(first_Y) == ceil_frac(4 * p)
        out.append((first_G, first_Y))
    ok = ok and out[1] == ([(0, 0), (0, 1), (1, 1)], [(0, 0), (0, 1), (1, 0)])
    ok = ok and all(g == yy for i, (g, yy) in enumerate(out) if i != 1)
    GA.check("the reflected-order rule: exact, not affine, differs from the sign rule on 4, 6, 2, 0 of 16 strings", ok)
    return ok


def check_exact_rules_need_not_be_monotone_nor_see_the_state_only_through_the_weight():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    premise("synthesis.selector-candidates-on-the-tower-integer-states-parity-deterministic-laws")
    ok = True
    n = 4
    st = strings(n)
    comp = {s: y(tuple(1 - b for b in s)) for s in st}
    Y4 = {s: y(s) for s in st}

    def two_branch(p):
        return threshold(Y4, p) if p <= F(1, 2) else threshold(comp, p)

    g = grid(n, WEIGHTS)
    ok = ok and all(len(two_branch(p)) == ceil_frac(p * 2 ** n) for p in g)
    # not monotone: the set at 9/25 is not contained in the set at 16/25
    ok = ok and not two_branch(F(9, 25)) <= two_branch(F(16, 25))
    ok = ok and len(two_branch(F(9, 25)) - two_branch(F(16, 25))) == 5
    # a rule that reads the relative sign of the two amplitudes, through the value of v_1 w_2 + w_2... on the state
    m = 2
    S = sq(m)
    P0 = proj((0, 0), (0, 1), S)
    inter = add(mul(v(0), w(1), S), mul(v(1), w(0), S))               # v_1 w_2 + its adjoint
    ok = ok and dagger(inter) == inter
    seen = []
    for a, b in ((F(3, 5), F(4, 5)), (F(-3, 5), F(4, 5))):
        yv = mul(add(scal(a, v(0)), scal(b, v(1))), P0, S)
        rho = mul(yv, dagger(yv), S)
        p = val(rho, on(0, S), S)
        c = val(rho, inter, S)
        ok = ok and p == F(9, 25) and c == 2 * a * b
        declared = threshold(Y4, p) if c >= 0 else threshold(comp, p)
        seen.append((c, declared))
        ok = ok and F(len(declared), 2 ** n) == F(3, 8)
    ok = ok and [c for c, _ in seen] == [F(24, 25), F(-24, 25)]
    ok = ok and len(seen[0][1] ^ seen[1][1]) == 12 and not (seen[0][1] & seen[1][1])
    GA.check("exact rules exist that are not monotone, and that read the sign of the interference value 24/25", ok)
    return ok


def binomial(n, k):
    out = 1
    for i in range(k):
        out = out * (n - i) // (i + 1)
    return out


def check_rules_symmetric_in_the_rungs_are_never_exact_from_four_rungs_and_still_select():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    ok = True
    # sizes of the sets of strings invariant under permutations of the rungs: sums of distinct binomials
    missing = {}
    for n in range(2, 11):
        bins = [binomial(n, j) for j in range(n + 1)]
        ok = ok and sum(bins) == 2 ** n
        sizes = {0}
        for bn in bins:
            sizes |= {x + bn for x in sizes}
        missing[n] = [x for x in range(2 ** n + 1) if x not in sizes]
        ok = ok and ((3 in missing[n]) == (n >= 4))
    ok = ok and missing[2] == [] and missing[3] == [] and missing[4] == [3, 13]
    ok = ok and [len(missing[n]) for n in (5, 6, 8)] == [12, 20, 140]
    # the stored weight 25/169 on four rungs needs three strings: no symmetric rule has the stored frequency 3/16
    ok = ok and ceil_frac(F(25, 169) * 16) == 3
    # enumerate all 32 symmetric sets on four rungs directly and confirm none has three strings
    st = strings(4)
    for levels in product((0, 1), repeat=5):
        ok = ok and sum(1 for s in st if levels[sum(s)]) != 3
    # the counting rule: first outcome iff fewer than c rungs are on, c chosen with frequency nearest to p
    expected = {
        4: [F(5, 16), F(11, 16), F(1, 16), F(5, 16)],
        8: [F(93, 256), F(163, 256), F(37, 256), F(37, 256)],
        16: [F(26333, 65536), F(39203, 65536), F(6885, 65536), F(14893, 65536)],
    }
    largest = {4: F(3, 8), 8: F(35, 128), 16: F(6435, 32768)}
    for n in (4, 8, 16):
        bins = [binomial(n, j) for j in range(n + 1)]
        cum = [F(sum(bins[:c]), 2 ** n) for c in range(n + 2)]
        top = F(max(bins), 2 ** n)
        ok = ok and top == largest[n]
        got = []
        for p in WEIGHTS:
            c = min(range(n + 2), key=lambda cc: abs(cum[cc] - p - F(1, 8)))
            got.append(cum[c])
            ok = ok and abs(cum[c] - p) <= top / 2
        ok = ok and got == expected[n]
    # the largest binomial weight decreases: ratio (2m + 1)/(2m + 2) from 2m to 2m + 2 rungs
    for mm in range(1, 12):
        ok = ok and F(binomial(2 * mm + 2, mm + 1), 4 ** (mm + 1)) == F(2 * mm + 1, 2 * mm + 2) * F(binomial(2 * mm, mm), 4 ** mm)
    GA.check("symmetric rules: three strings impossible from four rungs on; the counting rule errs by at most half the largest binomial weight", ok)
    return ok
