"""Referee RC: independent recomputations, exact arithmetic (Fractions, lib/GA.py).
Run: python3 recompute.py   (from anywhere; adds LAB/lib to the path)"""
import sys, itertools
from fractions import Fraction as F
sys.path.insert(0, "/home/claude/phys-graph/lib")
import GA
S = GA.sig(1, 3)
res = []
def ok(label, cond):
    res.append((label, bool(cond))); print(("ok   " if cond else "BAD  ") + label)
def mm(*xs):
    out = GA.sc(F(1))
    for x in xs: out = GA.mul(out, x, S)
    return out

# ---------- entity 1 ----------
# R1 Schwarzian of U = -z e^z at z = 0 from the SQUARED-RATIO form of the stored reparametrisation theorem:
# U'(z)U'(0) z^2 / U(z)^2 = (1+z) e^{-z} = 1 + (S/6) z^2 + O(z^3)
N = 8
fact = [F(1)]
for k in range(1, N + 2): fact.append(fact[-1] * k)
em = [F((-1) ** k) / fact[k] for k in range(N + 1)]           # e^{-z}
sq = GA.ps_mul([F(1), F(1)] + [F(0)] * (N - 1), em, N)
ok("R1 squared ratio (1+z)e^{-z} = 1 + 0 z - z^2/2 + ..., so S = -3 (and -3/(4M^2) in r)", sq[0] == 1 and sq[1] == 0 and sq[2] == F(-1, 2) and 6 * sq[2] == -3)
# and from derivatives of the series of U itself
Us = [F(0)] + [-F(1) / fact[k] for k in range(N)]               # -z e^z
d = [Us[1], 2 * Us[2], 6 * Us[3]]
ok("R1b derivatives of U at the crossing are -1, -2, -3; Schwarzian -3", d == [F(-1), F(-2), F(-3)] and d[2] / d[0] - F(3, 2) * (d[1] / d[0]) ** 2 == -3)

# R2 d ln|U| / d rho on v = const equals kappa d(v-u)/d rho = 2M * kappa * (1/(1+beta) + 1/(1-beta))
for M, s in ((F(1), F(3, 2)), (F(7, 3), F(2)), (F(1, 5), F(4, 3)), (F(2), F(1, 2))):
    kappa, beta, rho = 1 / (4 * M), 1 / s, s * s
    lhs = 1 / (rho - 1) + 1                                      # d/d rho of ln|1 - rho| + (rho - 1)
    rhs = 2 * M * kappa * (1 / (1 + beta) + 1 / (1 - beta))
    ok("R2 U = (1-rho)e^{rho-1} is e^{-kappa u} up to a constant on the sheet (M=%s, s=%s)" % (M, s), lhs == rhs)
    ok("R2c fails with kappa = 1/(2M)", 1 / (rho - 1) + 1 != 2 * M * (1 / (2 * M)) * (1 / (1 + beta) + 1 / (1 - beta)))
# R3 the ingoing tangent is parallel: a.grad k + Omega(a) x k = 0, from Omega(e_t) = -beta beta' sigma_r, Omega(e_r) = -beta' sigma_r
g0, g1, g2, g3 = (GA.gen(i) for i in range(4))
sig_r = mm(g1, g0)
def comm(A, B): return GA.scal(F(1, 2), GA.sub(mm(A, B), mm(B, A)))
for M, r in ((F(1), F(2)), (F(1), F(8)), (F(3), F(2, 3)), (F(1, 2), F(9, 4))):
    # beta rational needs 2M/r a square: choose via beta directly
    pass
for M, beta in ((F(1), F(1)), (F(2), F(1, 3)), (F(1, 7), F(5, 2))):
    r = 2 * M / beta ** 2; bp = -beta / (2 * r)
    Om = GA.add(GA.scal(-beta * bp / (1 + beta), sig_r), GA.scal(bp, sig_r))   # Omega(e_t)/(1+beta) - Omega(e_r)
    k = GA.scal(1 / (1 + beta), GA.sub(g0, g1))
    dk = GA.scal(bp / (1 + beta) ** 2, GA.sub(g0, g1))                          # -(d/dr) k
    ok("R3 ingoing tangent parallel, r affine (M=%s, beta=%s)" % (M, beta), GA.is_zero(GA.add(dk, comm(Om, k))))
    # outgoing direction is NOT affinely parametrised by r at the horizon scale: (1-beta) vanishes there (control)
