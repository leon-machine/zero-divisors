"""synthesis.tensor-powers-of-a-dying-line-need-boundedly-many-rungs: exact checks.

Paravectors of Cl(0, e-1) and a left ideal of it; the product of paravectors as a map that changes sign
with each factor and never vanishes; the coefficient (Cauchy) product; mod-2 heights of a sum of classes
in a truncated polynomial ring; the quarter-turn square map on L(4,1) in Cl(0,2). Rational arithmetic only.
"""
from fractions import Fraction as Fr
from itertools import combinations

import GA
from tp_premise import premise


def phi(j):
    """Number of i in 1..j with i = 0, 1, 2 or 4 modulo 8."""
    return sum(1 for i in range(1, j + 1) if i % 8 in (0, 1, 2, 4))


def conj(x):
    """Clifford conjugation: reversion composed with the grade involution."""
    return GA.grade_inv(GA.reverse(x))


def paravector(u):
    """a(u) = u_0 + u_1 f_1 + ... + u_m f_m in Cl(0, m), m = len(u) - 1."""
    out = GA.sc(u[0])
    for i in range(1, len(u)):
        out = GA.add(out, GA.scal(u[i], GA.gen(i - 1)))
    return out


def idempotent(m):
    """Greedy product f of (1 + T)/2 over commuting blades T of square +1 whose products are never scalar."""
    sq = GA.sig(1, m - 1)
    chosen, group = [], {(): Fr(1)}
    for b in GA.all_blades(m):
        if not b or GA.blade_mul(b, b, sq)[0] != 1:
            continue
        if not all(GA.commutes({b: Fr(1)}, {c: Fr(1)}, sq) for c in chosen):
            continue
        prods = {}
        clash = False
        for g, s in group.items():
            c, bb = GA.blade_mul(g, b, sq)
            if bb in group or bb in prods:
                clash = True
                break
            prods[bb] = s * c
        if not clash:
            chosen.append(b)
            group.update(prods)
    f = GA.sc(1)
    for b in chosen:
        f = GA.mul(f, GA.add(GA.sc(Fr(1, 2)), {b: Fr(1, 2)}), sq)
    return chosen, f


def ideal_rank(m, f):
    """Dimension of the left ideal Cl(0, m) f, by exact row reduction of the products b f."""
    sq = GA.sig(1, m - 1)
    blades = GA.all_blades(m)
    rows = [GA.basis_vector_of(GA.mul({b: Fr(1)}, f, sq), blades) for b in blades]
    return GA.mat_rank(rows)


SAMPLES = [Fr(3), Fr(-2, 5), Fr(7, 3), Fr(1), Fr(-4), Fr(5, 2), Fr(-1, 7), Fr(2), Fr(9, 4)]


def check_paravector_norm_and_ideal_dimensions():
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    ok = True
    dims = []
    for m in range(1, 10):
        sq = GA.sig(1, m - 1)
        ok = ok and all(GA.eq(GA.mul(GA.gen(i), GA.gen(i), sq), GA.sc(-1)) for i in range(m))
        ok = ok and all(GA.anticommutes(GA.gen(i), GA.gen(j), sq)
                        for i in range(m) for j in range(i + 1, m))
        for shift in range(3):
            u = [SAMPLES[(i + shift) % len(SAMPLES)] for i in range(m + 1)]
            a = paravector(u)
            Qu = sum(c * c for c in u)
            ok = ok and GA.eq(GA.mul(conj(a), a, sq), GA.sc(Qu)) and GA.eq(GA.mul(a, conj(a), sq), GA.sc(Qu))
        chosen, f = idempotent(m)
        ok = ok and GA.eq(GA.mul(f, f, sq), f)
        r = len(chosen)
        ok = ok and f.get((), Fr(0)) == Fr(1, 2 ** r)
        # dimension of Cl f = trace of X -> X f = 2^m <f>_0, checked against exact rank where cheap
        d = (2 ** m) * f.get((), Fr(0))
        if m <= 5:
            ok = ok and ideal_rank(m, f) == d
        ok = ok and d == 2 ** phi(m)
        dims.append(int(d))
    ok = ok and dims == [2, 4, 4, 8, 8, 8, 8, 16, 32]
    # the table d(e), e = m + 1 = 2..9, equals the next power of two at or above e; at e = 10 it does not
    ok = ok and all(2 ** phi(e - 1) == 2 ** (e - 1).bit_length() for e in range(2, 10))
    ok = ok and 2 ** phi(9) == 32 and 2 ** (9).bit_length() == 16
    GA.check("paravectors of Cl(0,m) have conj(a) a = Q(u); left ideal dimensions 2,4,4,8,8,8,8,16,32", ok)
    return ok


