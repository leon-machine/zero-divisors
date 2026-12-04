"""Scope of the collapse route to (R): orientation, rigid transport, coupled channels. Exact checks.

Cl(1,3), e_0^2 = +1, e_k^2 = -1, I_4 = e_0 e_1 e_2 e_3. The radial atom: v = (e_0 + e_1)/2, v* = (e_0 - e_1)/2,
sigma = e_0 e_1, K = sigma/2, P_+ = v* v, P_- = v v*, J = e_2 e_3; T(x) = 2<x>_0 - 2 J <J x>_0.

(i)   the one-mode relation of (R), omega(a tau_{t + J' p}(b)) = omega(tau_t(b) a) with tau_t = Ad(exp(J' t K)),
      at a rational point of the circle and Q = e^{p w} rational: it holds exactly at occupation 1/(1 + Q), for
      J' = J and for J' = -J alike; with the radial plane reversed (e_0 -> -e_0) it holds at Q/(1 + Q) instead;
      both reversals reverse I_4; control: flow with J and continuation with -J reverses the period;
(ii)  the stored Dirac channel equation (A Phi + lw gamma^01 Phi gamma_0) I sigma_3 = mf Phi gamma_0, split by the
      left eigenspaces of gamma^0 gamma^1: if the outgoing mover Phi_+ is rigidly transported,
      (d_t + d_r*) Phi_+ = 0, then Phi_- = 0 and Phi_+ = 0 unless lw = mf = 0 (ranks of the two linear maps);
      the displayed pair is checked with its signs on sample multivectors, and against the equation with
      the sphere term written without gamma^0 gamma^1;
(iii) for a unitary two-channel coupling with entries in span{1, I_4} the marginal of the transmitted mode
      has occupation T n_1 + (1 - T) n_2 (+ a cross term for correlated inputs); it is the Fermi-Dirac value
      n_1 exactly when T = 1 or n_2 = n_1; for the in-vacuum (n_2 = 0) and constant T it fits no period.
Exact arithmetic only (Fractions).
"""
from fractions import Fraction as F

import GA
from tp_premise import premise

SQ = GA.sig(1, 3)
ATOM_ID = "synthesis.transverse-bivector-is-the-complex-unit-of-the-radial-atom"
CHANNEL_ID = "synthesis.horizon-channels-of-scalar-dirac-and-maxwell-fields-are-two-dimensional"
KMS2_ID = "hawking.imported-quasi-free-kms-reduces-two"


def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def scalar(x):
    return x.get((), F(0))


def lin(*terms):
    """Sum of c * x over (c, x) pairs."""
    return GA.add(*[GA.scal(F(c), x) for c, x in terms])


# --------------------------------------------------------------------------------------------------
# (i) the atom
# --------------------------------------------------------------------------------------------------

def atom(s0=1, s2=1):
    """The radial atom built on the frame (s0 e_0, e_1, s2 e_2, e_3)."""
    e0, e1 = GA.scal(F(s0), GA.gen(0)), GA.gen(1)
    e2, e3 = GA.scal(F(s2), GA.gen(2)), GA.gen(3)
    A = {}
    A["v"] = lin((F(1, 2), e0), (F(1, 2), e1))
    A["vs"] = lin((F(1, 2), e0), (F(-1, 2), e1))
    A["sigma"] = m(e0, e1)
    A["K"] = GA.scal(F(1, 2), A["sigma"])
    A["J"] = m(e2, e3)
    A["I4"] = m(e0, e1, e2, e3)
    A["Pp"] = m(A["vs"], A["v"])
    A["Pm"] = m(A["v"], A["vs"])
    return A


def trace_J(x, J):
    """T(x) = 2<x>_0 - 2 J <J x>_0, a number of span{1, J}."""
    return GA.add(GA.sc(2 * scalar(x)), GA.scal(-2 * scalar(m(J, x)), J))


def state(n, ref):
    """The state of the reference atom with omega(v* v) = n, as a map x -> T(rho x)."""
    rho = lin((n, ref["Pp"]), (1 - n, ref["Pm"]))
    return lambda x: trace_J(m(rho, x), ref["J"])


