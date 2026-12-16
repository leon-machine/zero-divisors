"""The stored record coupling and the phase flows of mode numbers against the unseen form at four modes.

Cl_Q(4,4) of four modes: e_j (square +1) at index j - 1, f_j (square -1) at index 3 + j, j = 1..4; the dagger
sends a blade to its inverse; v_j = (e_j + f_j)/2 creates, w_j = v_j^dagger, on_j = v_j w_j, off_j = w_j v_j,
P_0 = off_1 off_2 off_3 off_4, s_I = v_I P_0; B_- = f1 f2 f3 f4 and tau_c(x) = <(1 + c B_-) x>_0.
With the unit: Cl_Q(5,7), four further generators of signature (1,3) at indices 8..11, I_4 their product.
Fraction arithmetic only.

(i)   the record coupling U = off_1 + on_1 R (modes 1, 2 the system, 3, 4 the record pair) is 1 + (1 - C) T^2 + S T
      with T = on_1 (v_3 w_4 - v_4 w_3); on the atoms of the flag with the system modes turned it gives the
      weights (1 + 2 a b S c)/16, and it carries an atom of the skew flag to the idempotent of s_14 - s_23;
(ii)  the Lie algebra generated over Q by the twelve bivectors of the split and T is all 56 even elements
      antisymmetric for the dagger;
(iii) with the unit, the phase flow of two mode numbers for a quarter period gives (1 +- c)/16 on a rational
      flag, and (1 +- (2CS)^2 c)/16 at a rational angle;
(iv)  for products g of vectors of the eight self-adjoint generators e_j, I_4 f_j the value of the idempotent
      of s_{} + s_1234 on g P_0 g^-1 is at most 1/32; the quartic rotation and the record coupling exceed it;
(v)   three modes: the reversion pairing vanishes on the even block; the trace and states get no negative
      weight from the maps of (i) and (iii).
"""
from fractions import Fraction as F
from itertools import combinations, product

import GA
from tp_premise import premise

ONE = GA.sc(F(1))
HALF = F(1, 2)
FOUR = 4
SQ8 = GA.sig(4, 4)
SQ12 = tuple([1] * 4 + [-1] * 4 + [1] + [-1] * 3)
SQ6 = GA.sig(3, 3)
SIXTEENTH = F(1, 16)

# rational points of the circle (a, b, h) with a^2 + b^2 = h^2
TRIPLES = [(3, 4, 5), (5, 12, 13), (20, 21, 29)]
C_VALUES = [F(2), F(1), F(1, 2), F(-2)]
# vectors of the eight self-adjoint generators: coefficients of e1..e4, then of I_4 f1..I_4 f4
EIGHT_VECTORS = [(1, 0, 0, 0, 1, 0, 0, 0), (1, 2, 0, 0, 0, 1, 0, 1), (0, 1, 1, 0, 2, 0, 1, 0), (1, 0, 0, 1, 0, 0, 1, 1),
                 (1, 0, 0, 0, 0, 0, 0, 0), (3, 0, 0, 0, 4, 0, 0, 0)]
PRODUCTS = [(), (0, 1), (1, 2), (0, 1, 2, 3), (0, 2), (4, 5), (0, 1, 2)]


def prod(sq, *xs):
    out = ONE
    for x in xs:
        out = GA.mul(out, x, sq)
    return out


