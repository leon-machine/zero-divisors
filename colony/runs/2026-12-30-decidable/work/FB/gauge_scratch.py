"""Scratch KB1: the stored sphere operator T~ in the constant frame, exactly.
Trig polynomials in c1 = cos(th/2), s1 = sin(th/2), c2 = cos(ph/2), s2 = sin(ph/2), normal form s^2 -> 1 - c^2."""
import os, sys
from fractions import Fraction as F
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import GA, tp_premise
tp_premise.configure(os.path.join(LAB, "store"))
L = tp_premise.premise("synthesis.spherical-harmonics-of-the-two-sphere-derived-with-their-completeness")
Poly, X_MV, vgrad, mvd, S3, XC = L["Poly"], L["X_MV"], L["vgrad"], L["mvd"], L["S3"], L["XC"]

class TP(object):
    """sum of coefficient * c1^a s1^b c2^c s2^d with b, d in {0, 1} after reduction."""
    __slots__ = ("t",)
    def __init__(self, t=None):
        cur = {}
        for e, c in (t or {}).items():
            if c != 0: cur[e] = cur.get(e, F(0)) + F(c)
        # reduce s^2 -> 1 - c^2
        while True:
            hi = [e for e in cur if e[1] >= 2 or e[3] >= 2]
            if not hi: break
            e = hi[0]; c = cur.pop(e)
            if e[1] >= 2:
                for ee, cc in (((e[0], e[1]-2, e[2], e[3]), c), ((e[0]+2, e[1]-2, e[2], e[3]), -c)):
                    cur[ee] = cur.get(ee, F(0)) + cc
            else:
                for ee, cc in (((e[0], e[1], e[2], e[3]-2), c), ((e[0], e[1], e[2]+2, e[3]-2), -c)):
                    cur[ee] = cur.get(ee, F(0)) + cc
        self.t = {e: c for e, c in cur.items() if c != 0}
    def __add__(self, o):
        o = _T(o); out = dict(self.t)
        for e, c in o.t.items(): out[e] = out.get(e, F(0)) + c
        return TP(out)
    __radd__ = __add__
    def __neg__(self): return TP({e: -c for e, c in self.t.items()})
    def __sub__(self, o): return self + (-_T(o))
    def __rsub__(self, o): return _T(o) - self
    def __mul__(self, o):
        o = _T(o); out = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                e = tuple(a + b for a, b in zip(e1, e2))
                out[e] = out.get(e, F(0)) + c1 * c2
        return TP(out)
    __rmul__ = __mul__
    def __eq__(self, o): return (self - _T(o)).t == {}
    def __ne__(self, o): return not self.__eq__(o)
    def __hash__(self): return hash(tuple(sorted(self.t.items())))
def _T(o): return o if isinstance(o, TP) else TP({(0,0,0,0): F(o)})
c1, s1, c2, s2 = TP({(1,0,0,0): 1}), TP({(0,1,0,0): 1}), TP({(0,0,1,0): 1}), TP({(0,0,0,1): 1})
def dth(p):
    out = TP()
    for (a, b, c, d), co in p.t.items():
        if a: out = out + TP({(a-1, b+1, c, d): -co * F(a, 2)})
        if b: out = out + TP({(a+1, b-1, c, d): co * F(b, 2)})
    return out
def dph(p):
    out = TP()
    for (a, b, c, d), co in p.t.items():
        if c: out = out + TP({(a, b, c-1, d+1): -co * F(c, 2)})
        if d: out = out + TP({(a, b, c+1, d-1): co * F(d, 2)})
    return out
sinth, costh = 2*s1*c1, c1*c1 - s1*s1
sinph, cosph = 2*s2*c2, c2*c2 - s2*s2
assert dth(sinth) == costh and dth(costh) == -sinth and dph(sinph) == cosph

S13 = GA.sig(1, 3)
g = [GA.gen(i) for i in range(4)]
def m13(*xs):
    out = xs[0]
    for y in xs[1:]: out = GA.mul(out, y, S13)
    return out
sig = [None, m13(g[1], g[0]), m13(g[2], g[0]), m13(g[3], g[0])]   # sigma_k = gamma_k gamma_0
def msc(c, A):
    out = {}
    for b, v in A.items():
        w = v * c
        if w != 0: out[b] = w
    return out
# embedding of Cl(3,0) blades (indices 0,1,2 <-> a1,a2,a3 = sigma_2, sigma_3, sigma_1) into Cl(1,3)
avec = [sig[2], sig[3], sig[1]]
def emb_blade(b):
    out = {(): F(1)}
    for i in b: out = m13(out, avec[i])
    return out
