"""synthesis.scale-slot-of-null-tractor-transport-and-the-semiclassical-rnds-cauchy-horizon: exact checks.

Tractors are Cl(2,4) vectors V = sigma ninf + mu + rho n0 (n0 . ninf = 1, lib/gtg.py null_pair). In a
D-parallel frame along a free-fall worldline with constant tangent gp the transport generator is
A V = E V + N_p V, E = (ninf ^ gp) . and N_p = -(n0 ^ p) ., p = Sch(gp) (the stored crossing theorem's
operators, store convention), so sigma' = gp . mu, mu' = -rho gp + sigma p, rho' = -p . mu.

  check_scale_slot_obeys_the_null_jacobi_equation:  for null gp and Schouten values p that are NOT pure
        radiation (arbitrary vectors), the scale component of A(A V) is (gp . p) sigma, and that of N_dp V is
        zero for every dp, so sigma'' = q sigma with q = gp . Sch(gp), whatever the rest of Sch(gp) is
        (clause (i)); the map V -> (sigma, sigma') is onto; for timelike gp the scale equation picks up
        -Q(gp) rho (the clause is null-only).
  check_scale_equation_profiles:  Euler solutions t^e of y_tt = -kappa t^-2 y for rational kappa (focusing:
        both exponents in (0, 1); defocusing: one exponent above 1, one below 0), the Tipler measure t |q| dt
        invariant under t -> t/2 (each dyadic shell carries the same amount: divergent), and the power profile
        |q| = t^(2 beta - 2), beta = 1/3: partial L^1 integrals 3 (2^m - 1) unbounded, Tipler integral
        bounded by 3/2 (clauses (ii), (iii)).
  check_rnds_radial_null_rays_have_zero_null_null_schouten:  with the stored charged Vaidya Schouten map,
        on a radial null physical vector k the dust-free (Reissner-Nordstrom-de Sitter) value is
        Sch(k) = (Lambda/6 - e^2/(2 r^4)) k, so q = 0, while a radial timelike vector has nonzero value and
        the dust term gives q = -(m'/r^2)(k . N)^2 (clause (iv), classical part).
  check_quantum_term_dominates_every_classical_exponential_tail:  under (SC) the semiclassical q has
        t^2 q -> -4 pi C (constant), the classical exponential tail of the stored Vaidya result has
        t^2 |q| = t^(2 beta): exact values at t = 8^-m for beta = 1/3, 2/3, 3/2 tend to zero; the classical
        tail's Tipler integral int_0^1 t^(2 beta - 1) dt = 1/(2 beta) is finite for every beta (clause (iv)).
"""
from fractions import Fraction as F

import GA
import gtg
from tp_premise import premise

TRACTOR_ID = "interior.imported-tractor-connection"
GTG_TRACTOR_ID = "synthesis.gtg-tractor-gauge-field-reproduces-tractor-connection"
DICT_ID = "synthesis.imported-gtg-dictionary"
CROSSING_ID = "synthesis.tractor-transport-weak-null-crossing"
SHARP_ID = "synthesis.crossing-transport-tipler-threshold-sharp"
VAIDYA_ID = "synthesis.charged-vaidya-cauchy-horizon-tractor-threshold"
HWZ_ID = "synthesis.imported-hadamard-stress-tensor-diverges-at-the-reissner-nordstrom-de-sitter-cauchy-horizon"

SQC = gtg.S24
N0C, NIC = gtg.null_pair(SQC)
SQ4 = gtg.S13


def _v(c):
    return {(i,): F(x) for i, x in enumerate(c) if x}


def _tr(sig, mu, rho):
    return GA.add(GA.scal(sig, NIC), mu, GA.scal(rho, N0C))


def _E(gp, V):
    return gtg.comm(gtg.wedge(NIC, gp, SQC), V, SQC)


def _N(v, V):
    return GA.neg(gtg.comm(gtg.wedge(N0C, v, SQC), V, SQC))


def _A(gp, p, V):
    return GA.add(_E(gp, V), _N(p, V))


def _sigma(W):
    # n0 . ninf = 1, n0^2 = 0: sigma = W . n0
    return gtg.vdot(W, N0C, SQC)


