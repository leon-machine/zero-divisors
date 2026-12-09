"""Sharpness on an atom as purity; stationary resonances, the symmetric rung and records: exact checks.

Mode algebras Cl_Q(m,m) in the Fock model of lib/fock.py (LSB bitmask basis): v_j is the wedge (creation),
w_j = v_j^dagger the contraction, on_j = v_j w_j, the adjoint of the split is the transpose, and the scalar
part is the trace divided by 2^m. A state is held as its element D of unit trace: omega(x) = tr(D x). By
clause (i) and the companion theorem on mixtures a state is sharp on an atom exactly when D has rank one. The sign changes of clause (iii) are
computed in the blade engine of GA.py on Cl(2,2), signature (1, -1, 1, -1). All arithmetic is exact.
"""
from fractions import Fraction as F
from itertools import product

import GA
import fock
from tp_premise import premise


def proj(v):
    """The atom of a Fock vector: v v^T / <v, v>."""
    return fock.msc(F(1) / fock.braket(v, v), fock.ket_bra(v, v))


def val(D, X):
    return fock.trace(fock.mm(D, X)) if D and X else F(0)


def rank(M, d):
    return GA.mat_rank(fock.to_dense(M, d))


def signature(M, d):
    return GA.congruence_signature(fock.to_dense(M, d))


def vac():
    return {0: F(1)}


def create(rungs):
    v = vac()
    for k in reversed(rungs):
        v = fock.cre_on(k, v)
    return v


def generator(m):
    """K = sum_j (j + 1/2) on_j, the stored weights in units of the surface gravity."""
    return fock.madd(*[fock.msc(F(2 * j + 1, 2), fock.num(j, m)) for j in range(m)])


def levels(m, first=0):
    """Values of 2K on the occupation strings, with the strings at each value; mode j has weight first + j + 1/2."""
    out = {}
    for s in range(2 ** m):
        e = sum(2 * (first + j) + 1 for j in range(m) if (s >> j) & 1)
        out[e] = out.get(e, []) + [s]
    return out


def check_fock_model_carries_the_mode_algebra_and_the_vacuum_projector_is_an_atom():
    premise("tower.ladder-pairs-satisfy-car-vectors")
    premise("tower.fock-module-one-qubit-per-rung")
    premise("synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional")
    premise("synthesis.mixtures-of-sharp-states-and-what-conditioning-on-a-record-leaves-sharp")
    premise("synthesis.restrictions-of-sharp-states-and-the-partner-modes-a-mixture-needs")
    m, d = 2, 4
    sq = tuple([1, -1] * m)
    gens = fock.fock_generators([(2 * j, 2 * j + 1) for j in range(m)], sq)
    ok = fock.clifford_ok(gens, sq, d)
    for j in range(m):                                # v_j is the wedge, w_j the contraction, dagger the transpose
        vj = fock.msc(F(1, 2), fock.madd(gens[2 * j], gens[2 * j + 1]))
        wj = fock.msc(F(1, 2), fock.msub(gens[2 * j], gens[2 * j + 1]))
        ok = ok and fock.meq(vj, fock.cre(j, m)) and fock.meq(wj, fock.ann(j, m)) and fock.meq(fock.dag(vj), wj)
    P0 = proj(vac())                                  # product of the off tests
    off = fock.mm(*[fock.msub(fock.eye(d), fock.num(j, m)) for j in range(m)])
    ok = ok and fock.meq(P0, off) and fock.trace(P0) == 1
    for i in range(d):                                # corner of the vacuum projector is its multiples
        for j in range(d):
            X = {(i, j): F(1)}
            ok = ok and fock.meq(fock.mm(P0, X, P0), fock.msc(val(P0, X), P0))
    # a mixture of three atoms with weights 1/2, 1/3, 1/6 has rank three: it is not the functional of an atom
    y1 = {0: F(1), 3: F(2)}
    y2 = {1: F(1), 2: F(1), 0: F(1)}
    y3 = {2: F(3), 3: F(-1)}
    D = fock.madd(fock.msc(F(1, 2), proj(y1)), fock.msc(F(1, 3), proj(y2)), fock.msc(F(1, 6), proj(y3)))
    ok = ok and fock.trace(D) == 1 and rank(D, d) == 3 and signature(D, d) == (3, 0, 1)
    ok = ok and val(D, proj(vac())) == F(19, 90) and rank(proj(y2), d) == 1
    GA.check("Fock model of Cl(2,2): v the wedge, dagger the transpose, vacuum projector with corner its multiples", ok)
    return ok