# R4 thermal kernel remainder by my own series division: z/sinh z
sh = [F(0)] * (N + 1)
for k in range(0, N + 1, 2): sh[k] = 1 / fact[k + 1]
inv = [F(0)] * (N + 1); inv[0] = 1 / sh[0]
for n in range(1, N + 1): inv[n] = -sum(sh[k] * inv[n - k] for k in range(1, n + 1)) / sh[0]
ok("R4 z/sinh z = 1 - z^2/6 + 7z^4/360 - 31 z^6/15120: remainder of the thermal kernel is -(pi/b)^2 t/6 + ..., bounded", inv[:7] == [1, 0, F(-1, 6), 0, F(7, 360), 0, F(-31, 15120)])
# R5 the C^1 example, at points of my own, straight from the definition
def xi(q, sgn=1): return sgn * (q * q + F(4, 3) * q ** 3 + q ** 4 / 2), (1 + q)
for q in (F(1, 7), F(1, 49), F(1, 343)):
    v, rt = xi(q); rem = (rt * 1 * q * q / v - 1) / (q * q)
    ok("R5 remainder at (q^2,0), q=%s equals -(1/3+q/2)/(q(1+4q/3+q^2/2)); q*|R| within 3 percent... of 1/3" % q, rem == -(F(1, 3) + q / 2) / (q * (1 + F(4, 3) * q + q * q / 2)) and abs(q * rem + F(1, 3)) < F(1, 3) * 7 * q)
# dilated remainder at (x, x') = (1, 0): eps R(eps, 0), eps = delta^2, is -delta/3 (1 + O(delta)): order eps^(1/2), not eps
for dl in (F(1, 10), F(1, 1000)):
    v, rt = xi(dl); val = (rt * dl * dl / v - 1)                 # = eps * R(eps, 0)
    ok("R5b dilated remainder at delta=%s is of order delta = eps^(1/2)" % dl, abs(val + dl / 3) < dl * dl)
# R6 slope jump with slopes (1, 9): kernel sqrt(ab)/(aU - bU') against 1/(U - U')
a, b, rab = F(1), F(9), F(3)
ok("R6 slope jump (1,9) at (-1,1): difference 1/2 - sqrt(ab)/(a+b) = 1/5, and AM-GM zero only for a = b", rab / (a * F(-1) - b * F(1)) - 1 / F(-2) == F(1, 5) == F(1, 2) - rab / (a + b))
# R7 pull-back of 1/(U1-U2) by U = -e^{-kappa u}, in y = e^{-kappa u}: kappa sqrt(y1 y2)/(y2 - y1); with y = w^2
for kappa, w1, w2 in ((F(1, 4), F(1, 2), F(3)), (F(5), F(2, 7), F(1, 9))):
    pulled = kappa * w1 * w2 / (w2 * w2 - w1 * w1)
    sinh_half = (w2 / w1 - w1 / w2) / 2                           # sinh(kappa (u1-u2)/2), e^{kappa u/2} = 1/w
    ok("R7 pulled-back kernel is (kappa/2)/sinh(kappa(u1-u2)/2)", pulled == (kappa / 2) / sinh_half)

