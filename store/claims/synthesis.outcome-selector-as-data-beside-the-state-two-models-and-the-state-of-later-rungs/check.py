"""synthesis.outcome-selector-as-data-beside-the-state-two-models-and-the-state-of-later-rungs: exact checks.

Cl_Q(4,4) with generators e_1, f_1, ..., e_4, f_4 (indices 0..7, squares +1, -1), v_j = (e_j + f_j)/2,
w_j = (e_j - f_j)/2, on_j = v_j w_j, off_j = w_j v_j, the adjoint of (P). The system's floor is the first two
rungs (script indices 0, 1), in the state of one quantum with amplitudes a, b; the later rungs are the last two
(script indices 2, 3). A state is held as a density element rho with value <rho x>_0 / <rho>_0. Strings of
four data rungs, where needed, are handled as tuples with exact fractions.
"""
from fractions import Fraction as F
from itertools import combinations, product

import GA
from GA import add, sub, scal, mul, gen, sc
from tp_premise import premise

WEIGHTS = (F(9, 25), F(16, 25), F(25, 169), F(64, 289))
AMPLITUDES = ((F(3, 5), F(4, 5)), (F(4, 5), F(3, 5)), (F(5, 13), F(12, 13)), (F(8, 17), F(15, 17)))
M = 4
S = tuple([1, -1] * M)
SYSTEM = (0, 1)
LATER = (2, 3)


def e(j):
    return gen(2 * j)


def f(j):
    return gen(2 * j + 1)


def v(j):
    return scal(F(1, 2), add(e(j), f(j)))


def w(j):
    return scal(F(1, 2), sub(e(j), f(j)))


def on(j):
    return mul(v(j), w(j), S)


def off(j):
    return mul(w(j), v(j), S)


def blades(idx):
    return [{tuple(c): F(1)} for r in range(len(idx) + 1) for c in combinations(idx, r)]


