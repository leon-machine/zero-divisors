"""Rotation weight of the slot operators: exact checks in the tower's Clifford engine.

Generators: the conformal base Cl(2,4) is 0 (gamma_0, +), 1, 2, 3 (gamma_1..3, -), 4 (e_plus, +),
5 (e_minus, -); the composite's floor Cl(5,5) is 6..10 (+) and 11..15 (-), with null pairs
v_k = (e_{6+k} + e_{11+k})/2, w_k = (e_{6+k} - e_{11+k})/2 (pairs k = 0, 1, 2; slots k = 3, 4).
Weights: on operators the weight under a base bivector D is read from ad_{D/2} X = (DX - XD)/2, on
values (elements of a left ideal) from left multiplication by D/2. Boost B = gamma_3 gamma_0 (B^2 = 1),
rotation J = gamma_1 gamma_2 (J^2 = -1).
  (i)   floor elements commute with the even base algebra: weight zero;
  (ii)  spectator slots v_k g have the weights of the base vector g, integers; values have halves;
        the rotor of the turn by 2 pi is -1 and its adjoint action is the identity;
  (iii) the blades implementing the floor's grading by conjugation: 64, none in the even base algebra;
  (iv)  the four sign assignments of a candidate univalence on the thirty-two states;
  (v)   two slot modules (one doublet, three doublets) with anomaly-free CPT halvings; bilinears are even.
"""
from fractions import Fraction as F
from itertools import combinations, product

import GA
from GA import add, eq, gen, is_zero, mul, scal, sc, sub
from tp_premise import premise

SQ = tuple([1, -1, -1, -1, 1, -1] + [1] * 5 + [-1] * 5)
BASE = list(range(6))
RUNG = list(range(6, 16))
TOWER_ID = "standard-model.imported-tower-commuting-copies-fock-module"
SPECTATOR_ID = "synthesis.even-slots-need-a-spectator-generator"
CPT_ID = "synthesis.cpt-closure-forces-slot-module-and-chirality"
ANOMALY_ID = "standard-model.imported-anomaly-coefficients"
GRADING_ID = "synthesis.univalence-from-even-stationary-dynamics"
HALF = F(1, 2)


def M(x, y):
    return mul(x, y, SQ)


def comm(x, y):
    return sub(M(x, y), M(y, x))


def acomm(x, y):
    return add(M(x, y), M(y, x))


def prod(xs):
    out = sc(1)
    for x in xs:
        out = M(out, x)
    return out


V = [scal(HALF, add(gen(6 + k), gen(11 + k))) for k in range(5)]
W = [scal(HALF, sub(gen(6 + k), gen(11 + k))) for k in range(5)]
I4 = prod([gen(0), gen(1), gen(2), gen(3)])
BOOST = M(gen(3), gen(0))
TURN = M(gen(1), gen(2))
PF = prod([gen(g) for g in RUNG])


def parity(ks):
    return prod([sub(sc(1), scal(2, M(V[k], W[k]))) for k in ks])


def ad_half(D, X):
    return scal(HALF, comm(D, X))


def check_floor_slot_operators_commute_with_the_even_base_algebra():
    premise(TOWER_ID)
    premise(SPECTATOR_ID)
    ok = True
    car = all(is_zero(acomm(V[i], V[j])) and is_zero(acomm(W[i], W[j]))
              and eq(acomm(V[i], W[j]), sc(1 if i == j else 0)) for i in range(5) for j in range(5))
    bivs = [M(gen(a), gen(b)) for a, b in combinations(BASE, 2)]
    ok = ok and car and len(bivs) == 15
    # every bivector of the conformal base commutes with the ten null vectors of the floor
    ok = ok and sum(1 for D in bivs for x in V + W if is_zero(comm(D, x))) == 150
    # the Klein-twisted slot operators of the stored result (grade 7) too
    GW = parity([0, 1, 2])
    tw = [M(V[k], GW) for k in (3, 4)]
    ok = ok and all(max(len(bl) for bl in t) == 7 and is_zero(ad_half(D, t)) for t in tw for D in bivs)
    # the unit I_4 of the complexified floor commutes with the floor and with the six bivectors of the
    # spacetime algebra; of the fifteen conformal bivectors it commutes with seven and anticommutes with eight
    ok = ok and eq(M(I4, I4), sc(-1)) and all(is_zero(comm(I4, x)) for x in V + W)
    ok = ok and sum(1 for D in bivs if is_zero(comm(I4, D))) == 7
    ok = ok and sum(1 for D in bivs if is_zero(acomm(I4, D))) == 8
    lorentz = [M(gen(a), gen(b)) for a, b in combinations(range(4), 2)]
    ok = ok and len(lorentz) == 6 and all(is_zero(comm(I4, D)) for D in lorentz)
    # so a slot operator x + I_4 y of the complexified floor has weight zero under every Lorentz bivector
    s = add(M(V[3], GW), M(I4, M(W[4], M(V[0], W[0]))))
    ok = ok and all(is_zero(ad_half(D, s)) for D in lorentz) and not is_zero(s)
    GA.check("(i) the fifteen conformal bivectors commute with the ten null vectors of the floor and with the "
             "twisted slot operators; I_4 commutes with the floor and with the six Lorentz bivectors: floor slot "
             "operators have weight zero", ok)
    assert ok
    return ok