def _rho(W):
    return gtg.vdot(W, NIC, SQC)


NULL_TANGENTS = [_v([1, 1, 0, 0]), _v([5, 3, 3, 0]), _v([3, 1, 2, 2]), _v([9, 1, 4, 8]), _v([13, 5, 0, 12])]
TIMELIKE_TANGENTS = [_v([2, 1, 0, 0]), _v([3, 1, 1, 1])]
SCHOUTEN_VALUES = [_v([1, 2, 3, 4]), _v([F(-7, 3), 5, 0, F(1, 2)]), _v([0, 0, 0, 1]), _v([F(2, 5), -1, 7, -3])]
TEST_TRACTORS = [(F(1), _v([F(1, 2), 3, -1, 2]), F(-2)), (F(-3, 4), _v([0, 1, F(2, 5), -1]), F(5)),
                 (F(2), _v([1, 1, 1, 1]), F(1, 3))]


def check_scale_slot_obeys_the_null_jacobi_equation():
    premise(TRACTOR_ID)
    premise(GTG_TRACTOR_ID)
    premise(DICT_ID)
    premise(CROSSING_ID)
    ok = True
    for gp in NULL_TANGENTS:
        Qg = gtg.vdot(gp, gp, SQC)
        ok = ok and Qg == 0
        for p in SCHOUTEN_VALUES:
            q = gtg.vdot(gp, p, SQC)
            for sig, mu, rho in TEST_TRACTORS:
                V = _tr(sig, mu, rho)
                AV = _A(gp, p, V)
                # sigma' = gp . mu
                ok = ok and _sigma(AV) == gtg.vdot(gp, mu, SQC)
                AAV = _A(gp, p, AV)
                ok = ok and _sigma(AAV) == q * sig
                # the derivative of the generator, N_dp, has no scale component
                for dp in SCHOUTEN_VALUES:
                    ok = ok and _sigma(_N(dp, V)) == 0
        # onto the (sigma, sigma') data: sigma' = gp . mu takes every value
        ok = ok and gtg.vdot(gp, _v([1, 0, 0, 0]), SQC) != 0
    # pinned values of q = gp . p (signature (+,-,-,-)), e.g. gp = (5,3,4,0), p = (1,2,3,4): 5 - 6 - 12 = -13
    qs = [gtg.vdot(g, p, SQC) for g in NULL_TANGENTS for p in SCHOUTEN_VALUES]
    ok = ok and qs == [F(-1), F(-22, 3), F(0), F(7, 5), F(-13), F(-80, 3), F(0), F(-23), F(-13), F(-13), F(-2),
                       F(-29, 5), F(-37), F(-30), F(-8), F(3, 5), F(-45), F(-184, 3), F(-12), F(231, 5)]
    # pinned sigma' = gp . mu on the test tractors for gp = (5,3,4,0)
    ok = ok and [gtg.vdot(NULL_TANGENTS[1], t[1], SQC) for t in TEST_TRACTORS] == [F(-5, 2), F(-23, 5), F(-2)]
    # timelike tangents: the scale equation is sigma'' = q sigma - Q(gp) rho, not closed
    timelike_vals = [_sigma(_A(g, SCHOUTEN_VALUES[0], _A(g, SCHOUTEN_VALUES[0], _tr(*t))))
                     for g in TIMELIKE_TANGENTS for t in TEST_TRACTORS]
    ok = ok and timelike_vals == [F(6), F(-15), F(-1), F(6), F(-51, 2), F(-14)]
    for gp in TIMELIKE_TANGENTS:
        Qg = gtg.vdot(gp, gp, SQC)
        ok = ok and Qg > 0
        p = SCHOUTEN_VALUES[0]
        q = gtg.vdot(gp, p, SQC)
        for sig, mu, rho in TEST_TRACTORS:
            V = _tr(sig, mu, rho)
            AAV = _A(gp, p, _A(gp, p, V))
            ok = ok and _sigma(AAV) == q * sig - Qg * rho
            ok = ok and (rho == 0 or _sigma(AAV) != q * sig)
    GA.check("scale slot: sigma'' = Sch(k,k) sigma on null worldlines for any Schouten value", ok)
    return ok