def r_relation(omega, A, unit, Q, c, s, cont_unit=None):
    """The one-mode relation of (R) on the atom A, with the flow written with `unit` and the continuation
    taken to t + cont_unit p (cont_unit = unit unless given), at the point of the circle (c, s) and with
    e^{p w} = Q: omega(a Ad(U D)(b)) = omega(Ad(U)(b) a) for a, b in the ladder, U = c + s (2 unit K) =
    exp(unit t K), and D the value of exp(unit z K) at z = cont_unit p w, that is exp(unit cont_unit p w K):
    proportional to P_+ + Q P_- when unit cont_unit = -1 and to P_+ + P_-/Q when unit cont_unit = +1. The
    product unit cont_unit is computed in the algebra, not assumed."""
    if cont_unit is None:
        cont_unit = unit
    prod = m(unit, cont_unit)
    if GA.eq(prod, GA.sc(-1)):
        q = F(Q)
    elif GA.eq(prod, GA.sc(1)):
        q = 1 / F(Q)
    else:
        return None
    twoJK = GA.scal(F(2), m(unit, A["K"]))
    U = lin((c, GA.sc(1)), (s, twoJK))
    Ui = lin((c, GA.sc(1)), (-s, twoJK))
    D = lin((1, A["Pp"]), (q, A["Pm"]))
    Di = lin((1, A["Pp"]), (1 / q, A["Pm"]))
    if not GA.eq(m(U, Ui), GA.sc(1)) or not GA.eq(m(D, Di), GA.sc(1)):
        return None
    ok = True
    for a in (A["v"], A["vs"]):
        for b in (A["v"], A["vs"]):
            lhs = omega(m(a, U, D, b, Di, Ui))
            rhs = omega(m(U, b, Ui, a))
            ok = ok and GA.eq(lhs, rhs)
    return ok


