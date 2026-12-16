"""R2: independent recomputation for the record-coupling entity (E4), own code, Fractions only.

Layout differs from the entity's: Cl(4,4) with e_j at 2j, f_j at 2j+1 (interleaved), and for the unit four more
generators at 8..11 with squares (+,-,-,-).  Recomputes:
 (i)   the stored coupling of the records theorem, off_1 + on_1 R, written from that theorem's formal text, equals
       1 + (1 - C) T^2 + S T with T = on_1 (v3 w4 - v4 w3); T^2 = -on_1 Pi, T^3 = -T; the weight (1 + 2 x y S c)/16
       at system turns and angles not in the entity's check; the order statement with another split map;
 (iii) the phase flow of two mode numbers at an angle not in the check, on the flag (e1,f3),(e2,f4),(e3,f1),(e4,f2);
 (iv)  the bound <Pi_+ g E g^-1>_0 <= 1/32 for products of vectors of e_j, I4 f_j not in the check, and for an
       atom of a non-standard flag in place of P_0.
"""
import os
import sys
from fractions import Fraction as F
from itertools import product

LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import GA  # noqa: E402

SQ = (1, -1, 1, -1, 1, -1, 1, -1, 1, -1, -1, -1)
E = [GA.gen(2 * j) for j in range(4)]
Fv = [GA.gen(2 * j + 1) for j in range(4)]
I4 = {(8, 9, 10, 11): F(1)}