# ---------- entity 2 ----------
import random
rnd = random.Random(20261203)                                    # integers only; exact
EVEN = [GA.sc(F(1)), mm(g0, g1), mm(g0, g2), mm(g0, g3), mm(g1, g2), mm(g1, g3), mm(g2, g3), mm(g0, g1, g2, g3)]
def rand_even(): return GA.add(*[GA.scal(F(rnd.randint(-9, 9), rnd.randint(1, 5)), e) for e in EVEN])
U0, U1 = g0, GA.neg(g1)                                           # gamma^0, gamma^1
s01 = mm(U0, U1); IS3 = mm(g2, g1)
I4 = mm(g0, g1, g2, g3)
ok("R8 I sigma_3 = I_4 gamma_3 gamma_0 = gamma_2 gamma_1", GA.eq(mm(I4, g3, g0), IS3))
def pr(sg, x): return GA.scal(F(1, 2), GA.add(x, GA.scal(F(sg), mm(s01, x))))
good = True
for _ in range(40):
    Pp, Pm, X, Y = pr(1, rand_even()), pr(-1, rand_even()), pr(1, rand_even()), pr(-1, rand_even())
    lw, mf = F(rnd.randint(-5, 5), rnd.randint(1, 4)), F(rnd.randint(-5, 5), rnd.randint(1, 4))
    Phi = GA.add(Pp, Pm)
    # A Phi with (d_t + d_r*)Phi_+ = X, (d_t - d_r*)Phi_- = Y:  gamma^0 d_t + gamma^1 d_r* ; gamma^1 Phi_pm = +-gamma^0 Phi_pm
    E = GA.sub(mm(GA.add(mm(U0, X), mm(U0, Y), GA.scal(lw, mm(s01, Phi, g0))), IS3), GA.scal(mf, mm(Phi, g0)))
    fac_p = GA.add(GA.scal(lw, IS3), GA.sc(mf)); fac_m = GA.add(GA.scal(lw, IS3), GA.sc(-mf))
    e_minus = GA.sub(mm(U0, X, IS3), mm(Pm, g0, fac_p))           # first displayed equation, lhs - rhs
    e_plus = GA.add(mm(U0, Y, IS3), mm(Pp, g0, fac_m))            # second displayed equation, lhs - rhs
    good = good and GA.eq(pr(-1, E), e_minus) and GA.eq(pr(1, E), e_plus)
    good = good and GA.eq(mm(fac_p, fac_m), GA.sc(-(lw * lw + mf * mf)))
ok("R9 the displayed pair of clause (ii), with its signs, is the stored channel equation split by gamma^0 gamma^1 (40 random rational instances)", good)
# R9b: sensitivity that the entity's own check lacks: a sign error in the sphere term of the SECOND equation is seen here
Pp, Pm, X, Y = pr(1, rand_even()), pr(-1, rand_even()), pr(1, rand_even()), pr(-1, rand_even())
lw, mf = F(2, 3), F(5)
E = GA.sub(mm(GA.add(mm(U0, X), mm(U0, Y), GA.scal(lw, mm(s01, GA.add(Pp, Pm), g0))), IS3), GA.scal(mf, mm(GA.add(Pp, Pm), g0)))
wrong = GA.add(mm(U0, Y, IS3), mm(Pp, g0, GA.add(GA.scal(-lw, IS3), GA.sc(-mf))))
ok("R9b a flipped sign of lambda in the second equation is detected", not GA.eq(pr(1, E), wrong))
# R10 clause (iii): mixture identity and the no-common-period polynomial
allok = True
for T in (F(1, 7), F(1, 2), F(9, 25), F(99, 100)):
    for x in (F(1, 100), F(1, 3), F(1, 2), F(9, 10), F(999, 1000)):
        lhs = (1 + (1 - T) * x) ** 2 - T * (1 + (1 - T) * x * x)
        allok = allok and lhs == (1 - T) * (1 + 2 * x + (1 - 2 * T) * x * x) and lhs > 0
        n1 = x / (1 + x); n = T * n1
        r1 = n / (1 - n); n2w = T * x * x / (1 + x * x); r2 = n2w / (1 - n2w)
        allok = allok and r1 == T * x / (1 + (1 - T) * x) and r2 != r1 * r1
ok("R10 (1+(1-T)x)^2 - T(1+(1-T)x^2) = (1-T)(1+2x+(1-2T)x^2) > 0: in-vacuum greybody mixture fits no common period", allok)
# R11 clause (i) by a route of my own: the reversals as algebra automorphisms applied to the whole relation
def auto(flip):                                                   # e_flip -> -e_flip, extended multiplicatively
    def f(x):
        out = {}
        for blade, c in x.items():
            out[blade] = c * (-1 if flip in blade else 1)
        return out
    return f