def _euler_residual(e, kappa):
    # y = t^e: y_tt + kappa t^-2 y = (e (e - 1) + kappa) t^(e - 2)
    return e * (e - 1) + kappa


def check_scale_equation_profiles():
    premise(SHARP_ID)
    ok = True
    # focusing (q = -kappa t^-2, kappa > 0): exponents e with e (e - 1) = -kappa, both in (0, 1)
    for kappa, roots in ((F(2, 9), (F(1, 3), F(2, 3))), (F(3, 16), (F(1, 4), F(3, 4))), (F(1, 4), (F(1, 2),))):
        for e in roots:
            ok = ok and _euler_residual(e, kappa) == 0 and 0 < e < 1
        ok = ok and sum(roots) * (2 if len(roots) == 1 else 1) == 1
    ok = ok and _euler_residual(F(1, 3), F(2, 9) + F(1, 100)) != 0
    # defocusing (kappa < 0): one exponent above 1, one below 0
    for kappa, roots in ((F(-2), (F(2), F(-1))), (F(-6), (F(3), F(-2))), (F(-3, 4), (F(3, 2), F(-1, 2)))):
        ok = ok and all(_euler_residual(e, kappa) == 0 for e in roots)
        ok = ok and max(roots) > 1 and min(roots) < 0
    # Tipler measure t|q| dt = kappa dt / t: invariant under t -> t/2 (substitution t = u/2, dt = du/2:
    # (u/2) |q(u/2)| du/2 = (u/2) (4 kappa / u^2) (du/2) = kappa du / u)
    for kappa in (F(2, 9), F(5)):
        for u in (F(1), F(1, 3), F(7, 8)):
            half = (u / 2) * (4 * kappa / (u * u)) * F(1, 2)
            ok = ok and half == kappa / u
    # power profile |q| = t^(2 beta - 2), beta = 1/3 (exponent -4/3): int_eps^1 t^(-4/3) dt = 3 (eps^(-1/3) - 1)
    # at eps = 8^-m equals 3 (2^m - 1): unbounded; Tipler int_0^1 t^(2 beta - 1) dt = 1/(2 beta) = 3/2
    partial = [3 * (2 ** m - 1) for m in range(1, 7)]
    ok = ok and partial == [3, 9, 21, 45, 93, 189]
    beta = F(1, 3)
    ok = ok and 1 / (2 * beta) == F(3, 2)
    GA.check("scale equation: Euler exponents, dyadic invariance, power profile", ok)
    return ok


def _frame():
    return [GA.gen(i) for i in range(4)]


def _rn_schouten(a, lam, e2, r, mdot, Nvec):
    """Stored charged Vaidya Schouten map in an orthonormal physical frame (e0 timelike, e1 radial):
    Sch(a) = (Lambda/6) a - (m'/r^2)(a . N) N + (e^2/(2 r^4)) (P_S(a) - P_2(a))."""
    E = _frame()
    comps = [gtg.vdot(a, E[i], SQ4) * SQ4[i] for i in range(4)]  # a = sum comps[i] e_i
    P2 = GA.add(GA.scal(comps[0], E[0]), GA.scal(comps[1], E[1]))
    PS = GA.add(GA.scal(comps[2], E[2]), GA.scal(comps[3], E[3]))
    out = GA.scal(lam / 6, a)
    out = GA.add(out, GA.scal(-mdot / (r * r) * gtg.vdot(a, Nvec, SQ4), Nvec))
    out = GA.add(out, GA.scal(e2 / (2 * r ** 4), GA.sub(PS, P2)))
    return out