def check_product_of_paravectors_is_multi_odd_and_never_zero():
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    ok = True
    pinned = {(3, 3): (Fr(64385884, 245), 4, Fr(-46013, 105)),
              (5, 3): (Fr(1769630581979, 1728720), 16, Fr(-1603, 15)),
              (9, 2): (Fr(68554243503001, 7779240000), 256, Fr(233, 480))}
    for e, N in ((3, 3), (5, 3), (9, 2)):
        m = e - 1
        sq = GA.sig(1, m - 1)
        _, f = idempotent(m)
        us = [[SAMPLES[(i + 2 * t) % len(SAMPLES)] * (t + 1) for i in range(e)] for t in range(N)]

        def Phi(vs):
            out = GA.sc(1)
            for v in vs:
                out = GA.mul(out, paravector(v), sq)
            return GA.mul(out, f, sq)

        P = Phi(us)
        ok = ok and not GA.is_zero(P)
        # conj(Phi) Phi = prod Q(u^t) times conj(f) f, and conj(f) f != 0
        prodQ = Fr(1)
        for v in us:
            prodQ *= sum(c * c for c in v)
        ok = ok and (prodQ, len(P), P.get((), Fr(0))) == pinned[(e, N)]
        lhs = GA.mul(conj(P), P, sq)
        ok = ok and GA.eq(lhs, GA.scal(prodQ, GA.mul(conj(f), f, sq))) and not GA.is_zero(GA.mul(conj(f), f, sq))
        # odd in each factor, and additive in each factor
        for t in range(N):
            flipped = [list(v) for v in us]
            flipped[t] = [-c for c in flipped[t]]
            ok = ok and GA.eq(Phi(flipped), GA.neg(P))
            other = [list(v) for v in us]
            other[t] = [Fr(i - 1, 2) for i in range(e)]
            summed = [list(v) for v in us]
            summed[t] = [us[t][i] + other[t][i] for i in range(e)]
            ok = ok and GA.eq(Phi(summed), GA.add(P, Phi(other)))
        # Phi lies in the left ideal: Phi f = Phi
        ok = ok and GA.eq(GA.mul(P, f, sq), P)
    GA.check("a(u^1)...a(u^N) f is odd and linear in each factor and never zero", ok)
    return ok


def cauchy(u, v):
    out = [Fr(0)] * (len(u) + len(v) - 1)
    for i, a in enumerate(u):
        for j, b in enumerate(v):
            out[i + j] += a * b
    return out


def check_cauchy_product_and_the_two_bounds():
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    ok = True
    u = [Fr(1), Fr(-2), Fr(0), Fr(3, 2)]
    v = [Fr(0), Fr(5), Fr(-1)]
    w = cauchy(u, v)
    ok = ok and len(w) == 6 and w[3 + 2] == u[3] * v[2] and any(w)
    ok = ok and w == [Fr(0), Fr(5), Fr(-11), Fr(2), Fr(15, 2), Fr(-3, 2)]
    ok = ok and cauchy([-c for c in u], v) == [-c for c in w] and cauchy(u, [-c for c in v]) == [-c for c in w]
    # top coefficient argument: the highest nonzero indices i0, j0 give w[i0 + j0] = u[i0] v[j0]
    u2, v2 = [Fr(2), Fr(0), Fr(0)], [Fr(0), Fr(-3), Fr(0), Fr(0)]
    ok = ok and cauchy(u2, v2)[0 + 1] == Fr(-6)
    # the better of the two upper bounds on e(L1 x L2) for e1, e2 in 2..9
    table = {}
    for e1 in range(2, 10):
        for e2 in range(e1, 10):
            table[(e1, e2)] = min(e1 + e2 - 1, 2 ** phi(max(e1, e2) - 1))
    ok = ok and table[(2, 2)] == 2 and table[(3, 3)] == 4 and table[(3, 5)] == 7 and table[(5, 5)] == 8
    ok = ok and table[(2, 9)] == 10 and table[(9, 9)] == 16
    # strictly below e1 + e2 always, so never superadditive on definite sides; at least max(e1, e2)
    ok = ok and all(b < e1 + e2 and b >= e2 for (e1, e2), b in table.items())
    GA.check("Cauchy product nonsingular; e(L1 x L2) <= min(e1 + e2 - 1, d(max e)) < e1 + e2", ok)
    return ok


def height_of_sum(h, N):
    """Least j with (x_1 + ... + x_N)^j = 0 in Z2[x_1..x_N]/(x_i^h)."""
    poly = {tuple([0] * N): 1}
    j = 0
    while poly:
        new = {}
        for mon, c in poly.items():
            for i in range(N):
                if mon[i] + 1 < h:
                    mm = list(mon)
                    mm[i] += 1
                    mm = tuple(mm)
                    new[mm] = (new.get(mm, 0) + c) % 2
        poly = {k: v for k, v in new.items() if v}
        j += 1
    return j