def check_faithful_state_is_sharp_on_no_projector_and_has_two_ensembles():
    premise("tower.fock-module-one-qubit-per-rung")
    premise("synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional")
    d = 2
    P_off, P_on = proj({0: F(1)}), proj({1: F(1)})
    D = fock.madd(fock.msc(F(4, 5), P_off), fock.msc(F(1, 5), P_on))
    a, b = {0: F(2), 1: F(1)}, {0: F(2), 1: F(-1)}
    D2 = fock.madd(fock.msc(F(1, 2), proj(a)), fock.msc(F(1, 2), proj(b)))
    ok = fock.meq(D, D2) and signature(D, d) == (2, 0, 0)
    ok = ok and val(proj(a), proj(b)) == F(9, 25)            # the second ensemble's atoms are not orthogonal
    E = proj({0: F(1), 1: F(2)})
    w1 = F(4, 5) * val(P_off, E) + F(1, 5) * val(P_on, E)
    w2 = F(1, 2) * val(proj(a), E) + F(1, 2) * val(proj(b), E)
    ok = ok and w1 == w2 == val(D, E) == F(8, 25)
    best = F(0)
    for p, q in product(range(-6, 7), repeat=2):
        if (p, q) != (0, 0):
            w = val(D, proj({0: F(p), 1: F(q)}))
            ok = ok and F(1, 5) <= w <= F(4, 5)
            best = max(best, w)
    ok = ok and best == F(4, 5)
    GA.check("one mode, weights 4/5 and 1/5: equal to the ensemble 1/2, 1/2 of two atoms of overlap 9/25; no atom above 4/5", ok)
    return ok


def check_symmetric_average_over_the_new_rung_leaves_no_atom():
    premise("synthesis.born-weights-under-positivity-a-state-sharp-on-an-atom-is-its-trace-functional")
    sq = (1, -1, 1, -1)                               # e_1, f_1, e (new), f (new)
    e1, f1, e, f = (GA.gen(i) for i in range(4))
    one = GA.sc(1)

    def mul(*xs):
        out = xs[0]
        for x in xs[1:]:
            out = GA.mul(out, x, sq)
        return out

    def dagger(x):                                    # blade inverse: reverse, then a sign per generator of square -1
        out = {}
        for bl, c in GA.reverse(x).items():
            out[bl] = c * (-1) ** sum(1 for i in bl if sq[i] == -1)
        return out

    def flip(x, idx):                                 # sign change of one generator
        return {bl: (-c if idx in bl else c) for bl, c in x.items()}

    def average(x):                                   # mean over 1, sigma_e, sigma_f, sigma_e sigma_f
        return GA.scal(F(1, 4), GA.add(x, flip(x, 2), flip(x, 3), flip(flip(x, 2), 3)))

    def tau(x):
        return x.get((), F(0))

    half = lambda x: GA.scal(F(1, 2), x)
    v1, w1 = half(GA.add(e1, f1)), half(GA.sub(e1, f1))
    v, w = half(GA.add(e, f)), half(GA.sub(e, f))
    off1, off = mul(w1, v1), mul(w, v)
    P0 = mul(off1, off)                               # vacuum projector of the two rungs
    p_new = mul(f, e)
    ok = GA.eq(dagger(v1), w1) and GA.eq(mul(P0, P0), P0) and tau(P0) == F(1, 4)
    ys = [one, v, v1, mul(v1, v), GA.add(GA.scal(2, one), mul(v1, v)), GA.add(v1, GA.scal(3, v)),
          GA.add(GA.scal(3, one), GA.scal(4, mul(v1, v)), v)]
    # the four parts A, A e, A f, A f e of an element are independent: the 16 blades split 4 + 4 + 4 + 4
    parts = [0, 0, 0, 0]
    for bl in GA.all_blades(4):
        parts[(1 if 2 in bl else 0) + (2 if 3 in bl else 0)] += 1
        fixed = flip({bl: F(1)}, 2) == {bl: F(1)} and flip({bl: F(1)}, 3) == {bl: F(1)}
        ok = ok and fixed == (2 not in bl and 3 not in bl)
    ok = ok and parts == [4, 4, 4, 4]
    purities = []
    for y in ys:
        num = mul(y, P0, dagger(y))
        Pi = GA.scal(F(1) / (4 * tau(num)), num)      # the atom of y, scalar part 1/4
        ok = ok and GA.eq(mul(Pi, Pi), Pi) and GA.eq(dagger(Pi), Pi) and tau(Pi) == F(1, 4)
        S = average(Pi)                               # element of the symmetric functional, times 1/4
        ok = ok and all(i in (0, 1) for bl in S for i in bl) and len(S) >= 2   # it lies in the algebra of the old rung
        ok = ok and tau(S) == F(1, 4) and not GA.eq(mul(S, S), S)     # not an atom: not sharp on an atom
        purities.append(4 * tau(mul(S, S)))
    ok = ok and purities == [F(1, 2), F(1, 2), F(1, 2), F(1, 2), F(17, 50), F(41, 100), F(97, 338)]
    # a projector of the old algebra is never an atom of the new one: its corner holds Pi p, self-adjoint
    for Pi in (off1, half(GA.add(one, e1)), half(GA.add(one, GA.scal(F(3, 5), e1), GA.scal(F(4, 5), mul(f1, e1))))):
        ok = ok and GA.eq(mul(Pi, Pi), Pi) and GA.eq(dagger(Pi), Pi)
        s = mul(Pi, p_new)
        ok = ok and GA.eq(mul(Pi, s, Pi), s) and GA.eq(dagger(s), s) and tau(s) == 0 and not GA.is_zero(s)
    GA.check("the mean over both sign changes of the new rung carries seven atoms of two rungs to elements that are no atoms", ok)
    return ok