def check_spectator_slot_operators_have_the_weights_of_a_vector():
    premise(SPECTATOR_ID)
    ok = True
    ok = ok and eq(M(BOOST, BOOST), sc(1)) and eq(M(TURN, TURN), sc(-1))
    k = add(gen(0), gen(3))
    m = sub(gen(0), gen(3))
    # the stored even slots s = v g with one base generator g: two-level and mutually anticommuting
    s4, s5 = M(V[3], gen(0)), M(V[4], gen(0))
    s4s, s5s = M(gen(0), W[3]), M(gen(0), W[4])
    ok = ok and is_zero(M(s4, s4)) and is_zero(acomm(s4, s5)) and eq(acomm(s4, s4s), sc(1))
    ok = ok and eq(acomm(s5, s5s), sc(1)) and all(len(bl) % 2 == 0 for bl in s4)
    # boost weights of v g: +1 on g = k, -1 on g = m, 0 on the four other base directions
    bw = {}
    for name, g in (("k", k), ("m", m), ("1", gen(1)), ("2", gen(2)), ("4", gen(4)), ("5", gen(5))):
        s = M(V[3], g)
        hits = [c for c in (-2, -1, 0, 1, 2) if eq(scal(2, ad_half(BOOST, s)), scal(c, s))]
        ok = ok and len(hits) == 1
        bw[name] = F(hits[0], 2) if hits else None
    ok = ok and bw == {"k": 1, "m": -1, "1": 0, "2": 0, "4": 0, "5": 0}
    # rotation weights: (ad_{J/2})^2 = -m^2 with m^2 = 1 on g = gamma_1, gamma_2 and 0 on the other four
    rw = []
    for g in BASE:
        s = M(V[3], gen(g))
        a2 = ad_half(BOOST, ad_half(BOOST, s))
        rw.append(1 if eq(a2, scal(-1, s)) else (0 if is_zero(a2) else None))
    ok = ok and rw == [0, 1, 1, 0, 0, 0]
    # values (elements of a left ideal) have half-integer weights: B/2 on (1 + B)/2 is 1/2, (J/2)^2 = -1/4
    lam = scal(HALF, add(sc(1), BOOST))
    ok = ok and eq(M(lam, lam), lam) and eq(scal(4, M(scal(HALF, BOOST), lam)), scal(2, lam))
    ok = ok and eq(scal(4, M(scal(HALF, TURN), scal(HALF, TURN))), sc(-1))
    # the rotor of the half turn squares to -1, the rotor of the turn by 2 pi; its adjoint action is trivial
    r2pi = M(TURN, TURN)
    sample = add(s4, scal(3, M(I4, W[4])), scal(F(2, 7), prod([gen(0), gen(5), gen(9)])))
    ok = ok and eq(r2pi, sc(-1)) and eq(M(M(r2pi, sample), r2pi), sample)
    ok = ok and eq(M(r2pi, lam), scal(-1, lam))
    GA.check("(ii) spectator slots v g have the weights of the vector g (boost +1, -1, 0; rotation 1 or 0), "
             "values have weights 1/2, and the rotor of the turn by 2 pi is -1 with trivial adjoint action", ok)
    assert ok
    return ok