def m_(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def dag(x):
    out = {}
    for b, c in x.items():
        g = len(b)
        s = F(-1) ** (g * (g - 1) // 2)
        for k in b:
            s *= SQ[k]
        out[b] = s * c
    return out


def lin(*pairs):
    return GA.add(*[GA.scal(F(c), x) for c, x in pairs])


def sc0(x):
    return x.get((), F(0))


v = [lin((F(1, 2), E[j]), (F(1, 2), Fv[j])) for j in range(4)]
w = [dag(x) for x in v]
on = [m_(v[j], w[j]) for j in range(4)]
off = [m_(w[j], v[j]) for j in range(4)]
P0 = m_(*off)
BM = m_(*Fv)
ONE = GA.sc(1)


def tau(c, x):
    return sc0(m_(lin((1, ONE), (c, BM)), x))


R = {}
h = GA.sub(m_(v[2], w[3]), m_(v[3], w[2]))
Pi = GA.add(m_(on[2], off[3]), m_(off[2], on[3]))
T = m_(on[0], h)
R["(i) T^2 = -on1 Pi, T^3 = -T, T^dag = -T"] = (GA.eq(m_(T, T), GA.neg(m_(on[0], Pi))) and GA.eq(m_(T, T, T), GA.neg(T))
                                               and GA.eq(dag(T), GA.neg(T)))
ok = True
for (C, S) in ((F(12, 13), F(-5, 13)), (F(-15, 17), F(8, 17)), (F(0), F(-1))):
    Rj = lin((1, GA.sub(ONE, Pi)), (C, Pi), (S, h))          # (1 - Pi) + c Pi + s (v_a w_b - v_b w_a)
    Ust = GA.add(off[0], m_(on[0], Rj))                     # U_j = off_0 + on_0 R_j
    U = lin((1, ONE), (1 - C, m_(T, T)), (S, T))
    ok = ok and GA.eq(U, Ust) and GA.eq(m_(U, dag(U)), ONE)
    for (x, y) in ((F(8, 17), F(15, 17)), (F(-7, 25), F(24, 25))):
        psi = m_(lin((x, v[0]), (y, v[1])), v[2], P0)
        At = m_(psi, dag(psi))
        img = m_(U, At, dag(U))
        for c in (F(5, 2), F(-3), F(1, 3)):
            ok = ok and tau(c, At) == F(1, 16) and tau(c, img) == (1 + 2 * x * y * S * c) / 16
R["(i) stored form = rotation; weight (1 + 2xySc)/16 at new angles/turns"] = ok
# the order statement with a different split map: g turning the system modes by (5/13, 12/13)
n1 = lin((1 - F(5, 13), E[0]), (-F(12, 13), E[1]))
n2 = lin((1 - F(5, 13), Fv[0]), (-F(12, 13), Fv[1]))
qn = sc0(m_(n1, n1))
g = GA.scal(1 / qn, m_(n1, n2))
U = lin((1, ONE), (1, m_(T, T)), (1, T))                     # C = 0, S = 1
gv = m_(g, v[0], dag(g))
R["(i) g even unitary, g v1 g^dag = +-(5/13 v1 + 12/13 v2)"] = (GA.eq(m_(g, dag(g)), ONE)
                                                              and (GA.eq(gv, lin((F(5, 13), v[0]), (F(12, 13), v[1])))
                                                                   or GA.eq(gv, lin((-F(5, 13), v[0]), (-F(12, 13), v[1])))))
vals_ug, vals_gu = set(), set()
for bits in product((0, 1), repeat=4):
    p = m_(*[on[j] if bits[j] else off[j] for j in range(4)])
    vals_ug.add(tau(F(2), m_(U, g, p, dag(g), dag(U))))
    vals_gu.add(tau(F(2), m_(g, U, p, dag(U), dag(g))))
k = 2 * F(5, 13) * F(12, 13)
R["(i) order: U g shows (1 +- 120/169 c)/16, g U shows 1/16 only"] = (vals_gu == {F(1, 16)}
                                                                      and vals_ug == {F(1, 16), (1 + 2 * k) / 16, (1 - 2 * k) / 16})
# (iii) phase flow of two mode numbers at (C,S) = (8/17, 15/17)
b = [m_(E[j], Fv[j]) for j in range(4)]
C, S = F(8, 17), F(15, 17)
u = m_(lin((C, ONE), (S, m_(I4, b[0]))), lin((C, ONE), (S, m_(I4, b[1]))))
bs = [m_(E[0], Fv[2]), m_(E[1], Fv[3]), m_(E[2], Fv[0]), m_(E[3], Fv[1])]
ok = GA.eq(m_(u, dag(u)), ONE)
for eps in product((1, -1), repeat=4):
    at = ONE
    for s_, bb in zip(eps, bs):
        at = m_(at, lin((F(1, 2), ONE), (F(s_, 2), bb)))
    for c in (F(7, 3), F(-1, 2)):
        ok = ok and tau(c, m_(u, at, dag(u))) == (1 + eps[0] * eps[1] * (2 * C * S) ** 2 * c) / 16
R["(iii) (1 + e1 e2 (2CS)^2 c)/16 at (8/17, 15/17)"] = ok
# (iv) bound for new products of vectors of the eight self-adjoint generators, on P0 and on an atom of a skew flag
cgen = E + [m_(I4, f) for f in Fv]
vecs = [(2, 0, -1, 0, 0, 3, 0, 1), (0, 1, 1, 1, -1, 0, 0, 2), (5, -1, 0, 0, 0, 0, 2, -3), (1, 1, 1, 1, 1, 1, 1, 1)]
VV = [GA.add(*[GA.scal(F(c), cg) for c, cg in zip(co, cgen) if c]) for co in vecs]
full = m_(v[0], v[1], v[2], v[3], P0)
yp = GA.add(P0, full)
Pip = GA.scal(F(1, 2), m_(yp, dag(yp)))
psk = m_(lin((1, v[0]), (1, v[1])), v[2], P0)                  # atom of the skew flag, as in E4 (i)
Ask = GA.scal(F(1, 2), m_(psk, dag(psk)))
worst = F(0)
ok = True
for word in ((0,), (0, 1), (1, 2, 3), (0, 1, 2, 3), (3, 2), (2, 0, 1)):
    g_ = ONE
    nrm = F(1)
    for kk in word:
        g_ = m_(g_, VV[kk])
        nrm *= sc0(m_(VV[kk], VV[kk]))
    ok = ok and GA.eq(m_(GA.reverse(g_), g_), GA.sc(nrm))
    for At in (P0, Ask):
        val = sc0(m_(Pip, g_, At, GA.reverse(g_))) / nrm
        ok = ok and F(0) <= val <= F(1, 32)
        worst = max(worst, val)
R["(iv) bound <= 1/32 on new products, P0 and a skew-flag atom (max %s)" % worst] = ok
for kk, okk in R.items():
    print(("PASS " if okk else "FAIL ") + kk)
print("failures:", [kk for kk, okk in R.items() if not okk])