def check_stationary_states_are_even_and_the_first_resonance_is_at_four_modes():
    premise("tower.fock-module-one-qubit-per-rung")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    dims = []
    ok = True
    for m in range(1, 9):
        lv = levels(m)
        # 2K has the parity of the number of quanta: a coincidence never joins strings of different parity
        for e, strings in lv.items():
            ok = ok and all(fock.popcount(s) % 2 == e % 2 for s in strings)
        ok = ok and max(lv) == m * m
        dims.append(sum(len(strings) ** 2 for strings in lv.values()))
    ok = ok and dims == [2, 4, 8, 18, 48, 138, 428, 1392]
    ok = ok and [len(levels(m)) for m in (3, 4, 5)] == [8, 15, 24]
    ok = ok and [strings for strings in levels(4).values() if len(strings) > 1] == [[6, 9]]
    # a window straddling the sea level, weights -1/2 and +1/2: the empty and the full string coincide at two modes
    straddle = levels(2, first=-1)
    ok = ok and sorted(straddle) == [-1, 0, 1] and straddle[0] == [0, 3]
    ok = ok and sum(len(strings) ** 2 for strings in straddle.values()) == 6
    ok = ok and all(fock.popcount(s) % 2 == e % 2 for e, strings in levels(5, first=-2).items() for s in strings)
    # the resonant atom is not quasi-free: its pair value <on_0 on_3> is 1/2, not the product 1/4 of a product state
    m, d = 4, 16
    K = generator(m)
    count = 0                                          # the commutant of K, on matrix units
    for i in range(d):
        for j in range(d):
            if fock.is_zero(fock.comm(K, {(i, j): F(1)})):
                count += 1
    ok = ok and count == 18
    psi = fock.vadd(create([0, 3]), create([1, 2]))    # (v_0 v_3 + v_1 v_2) on the vacuum
    ok = ok and psi == {9: F(1), 6: F(1)}
    D = proj(psi)
    ok = ok and fock.is_zero(fock.comm(K, D)) and fock.is_even_op(D, m) and rank(D, d) == 1
    blocks = fock.madd(*[fock.mm(proj({s: F(1)}), D, proj({s: F(1)})) for s in range(d)])
    O = fock.madd(fock.ket_bra({9: F(1)}, {6: F(1)}), fock.ket_bra({6: F(1)}, {9: F(1)}))
    # O = v_0 v_3 w_2 w_1 + its adjoint
    O2 = fock.mm(fock.cre(0, m), fock.cre(3, m), fock.ann(2, m), fock.ann(1, m))
    ok = ok and fock.meq(O, fock.madd(O2, fock.dag(O2)))
    ok = ok and val(D, O) == 1 and val(blocks, O) == 0 and not fock.meq(blocks, D)
    ok = ok and [val(D, fock.num(j, m)) for j in range(m)] == [F(1, 2)] * 4
    ok = ok and val(D, fock.mm(fock.num(0, m), fock.num(3, m))) == F(1, 2) and val(D, fock.mm(fock.num(0, m), fock.num(1, m))) == 0
    GA.check("stationary states are even; commutant of K has dimension 18 at four modes; the resonant atom has interference 1", ok)
    return ok