# position on the sphere, polar axis a3: x = sin th cos ph a1 + sin th sin ph a2 + cos th a3
xs = [sinth*cosph, sinth*sinph, costh]
def compose(p):   # Poly in x1,x2,x3 -> TP
    out = TP()
    for (a, b, c), co in p.t.items():
        term = _T(co)
        for _ in range(a): term = term * xs[0]
        for _ in range(b): term = term * xs[1]
        for _ in range(c): term = term * xs[2]
        out = out + term
    return out
def embed(A):   # Cl(3,0) Poly-multivector -> Cl(1,3) TP-multivector on the sphere
    out = {}
    for b, p in A.items():
        out = GA.add(out, msc(compose(p), emb_blade(b)))
    return {k: v for k, v in out.items() if v != 0}
# rotor R = exp(-ph a1a2/2) exp(-th a3a1/2), a1a2 = sigma_2 sigma_3, a3a1 = sigma_1 sigma_2
a1a2, a3a1 = m13(sig[2], sig[3]), m13(sig[1], sig[2])
Rph = GA.add(msc(c2, {(): F(1)}), msc(-s2, a1a2))
Rth = GA.add(msc(c1, {(): F(1)}), msc(-s1, a3a1))
R = m13(Rph, Rth); Rt = GA.reverse(R)
one = m13(R, Rt)
assert one == {(): TP({(0,0,0,0): 1})}, one
# R sigma_1 R~ = n, R sigma_2 R~ = e_theta, R sigma_3 R~ = e_phi
n = embed(X_MV)
assert GA.sub(m13(R, sig[1], Rt), n) == {}
eth = GA.add(msc(costh*cosph, avec[0]), msc(costh*sinph, avec[1]), msc(-sinth, avec[2]))
eph = GA.add(msc(-sinph, avec[0]), msc(cosph, avec[1]))
assert GA.sub(m13(R, sig[2], Rt), eth) == {} and GA.sub(m13(R, sig[3], Rt), eph) == {}
print("rotor frame ok")
def D(A, f): return {b: f(v) for b, v in A.items() if f(v) != 0}
gu = [g[0], GA.neg(g[1]), GA.neg(g[2]), GA.neg(g[3])]   # reciprocal frame gamma^a
def sinT(Phi):   # sin(th) * T~ Phi = gamma^0 gamma^1 [gamma^2 (sin d_th + cos/2) + gamma^3 d_ph] Phi gamma_0
    KP = GA.add(m13(gu[2], GA.add(msc(sinth, D(Phi, dth)), msc(costh * F(1, 2), Phi))), m13(gu[3], D(Phi, dph)))
    return m13(gu[0], gu[1], KP, g[0])
# Cl(3,0) side
def mmul(A, B): return GA.mul(A, B, S3)
def pmsc(c, A):
    out = {}
    for b, v in A.items():
        w = v * c
        if w != 0: out[b] = w
    return out
def euler_mv(A): return GA.add(*[pmsc(XC[i], mvd(A, i)) for i in range(3)])
def gam(A): return GA.sub(mmul(X_MV, vgrad(A)), euler_mv(A))
def hat(A): return {b: (c if len(b) % 2 == 0 else c * (-1)) for b, c in A.items()}
def Tc(A): return GA.sub(hat(A), gam(hat(A)))
BL = GA.all_blades(3)
bad = 0; n_tests = 0
for k in range(0, 3):
    for e in L["monos"](k):
        for b in BL:
            Psi = {b: L["mono"](e)}
            Phi = m13(Rt, embed(Psi))
            lhs = sinT(Phi)
            rhs = msc(sinth, m13(Rt, embed(Tc(Psi))))
            n_tests += 1
            if GA.sub(lhs, rhs) != {}: bad += 1
print("tests", n_tests, "failures of  T~ = R~ (1 - x^grad) hat R :", bad)
# wrong variants must fail
Psi = {(0,): L["mono"]((1, 0, 0))}
Phi = m13(Rt, embed(Psi))
w1 = msc(sinth, m13(Rt, embed(GA.sub(Psi, gam(Psi)))))          # without the grade involution
w2 = msc(sinth, m13(Rt, embed(GA.neg(gam(hat(Psi))))))          # without the 1
print("variant without hat differs:", GA.sub(sinT(Phi), w1) != {}, " without the 1 differs:", GA.sub(sinT(Phi), w2) != {})
