"""I2, attacker B (second half): the reciprocal, the spatial reflection and the total reflection on the two
tube-point spaces, machine-checked on levels 0, 1 (2 where cheap), helicity two and helicity one.
Uses the helper functions of the stored tube-point check as a library (scratch only)."""
import importlib.util, os, sys, time
from fractions import Fraction as F
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
path = os.path.join(LAB, "store/claims/synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point/check.py")
spec = importlib.util.spec_from_file_location("tc", path); tc = importlib.util.module_from_spec(spec); spec.loader.exec_module(tc)
from GA import add, mul, scal, sub
S, E, I4, ONE = tc.S, tc.E, tc.I4, tc.ONE

def alpha(c):                      # e0 c e0
    return mul(mul(E[0], c, S), E[0], S)

def theta_p(p):                    # p(-x)
    return tc.clean({e: scal((-1) ** sum(e), c) for e, c in p.items()})

def pi_p(p):                       # alpha(p(xbar)) on a multivector-valued polynomial
    return tc.clean({e: scal((-1) ** (e[1] + e[2] + e[3]), alpha(c)) for e, c in p.items()})

def Theta(W):
    return [theta_p(c) for c in W]

def Pi(W):
    sgn = -1 if len(W) == 3 else 1          # (Pi W)(s_j) = alpha(W(xbar)(alpha s_j)) = -alpha(F_j(xbar))
    return [tc.pscal(sgn, pi_p(c)) for c in W]

def hom(W, d):
    return [tc.clean({e: c for e, c in comp.items() if sum(e) == d}) for comp in W]

def recip_num(num, n, s, pw):
    """numerator R with K_2(num / q^pw) = R / (Q^(n + 2s) q^pw)"""
    top = 2 * n + 2 * s
    out = [dict() for _ in num]
    for d in range(top + 1):
        part = hom(num, d)
        if tc.fzero(part):
            continue
        out = tc.fadd(out, tc.fpmul(tc.ppow(tc.QP, top - d), tc.Nmap(part)))
    assert tc.degree(num) <= top
    return tc.fscal((-1) ** pw, out)

def conj_num(z):
    return add(tc.grade_part(z, 0), scal(-1, tc.grade_part(z, 4)))

ok_all = True
def rep(label, ok):
    global ok_all
    ok_all = ok_all and ok
    print(("ok   " if ok else "FAIL ") + label, flush=True)