def check_no_rotor_of_the_base_implements_the_grading_of_the_floor():
    premise(SPECTATOR_ID)
    premise(GRADING_ID)

    def signs(bl):
        out = []
        for g in RUNG:
            e = {bl: F(1)}
            if is_zero(comm(e, gen(g))):
                out.append(1)
            else:
                assert is_zero(acomm(e, gen(g)))
                out.append(-1)
        return tuple(out)

    base_blades = [bl for r in range(7) for bl in combinations(BASE, r)]
    floor_blades = [bl for r in range(11) for bl in combinations(RUNG, r)]
    bs = {bl: signs(bl) for bl in base_blades}
    fs = {bl: signs(bl) for bl in floor_blades}
    ok = len(base_blades) == 64 and len(floor_blades) == 1024
    # a base blade acts on the ten floor generators by its parity alone
    ok = ok and all(bs[bl] == tuple([(-1) ** len(bl)] * 10) for bl in base_blades)
    minus = tuple([-1] * 10)
    # a blade of the sixteen generators is (base blade)(floor blade) up to sign; its signs multiply
    impl = [(b, f) for b in base_blades for f in floor_blades
            if tuple(x * y for x, y in zip(bs[b], fs[f])) == minus]
    ok = ok and len(impl) == 64
    odd_base = [(b, f) for b, f in impl if f == ()]
    with_pf = [(b, f) for b, f in impl if f == tuple(RUNG)]
    ok = ok and len(odd_base) == 32 and len(with_pf) == 32
    ok = ok and all(len(b) % 2 == 1 for b, _ in odd_base) and all(len(b) % 2 == 0 for b, _ in with_pf)
    # none of them lies in the even base algebra: its 32 blades all commute with the floor
    even_base = [bl for bl in base_blades if len(bl) % 2 == 0]
    ok = ok and len(even_base) == 32 and not any((b, ()) in impl for b in even_base)
    # inside the floor the grading is conjugation by its pseudoscalar, which squares to +1 here and is
    # the product of the five mode parities (the stored half turn in every mode plane)
    ok = ok and eq(M(PF, PF), sc(1)) and fs[tuple(RUNG)] == minus
    gt = parity(range(5))
    ok = ok and (eq(gt, PF) or eq(gt, scal(-1, PF)))
    ok = ok and all(eq(M(M(PF, x), PF), scal(-1, x)) for x in V + W)
    GA.check("(iii) sixty-four blades implement the floor's grading by conjugation, the odd base blades and the "
             "floor pseudoscalar times the even base blades; no element of the even base algebra does", ok)
    assert ok
    return ok


def check_univalence_assignments_on_the_composite_space():
    premise(CPT_ID)
    ok = True
    # the thirty-two states v_J v_K P0 of the five modes (slots 3, 4; pairs 0, 1, 2) in the floor
    p0 = prod([M(W[k], V[k]) for k in range(5)])
    ok = ok and eq(M(p0, p0), p0)
    gs, gw = parity([3, 4]), parity([0, 1, 2])
    states = []
    for nj in range(3):
        for J in combinations((3, 4), nj):
            for nk in range(4):
                for K in combinations((0, 1, 2), nk):
                    st = p0
                    for k in reversed(K):
                        st = M(V[k], st)
                    for k in reversed(J):
                        st = M(V[k], st)
                    es = 1 if eq(M(gs, st), st) else -1
                    ew = 1 if eq(M(gw, st), st) else -1
                    ok = ok and not is_zero(st) and es == (-1) ** nj and ew == (-1) ** nk
                    states.append((nj, nk, es, ew))
    ok = ok and len(states) == 32
    plus_half = [s for s in states if (s[0] + s[1]) % 2 == 0]
    minus_half = [s for s in states if (s[0] + s[1]) % 2 == 1]
    ok = ok and len(plus_half) == 16 and len(minus_half) == 16
    # a candidate univalence u with u(vacuum) = 1: slot creation of sign a, pair creation of sign b
    table = {}
    for a, b in product((1, -1), repeat=2):
        def u(s):
            return (s[2] if a == -1 else 1) * (s[3] if b == -1 else 1)
        table[(a, b)] = (sum(1 for s in plus_half if u(s) == 1), sum(1 for s in plus_half if u(s) == -1),
                         sum(1 for s in minus_half if u(s) == 1), sum(1 for s in minus_half if u(s) == -1))
    ok = ok and table[(1, 1)] == (16, 0, 16, 0)
    ok = ok and table[(-1, 1)] == (8, 8, 8, 8)
    ok = ok and table[(1, -1)] == (8, 8, 8, 8)
    ok = ok and table[(-1, -1)] == (16, 0, 0, 16)
    # only (1, 1) is constant on all thirty-two states
    ok = ok and [ab for ab, t in table.items() if t[1] == 0 and t[3] == 0] == [(1, 1)]
    GA.check("(iv) of the four sign assignments only the one with slot and pair creation both even gives all "
             "thirty-two states one univalence; odd slots split the particle half 8 to 8 or separate it from "
             "its conjugate half 16 to 16", ok)
    assert ok
    return ok