def check_thermal_product_state_is_faithful_and_has_two_orthogonal_ensembles_at_the_resonance():
    premise("tower.fock-module-one-qubit-per-rung")
    premise("tower.ladder-pairs-satisfy-car-vectors")
    m, d, q = 4, 16, F(1, 2)
    D = {}
    for s in range(d):
        wgt = F(1)
        for j in range(m):
            a = q ** (2 * j + 1)
            wgt *= a / (1 + a) if (s >> j) & 1 else 1 / (1 + a)
        D[(s, s)] = wgt
    K = generator(m)
    ok = fock.trace(D) == 1 and fock.is_zero(fock.comm(K, D)) and signature(D, d) == (16, 0, 0)
    ok = ok and min(D.values()) == F(1, 114939) and D[(6, 6)] == D[(9, 9)] == F(256, 114939)
    plus, minus = {9: F(1), 6: F(1)}, {9: F(1), 6: F(-1)}
    other = fock.madd(fock.msub(D, fock.msc(D[(6, 6)], fock.madd(proj({6: F(1)}), proj({9: F(1)})))),
                      fock.msc(D[(6, 6)], fock.madd(proj(plus), proj(minus))))
    ok = ok and fock.meq(other, D) and val(proj(plus), proj(minus)) == 0
    ok = ok and val(proj(plus), proj({6: F(1)})) == F(1, 2)
    GA.check("thermal product state at q = 1/2: faithful, least weight 1/114939, two orthogonal ensembles at the resonance", ok)
    return ok


def check_record_coupling_with_a_spectator_rung_same_interference_and_conditional_states():
    premise("tower.fock-module-one-qubit-per-rung")
    premise("synthesis.records-of-unbounded-length-on-the-tower-interference-factor-and-limit")
    m, d = 5, 32                                       # rungs 0, 1 system; 2 spectator; 3, 4 the record pair
    al, be = F(3, 5), F(4, 5)
    n = [fock.num(j, m) for j in range(m)]
    I = fock.eye(d)
    Pi = fock.madd(n[3], n[4], fock.msc(-2, fock.mm(n[3], n[4])))          # the pair holds one quantum
    h = fock.msub(fock.mm(fock.cre(3, m), fock.ann(4, m)), fock.mm(fock.cre(4, m), fock.ann(3, m)))
    ops = (lambda k: I, lambda k: fock.cre(k, m), lambda k: fock.ann(k, m), lambda k: n[k])
    ok = True
    ranks = {}
    for c, s in ((F(0), F(1)), (F(3, 5), F(4, 5))):
        R = fock.madd(fock.msub(I, Pi), fock.msc(c, Pi), fock.msc(s, h))
        U = fock.madd(fock.msub(I, n[0]), fock.mm(n[0], R))
        ok = ok and fock.meq(fock.mm(U, fock.dag(U)), I)
        A0, B0 = create([0, 3]), create([1, 3])
        A1, B1 = fock.apply(U, A0), fock.apply(U, B0)
        ok = ok and B1 == B0
        for t in (F(0), F(1, 2), F(1)):
            def state(vec):                            # the spectator has on with weight t, off with weight 1 - t
                return fock.madd(fock.msc(1 - t, proj(vec)), fock.msc(t, proj(fock.cre_on(2, vec))))
            before = state(fock.vadd(fock.vsc(al, A0), fock.vsc(be, B0)))
            after = state(fock.vadd(fock.vsc(al, A1), fock.vsc(be, B1)))
            mix0 = fock.madd(fock.msc(al * al, state(A0)), fock.msc(be * be, state(B0)))
            mix1 = fock.madd(fock.msc(al * al, state(A1)), fock.msc(be * be, state(B1)))
            seen = 0
            for word in product(range(4), repeat=3):   # a basis of the algebra of rungs 0, 1, 2
                X = fock.mm(*[ops[o](k) for o, k in zip(word, (0, 1, 2))])
                i0 = val(before, X) - val(mix0, X)
                i1 = val(after, X) - val(mix1, X)
                ok = ok and i1 == c * i0
                seen += 1 if i0 != 0 else 0
            ok = ok and seen == (2 if t == 0 else 4)   # words with on of the spectator count when its weight is not 0
            if c == 0:
                E = n[4]                               # the record: the pair's quantum has moved to the second rung
                wE = val(after, E)
                cond = fock.msc(F(1) / wE, fock.mm(E, after, E))
                ok = ok and wE == F(9, 25) and val(cond, E) == 1 and val(cond, n[0]) == 1
                ok = ok and val(cond, n[2]) == t and fock.meq(cond, state(A1))
                E2 = n[3]
                cond2 = fock.msc(F(1) / val(after, E2), fock.mm(E2, after, E2))
                ok = ok and val(after, E2) == F(16, 25) and val(cond2, n[1]) == 1
                ranks[t] = (rank(cond, d), rank(cond2, d))
    ok = ok and ranks == {F(0): (1, 1), F(1, 2): (2, 2), F(1): (1, 1)}
    GA.check("record pair with a spectator rung: interference factor c for every weight; conditional states sharp on an atom only at weights 0, 1", ok)
    return ok
