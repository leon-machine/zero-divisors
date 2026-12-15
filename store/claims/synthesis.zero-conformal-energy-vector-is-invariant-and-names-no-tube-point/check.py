"""A vector of zero conformal energy is invariant, and the vacuum names no tube point: the exact algebra.

Cl(2,4) in the frame of the stored positivity result: e0, nu (square +1), e1, e2, e3, e- (square -1);
n_inf = nu + e-, n0 = (nu - e-)/2, P_a = a n_inf / 2, Z = e0 nu. P = span(e0, nu) is the positive plane of Z and
Pperp = span(e1, e2, e3, e-).

(i)   For unit u in P with quarter turn u' (u u' = Z) and unit w in Pperp (Q(w) = -1), N(u, w) = u (u' + w)/2 is
      nilpotent, N(u, w) + N(u, -w) = Z, 2 N(u, w) - Z = u w, and N(u, w) = g P_{e0} g^{-1} for a versor g that
      commutes with Z. So Z is, in many ways, a sum of two conjugates of the time translation.
(ii)  The eight products u w (u in {e0, nu}, w in {e1, e2, e3, e-}) are independent, their commutators span the
      seven bivectors commuting with Z, and together they span all fifteen bivectors.
(iii) Z_rho = rho P_{e0} + e0 n0 / rho is the central rotation S_m R_m / Q(y) of the tube point m = I7 rho e0
      (the stored result on tube points as splits, clause (ii) at x = 0: R_m = n0 + rho^2 n_inf / 2,
      S_m = rho e0, Z_m = P_y + y^{-1} n0), the unit bivector of the stored positive plane, and equal to
      (rho/2) e0 I_Lambda at Lambda = 12 / rho^2 (that result's clause (vii) at u = e0: H Z_m = u I_Lambda at
      rho = 2/H); added here: it is the dilation conjugate of Z, two of them with different rho do not commute,
      and the dilation that fixes every vector of zero conformal energy moves the positive plane.
(iv)  Z_rho^2 = -1, so no module of Cl(2,4) has a vector annihilated by Z_rho (no stored result is needed
      for this clause; the oscillator energy of the stored attachment result is a reading, not checked).
Controls: a spacelike w' (Q = +1) gives no nilpotent; a boost in place of Z has no such splitting.
"""
from fractions import Fraction as F
from itertools import combinations

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

SQ = (1, -1, -1, -1, 1, -1)
E0, E1, E2, E3, NU, EM = [gen(i) for i in range(6)]
NINF = add(NU, EM)
N0 = scal(F(1, 2), sub(NU, EM))


def _m(*xs):
    r = GA.sc(F(1))
    for x in xs:
        r = mul(r, x, SQ)
    return r


Z = _m(E0, NU)
P_E0 = scal(F(1, 2), _m(E0, NINF))
K_E0 = _m(E0, N0)


def _comm(a, b):
    return sub(_m(a, b), _m(b, a))


def _conj(v, x):
    """v x v~ / (v v~) for a versor v with scalar v v~."""
    vt = GA.reverse(v)
    lam = _m(v, vt)
    assert set(lam.keys()) <= {()} and lam.get((), 0) != 0
    return scal(1 / lam[()], _m(v, x, vt))


def _biv_coords(x):
    return [x.get(c, F(0)) for c in combinations(range(6), 2)]


def _rank(elems):
    return GA.mat_rank([_biv_coords(x) for x in elems]) if elems else 0


def _is_bivector(x):
    return all(len(k) == 2 for k, c in x.items() if c != 0)


# versors commuting with Z: rotations of P (1 + t Z) and of Pperp (1 + t a b, a, b orthogonal in Pperp)
SAMPLES = [
    (F(0), GA.sc(F(1))),
    (F(1, 2), GA.sc(F(1))),
    (F(0), add(GA.sc(F(1)), _m(EM, E1))),
    (F(1, 3), add(GA.sc(F(1)), scal(F(1, 2), _m(EM, E2)))),
    (F(2), add(GA.sc(F(1)), scal(F(3), _m(EM, E3)))),
    (F(-1, 2), _m(add(GA.sc(F(1)), _m(EM, E1)), add(GA.sc(F(1)), scal(F(1, 2), _m(E1, E2))))),
]