def dagger(x, sq):
    out = {}
    for b, c in x.items():
        g = len(b)
        s = F(-1) ** (g * (g - 1) // 2)
        for k in b:
            s *= sq[k]
        out[b] = s * c
    return out


def scalar(x):
    return x.get((), F(0))


def modes(count, sq):
    """(e, f, v, w, on, off, P_0) for `count` modes with e at 0..count-1 and f at count..2 count-1."""
    e = [GA.gen(i) for i in range(count)]
    f = [GA.gen(count + i) for i in range(count)]
    v = [GA.scal(HALF, GA.add(e[i], f[i])) for i in range(count)]
    w = [dagger(x, sq) for x in v]
    on = [prod(sq, v[i], w[i]) for i in range(count)]
    off = [prod(sq, w[i], v[i]) for i in range(count)]
    return e, f, v, w, on, off, prod(sq, *off)


def tau(sq, bminus, c, x):
    return scalar(prod(sq, GA.add(ONE, GA.scal(c, bminus)), x))


def is_even(x):
    return all(len(b) % 2 == 0 for b in x)


def record_generator(sq, v, w, on):
    """T = on_1 (v_3 w_4 - v_4 w_3)."""
    return prod(sq, on[0], GA.sub(prod(sq, v[2], w[3]), prod(sq, v[3], w[2])))


def rotation(sq, t, cos, sin):
    """1 + (1 - cos) T^2 + sin T, for T with T^3 = -T."""
    return GA.add(ONE, GA.scal(1 - cos, prod(sq, t, t)), GA.scal(sin, t))


def check_stored_record_coupling_carries_a_flag_atom_to_a_pattern_and_its_complement():
    premise("synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    sq = SQ8
    e, f, v, w, on, off, p0 = modes(FOUR, sq)
    bminus = prod(sq, *f)
    t = record_generator(sq, v, w, on)
    ok = dagger(t, sq) == GA.neg(t) and prod(sq, t, t, t) == GA.neg(t) and is_even(t)
    values = {}
    for (a, b, h) in TRIPLES:
        cos, sin = F(a, h), F(b, h)
        # the coupling in the form of the stored theorem: off_1 + on_1 ((1 - Pi) + cos Pi + sin (v3 w4 - v4 w3))
        pi = GA.add(prod(sq, on[2], off[3]), prod(sq, off[2], on[3]))
        rot = GA.add(GA.sub(ONE, pi), GA.scal(cos, pi), GA.scal(sin, GA.sub(prod(sq, v[2], w[3]), prod(sq, v[3], w[2]))))
        u_stored = GA.add(off[0], prod(sq, on[0], rot))
        u = rotation(sq, t, cos, sin)
        ok = ok and u == u_stored and prod(sq, u, dagger(u, sq)) == ONE and is_even(u)
        for (a2, b2, h2) in TRIPLES:
            al, be = F(a2, h2), F(b2, h2)
            for (x, y) in ((al, be), (-be, al)):
                psi = prod(sq, GA.add(GA.scal(x, v[0]), GA.scal(y, v[1])), v[2], p0)
                atom = prod(sq, psi, dagger(psi, sq))
                ok = ok and prod(sq, atom, atom) == atom and scalar(atom) == SIXTEENTH
                image = prod(sq, u, atom, dagger(u, sq))
                for c in C_VALUES:
                    ok = ok and tau(sq, bminus, c, atom) == SIXTEENTH
                    ok = ok and tau(sq, bminus, c, image) == (1 + 2 * x * y * sin * c) / 16
                values[(a, h, a2, h2, x > 0)] = tau(sq, bminus, F(2), image)
    # pinned: the stored angles 3/5, 4/5 of the system with the record written in part (3/5, 4/5)
    ok = ok and values[(3, 5, 3, 5, True)] == F(317, 2000) and values[(3, 5, 3, 5, False)] == F(-67, 2000)
    # the record written in full (cos = 0, sin = 1) on the stored system state and on the skew flag
    u = rotation(sq, t, F(0), F(1))
    psi = prod(sq, GA.add(GA.scal(F(3, 5), v[0]), GA.scal(F(4, 5), v[1])), v[2], p0)
    image = prod(sq, u, psi, dagger(psi, sq), dagger(u, sq))
    ok = ok and tau(sq, bminus, F(2), image) == F(73, 400) and tau(sq, bminus, F(-2), image) == F(-23, 400)
    skew = {}
    for sign in (1, -1):
        psi = prod(sq, GA.add(v[0], GA.scal(F(sign), v[1])), v[2], p0)
        atom = GA.scal(HALF, prod(sq, psi, dagger(psi, sq)))
        # an atom of the flag with modes (e1 + e2, f1 + f2), (e1 - e2, f1 - f2), (e3, f3), (e4, f4)
        b1 = GA.scal(HALF, prod(sq, GA.add(e[0], e[1]), GA.add(f[0], f[1])))
        b2 = GA.scal(HALF, prod(sq, GA.sub(e[0], e[1]), GA.sub(f[0], f[1])))
        flag_atom = ONE
        # a mode bivector is 1 on the empty mode and -1 on the occupied one (b = 1 - 2 on)
        for s, b in zip((-sign, sign, -1, 1), (b1, b2, prod(sq, e[2], f[2]), prod(sq, e[3], f[3]))):
            flag_atom = prod(sq, flag_atom, GA.scal(HALF, GA.add(ONE, GA.scal(F(s), b))))
        ok = ok and atom == flag_atom
        image = prod(sq, u, atom, dagger(u, sq))
        y = GA.sub(prod(sq, v[0], v[3], p0), GA.scal(F(sign), prod(sq, v[1], v[2], p0)))
        ok = ok and image == GA.scal(HALF, prod(sq, y, dagger(y, sq)))
        skew[sign] = [tau(sq, bminus, c, image) for c in C_VALUES]
    ok = ok and skew[1] == [F(3, 16), F(1, 8), F(3, 32), F(-1, 16)] and skew[-1] == [F(-1, 16), F(0), F(1, 32), F(3, 16)]
    # the order of the maps: with the split-respecting map g = (e1 - 2 e2)(f1 - 2 f2)/5 (it turns the system
    # modes by (3/5, 4/5)), u g carries the strings (1,0,1,0) and (0,1,1,0) to idempotents of weight
    # (1 +- 24 c/25)/16, while g u carries every one of the sixteen strings to an idempotent of weight 1/16
    g = GA.scal(F(1, 5), prod(sq, GA.sub(e[0], GA.scal(F(2), e[1])), GA.sub(f[0], GA.scal(F(2), f[1]))))
    ok = ok and prod(sq, g, dagger(g, sq)) == ONE and is_even(g)
    ok = ok and prod(sq, g, v[0], dagger(g, sq)) == GA.add(GA.scal(F(3, 5), v[0]), GA.scal(F(4, 5), v[1]))
    ug, gu = prod(sq, u, g), prod(sq, g, u)
    strings = {}
    for bits in product((0, 1), repeat=FOUR):
        p = ONE
        for j, bit in enumerate(bits):
            p = prod(sq, p, on[j] if bit else off[j])
        strings[bits] = p
        ok = ok and tau(sq, bminus, F(2), prod(sq, gu, p, dagger(gu, sq))) == SIXTEENTH
    for bits, p in strings.items():
        val = tau(sq, bminus, F(2), prod(sq, ug, p, dagger(ug, sq)))
        if bits[0] != bits[1] and bits[2] != bits[3]:
            ok = ok and val == (F(73, 400) if bits[0] else F(-23, 400))
        else:
            ok = ok and val == SIXTEENTH
    GA.check("(i) four modes over Q: T = on_1 (v3 w4 - v4 w3) has T^dagger = -T, T^3 = -T; at three rational "
             "angles 1 + (1 - C) T^2 + S T is the stored coupling off_1 + on_1 R and an even unitary; on the atoms "
             "of (x v1 + y v2) v3 P_0 at three turns of the system the weight after it is (1 + 2 x y S c)/16 at four "
             "values of c (317/2000 and -67/2000 at c = 2 pinned); with the record written in full: 73/400 and -23/400 "
             "at c = 2, -2 on the stored system state, the atoms of the skew flag go to the idempotents of "
             "s_14 -+ s_23 with weights 3/16, 1/8, 3/32, -1/16 and -1/16, 0, 1/32, 3/16; composed with a map of "
             "the split, the coupling shows c on four of the sixteen strings in one order (73/400, -23/400) and on none in the other",
             ok)
    return ok


def check_lie_algebra_of_the_coupling_and_the_split_bivectors_is_every_antisymmetric_even_element():
    premise("synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    sq = SQ8
    e, f, v, w, on, off, p0 = modes(FOUR, sq)
    t = record_generator(sq, v, w, on)
    bivectors = ([prod(sq, e[i], e[j]) for i, j in combinations(range(FOUR), 2)]
                 + [prod(sq, f[i], f[j]) for i, j in combinations(range(FOUR), 2)])

    def closure_dimension(generators, cap):
        rows = []

        def reduce_and_add(x):
            x = dict(x)
            for pivot, r in rows:
                if pivot in x:
                    q = x[pivot] / r[pivot]
                    for k, c in r.items():
                        n = x.get(k, F(0)) - q * c
                        if n:
                            x[k] = n
                        else:
                            x.pop(k, None)
            if x:
                rows.append((min(x), x))
                return True
            return False

        elems = [g for g in generators if reduce_and_add(g)]
        i = 0
        while i < len(elems) and len(elems) < cap:
            for j in range(i):
                c = GA.sub(prod(sq, elems[i], elems[j]), prod(sq, elems[j], elems[i]))
                if c and reduce_and_add(c):
                    elems.append(c)
            i += 1
        return len(elems), all(dagger(x, sq) == GA.neg(x) and is_even(x) for x in elems)

    d_split, ok_split = closure_dimension(bivectors, 130)
    d_all, ok_all = closure_dimension(bivectors + [t], 130)
    # the even blades of square -1 (antisymmetric for the dagger), by grade
    counts = {}
    for grade in (2, 4, 6, 8):
        for b in combinations(range(8), grade):
            blade = {b: F(1)}
            if dagger(blade, sq) == GA.neg(blade):
                counts[grade] = counts.get(grade, 0) + 1
    ok = (d_split == 12 and d_all == 56 and ok_split and ok_all
          and counts == {2: 12, 4: 32, 6: 12} and sum(counts.values()) == 56)
    GA.check("(ii) four modes over Q: the twelve bivectors e_i e_j, f_i f_j close on themselves (dimension 12); "
             "with T they generate under commutators a space of dimension 56 of even elements antisymmetric for "
             "the dagger, and the even blades of square -1 number 12 + 32 + 12 = 56, so it is all of them", ok)
    return ok


def unit_setting():
    sq = SQ12
    e, f, v, w, on, off, p0 = modes(FOUR, SQ8)          # indices 0..7 are those of the four modes
    i4 = prod(sq, *[GA.gen(8 + i) for i in range(FOUR)])
    return sq, e, f, v, w, on, off, p0, i4


def check_phase_flow_of_two_mode_numbers_shows_the_form_on_a_rational_flag():
    premise("synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    sq, e, f, v, w, on, off, p0, i4 = unit_setting()
    bminus = prod(sq, *f)
    ok = prod(sq, i4, i4) == GA.neg(ONE) and dagger(i4, sq) == GA.neg(i4)
    ok = ok and all(GA.commutes(i4, x, sq) for x in e + f)
    b = [prod(sq, e[j], f[j]) for j in range(FOUR)]
    # the mode bivector is 1 - 2 on_j, so I_4 b_j generates the phase flow of the number of mode j
    ok = ok and all(b[j] == GA.sub(ONE, GA.scal(F(2), on[j])) for j in range(FOUR))
    u = GA.scal(HALF, prod(sq, GA.add(ONE, prod(sq, i4, b[0])), GA.add(ONE, prod(sq, i4, b[1]))))
    ok = ok and prod(sq, u, dagger(u, sq)) == ONE
    ok = ok and prod(sq, u, e[0], dagger(u, sq)) == GA.neg(prod(sq, i4, f[0]))
    ok = ok and prod(sq, dagger(u, sq), bminus, u) == GA.neg(prod(sq, e[0], e[1], f[2], f[3]))
    # the rational flag with modes (e1, f3), (e2, f4), (e3, f1), (e4, f2)
    bs = [prod(sq, e[0], f[2]), prod(sq, e[1], f[3]), prod(sq, e[2], f[0]), prod(sq, e[3], f[1])]
    plus = minus = 0
    for signs in product((1, -1), repeat=FOUR):
        atom = ONE
        for s, bb in zip(signs, bs):
            atom = prod(sq, atom, GA.scal(HALF, GA.add(ONE, GA.scal(F(s), bb))))
        image = prod(sq, u, atom, dagger(u, sq))
        ok = ok and tau(sq, bminus, F(2), atom) == SIXTEENTH
        val = tau(sq, bminus, F(2), image)
        ok = ok and val in (F(3, 16), F(-1, 16)) and tau(sq, bminus, HALF, image) in (F(3, 32), F(1, 32))
        ok = ok and val == (1 + 2 * signs[0] * signs[1]) * SIXTEENTH
        plus += val == F(3, 16)
        minus += val == F(-1, 16)
    ok = ok and plus == 8 and minus == 8
    # rational angles: (C + S I_4 b1)(C + S I_4 b2) on the atom of all plus signs
    atom = ONE
    for bb in bs:
        atom = prod(sq, atom, GA.scal(HALF, GA.add(ONE, bb)))
    pinned = []
    for (a2, b2, h2) in TRIPLES:
        cos, sin = F(a2, h2), F(b2, h2)
        ut = prod(sq, GA.add(GA.sc(cos), GA.scal(sin, prod(sq, i4, b[0]))), GA.add(GA.sc(cos), GA.scal(sin, prod(sq, i4, b[1]))))
        ok = ok and prod(sq, ut, dagger(ut, sq)) == ONE
        val = tau(sq, bminus, F(2), prod(sq, ut, atom, dagger(ut, sq)))
        ok = ok and val == (1 + (2 * cos * sin) ** 2 * 2) * SIXTEENTH
        pinned.append(val)
    ok = ok and pinned[0] == F(1777, 10000)
    ut = prod(sq, GA.add(GA.sc(F(3, 5)), GA.scal(F(4, 5), prod(sq, i4, b[0]))), GA.add(GA.sc(F(3, 5)), GA.scal(F(4, 5), prod(sq, i4, b[1]))))
    for signs in product((1, -1), repeat=FOUR):
        other = ONE
        for s, bb in zip(signs, bs):
            other = prod(sq, other, GA.scal(HALF, GA.add(ONE, GA.scal(F(s), bb))))
        val = tau(sq, bminus, F(2), prod(sq, ut, other, dagger(ut, sq)))
        ok = ok and val == (1 + signs[0] * signs[1] * F(576, 625) * 2) * SIXTEENTH
    # the elements that commute with B_-: a product of two mode bivectors, and the split bivectors
    ok = ok and GA.commutes(prod(sq, b[0], b[1]), bminus, sq) and GA.anticommutes(b[0], bminus, sq)
    ok = ok and GA.commutes(prod(sq, e[0], e[1]), bminus, sq) and GA.commutes(prod(sq, f[0], f[1]), bminus, sq)
    uq = GA.add(GA.sc(F(3, 5)), GA.scal(F(4, 5), prod(sq, i4, b[0], b[1])))
    ok = ok and prod(sq, uq, dagger(uq, sq)) == ONE and tau(sq, bminus, F(2), prod(sq, uq, atom, dagger(uq, sq))) == SIXTEENTH
    GA.check("(iii) in Cl(5,7): I_4 squares to -1, is anti-self-adjoint and commutes with the mode generators; "
             "b_j = 1 - 2 on_j; u = (1 + I_4 b1)(1 + I_4 b2)/2 is unitary, sends e1 to -I_4 f1 and B_- to "
             "-e1 e2 f3 f4 under the adjoint action; on the sixteen atoms of the flag (e1,f3), (e2,f4), (e3,f1), "
             "(e4,f2) the weights after u at c = 2 are 3/16 on eight and -1/16 on eight (3/32, 1/32 at c = 1/2); at "
             "three rational angles the weight is (1 + 2 (2CS)^2)/16 (1777/10000 at 3, 4, 5), and at (3, 4, 5) it is "
             "(1 + 2 e1 e2 576/625)/16 on all sixteen atoms, e1, e2 the first two signs; a product of two mode "
             "bivectors commutes with B_- and its rotation with the unit keeps the weight 1/16", ok)
    return ok


def check_products_of_vectors_of_the_eight_self_adjoint_generators_stay_at_or_below_one_half():
    premise("synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    sq, e, f, v, w, on, off, p0, i4 = unit_setting()
    gens = e + [prod(sq, i4, x) for x in f]
    ok = all(prod(sq, g, g) == ONE and dagger(g, sq) == g and GA.reverse(g) == g for g in gens)
    ok = ok and all(GA.anticommutes(gens[i], gens[j], sq) for i, j in combinations(range(8), 2))
    full = prod(sq, v[0], v[1], v[2], v[3], p0)
    yplus = GA.add(p0, full)
    piplus = GA.scal(HALF, prod(sq, yplus, dagger(yplus, sq)))
    ok = ok and prod(sq, piplus, piplus) == piplus and scalar(piplus) == SIXTEENTH
    # the reversion pairing: P_0 is null, s_{} + s_1234 is not
    ok = ok and prod(sq, GA.reverse(p0), p0) == {} and prod(sq, GA.reverse(yplus), yplus) != {}
    vectors = []
    for coeffs in EIGHT_VECTORS:
        y = {}
        for c, g in zip(coeffs, gens):
            if c:
                y = GA.add(y, GA.scal(F(c), g))
        vectors.append((y, sum(F(c) * F(c) for c in coeffs)))
    # coefficients of a vector psi = sum_I (a1 + a2 I_4) s_I of the ideal.  The blade e_I (the product of the
    # e_i, i in I) occurs in s_I and in no other s_J (a blade of s_J is odd exactly in the modes of J), so the
    # coefficient is read off that blade and off the blade I_4 e_I
    patterns = [subset for k in range(FOUR + 1) for subset in combinations(range(FOUR), k)]
    basis = {subset: prod(sq, *([v[i] for i in subset] + [p0])) for subset in patterns}
    ok = ok and all(sum(subset in basis[other] for other in patterns) == 1 for subset in patterns)
    lead = {}
    for subset in patterns:
        (blade, sign), = prod(sq, i4, {subset: F(1)}).items()
        lead[subset] = (basis[subset][subset], blade, sign * basis[subset][subset])

    def coefficient(subset, psi):
        c_re, blade_im, c_im = lead[subset]
        return (psi.get(subset, F(0)) / c_re, psi.get(blade_im, F(0)) / c_im)

    def times(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def modulus2(a):
        return a[0] * a[0] + a[1] * a[1]

    quadric_signs = {((), (0, 1, 2, 3)): 1, ((0, 1), (2, 3)): -1, ((0, 2), (1, 3)): 1, ((0, 3), (1, 2)): -1}
    values = []
    for word in PRODUCTS:
        g = ONE
        norm = F(1)
        for k in word:
            g = prod(sq, g, vectors[k][0])
            norm *= vectors[k][1]
        ok = ok and prod(sq, GA.reverse(g), g) == GA.sc(norm) and dagger(g, sq) == GA.reverse(g)
        psi = prod(sq, g, p0)
        phi = {subset: coefficient(subset, psi) for subset in patterns}
        ok = ok and all(phi[subset] == (0, 0) for subset in patterns if len(subset) % 2 != len(word) % 2)
        ok = ok and sum(modulus2(a) for a in phi.values()) == norm                # psi^dagger psi = norm P_0
        q = (F(0), F(0))
        for (s1, s2), sign in quadric_signs.items():
            t12 = times(phi[s1], phi[s2])
            q = (q[0] + sign * t12[0], q[1] + sign * t12[1])
        ok = ok and q == (0, 0)                                                  # null for the reversion pairing
        a = (phi[()][0] + phi[(0, 1, 2, 3)][0], phi[()][1] + phi[(0, 1, 2, 3)][1])
        val = modulus2(a) / (32 * norm)
        ok = ok and 0 <= val <= F(1, 32)
        if word == (0, 1):
            # the same by the algebra, once: the expansion in the s_I, the reversion pairing of g P_0 with
            # itself, the value on g P_0 g^-1
            rebuilt = {}
            for subset in patterns:
                a1, a2 = phi[subset]
                rebuilt = GA.add(rebuilt, GA.scal(a1, basis[subset]), GA.scal(a2, prod(sq, i4, basis[subset])))
            ok = ok and rebuilt == psi
            image = GA.scal(1 / norm, prod(sq, g, p0, GA.reverse(g)))
            ok = ok and prod(sq, GA.reverse(psi), psi) == {} and scalar(prod(sq, piplus, image)) == val
            ok = ok and image == GA.scal(1 / norm, prod(sq, psi, dagger(psi, sq)))
        values.append(val)
    ok = ok and values == [F(1, 32), F(1, 224), F(5, 1568), F(29, 3136), F(1, 56), F(1, 32), F(0)]
    # the functional x -> <(1 - k Pi_+) x>_0 at k = 2: non-negative on these images, negative on Pi_+
    ok = ok and all(SIXTEENTH - 2 * val >= 0 for val in values) and scalar(prod(sq, GA.sub(ONE, GA.scal(F(2), piplus)), piplus)) == F(-1, 16)
    # the quartic rotation exceeds one half: (1 + 2 C S)/32
    t4 = GA.sub(prod(sq, v[0], v[1], v[2], v[3]), prod(sq, w[3], w[2], w[1], w[0]))
    ok = ok and dagger(t4, sq) == GA.neg(t4) and prod(sq, t4, t4, t4) == GA.neg(t4)
    ok = ok and prod(sq, t4, p0) == full and prod(sq, t4, full) == GA.neg(p0)
    ok = ok and prod(sq, t4, t4) == GA.neg(GA.add(prod(sq, *on), p0))
    u4 = rotation(sq, t4, F(3, 5), F(4, 5))
    ok = ok and prod(sq, u4, dagger(u4, sq)) == ONE
    ok = ok and scalar(prod(sq, piplus, u4, p0, dagger(u4, sq))) == F(49, 800)
    # the record coupling reaches the whole of the idempotent of s_14 - s_23 (value 1/16)
    t = record_generator(sq, v, w, on)
    u = rotation(sq, t, F(0), F(1))
    psi = prod(sq, GA.add(v[0], v[1]), v[2], p0)
    atom = GA.scal(HALF, prod(sq, psi, dagger(psi, sq)))
    y = GA.sub(prod(sq, v[0], v[3], p0), prod(sq, v[1], v[2], p0))
    pi14 = GA.scal(HALF, prod(sq, y, dagger(y, sq)))
    ok = ok and scalar(prod(sq, pi14, u, atom, dagger(u, sq))) == SIXTEENTH
    # and that idempotent is the image of Pi_- or Pi_+ under the product e1 e4 of two of the eight generators
    yminus = GA.sub(p0, full)
    piminus = GA.scal(HALF, prod(sq, yminus, dagger(yminus, sq)))
    flip = prod(sq, e[0], e[3])
    moved = prod(sq, flip, piminus, GA.reverse(flip))
    moved2 = prod(sq, flip, piplus, GA.reverse(flip))
    ok = ok and pi14 == moved2 and pi14 != moved
    turn = prod(sq, gens[0], gens[4])                                          # e1 (I_4 f1) = I_4 b_1
    ok = ok and prod(sq, turn, piplus, GA.reverse(turn)) == piminus and prod(sq, GA.reverse(turn), turn) == ONE
    # the reverse of an atom of a flag is the opposite atom, so the vectors of an atom are null
    b1 = GA.scal(HALF, prod(sq, GA.add(e[0], e[1]), GA.add(f[0], f[1])))
    b2 = GA.scal(HALF, prod(sq, GA.sub(e[0], e[1]), GA.sub(f[0], f[1])))
    flag = (b1, b2, prod(sq, e[2], f[3]), prod(sq, e[3], f[2]))
    for signs in product((1, -1), repeat=FOUR):
        at = ONE
        opp = ONE
        for s, bb in zip(signs, flag):
            at = prod(sq, at, GA.scal(HALF, GA.add(ONE, GA.scal(F(s), bb))))
            opp = prod(sq, opp, GA.scal(HALF, GA.add(ONE, GA.scal(F(-s), bb))))
        ok = ok and GA.reverse(at) == opp and prod(sq, GA.reverse(at), at) == {}
    GA.check("(iv) in Cl(5,7): the eight elements e_j, I_4 f_j are self-adjoint, of square 1, anticommuting and "
             "fixed by the reversion; P_0 is null for the reversion pairing and s_{} + s_1234 is not; for seven "
             "products g of six sample vectors, g~ g is the product of the squares, g P_0 has squared norm that "
             "product and is null (the quadric of its sixteen coefficients, read off the blades e_I and I_4 e_I, "
             "vanishes; for one product of two vectors the expansion and the pairing also by the algebra), and the value of the idempotent of s_{} + s_1234 on g P_0 g^-1 is 1/32, "
             "1/224, 5/1568, 29/3136, 1/56, 1/32 (the phase turn 3 + 4 I_4 e1 f1 of one mode) and 0 "
             "(an odd product), never above 1/32; the functional with density 1 - 2 Pi_+ is non-negative on them and -1/16 on Pi_+; the "
             "quartic element T_4 has T_4^dagger = -T_4, T_4^3 = -T_4, T_4 s_{} = s_1234, T_4 s_1234 = -s_{}, T_4^2 minus the two extreme strings, its "
             "rotation at (3,4,5) is unitary and gives 49/800 and the record coupling gives 1/16 on the idempotent of "
             "s_14 - s_23, which is the image of Pi_+ under e1 e4; Pi_- is the image of Pi_+ under e1 (I_4 f1); the reverse of each of "
             "the sixteen atoms of a skew flag is the opposite atom", ok)
    return ok


def check_three_modes_have_no_pairing_on_the_even_block_and_states_get_no_negative_weight():
    premise("synthesis.flag-sector-weights-at-four-modes-linear-and-blind-to-one-form-per-block")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    sq = SQ6
    e, f, v, w, on, off, p0 = modes(3, sq)
    even = [prod(sq, *([v[i] for i in subset] + [p0])) for k in (0, 2) for subset in combinations(range(3), k)]
    ok = len(even) == 4 and all(prod(sq, GA.reverse(x), y) == {} for x in even for y in even)
    # four modes: the same pairing is not zero on the even block
    sq = SQ8
    e, f, v, w, on, off, p0 = modes(FOUR, sq)
    bminus = prod(sq, *f)
    even4 = {subset: prod(sq, *([v[i] for i in subset] + [p0])) for k in (0, 2, 4) for subset in combinations(range(FOUR), k)}
    pairs = 0
    for s1, x in even4.items():
        for s2, y in even4.items():
            nonzero = prod(sq, GA.reverse(x), y) != {}
            ok = ok and nonzero == (set(s1) | set(s2) == set(range(FOUR)) and not set(s1) & set(s2))
            pairs += nonzero
    ok = ok and len(even4) == 8 and pairs == 8
    top = even4[(0, 1, 2, 3)]
    signs = {s1: (1 if prod(sq, GA.reverse(x), even4[tuple(j for j in range(FOUR) if j not in s1)]) == top else -1)
             for s1, x in even4.items()}
    ok = ok and all(prod(sq, GA.reverse(x), even4[tuple(j for j in range(FOUR) if j not in s1)]) == GA.scal(F(signs[s1]), top)
                    for s1, x in even4.items())
    ok = ok and signs == {(): 1, (0, 1): -1, (0, 2): 1, (0, 3): -1, (1, 2): -1, (1, 3): 1, (2, 3): -1, (0, 1, 2, 3): 1}
    # the trace (c = 0) and the states |c| <= 1 after the record coupling: weights (1 +- c)/16 >= 0
    t = record_generator(sq, v, w, on)
    u = rotation(sq, t, F(0), F(1))
    weights = []
    for sign in (1, -1):
        psi = prod(sq, GA.add(v[0], GA.scal(F(sign), v[1])), v[2], p0)
        image = prod(sq, u, GA.scal(HALF, prod(sq, psi, dagger(psi, sq))), dagger(u, sq))
        weights += [tau(sq, bminus, c, image) for c in (F(0), F(1, 2), F(-1, 2), F(1), F(-1), F(3, 4))]
    ok = ok and min(weights) == 0 and weights[0] == SIXTEENTH and sorted(set(weights)) == [
        F(0), F(1, 64), F(1, 32), F(1, 16), F(3, 32), F(7, 64), F(1, 8)]
    GA.check("(v) three modes: the reversion pairing s_I~ s_J vanishes for all 16 pairs of the four even "
             "vectors; four modes: among the 64 pairs of the eight even vectors it is nonzero exactly on the 8 "
             "pairs of a pattern with its complement, where it is s_1234 with the signs +, -, +, -, -, +, -, + for the "
             "patterns {}, 12, 13, 14, 23, 24, 34, 1234 (equal on a pattern and its complement); after the record coupling the trace has weight 1/16 and "
             "the functionals with c = 1/2, -1/2, 1, -1, 3/4 have weights in {0, 1/64, 1/32, 3/32, 7/64, 1/8}, "
             "none negative", ok)
    return ok


if __name__ == "__main__":
    check_stored_record_coupling_carries_a_flag_atom_to_a_pattern_and_its_complement()
    check_lie_algebra_of_the_coupling_and_the_split_bivectors_is_every_antisymmetric_even_element()
    check_phase_flow_of_two_mode_numbers_shows_the_form_on_a_rational_flag()
    check_products_of_vectors_of_the_eight_self_adjoint_generators_stay_at_or_below_one_half()
    check_three_modes_have_no_pairing_on_the_even_block_and_states_get_no_negative_weight()
    print("failures:", GA.FAILURES)