e0, e1 = g0, g1
v = GA.scal(F(1, 2), GA.add(e0, e1)); vs = GA.scal(F(1, 2), GA.sub(e0, e1))
J = mm(g2, g3); sigma = mm(e0, e1); Pp_, Pm_ = mm(vs, v), mm(v, vs)
blade_ok = all(isinstance(k, tuple) for k in v.keys())
def Tr(x, Ju): return GA.add(GA.sc(2 * x.get((), F(0))), GA.scal(-2 * mm(Ju, x).get((), F(0)), Ju))
def rel(n, Q, Ju, vv, vvs, PP, PM, c=F(5, 13), s=F(12, 13)):
    rho = GA.add(GA.scal(n, Pp_), GA.scal(1 - n, Pm_))            # the SAME state throughout (reference atom)
    Kk = GA.scal(F(1, 2), GA.sub(PP, PM))
    Uf = GA.add(GA.sc(c), GA.scal(2 * s, mm(Ju, Kk))); Ui = GA.add(GA.sc(c), GA.scal(-2 * s, mm(Ju, Kk)))
    D = GA.add(PP, GA.scal(Q, PM)); Di = GA.add(PP, GA.scal(1 / Q, PM))
    return all(GA.eq(Tr(mm(rho, a, Uf, D, bb, Di, Ui), J), Tr(mm(rho, Uf, bb, Ui, a), J)) for a in (vv, vvs) for bb in (vv, vvs))
ok("R11 blades are tuples (automorphism helper valid)", blade_ok)
Q = F(7, 2); n = 1 / (1 + Q)
ok("R11a relation holds at n = 1/(1+Q) with J, and with -J", rel(n, Q, J, v, vs, Pp_, Pm_) and rel(n, Q, GA.neg(J), v, vs, Pp_, Pm_))
ok("R11b it fails at n = Q/(1+Q) and at n = 1/2", not rel(Q / (1 + Q), Q, J, v, vs, Pp_, Pm_) and not rel(F(1, 2), Q, J, v, vs, Pp_, Pm_))
f2, f0 = auto(2), auto(0)
ok("R11c e2 -> -e2: J -> -J, I4 -> -I4, ladder fixed; trace T is the same function for J and -J", GA.eq(f2(J), GA.neg(J)) and GA.eq(f2(I4), GA.neg(I4)) and GA.eq(f2(v), v)
   and all(GA.eq(Tr(x, J), Tr(x, GA.neg(J))) for x in (mm(J, Pp_), mm(v, vs), I4, GA.add(J, GA.sc(F(3))))))
vr, vsr = f0(v), f0(vs)
ok("R11d e0 -> -e0: v -> -v*, v* -> -v, sigma -> -sigma, J fixed, I4 -> -I4", GA.eq(vr, GA.neg(vs)) and GA.eq(vsr, GA.neg(v)) and GA.eq(f0(sigma), GA.neg(sigma)) and GA.eq(f0(J), J) and GA.eq(f0(I4), GA.neg(I4)))
ok("R11e same state, reversed radial plane: relation fails at Q and holds at 1/Q (period reversed)", not rel(n, Q, J, vr, vsr, mm(vsr, vr), mm(vr, vsr)) and rel(n, 1 / Q, J, vr, vsr, mm(vsr, vr), mm(vr, vsr)))
# R11f what clause (i) does NOT cover: flow written with J but continuation taken with -J (units not one and the same) reverses the period
def rel_mixed(n, Q):
    rho = GA.add(GA.scal(n, Pp_), GA.scal(1 - n, Pm_)); D = GA.add(Pp_, GA.scal(1 / Q, Pm_)); Di = GA.add(Pp_, GA.scal(Q, Pm_))
    return all(GA.eq(Tr(mm(rho, a, D, bb, Di), J), Tr(mm(rho, bb, a), J)) for a in (v, vs) for bb in (v, vs))
ok("R11f mixed units (flow with J, continuation with -J): the same state fails, the state at -p passes", not rel_mixed(n, Q) and rel_mixed(Q / (1 + Q), Q))
print("\n%d of %d recomputations agree" % (sum(c for _, c in res), len(res)))