def check_one_mode_relation_of_r_is_even_in_the_unit_and_odd_in_the_radial_plane():
    premise(ATOM_ID)
    ref = atom()
    J, sigma = ref["J"], ref["sigma"]
    ok = GA.eq(m(J, J), GA.sc(-1)) and GA.eq(m(GA.neg(J), GA.neg(J)), GA.sc(-1))
    ok = ok and GA.eq(m(J, sigma), ref["I4"]) and GA.commutes(J, ref["v"], SQ) and GA.commutes(J, ref["vs"], SQ)
    ok = ok and GA.eq(GA.add(m(ref["v"], ref["vs"]), m(ref["vs"], ref["v"])), GA.sc(1))
    GA.check("atom: J^2 = (-J)^2 = -1, J sigma = I_4, J commutes with the ladder, {v, v*} = 1", ok)
    # the flow at the point (c, s) = (3/5, 4/5): Ad(U) v = (C - S J) v with C = -7/25, S = 24/25
    c, s = F(3, 5), F(4, 5)
    U = lin((c, GA.sc(1)), (2 * s, m(J, ref["K"])))
    Ui = lin((c, GA.sc(1)), (-2 * s, m(J, ref["K"])))
    phase = lin((F(-7, 25), GA.sc(1)), (F(-24, 25), J))
    GA.check("flow: Ad(exp(J t K)) v = (cos t - J sin t) v at cos t = -7/25, sin t = 24/25",
             GA.eq(m(U, ref["v"], Ui), m(phase, ref["v"])))
    D = lin((1, ref["Pp"]), (3, ref["Pm"]))
    Di = lin((1, ref["Pp"]), (F(1, 3), ref["Pm"]))
    GA.check("continuation: Ad(P_+ + Q P_-) v = Q v and v* -> v*/Q at Q = 3",
             GA.eq(m(D, ref["v"], Di), GA.scal(F(3), ref["v"]))
             and GA.eq(m(D, ref["vs"], Di), GA.scal(F(1, 3), ref["vs"])))
    good = True
    for Q in (F(3), F(5, 2), F(1, 7)):
        w_lo = state(1 / (1 + Q), ref)
        w_hi = state(Q / (1 + Q), ref)
        GA.check("state: omega(v* v) = 1/(1 + Q) and omega(1) = 1 at Q = %s" % Q,
                 GA.eq(w_lo(ref["Pp"]), GA.sc(1 / (1 + Q))) and GA.eq(w_lo(GA.sc(1)), GA.sc(1)))
        for unit in (J, GA.neg(J)):
            good = good and r_relation(w_lo, ref, unit, Q, c, s) is True
            good = good and r_relation(w_hi, ref, unit, Q, c, s) is False
            good = good and r_relation(w_hi, ref, unit, 1 / Q, c, s) is True
        # other occupations fail at this Q
        for n in (F(1, 2), F(1, 3), F(0)):
            if n != 1 / (1 + Q):
                good = good and r_relation(state(n, ref), ref, J, Q, c, s) is False
    GA.check("(R) on one mode holds exactly at occupation 1/(1 + Q), with the unit J and with -J alike", good)
    # control: flow written with J, continuation with -J (and the reverse): the period reverses
    mixed = True
    for Q in (F(3), F(5, 2)):
        w_lo = state(1 / (1 + Q), ref)
        w_hi = state(Q / (1 + Q), ref)
        for unit, cu in ((J, GA.neg(J)), (GA.neg(J), J)):
            mixed = mixed and r_relation(w_lo, ref, unit, Q, c, s, cont_unit=cu) is False
            mixed = mixed and r_relation(w_hi, ref, unit, Q, c, s, cont_unit=cu) is True
            mixed = mixed and r_relation(w_lo, ref, unit, 1 / Q, c, s, cont_unit=cu) is True
    GA.check("control: flow with J and continuation with -J reverses the period (holds at Q/(1 + Q), not 1/(1 + Q))",
             mixed)
    # the unit-reversing map (e_2 -> -e_2 on the algebra) conjugates the trace: T_J and T_{-J} agree
    same = all(GA.eq(trace_J(x, J), trace_J(x, GA.neg(J)))
               for x in (ref["Pp"], m(J, ref["Pp"]), ref["v"], m(J, ref["sigma"]), GA.sc(3)))
    GA.check("the trace T is the same function for J and for -J", same)
    # reversal of the transverse plane: J -> -J, I_4 -> -I_4, sigma and the ladder fixed
    tr = atom(s2=-1)
    ok = GA.eq(tr["J"], GA.neg(J)) and GA.eq(tr["I4"], GA.neg(ref["I4"])) and GA.eq(tr["sigma"], sigma)
    ok = ok and GA.eq(tr["v"], ref["v"]) and GA.eq(m(tr["J"], tr["sigma"]), tr["I4"])
    Q = F(3)
    w = state(1 / (1 + Q), ref)
    ok = ok and r_relation(w, tr, tr["J"], Q, c, s) is True
    GA.check("transverse reversal: J and I_4 change sign, the relation of (R) and its period do not", ok)
    # reversal of the radial plane: e_0 -> -e_0, sigma -> -sigma, I_4 -> -I_4, J fixed, v <-> -v*
    rr = atom(s0=-1)
    ok = GA.eq(rr["J"], J) and GA.eq(rr["I4"], GA.neg(ref["I4"])) and GA.eq(rr["sigma"], GA.neg(sigma))
    ok = ok and GA.eq(rr["v"], GA.neg(ref["vs"])) and GA.eq(rr["vs"], GA.neg(ref["v"]))
    ok = ok and GA.eq(m(rr["J"], rr["sigma"]), rr["I4"])
    ok = ok and r_relation(w, rr, rr["J"], Q, c, s) is False
    ok = ok and r_relation(w, rr, rr["J"], 1 / Q, c, s) is True
    GA.check("radial reversal: sigma and I_4 change sign, J does not, and the period of (R) changes sign", ok)
    return True


# --------------------------------------------------------------------------------------------------
# (ii) no rigidly transported outgoing mover in a coupled Dirac channel
# --------------------------------------------------------------------------------------------------

G0, G1, G2, G3 = GA.gen(0), GA.gen(1), GA.gen(2), GA.gen(3)
GU0, GU1 = G0, GA.neg(G1)                 # reciprocal frame: gamma^0 = gamma_0, gamma^1 = -gamma_1
S01 = m(GU0, GU1)                          # gamma^0 gamma^1
IS3 = m(G2, G1)                            # I sigma_3 = gamma_2 gamma_1
EVEN = [GA.sc(1), m(G0, G1), m(G0, G2), m(G0, G3), m(G1, G2), m(G1, G3), m(G2, G3), m(G0, G1, G2, G3)]
ODD = [G0, G1, G2, G3, m(G0, G1, G2), m(G0, G1, G3), m(G0, G2, G3), m(G1, G2, G3)]


def proj(sign, x):
    """Left projection (1 + sign gamma^0 gamma^1)/2."""
    return GA.scal(F(1, 2), GA.add(x, GA.scal(F(sign), m(S01, x))))