def check_central_rotation_is_a_sum_of_two_conjugates_of_the_time_translation():
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    ok = GA.eq(Z, add(P_E0, K_E0)) and GA.eq(_m(Z, Z), GA.sc(F(-1)))
    seen = 0
    values = []
    for t, s in SAMPLES:
        g = _m(add(GA.sc(F(1)), scal(t, Z)), s)
        ok = ok and GA.eq(_conj(g, Z), Z)
        u, up, w = _conj(g, E0), _conj(g, NU), _conj(g, EM)
        ok = ok and GA.eq(_m(u, up), Z) and GA.eq(_m(w, w), GA.sc(F(-1))) and GA.eq(_m(u, u), GA.sc(F(1)))
        n_plus = scal(F(1, 2), _m(u, add(up, w)))
        n_minus = scal(F(1, 2), _m(u, sub(up, w)))
        ok = ok and GA.eq(n_plus, _conj(g, P_E0))
        ok = ok and GA.is_zero(_m(n_plus, n_plus)) and GA.is_zero(_m(n_minus, n_minus))
        ok = ok and GA.eq(add(n_plus, n_minus), Z)
        ok = ok and GA.eq(sub(scal(F(2), n_plus), Z), _m(u, w))
        ok = ok and _is_bivector(n_plus) and not GA.is_zero(n_plus)
        values.append(n_plus)
        seen += 1
    ok = ok and seen == 6
    # pinned instance: t = 1/2 turns e0 to (3 e0 - 4 nu)/5; with w = e- the nilpotent is
    u = add(scal(F(3, 5), E0), scal(F(-4, 5), NU))
    up = add(scal(F(4, 5), E0), scal(F(3, 5), NU))
    ok = ok and GA.eq(_conj(add(GA.sc(F(1)), scal(F(1, 2), Z)), E0), u)
    ok = ok and GA.eq(values[1], scal(F(1, 2), _m(u, add(up, EM))))
    ok = ok and values[1].get((0, 5), 0) == F(3, 10) and values[1].get((4, 5), 0) == F(-2, 5)
    ok = ok and values[1].get((0, 4), 0) == F(1, 2)
    # the time translation itself, and its partner, the special conformal generator of e0
    ok = ok and GA.eq(values[0], P_E0) and GA.eq(sub(Z, P_E0), K_E0)
    ok = ok and GA.eq(K_E0, scal(F(1, 2), _m(E0, sub(NU, EM))))
    GA.check("Z = N(u, w) + N(u, -w) with N nilpotent, N(u, w) = g P_e0 g~ for a versor g commuting with Z, and "
             "2 N(u, w) - Z = u w, at six rational samples; the instance at t = 1/2 has coefficients 3/10, -2/5, 1/2",
             ok)
    return ok


def check_nilpotent_differences_span_the_boosts_and_generate_every_bivector():
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    boosts = []
    for u, up in ((E0, NU), (NU, scal(F(-1), E0))):
        for w in (E1, E2, E3, EM):
            n = scal(F(1, 2), _m(u, add(up, w)))
            b = sub(scal(F(2), n), Z)
            boosts.append(b)
    ok = len(boosts) == 8 and _rank(boosts) == 8
    ok = ok and all(GA.eq(_m(b, b), GA.sc(F(1))) for b in boosts)
    ok = ok and all(GA.eq(_comm(Z, _comm(Z, b)), scal(F(-4), b)) for b in boosts)
    comms = [_comm(a, b) for a, b in combinations(boosts, 2)]
    ok = ok and all(_is_bivector(c) for c in comms)
    ok = ok and all(GA.is_zero(_comm(Z, c)) for c in comms)
    ok = ok and _rank(comms) == 7
    ok = ok and _rank(boosts + comms) == 15
    # the two commutators the proof names
    ok = ok and GA.eq(_comm(_m(E0, E1), _m(NU, E1)), scal(F(2), Z))
    ok = ok and GA.eq(_comm(_m(E0, E1), _m(E0, E2)), scal(F(2), _m(E2, E1)))
    # the stabiliser of Z alone: seven bivectors, so invariance under Z and the rotations is not the conclusion
    allb = [_m(gen(i), gen(j)) for i, j in combinations(range(6), 2)]
    ok = ok and sum(1 for b in allb if GA.is_zero(_comm(Z, b))) == 7
    GA.check("the eight u w = 2 N(u, w) - Z have rank 8, square +1 and ad(Z)^2 = -4; their commutators commute "
             "with Z and have rank 7; together rank 15; [e0 e1, nu e1] = 2 Z", ok)
    return ok


def _z_rho(rho):
    return add(scal(rho, P_E0), scal(1 / rho, K_E0))


def _dil(r):
    return add(GA.sc(F(1, 2) * (r + 1 / r)), scal(F(1, 2) * (r - 1 / r), _m(EM, NU)))