t0 = time.time()
for s in (2, 1):
    w = tc.WEIGHT[s]
    # ---- conjugation table on polynomial test fields
    tf = tc._test_fields(s)[2:6]
    ok = True
    for W in tf:
        ok = ok and tc.fzero(tc.fsub(Theta(tc.Dil(W)), tc.Dil(Theta(W))))
        ok = ok and tc.fzero(tc.fsub(Pi(tc.Dil(W)), tc.Dil(Pi(W))))
        ok = ok and tc.fzero(tc.fadd(Pi(tc.fpmul(tc.const(I4), W)), tc.fpmul(tc.const(I4), Pi(W))))     # antilinear
        ok = ok and tc.fzero(tc.fsub(Theta(tc.fpmul(tc.const(I4), W)), tc.fpmul(tc.const(I4), Theta(W))))  # linear
        ok = ok and tc.fzero(tc.fsub(Pi(Pi(W)), W)) and tc.fzero(tc.fsub(Theta(Theta(W)), W))
        for a in tc.FRAME + [(2, 0, -1, 3)]:
            ab = tc.bar(a)
            ok = ok and tc.fzero(tc.fadd(Theta(tc.P(a, W)), tc.P(a, Theta(W))))
            ok = ok and tc.fzero(tc.fadd(Theta(tc.K(a, W)), tc.K(a, Theta(W))))
            ok = ok and tc.fzero(tc.fsub(Pi(tc.P(a, W)), tc.P(ab, Pi(W))))
            ok = ok and tc.fzero(tc.fsub(Pi(tc.K(a, W)), tc.K(ab, Pi(W))))
        for B in (mul(E[1], E[2], S), mul(E[1], E[0], S), add(mul(E[2], E[3], S), scal(2, mul(E[3], E[0], S)))):
            ok = ok and tc.fzero(tc.fsub(Theta(tc.Mrot(B, W)), tc.Mrot(B, Theta(W))))
            ok = ok and tc.fzero(tc.fsub(Pi(tc.Mrot(B, W)), tc.Mrot(alpha(B), Pi(W))))
        # Pi and Theta commute with the map N of the reciprocal
        ok = ok and tc.fzero(tc.fsub(Pi(tc.Nmap(W)), tc.Nmap(Pi(W)))) and tc.fzero(tc.fsub(Theta(tc.Nmap(W)), tc.Nmap(Theta(W))))
    rep("s=%d conjugation table of Theta (P,K -> -; D,M ->+; linear) and Pi (a -> abar, B -> e0 B e0; antilinear), N commutes" % s, ok)

    cvals = {}
    for n in (0, 1, 2):
        sols = tc.solutions(s, n)
        picks = {0: range(len(sols)), 1: (0, 5, 15, len(sols) - 1), 2: (0, len(sols) - 1)}[n]
        okT = okP = okK = True
        for idx in picks:
            p = sols[idx]
            for sgn in (1, -1):
                num, q, pw = tc.cayley(p, n, sgn)
                num_m, q_m, pw_m = tc.cayley(p, n, -sgn)
                # Theta
                okT = okT and not tc.psub(theta_p(q), q_m) and tc.fzero(tc.fsub(Theta(num), tc.fscal((-1) ** n, num_m)))
                okT = okT and not tc.fzero(tc.fsub(Theta(num), tc.fscal((-1) ** (n + 1), num_m)))
                # Pi
                numP, qP, pwP = tc.cayley(Pi(p), n, -sgn)
                okP = okP and not tc.psub(pi_p(q), qP) and tc.fzero(tc.fsub(Pi(num), numP)) and not tc.fzero(numP)
                # reciprocal (levels 0 and 1; level 2 on one field)
                if n <= 1 or (idx == 0 and sgn == 1 and s == 1):
                    R = recip_num(num, n, s, pw)
                    numS, qS, pwS = tc.cayley(Pi(p), n, sgn)           # same sign: K_2 keeps the space
                    target = tc.fpmul(tc.ppow(tc.QP, n + 2 * s), numS)
                    found = None
                    for c in (ONE, scal(-1, ONE), I4, scal(-1, I4)):
                        if tc.fzero(tc.fsub(R, tc.fpmul(tc.const(c), target))):
                            found = c
                    okK = okK and found is not None
                    cvals.setdefault((n, sgn), set()).add(str(found))
        rep("s=%d level %d: Theta C_t p = (-1)^n C_{-t} p" % (s, n), okT)
        rep("s=%d level %d: Pi C_t p = C_{-t} Pi p" % (s, n), okP)
        rep("s=%d level %d: K_2 C_t p = c C_t Pi p, c per (level, sign): %s" % (s, n, {k: v for k, v in cvals.items() if k[0] == n}), okK)
        print("    time %.0f s" % (time.time() - t0), flush=True)

    # ---- forms on the lowest level and the level-one Gram formula
    vals = tc.value_basis(s)
    ok = True
    for v in vals[0:4]:
        for u in vals[2:7]:
            ok = ok and GA.is_zero(sub(tc.h0(Pi(v), Pi(u)), conj_num(tc.h0(v, u))))
            for a, b in (((1, 0, 0, 0), (0, 1, 0, 0)), ((0, 1, 0, 0), (0, 1, 0, 0)), ((0, 0, 1, 0), (0, 0, 0, 1)), ((1, 0, 0, 0), (1, 0, 0, 0))):
                lhs = tc.h0(Pi(v), tc.P(tc.bar(a), tc.K(b, Pi(u))))
                rhs = conj_num(tc.h0(v, tc.P(a, tc.K(tc.bar(b), u))))
                ok = ok and GA.is_zero(sub(lhs, rhs))
    rep("s=%d h0(Pi v, Pi u) = conj h0(v, u) and the level-one Gram formula is carried to its conjugate" % s, ok)

    # ---- the compact generators (P_a + K_a)/2, a spatial, on the lowest level: = -t C_t(M_{a^e0} v), not zero
    ok = True
    for sgn in (1, -1):
        t = scal(sgn, I4)
        for iv in (0, 3, len(vals) - 1):
            v = vals[iv]
            num, q, pw = tc.cayley(v, 0, sgn)
            for a in ((0, 1, 0, 0), (0, 0, 0, 1)):
                B = tc.wedge_vec(a, (1, 0, 0, 0))
                lhs = tc.fscal(F(1, 2), tc.fadd(tc.rat_apply(lambda W: tc.P(a, W), lambda c: tc._vf_P(a, c), num, q, pw),
                                                tc.rat_apply(lambda W: tc.K(a, W), lambda c: tc._vf_K(a, c), num, q, pw)))
                Mv = tc.Mrot(B, v)
                numM, qM, pwM = tc.cayley(Mv, 0, sgn)
                rhs = tc.fpmul(q, tc.fpmul(tc.const(scal(-1, t)), numM))
                ok = ok and tc.fzero(tc.fsub(lhs, rhs))
        nz = any(not tc.fzero(tc.Mrot(tc.wedge_vec((0, 1, 0, 0), (1, 0, 0, 0)), v)) for v in vals)
        ok = ok and nz
    rep("s=%d (P_a + K_a)/2 C_t v = -t C_t(M_{a^e0} v) on the lowest level, not zero" % s, ok)

    # ---- commutant of the spatial rotations and I4 on the constants
    exps = [tc.Z4]
    rows = [tc.flat(v, exps) for v in vals]
    nv = len(vals)
    def coords(W):
        r = tc.flat(W, exps)
        # solve sum_j c_j rows[j] = r
        cols = [[rows[j][i] for j in range(nv)] + [r[i]] for i in range(len(r))]
        ker = tc.kernel(cols, nv + 1)
        sol = [k for k in ker if k[nv] != 0]
        assert len(ker) == 1 and sol
        return [-x / sol[0][nv] for x in sol[0][:nv]]
    ops = [lambda W: tc.fpmul(tc.const(I4), W)] + [(lambda B: (lambda W: tc.rho(tc.const(B), W)))(mul(E[i], E[j], S)) for (i, j) in ((1, 2), (2, 3), (1, 3))]
    mats = [[coords(op(v)) for v in vals] for op in ops]         # mats[o][j] = coordinates of op(v_j)
    # unknown L (nv x nv): L op = op L
    eqs = []
    for m in mats:
        for i in range(nv):
            for j in range(nv):
                row = [F(0)] * (nv * nv)
                # (L m - m L)[i][j] with (m as matrix)[r][c] = m[c][r]
                for k in range(nv):
                    row[i * nv + k] += m[j][k]
                    row[k * nv + j] -= m[k][i]
                eqs.append(row)
    dim = len(tc.kernel(eqs, nv * nv))
    rep("s=%d commutant of I4 and the spatial rotations on the constants has real dimension %d (2 = the numbers)" % (s, dim), dim == 2)
print("ALL", ok_all, "time %.0f s" % (time.time() - t0))