def anomaly_free_halvings(b, cubic_colour=False):
    """The gauge-commuting CPT halvings of F (x) Lambda W, F = Lambda^0 + b Lambda^1 + Lambda^2, that
    commute with the slot and pair numbers, counted by anomaly freedom of the particle half."""
    weak = {0: 1, 1: 2, 2: 1}
    colour = {0: 1, 1: 3, 2: 3, 3: 1}

    def y(n, k):
        return F(3 * n - 2 * k, 6)

    found = 0
    # conjugate pairs: (0,k) with (2,3-k); the b copies of (1,1) with those of (1,2), of (1,3) with (1,0)
    for c1, c2, c3, c0 in product((0, 1), repeat=4):
        for p in range(b + 1):
            for q in range(b + 1):
                mult = {(0, 0): c0, (2, 3): 1 - c0, (0, 1): c1, (2, 2): 1 - c1, (0, 2): c2, (2, 1): 1 - c2,
                        (0, 3): c3, (2, 0): 1 - c3, (1, 1): p, (1, 2): b - p, (1, 3): q, (1, 0): b - q}
                a3 = sum(mu * weak[n] * y(n, k) for (n, k), mu in mult.items() if k in (1, 2))
                a2 = sum(mu * colour[k] * y(n, k) for (n, k), mu in mult.items() if n == 1)
                a1 = sum(mu * weak[n] * colour[k] * y(n, k) ** 3 for (n, k), mu in mult.items())
                ag = sum(mu * weak[n] * colour[k] * y(n, k) for (n, k), mu in mult.items())
                dim = sum(mu * weak[n] * colour[k] for (n, k), mu in mult.items())
                assert dim == 8 * (1 + b)
                # the cubic colour condition: triplets (k = 1) minus antitriplets (k = 2), weak multiplicity
                c3c = sum(mu * weak[n] * (1 if k == 1 else -1) for (n, k), mu in mult.items() if k in (1, 2))
                if a3 == 0 and a2 == 0 and a1 == 0 and ag == 0 and (c3c == 0 or not cubic_colour):
                    found += 1
    return found


def check_one_and_three_doublets_both_pass_every_field_level_condition():
    premise(CPT_ID)
    premise(ANOMALY_ID)
    ok = True
    # anomaly-free halvings (counted with both lines of the neutral block, c0 = 0, 1, and both signs):
    # four for one doublet and for three, none for two
    counts = {b: anomaly_free_halvings(b) for b in (1, 2, 3)}
    ok = ok and counts == {1: 4, 2: 0, 3: 4}
    # unchanged when the cubic colour condition is added to the four of the stored Fact
    ok = ok and {b: anomaly_free_halvings(b, True) for b in (1, 2, 3)} == {1: 4, 2: 0, 3: 4}
    # graded dimensions: the exterior algebra of one doublet is (1, 2, 1); three doublets give (1, 6, 1)
    dims = {b: (1, 2 * b, 1) for b in (1, 3)}
    ok = ok and sum(dims[1]) == 4 and sum(dims[3]) == 8 and 8 * sum(dims[3]) == 64
    # a bilinear in the odd generators is even: it commutes with the floor's grading element
    bil = [M(x, y) for x in V[:2] + W[3:] for y in V[2:4] + W[:1]]
    ok = ok and len(bil) == 12 and all(is_zero(comm(PF, z)) for z in bil)
    ok = ok and all(is_zero(acomm(PF, x)) for x in V + W)
    GA.check("(v) one doublet and three doublets both admit anomaly-free CPT halvings (four each, none for two "
             "doublets); the modules differ in graded dimension; bilinears in odd generators are even", ok)
    assert ok
    return ok
