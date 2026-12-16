"""R2: independent recomputation for the contact-term entity (E3).

Route: take H from the STORED check of field-theory.contact-interactions-tower (its own _H, _spinor, CONFIGS),
work in the twelve-generator algebra Cl(1,3) + four tower planes with I4 = g0 g1 g2 g3 as an actual blade
(no QI numbers), and recompute: (a) that the entity's H is the stored H; (b) m by the trace route
m = 16 <X^dagger H>_{0 or I4}; (c) the nested commutators Y2, Y3, T; (d) tau_c(u E0 u^dagger) at rational
points of the circle that the entity's check does not use; (e) E3 (iv) and whether Pi (s12 + s34) is a
conjugate of Pi_+ by a product of vectors of the eight self-adjoint generators (E4 (iv)).
Fractions only.
"""
import importlib.util
import os
import sys
from fractions import Fraction as F

LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import GA  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


import tp_premise  # noqa: E402
tp_premise.configure(os.path.join(LAB, "store"))
ST = load(LAB + "/store/claims/field-theory.contact-interactions-tower/check.py", "stored_ct")
E3 = load(LAB + "/store/claims/synthesis.stored-contact-term-with-the-unit-generates-every-even-unitary-map-of-four-modes/check.py", "e3")

SQ = ST.ST                      # (1,-1,-1,-1, 1,-1, 1,-1, 1,-1, 1,-1)
I4 = {(0, 1, 2, 3): F(1)}