def check_central_rotations_of_the_tube_points_over_the_origin():
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    premise("synthesis.positive-structure-and-natural-scale-actions-do-not-select-the-almost-einstein-scale")
    premise("synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra")
    ok = True
    for r in (F(1), F(2), F(3, 2), F(1, 3)):
        rho = r * r
        zr = _z_rho(rho)
        # the pinned result's clause (ii) at x = 0, y = rho e0: R_m = X(0) + Q(y) n_inf / 2, S_m = y,
        # Z_m = S_m R_m / Q(y) = P_y + y^{-1} n0 with y^{-1} = y / Q(y)
        y = scal(rho, E0)
        qy = GA.dot(y, y, SQ)
        a = add(N0, scal(qy / 2, NINF))                 # R_m
        ok = ok and qy == rho * rho
        ok = ok and GA.dot(a, a, SQ) == rho * rho and GA.dot(a, E0, SQ) == 0
        ok = ok and GA.eq(zr, scal(1 / qy, _m(y, a)))
        ok = ok and GA.eq(zr, add(scal(F(1, 2), _m(y, NINF)), _m(scal(1 / qy, y), N0)))
        ok = ok and GA.eq(zr, scal(1 / rho, _m(E0, a)))
        ok = ok and GA.eq(_m(zr, zr), GA.sc(F(-1)))
        d = _dil(r)
        ok = ok and GA.eq(_m(d, GA.reverse(d)), GA.sc(F(1)))
        ok = ok and GA.eq(_m(d, Z, GA.reverse(d)), zr)
        ok = ok and GA.eq(_m(d, P_E0, GA.reverse(d)), scal(rho, P_E0))
        lam = F(12) / (rho * rho)                       # the de Sitter field whose clause selects this point
        i_lam = add(NINF, scal(lam / 6, N0))
        hub = F(2) / rho                                # H = 2 / rho_Lambda, H^2 = Lambda / 3 = Q(I_Lambda)
        ok = ok and hub * hub == lam / 3 and GA.dot(i_lam, i_lam, SQ) == lam / 3
        ok = ok and GA.eq(scal(hub, zr), _m(E0, i_lam))  # the pinned result's clause (vii) at u = e0
        ok = ok and GA.eq(zr, scal(rho / 2, _m(E0, i_lam)))
        ok = ok and GA.eq(a, scal(rho * rho / 2, i_lam))
        # the backward component: the same plane with the other orientation
        ok = ok and GA.eq(scal(1 / rho, _m(a, E0)), GA.neg(zr))
    # pinned instances: Lambda = 3/4 gives rho = 4, Lambda = 12 gives rho = 1 (Z itself)
    z4 = _z_rho(F(4))
    ok = ok and GA.eq(z4, add(scal(F(4), P_E0), scal(F(1, 4), K_E0)))
    ok = ok and GA.eq(z4, scal(F(2), _m(E0, add(NINF, scal(F(1, 8), N0)))))
    ok = ok and GA.eq(_z_rho(F(1)), Z)
    c = _comm(z4, Z)
    ok = ok and GA.eq(c, scal(F(4) - F(1, 4), _comm(P_E0, K_E0)))
    ok = ok and GA.eq(_comm(P_E0, K_E0), _m(NU, EM))
    ok = ok and c.get((4, 5), 0) == F(15, 4) and len([k for k, v in c.items() if v != 0]) == 1
    # the dilation generator is none of the seven bivectors commuting with Z
    ok = ok and not GA.is_zero(_comm(Z, _m(EM, NU)))
    ok = ok and GA.eq(_comm(Z, _m(EM, NU)), scal(F(-2), _m(E0, EM)))
    GA.check("Z_rho = rho P_e0 + e0 n0 / rho = S_m R_m / Q(y) = P_y + y^-1 n0 at m = I7 rho e0 = D Z D~, and "
             "H Z_rho = e0 I_Lambda with H = 2/rho, Lambda rho^2 = 12, at rho = 1, 4, 9/4, 1/9; [Z_4, Z] = (15/4) [P_e0, e0 n0] = (15/4) nu e-", ok)
    return ok


def check_no_vector_of_zero_energy_on_a_module_and_controls():
    premise("synthesis.positive-conformal-energy-gives-positive-null-translations")
    ok = True
    for rho in (F(1), F(4), F(9, 4)):
        zr = _z_rho(rho)
        ok = ok and GA.eq(_m(zr, zr), GA.sc(F(-1)))
        # so Z_rho v = 0 forces v = -Z_rho Z_rho v = 0, in the algebra and in every module
    # controls. (a) with a vector w' of square +1 in place of w the element is not nilpotent
    bad = scal(F(1, 2), _m(E0, add(NU, NU)))
    ok = ok and GA.eq(_m(bad, bad), GA.sc(F(-1)))
    # (b) a boost has no splitting into two commuting-plane nilpotents of this kind: e0 e1 squares to +1
    k = _m(E0, E1)
    ok = ok and GA.eq(_m(k, k), GA.sc(F(1)))
    n1 = scal(F(1, 2), _m(E0, add(E1, E2)))
    ok = ok and GA.eq(_m(n1, n1), GA.sc(F(1, 2)))
    # (c) the two nilpotent halves of Z do not commute, so invariance under both is more than under Z
    ok = ok and GA.eq(_comm(P_E0, K_E0), _m(NU, EM)) and not GA.is_zero(_comm(P_E0, K_E0))
    # (d) the centre of the stabiliser of Z: among the seven commuting bivectors only the multiples of Z commute
    allb = [_m(gen(i), gen(j)) for i, j in combinations(range(6), 2)]
    stab = [b for b in allb if GA.is_zero(_comm(Z, b))]
    central = [b for b in stab if all(GA.is_zero(_comm(b, c)) for c in stab)]
    ok = ok and len(stab) == 7 and len(central) == 1 and GA.eq(central[0], Z)
    GA.check("Z_rho^2 = -1 at rho = 1, 4, 9/4; controls: e0 nu squares to -1 (no nilpotent from a positive w'), "
             "e0 (e1 + e2)/2 squares to 1/2, [P_e0, e0 n0] = nu e-, and Z spans the centre of its stabiliser", ok)
    return ok