def check_height_of_a_sum_of_classes():
    premise("synthesis.imported-whitney-product-formula-and-projective-space")
    premise("sheaf.imported-real-line-bundles")
    ok = True
    rows = {}
    for h in range(2, 10):
        rows[h] = [height_of_sum(h, N) for N in range(1, 6)]
        c = (h - 1).bit_length()
        ok = ok and rows[h][0] == h
        ok = ok and all(rows[h][N - 1] == 2 ** c for N in range(max(c, 1), 6))
        ok = ok and all(rows[h][N - 1] <= rows[h][N] for N in range(1, 5))
    ok = ok and rows[3] == [3, 4, 4, 4, 4] and rows[5] == [5, 8, 8, 8, 8] and rows[9] == [9, 16, 16, 16, 16]
    # the monomial x_1 x_2^2 ... x_c^(2^(c-1)) has odd multinomial coefficient in (sum x)^(2^c - 1)
    for c in range(1, 5):
        n = 2 ** c - 1
        coeff = 1
        rest = n
        for j in range(c):
            k = 2 ** j
            num = 1
            for t in range(k):
                num = num * (rest - t) // (t + 1)
            coeff *= num
            rest -= k
        ok = ok and rest == 0 and coeff % 2 == 1
    GA.check("height of x_1 + ... + x_N is 2^ceil(log2 h) once N >= ceil(log2 h)", ok)
    return ok


def check_quarter_turn_square_map_on_two_lens_factors():
    premise("synthesis.lens-space-wall-rung-count-sees-the-integral-twist")
    premise("synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial")
    ok = True
    sq = GA.sig(0, 2)
    f1, f2 = GA.gen(0), GA.gen(1)
    blades = [(), (0,), (1,), (0, 1)]

    def element(c):
        return GA.add(*[{b: Fr(x)} for b, x in zip(blades, c) if x])

    def phi_map(z):  # z -> conj(z) f2 z: quadratic, three components
        return GA.mul(GA.mul(conj(z), f2, sq), z, sq)

    def J(z):  # the quarter turn: left multiplication by f1, of order four
        return GA.mul(f1, z, sq)

    zs = [element(c) for c in ([1, 2, -1, 3], [Fr(1, 2), 0, 4, -1], [2, -3, 1, 1], [0, 1, 1, Fr(-5, 3)])]
    ok = ok and GA.eq(J(J(J(J(zs[0])))), zs[0]) and GA.eq(J(J(zs[0])), GA.neg(zs[0]))
    for z in zs:
        p = phi_map(z)
        Qz = sum(c * c for c in GA.basis_vector_of(z, blades))
        ok = ok and p.get((), Fr(0)) == 0 and GA.eq(phi_map(J(z)), GA.neg(p))
        ok = ok and GA.eq(GA.mul(conj(p), p, sq), GA.sc(Qz * Qz))
    # the three components of phi read as a paravector of Cl(0,2) = R + R^2, then multiplied
    def as_paravector(p):
        return paravector([p.get((0,), Fr(0)), p.get((1,), Fr(0)), p.get((0, 1), Fr(0))])

    for z1 in zs:
        for z2 in zs:
            P = GA.mul(as_paravector(phi_map(z1)), as_paravector(phi_map(z2)), sq)
            ok = ok and not GA.is_zero(P)
            ok = ok and GA.eq(GA.mul(as_paravector(phi_map(J(z1))), as_paravector(phi_map(z2)), sq), GA.neg(P))
            ok = ok and GA.eq(GA.mul(as_paravector(phi_map(z1)), as_paravector(phi_map(J(z2))), sq), GA.neg(P))
    GA.check("on L(4,1) x L(4,1) the dying line x dying line sits in a trivial bundle of rank 4", ok)
    return ok


def check_rung_tables():
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    premise("synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial")
    premise("synthesis.imported-whitney-product-formula-and-projective-space")
    premise("synthesis.lens-space-wall-rung-count-sees-the-integral-twist")
    premise("synthesis.definite-side-rung-count-on-the-quarter-turn-lens-wall-of-dimension-five")
    premise("synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line")
    ok = True
    # every side: k >= s, and s of a product is at least s of a factor; on L^5(4)^N, s(L) = 4 (stored)
    s_lens5, e_lens5 = 4, 5
    ok = ok and s_lens5 <= e_lens5 <= 2 ** phi(e_lens5 - 1) == 8
    # projective walls RP^n, e = ht = n + 1: stable count on every side for N >= ceil(log2(n + 1))
    stable = {}
    for n in range(1, 9):
        e = n + 1
        lo = 2 ** (e - 1).bit_length()
        hi = 2 ** phi(e - 1)
        ok = ok and lo == hi
        stable[n] = (e, lo, max((e - 1).bit_length(), 1))
    ok = ok and [stable[n][1] for n in range(1, 9)] == [2, 4, 4, 8, 8, 8, 8, 16]
    ok = ok and [stable[n][2] for n in range(1, 9)] == [1, 2, 2, 3, 3, 3, 3, 4]
    # RP^9: e = 10, window 16 <= k_infinity <= 32
    ok = ok and (2 ** (9).bit_length(), 2 ** phi(9)) == (16, 32)
    # lens walls, definite sides: L(4,1) e = 3 -> window [3, 4]; L^5(4) e = 5 -> [5, 8]
    ok = ok and (3, 2 ** phi(2)) == (3, 4) and (5, 2 ** phi(4)) == (5, 8)
    GA.check("stable rung counts 2,4,4,8,8,8,8,16 on RP^1..RP^8; lens windows [3,4] and [5,8]", ok)
    return ok