def m_(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def comm(x, y):
    return GA.sub(m_(x, y), m_(y, x))


def dag(x):
    return ST._star(x, SQ)


def scalar(x):
    return x.get((), F(0))


def i4part(x):
    return x.get((0, 1, 2, 3), F(0))


results = {}
# (a) the stored H at CONFIGS[0], against the entity's
us = [ST._spinor(k) for k in ST.CONFIGS[0]]
H = ST._H(us)
H_e3, _ = E3.stored_contact_term()
results["a: entity H == stored _H(CONFIGS[0])"] = GA.eq(H, H_e3)
results["a: entity CONFIG == stored CONFIGS[0]"] = tuple(E3.CONFIG) == tuple(ST.CONFIGS[0])
results["a: H* = H"] = GA.eq(dag(H), H)

PL = ST._pl()
v = [p[0] for p in PL]
w = [p[1] for p in PL]
on = [m_(v[j], w[j]) for j in range(4)]
off = [m_(w[j], v[j]) for j in range(4)]
X = m_(v[2], v[3], w[1], w[0])                 # v3 v4 w2 w1, modes numbered 1..4
Xd = dag(X)
E0 = m_(on[0], on[1], off[2], off[3])
results["X^dagger X = E0"] = GA.eq(m_(Xd, X), E0)
# (b) m by the trace route: <X^dagger H> = m <X^dagger X> = m/16 (other weight parts are trace-orthogonal)
z = m_(Xd, H)
m_re, m_im = 16 * scalar(z), 16 * i4part(z)
results["b: m by trace route = 3/20 + (1/5) I4"] = (m_re, m_im) == (F(3, 20), F(1, 5))
amp, form = ST._amplitude(H)
results["b: stored amplitude routine gives the same m"] = form and amp == GA.QI(m_re, m_im)
mel = GA.add(GA.sc(m_re), GA.scal(m_im, I4))
mbar = GA.sub(GA.sc(m_re), GA.scal(m_im, I4))
results["b: s = Q(k1+k2) = 100 and |m|^2 = c1c2c3c4 s^2/4"] = None
cs = [ST._cnorm(k, f)[0] for k, f in zip(ST.CONFIGS[0], us)]
prodc = cs[0] * cs[1] * cs[2] * cs[3]
s = ST._mink([ST.CONFIGS[0][0][i] + ST.CONFIGS[0][1][i] for i in range(4)])
results["b: s = Q(k1+k2) = 100 and |m|^2 = c1c2c3c4 s^2/4"] = (s == 100 and m_re ** 2 + m_im ** 2 == prodc * s * s / 4)
print("spinor norms c_i:", cs, " c1c2c3c4 =", prodc, " s =", s)

# (c) nested commutators in the twelve-generator algebra
I4H = m_(I4, H)


def D(j, x):
    return comm(m_(I4, on[j]), x)


Y = I4H
for j in range(4):
    Y = D(j, D(j, Y))
Y2 = GA.scal(F(1, 2), GA.sub(Y, D(0, D(1, Y))))
Y3 = D(0, Y2)
results["c: Y2 = I4 (m X + mbar X^dagger)"] = GA.eq(Y2, m_(I4, GA.add(m_(mel, X), m_(mbar, Xd))))
results["c: Y3 = m X - mbar X^dagger"] = GA.eq(Y3, GA.sub(m_(mel, X), m_(mbar, Xd)))
T = GA.scal(1 / (m_re ** 2 + m_im ** 2), GA.sub(GA.scal(m_re, Y3), GA.scal(m_im, Y2)))
results["c: T = X - X^dagger, no I4 part"] = GA.eq(T, GA.sub(X, Xd)) and all(0 not in b for b in T)
results["c: T^3 = -T, T^dagger = -T"] = GA.eq(m_(T, T, T), GA.neg(T)) and GA.eq(dag(T), GA.neg(T))

# (d) weights at rational points of the circle not in the entity's check
BM = m_(*[GA.gen(5 + 2 * j) for j in range(4)])


def tau(c, x):
    y = m_(GA.add(GA.sc(1), GA.scal(c, BM)), x)
    return scalar(y), i4part(y)


TT = m_(T, T)
for (C, S_) in ((F(5, 13), F(12, 13)), (F(-8, 17), F(15, 17)), (F(119, 169), F(-120, 169))):
    u = GA.add(GA.sc(1), GA.scal(1 - C, TT), GA.scal(S_, T))
    Eu = m_(u, E0, dag(u))
    ok = GA.eq(m_(u, dag(u)), GA.sc(1))
    for c in (F(3), F(-5, 4), F(7, 6)):
        ok = ok and tau(c, Eu) == ((1 - 2 * C * S_ * c) / 16, F(0))
    results["d: (1 - 2CSc)/16 at (C,S) = (%s,%s)" % (C, S_)] = ok
# the h = 169 member of the family: 2CS = (h^2 - 1)/h^2, negative at c = 1 + 1/1000 for the sign that makes it so
C, S_ = F(119, 169), F(120, 169)
results["d: 2CS = 28560/28561 at h = 169"] = 2 * C * S_ == F(28560, 28561)
u = GA.add(GA.sc(1), GA.scal(1 - C, TT), GA.scal(S_, T))
results["d: weight negative at c = 1001/1000 (h=169)"] = tau(F(1001, 1000), m_(u, E0, dag(u)))[0] < 0
results["d: H does not commute with E0"] = not GA.eq(comm(H, E0), {})

# (e) E3 (iv): Pi of s12 + s34, and is it e1 e3 Pi_+ (e1 e3)^-1 style conjugate under Gamma of E4 (iv)?
P0 = m_(*off)
s12 = m_(v[0], v[1], P0)
s34 = m_(v[2], v[3], P0)
s1234 = m_(v[0], v[1], v[2], v[3], P0)
y = GA.add(s12, s34)
Pi = GA.scal(F(1, 2), m_(y, dag(y)))
yp = GA.add(P0, s1234)
Pip = GA.scal(F(1, 2), m_(yp, dag(yp)))
results["e: Pi idempotent, <Pi> = 1/16"] = GA.eq(m_(Pi, Pi), Pi) and scalar(Pi) == F(1, 16)
u = GA.add(GA.sc(1), GA.scal(1 - F(3, 5), TT), GA.scal(F(4, 5), T))
Eu = m_(u, E0, dag(u))
results["e: <Pi u E0 u^dag> = 49/800, lambda_{3/2} = -47/1600"] = (scalar(m_(Pi, Eu)) == F(49, 800)
                                                                   and F(1, 16) - F(3, 2) * F(49, 800) == F(-47, 1600))
# products of two of the eight self-adjoint generators e_j, I4 f_j (generators 4+2j and I4 * (5+2j))
EV = [GA.gen(4 + 2 * j) for j in range(4)]
FV = [GA.gen(5 + 2 * j) for j in range(4)]
eight = EV + [m_(I4, f) for f in FV]
found = []
for a in range(8):
    for b in range(a + 1, 8):
        g = m_(eight[a], eight[b])
        conj = m_(g, Pip, GA.reverse(g) if False else dag(g))
        if GA.eq(conj, Pi):
            found.append((a, b))
results["e: Pi = g Pi_+ g^dagger for a product g of two of the eight generators %s" % found] = len(found) > 0

bad = [k for k, ok in results.items() if not ok]
for k, ok in results.items():
    print(("PASS " if ok else "FAIL ") + k)
print("failures:", bad)