def dagger(x):
    out = {}
    for b, c in x.items():
        g = len(b)
        out[b] = c * F(-1) ** (g * (g - 1) // 2) * F(-1) ** sum(1 for i in b if i % 2 == 1)
    return out


def flip(x, which):
    return {b: c * F(-1) ** sum(1 for i in b if i in which) for b, c in x.items()}


def relabel(x, perm):
    out = {}
    for blade, coef in x.items():
        prod = sc(coef)
        for i in blade:
            prod = mul(prod, gen(perm[i]), S)
        out = add(out, prod)
    return out


def s0(x):
    return x.get((), F(0))


def is_even(x):
    return all(len(k) % 2 == 0 for k in x)


def proj(bits, rungs):
    P = sc(1)
    for j, b in zip(rungs, bits):
        P = mul(P, on(j) if b else off(j), S)
    return P


def val(rho, x):
    return s0(mul(rho, x, S)) / s0(rho)


def system_vector(a, b):
    return mul(add(scal(a, v(0)), scal(b, v(1))), proj((0, 0), SYSTEM), S)


def rho_system(a, b):
    yv = system_vector(a, b)
    return mul(yv, dagger(yv), S)


def weight_factor(t, j):
    return add(scal(t, on(j)), scal(1 - t, off(j)))


def rho_product(a, b, ts):
    """The product extension Omega_t of the system's state to the later rungs, as a density element."""
    rho = rho_system(a, b)
    for t, j in zip(ts, LATER):
        rho = mul(rho, weight_factor(t, j), S)
    return rho


def strings(n):
    return list(product((0, 1), repeat=n))


def y(s):
    return sum(F(b, 2 ** (k + 1)) for k, b in enumerate(s))


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


SYSTEM_BLADES = blades(range(4))
LATER_BLADES = blades(range(4, 8))
ALL_BLADES = blades(range(8))
TS = ((F(0), F(1)), (F(1, 3), F(3, 4)), (F(1, 2), F(1, 2)), (F(1), F(1)), (F(1, 2), F(1, 5)))


def check_product_extensions_are_states_and_restrict_to_the_floor_state():
    premise("synthesis.state-of-a-new-rung-unique-symmetric-extension-is-the-half-weight")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    a, b = AMPLITUDES[0]
    rs = rho_system(a, b)
    ok = True
    atoms = 0
    for ts in TS:
        rho = rho_product(a, b, ts)
        # restricts to the floor state on every element of the system's floor, and is even
        ok = ok and all(val(rho, B) == val(rs, B) for B in SYSTEM_BLADES) and is_even(rho)
        # the product formula on the strings of the later rungs, and on the blades of the later generators
        for B in SYSTEM_BLADES:
            for s in strings(2):
                wt = F(1)
                for t, bit in zip(ts, s):
                    wt *= t if bit else 1 - t
                ok = ok and val(rho, mul(B, proj(s, LATER), S)) == wt * val(rs, B)
        for L in LATER_BLADES:
            idx = set(next(iter(L)))
            lone = any((2 * j in idx) != (2 * j + 1 in idx) for j in LATER)
            expect = F(0) if lone else F(1)
            if not lone:
                for t, j in zip(ts, LATER):
                    if 2 * j in idx:
                        expect *= -(2 * t - 1)              # e_j f_j = -f_j e_j has the value -(2 t_j - 1)
            ok = ok and val(rho, L) == expect
        # positivity: rho is a mixture, with weights the string weights, of elements z z^dagger
        parts = []
        for s in strings(2):
            wt = F(1)
            for t, bit in zip(ts, s):
                wt *= t if bit else 1 - t
            z = mul(system_vector(a, b), proj(s, LATER), S)
            parts.append(scal(wt, mul(z, dagger(z), S)))
            ok = ok and wt >= 0
        ok = ok and rho == add(*[p for p in parts if p]) and dagger(rho) == rho
        ok = ok and all(val(rho, mul(x, dagger(x), S)) >= 0 for x in ALL_BLADES[::5])
        # sharp on an atom (an idempotent of scalar part 1/16 after normalisation) only for weights 0 and 1
        idem = scal(F(1, 16) / s0(rho), rho)
        is_atom = mul(idem, idem, S) == idem
        ok = ok and (is_atom == all(t in (F(0), F(1)) for t in ts))
        atoms += 1 if is_atom else 0
    ok = ok and atoms == 2 and len(TS) == 5
    GA.check("product extensions with five choices of weights are states restricting to the floor state", ok)
    return ok


def check_symmetric_extension_is_the_one_extension_invariant_under_the_later_sign_changes():
    premise("synthesis.state-of-a-new-rung-unique-symmetric-extension-is-the-half-weight")
    a, b = AMPLITUDES[0]
    later_generators = (4, 5, 6, 7)
    # a functional invariant under each later sign change vanishes on every blade containing a later generator
    fixed = [B for B in ALL_BLADES if all(flip(B, {g}) == B for g in later_generators)]
    ok = len(fixed) == 16 and all(set(next(iter(B))) <= {0, 1, 2, 3} for B in fixed)
    invariant = []
    for ts in TS:
        rho = rho_product(a, b, ts)
        invariant.append(all(flip(rho, {g}) == rho for g in later_generators))
    ok = ok and invariant == [False, False, True, False, False]
    sym = rho_product(a, b, (F(1, 2), F(1, 2)))
    rs = rho_system(a, b)
    ok = ok and sym == scal(F(1, 4), rs)
    # every string of the later rungs has weight 1/4, independently of the floor
    ok = ok and all(val(sym, mul(B, proj(s, LATER), S)) == F(1, 4) * val(rs, B)
                    for B in SYSTEM_BLADES for s in strings(2))
    # covariance of the family: the sign change of f on a later rung carries Omega_t to Omega_(1 - t) there
    r1 = rho_product(a, b, (F(1, 3), F(3, 4)))
    ok = ok and flip(r1, {5}) == rho_product(a, b, (F(2, 3), F(3, 4)))
    ok = ok and flip(r1, {7}) == rho_product(a, b, (F(1, 3), F(1, 4)))
    GA.check("of the product extensions only the symmetric one is fixed by the four later sign changes", ok)
    return ok


def check_string_models_agree_on_the_floor_and_average_to_the_symmetric_model():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    premise("synthesis.sharpness-on-an-atom-is-purity-stationary-resonances-the-symmetric-rung-and-records")
    a, b = AMPLITUDES[0]
    sym = rho_product(a, b, (F(1, 2), F(1, 2)))
    model = {s: rho_product(a, b, tuple(F(x) for x in s)) for s in strings(2)}
    ok = True
    differ = 0
    for B in ALL_BLADES:
        vals = [val(model[s], B) for s in strings(2)]
        ok = ok and sum(vals) / 4 == val(sym, B)
        differ += 1 if any(x != val(sym, B) for x in vals) else 0
    ok = ok and differ == 18
    ok = ok and all(val(model[s], B) == val(sym, B) for s in strings(2) for B in SYSTEM_BLADES)
    # the two values the stored rule compares are values of elements in the string model
    Y = add(scal(F(1, 2), on(2)), scal(F(1, 4), on(3)))
    ok = ok and all(val(model[s], Y) == y(s) and val(model[s], on(0)) == F(9, 25) for s in strings(2))
    declared = [s for s in strings(2) if val(model[s], sub(Y, on(0))) < 0]
    ok = ok and declared == [(0, 0), (0, 1)]
    # separation: each string model is sharp on an atom and moved by a later sign change; the symmetric one neither
    for s in strings(2):
        idem = scal(F(1, 16) / s0(model[s]), model[s])
        ok = ok and mul(idem, idem, S) == idem and s0(idem) == F(1, 16)
        ok = ok and flip(model[s], {5}) == model[(1 - s[0], s[1])] and flip(model[s], {5}) != model[s]
    idem = scal(F(1, 4) / s0(sym), sym)
    ok = ok and mul(idem, idem, S) == idem and s0(idem) == F(1, 4) and flip(sym, {5}) == sym
    GA.check("four string models: equal on the floor, average the symmetric model on all 256 blades, differ on 18", ok)
    return ok


def check_sign_rule_without_a_string_declares_one_outcome_per_state():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    Y = add(scal(F(1, 2), on(2)), scal(F(1, 4), on(3)))
    ok = True
    first = []
    for (a, b), p in zip(AMPLITUDES, WEIGHTS):
        sym = rho_product(a, b, (F(1, 2), F(1, 2)))
        ok = ok and val(sym, Y) == F(3, 8) and val(sym, on(0)) == p
        first.append(val(sym, sub(Y, on(0))) < 0)
    ok = ok and first == [False, True, False, False]
    # for n data rungs the value of Y_n in the symmetric extension is (1 - 2^-n)/2
    ok = ok and all(sum(F(1, 2 ** (k + 1)) * F(1, 2) for k in range(n)) == (1 - F(1, 2 ** n)) / 2 for n in range(1, 9))
    # with a string and the uniform weight the same rule has the frequencies ceil(4 p)/4
    freq = [F(sum(1 for s in strings(2) if y(s) < p), 4) for p in WEIGHTS]
    ok = ok and freq == [F(1, 2), F(3, 4), F(1, 4), F(1, 4)] and all(q == F(ceil_frac(4 * p), 4) for q, p in zip(freq, WEIGHTS))
    GA.check("with the later rungs symmetric and no string the sign rule declares one outcome per state: no, yes, no, no", ok)
    return ok


def check_string_and_allocation_are_not_functions_of_the_state():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    premise("synthesis.reading-rules-with-the-sign-rules-weights-signed-permutations-and-rules-outside-them")
    a, b = AMPLITUDES[0]
    sym = rho_product(a, b, (F(1, 2), F(1, 2)))
    swap = {0: 0, 1: 1, 2: 2, 3: 3, 4: 6, 5: 7, 6: 4, 7: 5}
    # automorphisms that fix the state on every blade
    ok = all(val(flip(sym, {5}), B) == val(sym, B) and val(relabel(sym, swap), B) == val(sym, B) for B in ALL_BLADES)
    ok = ok and flip(sym, {5}) == sym and relabel(sym, swap) == sym
    # and move the string projectors
    ok = ok and all(flip(proj(s, LATER), {5}) == proj((1 - s[0], s[1]), LATER) for s in strings(2))
    ok = ok and all(relabel(proj(s, LATER), swap) == proj((s[1], s[0]), LATER) for s in strings(2))
    # what is declared changes: four data rungs, the four stored weights
    st = strings(4)
    top, rev, other = [], [], []
    for p in WEIGHTS:
        base = {s for s in st if y(s) < p}
        top.append(len(base ^ {s for s in st if y((1 - s[0],) + s[1:]) < p}))
        rev.append(len(base ^ {s for s in st if y(s[::-1]) < p}))
        other.append(len(base ^ {s for s in st if y(s[2:] + s[:2]) < p}))
    ok = ok and top == [12, 10, 6, 8] and rev == [6, 4, 4, 6] and other == OTHER_BLOCK
    # two data rungs: exchanging their order changes the outcome on two of the four strings at 9/25
    two = strings(2)
    ok = ok and [len({s for s in two if y(s) < p} ^ {s for s in two if y(s[::-1]) < p}) for p in WEIGHTS] == [2, 0, 0, 0]
    GA.check("sign changes and permutations of later rungs fix the state and change the declared outcome", ok)
    return ok


OTHER_BLOCK = [4, 4, 4, 6]      # the two halves of the four data rungs exchanged (recorded from the computation)


def check_frequency_of_the_sign_rule_depends_on_the_weights_of_the_later_rungs():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    premise("synthesis.state-of-a-new-rung-unique-symmetric-extension-is-the-half-weight")
    # in the product extension with weight t on each of four data rungs, the first outcome has weight
    # sum over the strings with y(s) < p of t^|s| (1 - t)^(4 - |s|); only t = 1/2 gives ceil(16 p)/16
    st = strings(4)
    table = {}
    for t in (F(1, 2), F(1, 3), F(1, 5)):
        row = []
        for p in WEIGHTS:
            row.append(sum(t ** sum(s) * (1 - t) ** (4 - sum(s)) for s in st if y(s) < p))
        table[t] = row
    ok = table[F(1, 2)] == [F(3, 8), F(11, 16), F(3, 16), F(1, 4)]
    ok = ok and table[F(1, 3)] == THIRD and table[F(1, 5)] == FIFTH
    ok = ok and all(abs(x - p) > F(1, 16) for t in (F(1, 3), F(1, 5)) for x, p in zip(table[t], WEIGHTS))
    # the same in the algebra on two data rungs: the weight of the set declared at 9/25 in Omega_t
    a, b = AMPLITUDES[0]
    for ts, expect in (((F(1, 2), F(1, 2)), F(1, 2)), ((F(1, 3), F(3, 4)), F(2, 3)), ((F(1, 2), F(1, 5)), F(1, 2))):
        rho = rho_product(a, b, ts)
        declared = add(proj((0, 0), LATER), proj((0, 1), LATER))        # the strings with y(s) < 9/25
        ok = ok and val(rho, declared) == expect
    # extensions that are not symmetric and give every string of the two later rungs the weight 1/4
    u1 = e(2)
    u2 = mul(mul(f(2), e(2), S), e(3), S)
    one = sc(1)
    ok = ok and dagger(u1) == u1 and dagger(u2) == u2 and mul(u1, u1, S) == one and mul(u2, u2, S) == one
    ok = ok and mul(u1, u2, S) == mul(u2, u1, S)
    rs = rho_system(a, b)
    pure = mul(rs, scal(F(1, 4), mul(add(one, u1), add(one, u2), S)), S)
    even = mul(rs, scal(F(1, 4), add(one, mul(u1, u2, S))), S)
    sym = rho_product(a, b, (F(1, 2), F(1, 2)))
    for rho, is_ev, sharp, elem in ((pure, False, True, u1), (even, True, False, mul(u1, u2, S))):
        ok = ok and dagger(rho) == rho and all(val(rho, mul(x, dagger(x), S)) >= 0 for x in ALL_BLADES[::5])
        ok = ok and all(val(rho, mul(B, proj(s, LATER), S)) == F(1, 4) * val(rs, B)
                        for B in SYSTEM_BLADES for s in strings(2))
        ok = ok and all(val(rho, B) == val(rs, B) for B in SYSTEM_BLADES)
        ok = ok and is_even(rho) == is_ev and val(rho, elem) == 1 and val(sym, elem) == 0
        idem = scal(F(1, 16) / s0(rho), rho)
        ok = ok and (mul(idem, idem, S) == idem) == sharp
        ok = ok and rho != sym and any(flip(rho, {g}) != rho for g in (4, 5, 6, 7))
        # so the stored rule has its frequencies ceil(4 p)/4 on them as on the symmetric extension
        for p in WEIGHTS:
            declared = add(*[proj(s, LATER) for s in strings(2) if y(s) < p])
            ok = ok and val(rho, declared) == F(ceil_frac(4 * p), 4) == val(sym, declared)
    # among product extensions the uniform weight on the strings forces t = 1/2: the ratio of two string weights
    for t in (F(1, 3), F(1, 5), F(3, 4)):
        rho = rho_product(a, b, (t, F(1, 2)))
        ok = ok and val(rho, proj((1, 0), LATER)) / val(rho, proj((0, 0), LATER)) == t / (1 - t) != 1
    GA.check("frequencies ceil(2^n p)/2^n need only the uniform weight on strings: three product weights fail, a pure and an even state pass", ok)
    return ok


THIRD = [F(16, 27), F(70, 81), F(32, 81), F(4, 9)]         # weight 1/3 on every data rung
FIFTH = [F(96, 125), F(596, 625), F(384, 625), F(16, 25)]   # weight 1/5 on every data rung


def check_thresholds_conditional_on_declared_records_make_a_repeated_test_repeat():
    premise("synthesis.infinite-strings-tail-classes-and-reading-rules-linear-and-not")
    premise("synthesis.reading-rules-with-the-sign-rules-weights-signed-permutations-and-rules-outside-them")
    a, b = AMPLITUDES[0]
    sym = rho_product(a, b, (F(1, 2), F(1, 2)))
    one = sc(1)
    st = strings(4)

    def run(tests, conditional):
        """Declared pairs over all 256 pairs of strings (four rungs for each of two events), stored rule."""
        counts = {}
        for s1 in st:
            for s2 in st:
                Fk = one
                xs = []
                for Ek, sk in zip(tests, (s1, s2)):
                    p = val(sym, mul(Fk, Ek, S)) / val(sym, Fk) if conditional else val(sym, Ek)
                    x = 1 if y(sk) < p else 0
                    xs.append(x)
                    Fk = mul(Fk, Ek if x else sub(one, Ek), S)
                    if val(sym, Fk) <= 0:
                        return None                       # a declared sequence of weight zero: must not happen
                counts[tuple(xs)] = counts.get(tuple(xs), 0) + 1
        return counts

    E = on(0)
    ok = val(sym, E) == F(9, 25) and val(sym, mul(E, on(1), S)) == 0 and val(sym, on(1)) == F(16, 25)
    # the same test twice
    rep = run((E, E), True)
    ok = ok and rep == {(1, 1): 96, (0, 0): 160}
    unc = run((E, E), False)
    ok = ok and unc is None                               # the unconditional rule declares a sequence of weight zero
    plain = {}
    for s1 in st:
        for s2 in st:
            key = (1 if y(s1) < F(9, 25) else 0, 1 if y(s2) < F(9, 25) else 0)
            plain[key] = plain.get(key, 0) + 1
    ok = ok and plain == {(1, 1): 36, (1, 0): 60, (0, 1): 60, (0, 0): 100} and plain[(1, 0)] + plain[(0, 1)] == 120
    # two tests that exclude one another on the state: on_1 and on_2 for one quantum on two rungs
    excl = run((E, on(1)), True)
    ok = ok and excl == {(1, 0): 96, (0, 1): 160}
    both = sum(1 for s1 in st for s2 in st if y(s1) < F(9, 25) and y(s2) < F(16, 25))
    ok = ok and both == 66
    # the other order of the two events: other declared pairs on the same strings, frequencies 11/16 and 5/16
    other = run((on(1), E), True)
    ok = ok and other == {(1, 0): 176, (0, 1): 80}
    # clause (iii)(f): the records "on_1 yes, on_2 no" have weight 9/25; their declared frequency at four rungs
    # is 3/8 with on_1 first and 5/16 with on_2 first, each within m 2^-n = 2/16 of the weight
    weight = val(sym, mul(E, sub(one, on(1)), S))
    f_first = F(excl[(1, 0)], 256)
    f_second = F(other[(0, 1)], 256)
    ok = ok and weight == F(9, 25) and f_first == F(3, 8) and f_second == F(5, 16) and f_first != f_second
    ok = ok and abs(f_first - weight) == F(3, 200) and abs(f_second - weight) == F(19, 400)
    ok = ok and abs(f_first - weight) < F(2, 16) and abs(f_second - weight) < F(2, 16)
    # the product formula for the counts: 6 * 16 and (16 - 11) * 16
    ok = ok and excl[(1, 0)] == ceil_frac(16 * F(9, 25)) * 16 and other[(0, 1)] == (16 - ceil_frac(16 * F(16, 25))) * 16
    GA.check("conditional thresholds: a repeated test repeats on all 256 pairs; frequencies 3/8 and 5/16 in the two orders against 9/25", ok)
    return ok