def coords(x, blades):
    keys = [list(b.keys())[0] for b in blades]
    signs = [list(b.values())[0] for b in blades]
    return [x.get(k, F(0)) * sg for k, sg in zip(keys, signs)]


def span_basis(sign):
    """A basis of the image of the left projection on the even subalgebra."""
    vecs, out = [], []
    for e in EVEN:
        p = proj(sign, e)
        trial = vecs + [coords(p, EVEN)]
        if GA.mat_rank(trial) > len(vecs):
            vecs.append(coords(p, EVEN))
            out.append(p)
    return out


def channel(phi_p, phi_m, X, Y, lw, mf):
    """(A Phi + lw gamma^01 Phi gamma_0) I sigma_3 - mf Phi gamma_0 with (d_t + d_r*) Phi_+ = X and
    (d_t - d_r*) Phi_- = Y: A Phi_+ = gamma^0 X, A Phi_- = gamma^0 Y."""
    phi = GA.add(phi_p, phi_m)
    first = m(GU0, GA.add(X, Y), IS3)
    second = GA.scal(F(lw), m(S01, phi, G0, IS3))
    third = GA.scal(-F(mf), m(phi, G0))
    return GA.add(first, second, third)


def check_no_rigidly_transported_outgoing_mover_in_a_coupled_dirac_channel():
    premise(CHANNEL_ID)
    ok = GA.eq(m(S01, S01), GA.sc(1)) and GA.eq(m(IS3, IS3), GA.sc(-1)) and GA.commutes(IS3, G0, SQ)
    ok = ok and GA.eq(m(GU1, S01), GU0) and GA.eq(m(GU0, GU0), GA.sc(1)) and GA.eq(m(GU1, GU1), GA.sc(-1))
    GA.check("(gamma^0 gamma^1)^2 = 1, gamma^1 gamma^01 = gamma^0, (I sigma_3)^2 = -1, I sigma_3 commutes with gamma_0", ok)
    Bp, Bm = span_basis(1), span_basis(-1)
    GA.check("the two left eigenspaces of gamma^0 gamma^1 on the even subalgebra have dimension 4 each",
             len(Bp) == 4 and len(Bm) == 4)
    # gamma^0 (d_t + s d_r*) on the s eigenspace; gamma^0 exchanges the eigenspaces; right factors keep them
    ok = True
    for x in Bp:
        ok = ok and GA.eq(m(GU1, x), m(GU0, x))                      # gamma^1 Phi_+ = gamma^0 Phi_+
        ok = ok and GA.eq(proj(-1, m(GU0, x)), m(GU0, x))            # gamma^0 Phi_+ lies in the - space
        ok = ok and GA.eq(proj(1, m(x, G0, IS3)), m(x, G0, IS3))
    for y in Bm:
        ok = ok and GA.eq(m(GU1, y), GA.neg(m(GU0, y)))              # gamma^1 Phi_- = -gamma^0 Phi_-
        ok = ok and GA.eq(proj(1, m(GU0, y)), m(GU0, y))
        ok = ok and GA.eq(proj(-1, m(y, G0)), m(y, G0))
    GA.check("A Phi_+ = gamma^0 (d_t + d_r*) Phi_+, A Phi_- = gamma^0 (d_t - d_r*) Phi_-; gamma^0 swaps the spaces", ok)
    # the displayed pair, with its signs, on sample even multivectors (not only ranks)
    def sample(sign, seed):
        B = Bp if sign > 0 else Bm
        return GA.add(*[GA.scal(F((seed * (k + 2)) % 7 - 3, k + 1), B[k]) for k in range(4)])
    pair = True
    for seed, (lw, mf) in enumerate(((F(2, 3), F(5)), (F(-1), F(1, 2)), (F(3), F(0)), (F(0), F(-2, 7))), start=1):
        php, phm = sample(1, seed), sample(-1, seed + 3)
        X, Y = sample(1, seed + 5), sample(-1, seed + 8)
        e = channel(php, phm, X, Y, lw, mf)
        fac_p = GA.add(GA.scal(lw, IS3), GA.sc(mf))        # lw I sigma_3 + mf
        fac_m = GA.add(GA.scal(lw, IS3), GA.sc(-mf))       # lw I sigma_3 - mf
        minus_part = GA.sub(m(GU0, X, IS3), m(phm, G0, fac_p))
        plus_part = GA.add(m(GU0, Y, IS3), m(php, G0, fac_m))
        pair = pair and GA.eq(proj(-1, e), minus_part) and GA.eq(proj(1, e), plus_part)
        pair = pair and not GA.is_zero(php) and not GA.is_zero(phm)
        # the sphere term must carry gamma^0 gamma^1 on the left: without it the - part has the other sign
        wrong = GA.add(m(GU0, GA.add(X, Y), IS3), GA.scal(lw, m(GA.add(php, phm), G0, IS3)),
                       GA.scal(-mf, m(GA.add(php, phm), G0)))
        if lw != 0:
            pair = pair and not GA.eq(proj(-1, wrong), minus_part)
    GA.check("the pair: - part = g^0 X Is3 - Phi_- g_0 (lw Is3 + mf), + part = g^0 Y Is3 + Phi_+ g_0 (lw Is3 - mf)",
             pair)
    zero = {}
    good = True
    ranks = {}
    for lw, mf in ((F(1), F(0)), (F(0), F(1)), (F(2, 3), F(5)), (F(-1), F(1, 2)), (F(0), F(0))):
        # with X = 0 the - part of the equation is a map of Phi_- alone, and the + part a map of Phi_+ and Y
        rows_minus, indep = [], True
        for y in Bm:
            e = channel(zero, y, zero, zero, lw, mf)
            rows_minus.append(coords(proj(-1, e), ODD))
            indep = indep and GA.is_zero(proj(1, e))
        for x in Bp:
            e = channel(x, zero, zero, zero, lw, mf)
            indep = indep and GA.is_zero(proj(-1, e))
        for yv in Bm:                                             # Y enters the + part only
            e = channel(zero, zero, zero, yv, lw, mf)
            indep = indep and GA.is_zero(proj(-1, e))
        rows_plus = [coords(proj(1, channel(x, zero, zero, zero, lw, mf)), ODD) for x in Bp]
        r_minus, r_plus = GA.mat_rank(rows_minus), GA.mat_rank(rows_plus)
        ranks[(lw, mf)] = (r_minus, r_plus)
        good = good and indep
    GA.check("with (d_t + d_r*) Phi_+ = 0 the - part of the channel equation contains Phi_- alone", good)
    GA.check("coupled channel: both maps injective (rank 4, 4), so Phi_- = 0 and then Phi_+ = 0",
             all(ranks[k] == (4, 4) for k in ranks if k != (F(0), F(0))) and len(ranks) == 5)
    GA.check("decoupled channel (lambda W = 0 and m = 0): rank (0, 0), rigid movers are solutions",
             ranks[(F(0), F(0))] == (0, 0))
    # the right factor: Phi gamma_0 (lw I sigma_3 +- mf) with inverse (lw I sigma_3 -+ mf) / -(lw^2 + mf^2)
    lw, mf = F(2, 3), F(5)
    fac = GA.add(GA.scal(lw, IS3), GA.sc(mf))
    inv = GA.scal(-1 / (lw * lw + mf * mf), GA.add(GA.scal(lw, IS3), GA.sc(-mf)))
    GA.check("(lw I sigma_3 + mf)^(-1) = -(lw I sigma_3 - mf)/(lw^2 + mf^2) at lw = 2/3, mf = 5",
             GA.eq(m(fac, inv), GA.sc(1)) and lw * lw + mf * mf == F(229, 9))
    return True