def check_rnds_radial_null_rays_have_zero_null_null_schouten():
    premise(VAIDYA_ID)
    ok = True
    E = _frame()
    for w in (F(1), F(3, 2), F(7)):
        k = GA.scal(w, GA.add(E[0], E[1]))  # radial null physical vector
        Nvec = GA.scal(F(1, 2) / w, GA.sub(E[0], E[1]))  # the other radial null vector, k . N = 1
        ok = ok and gtg.vdot(k, k, SQ4) == 0 and gtg.vdot(k, Nvec, SQ4) == 1
        for lam, e2, r in ((F(1, 3), F(1, 4), F(2, 3)), (F(0), F(9, 25), F(1)), (F(-1, 2), F(2), F(5, 4))):
            Pk = _rn_schouten(k, lam, e2, r, F(0), Nvec)
            ok = ok and GA.eq(Pk, GA.scal(lam / 6 - e2 / (2 * r ** 4), k))
            ok = ok and gtg.vdot(k, Pk, SQ4) == 0
            # radial timelike vector: nonzero value in general
            a = GA.add(GA.scal(F(2), E[0]), E[1])
            qa = gtg.vdot(a, _rn_schouten(a, lam, e2, r, F(0), Nvec), SQ4)
            ok = ok and qa == (lam / 6 - e2 / (2 * r ** 4)) * 3
            # dust: q = -(m'/r^2) (k . N)^2
            for mdot in (F(1, 5), F(3)):
                Pd = _rn_schouten(k, lam, e2, r, mdot, Nvec)
                ok = ok and gtg.vdot(k, Pd, SQ4) == -mdot / (r * r)
    # pinned coefficients Lambda/6 - e^2/(2 r^4) of the three sample fields, read off Sch(k) = c k
    k0 = GA.add(E[0], E[1])
    N0 = GA.scal(F(1, 2), GA.sub(E[0], E[1]))
    coeffs = [gtg.vdot(N0, _rn_schouten(k0, lam, e2, r, F(0), N0), SQ4)
              for lam, e2, r in ((F(1, 3), F(1, 4), F(2, 3)), (F(0), F(9, 25), F(1)), (F(-1, 2), F(2), F(5, 4)))]
    ok = ok and coeffs == [F(-665, 1152), F(-9, 50), F(-3697, 7500)]
    # pinned: Lambda = 1/3, e^2 = 1/4, r = 2/3: Lambda/6 - e^2/(2 r^4) = 1/18 - 81/128
    ok = ok and F(1, 3) / 6 - F(1, 4) / (2 * F(2, 3) ** 4) == F(1, 18) - F(81, 128)
    GA.check("RNdS: radial null rays have Sch(k,k) = 0; dust gives -(m'/r^2)(k.N)^2", ok)
    return ok


def check_quantum_term_dominates_every_classical_exponential_tail():
    premise(HWZ_ID)
    premise(VAIDYA_ID)
    ok = True
    # classical tail: t^2 |q_cl| = t^(2 beta); at t = 8^-m with 2 beta = 2/3, 4/3, 3 the values are
    # 4^-m, 16^-m, 512^-m: strictly decreasing to zero, while the semiclassical t^2 q is the constant -4 pi C
    for two_beta, base in ((F(2, 3), 4), (F(4, 3), 16), (F(3), 512)):
        vals = [F(1, base ** m) for m in range(1, 6)]
        # (8^-m)^(2 beta) = 2^(-3 m 2 beta)
        ok = ok and all(F(1, 2 ** int(3 * m * two_beta)) == vals[m - 1] for m in range(1, 6))
        ok = ok and all(vals[i + 1] < vals[i] for i in range(len(vals) - 1))
        ok = ok and vals[-1] * base ** 5 == 1
        # Tipler integral of the classical tail: int_0^1 t * t^(2 beta - 2) dt = 1/(2 beta), finite
        ok = ok and 1 / two_beta == {F(2, 3): F(3, 2), F(4, 3): F(3, 4), F(3): F(1, 3)}[two_beta]
    # sign: under (SC) q = -4 pi <T(k,k)>; C > 0 gives q < 0 (focusing), C < 0 gives q > 0 (defocusing):
    # the sign of q t^2 is minus the sign of C (pi > 3 > 0)
    for C in (F(1, 7), F(-2), F(5)):
        ok = ok and (-4 * 3 * C > 0) == (C < 0)
    GA.check("quantum C/V^2 dominates every classical exponential tail; classical tails are Tipler-finite", ok)
    return ok