# --------------------------------------------------------------------------------------------------
# (iii) coupled channels
# --------------------------------------------------------------------------------------------------

I4 = m(GA.gen(0), GA.gen(1), GA.gen(2), GA.gen(3))


def num(re, im=0):
    """re + im I_4, a number of span{1, I_4}."""
    return GA.add(GA.sc(F(re)), GA.scal(F(im), I4))


def conj(x):
    return GA.add(GA.sc(scalar(x)), GA.scal(-scalar(m(GA.neg(I4), x)), I4))


def mat_mul(A, B):
    n = len(A)
    return [[GA.add(*[m(A[i][k], B[k][j]) for k in range(n)]) for j in range(n)] for i in range(n)]


def dagger(A):
    n = len(A)
    return [[conj(A[j][i]) for j in range(n)] for i in range(n)]


def mat_eq(A, B):
    return all(GA.eq(A[i][j], B[i][j]) for i in range(len(A)) for j in range(len(A)))


def check_coupled_channels_spoil_the_fermi_dirac_marginal_unless_decoupled():
    premise(KMS2_ID)
    GA.check("I_4^2 = -1 and I_4 commutes with numbers of span{1, I_4}",
             GA.eq(m(I4, I4), GA.sc(-1)) and GA.eq(conj(num(2, 3)), num(2, -3)))
    one = [[num(1), num(0)], [num(0), num(1)]]
    ok = True
    cases = (((F(3, 5), F(0)), (F(0), F(4, 5)), F(9, 25)),
             ((F(5, 13), F(0)), (F(12, 13), F(0)), F(25, 169)),
             ((F(0), F(8, 17)), (F(15, 17), F(0)), F(64, 289)))
    for (tr, ti), (rr, ri), T in cases:
        tau, rho = num(tr, ti), num(rr, ri)
        # b_1 = tau a_1 + rho a_2, b_2 = -conj(rho) a_1 + conj(tau) a_2
        S = [[tau, rho], [GA.neg(conj(rho)), conj(tau)]]
        ok = ok and mat_eq(mat_mul(S, dagger(S)), one) and mat_eq(mat_mul(dagger(S), S), one)
        ok = ok and GA.eq(m(conj(tau), tau), GA.sc(T))
        for x, y in ((F(1, 3), F(1, 2)), (F(1, 3), F(0)), (F(2, 5), F(2, 5)), (F(1, 9), F(4))):
            n1, n2 = x / (1 + x), y / (1 + y)          # x = e^{-p w}, y = e^{-b w}
            N_in = [[num(n1), num(0)], [num(0), num(n2)]]
            # omega(b_i^* b_j) = sum conj(S_ik) n_k S_jk
            N_out = mat_mul(mat_mul([[conj(e) for e in row] for row in S], N_in),
                            [[S[j][i] for j in range(2)] for i in range(2)])
            n_out = N_out[0][0]
            mix = T * n1 + (1 - T) * n2
            ok = ok and GA.eq(n_out, GA.sc(mix)) and mix - n1 == (1 - T) * (n2 - n1)
            ok = ok and ((mix == n1) == (n2 == n1))
            # two-point KMS identity at the period p: n/(1 - n) = e^{-p w}
            ok = ok and ((mix / (1 - mix) == x) == (n2 == n1))
    GA.check("marginal of the transmitted mode: T n_1 + (1 - T) n_2, Fermi-Dirac at p only if n_2 = n_1 (T < 1)", ok)
    T, x, y = F(9, 25), F(1, 3), F(1, 2)
    n1, n2 = x / (1 + x), y / (1 + y)
    mix = T * n1 + (1 - T) * n2
    GA.check("pinned: T = 9/25, e^{-p w} = 1/3, e^{-b w} = 1/2 give 91/300, not 1/4; ratio 91/209, not 1/3",
             n1 == F(1, 4) and n2 == F(1, 3) and mix == F(91, 300) and mix / (1 - mix) == F(91, 209))
    # a correlated input adds 2 Re(conj(tau) rho c)
    tau, rho, cc = num(F(3, 5)), num(0, F(4, 5)), num(0, F(1, 10))
    S = [[tau, rho], [GA.neg(conj(rho)), conj(tau)]]
    N_in = [[num(n1), cc], [conj(cc), num(n2)]]
    N_out = mat_mul(mat_mul([[conj(e) for e in row] for row in S], N_in),
                    [[S[j][i] for j in range(2)] for i in range(2)])
    cross = N_out[0][0]
    GA.check("correlated inputs: cross term 2 Re(conj(tau) rho conj(c)) = -24/250 on top of the mixture",
             GA.eq(cross, GA.sc(mix + F(-24, 250))))
    # in-vacuum (n_2 = 0) with constant T: no period fits two frequencies w and 2 w
    g1 = T * n1
    x2 = x * x
    g2 = T * x2 / (1 + x2)
    r1, r2 = g1 / (1 - g1), g2 / (1 - g2)
    GA.check("in-vacuum greybody: ratios 9/91 at w and 9/241 at 2 w, and (9/91)^2 is not 9/241",
             r1 == F(9, 91) and r2 == F(9, 241) and r1 * r1 != r2)
    # decoupled limit
    GA.check("decoupled channel (T = 1): the marginal is n_1 whatever the other channel holds",
             all(1 * n1 + (1 - 1) * yy == n1 for yy in (F(0), F(1, 3), F(1))))
    return True
