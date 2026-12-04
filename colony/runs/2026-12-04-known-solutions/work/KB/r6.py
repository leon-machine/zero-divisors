"""R6 scratch: zero-momentum subtraction of the one-loop self-energy and vertex. Exact."""
import sys
sys.path.insert(0, "/home/claude/phys-graph/lib")
from fractions import Fraction as Fr
import GA
from GA import RF
S = (1, -1, -1, -1)
G = [GA.gen(i) for i in range(4)]
GU = [GA.scal(Fr(1, S[i]), G[i]) for i in range(4)]
I4 = GA.mul(GA.mul(G[0], G[1], S), GA.mul(G[2], G[3], S), S)
def mul(*xs):
    o = xs[0]
    for x in xs[1:]: o = GA.mul(o, x, S)
    return o
def vec(c): return GA.add(*[GA.scal(Fr(c[i]), G[i]) for i in range(4)])
def dot(a, b): return sum((Fr(a[i]) * Fr(b[i]) * S[i] for i in range(4)), Fr(0))
def vadd(a, b, s=1): return tuple(Fr(a[i]) + s * Fr(b[i]) for i in range(4))
def vs(t, a): return tuple(Fr(t) * Fr(a[i]) for i in range(4))
def prop(p, m): return GA.scal(Fr(1) / (dot(p, p) - m * m), GA.add(vec(p), GA.sc(m)))
M = Fr(3)
def photon(l): return Fr(-1) / dot(l, l)        # Feynman line a -> -a/Q(l)
def sig(p, l, m=M):
    return GA.scal(photon(l), GA.add(*[mul(GU[n], prop(vadd(p, l, -1), m), G[n]) for n in range(4)]))
def lam(pp, p, h, l, m=M):
    """h_mu Lambda^mu(p', p; l)"""
    return GA.scal(photon(l), GA.add(*[mul(GU[n], prop(vadd(pp, l, -1), m), vec(h), prop(vadd(p, l, -1), m), G[n]) for n in range(4)]))
Z = (0, 0, 0, 0)
def sigR(p, l): return GA.add(sig(p, l), GA.neg(sig(Z, l)), lam(Z, Z, p, l))
def lamR(pp, p, h, l): return GA.sub(lam(pp, p, h, l), lam(Z, Z, h, l))
# KB-c
l = (2, 1, -1, 3); p = (1, 0, 4, -2); h = (3, 3, 1, 1)
ph = vadd(p, h)
print("WT raw ", GA.eq(GA.sub(sig(ph, l), sig(p, l)), GA.neg(lam(ph, p, h, l))))
print("WT subtr", GA.eq(GA.sub(sigR(ph, l), sigR(p, l)), GA.neg(lamR(ph, p, h, l))))
print(GA.is_zero(sigR(p,l)), GA.is_zero(lamR(ph,p,h,l)))
# multivectors over RF in a variable
def rmul(x, y):
    out = {}
    for b1, c1 in x.items():
        for b2, c2 in y.items():
            s, b = GA.blade_mul(b1, b2, S)
            if s == 0: continue
            c = c1 * c2 * RF.const(s)
            out[b] = (out[b] + c) if b in out else c
    return {b: c for b, c in out.items() if not c.is_zero()}
def radd(*xs):
    out = {}
    for x in xs:
        for b, c in x.items(): out[b] = (out[b] + c) if b in out else c
    return {b: c for b, c in out.items() if not c.is_zero()}
def rsc(c, x): return {b: c * v for b, v in x.items() if not (c * v).is_zero()}
def lift(x): return {b: RF.const(c) for b, c in x.items()}
t = RF.var()
def rvec_line(a, u):  # a + t u as RF multivector
    return {(i,): RF.const(Fr(a[i])) + t * RF.const(Fr(u[i])) for i in range(4) if (a[i] != 0 or u[i] != 0)}
def rdot_line(a, u):  # Q(a + t u)
    out = RF.const(0)
    for i in range(4): out = out + RF.const(Fr(S[i])) * (RF.const(Fr(a[i])) + t * RF.const(Fr(u[i]))) * (RF.const(Fr(a[i])) + t * RF.const(Fr(u[i])))
    return out
def rprop(a, u, m=M):
    """S(a + t u)"""
    num = radd(rvec_line(a, u), {(): RF.const(m)})
    return rsc(RF.const(1) / (rdot_line(a, u) - RF.const(m * m)), num)
def rsig(p, u, m=M):  # l = t u, fermion p - t u
    ph_ = RF.const(-1) / rdot_line(Z, u)
    return rsc(ph_, radd(*[rmul(rmul(lift(GU[n]), rprop(p, vs(-1, u), m)), lift(G[n])) for n in range(4)]))
def rlam(pp, p, h, u, m=M):
    ph_ = RF.const(-1) / rdot_line(Z, u)
    return rsc(ph_, radd(*[rmul(rmul(rmul(rmul(lift(GU[n]), rprop(pp, vs(-1, u), m)), lift(vec(h))), rprop(p, vs(-1, u), m)), lift(G[n])) for n in range(4)]))
def deg(f):
    n, d = GA.ptrim(list(f.num)), GA.ptrim(list(f.den))
    return len(n) - len(d)
def maxdeg(x): return max(deg(c) for c in x.values())
def lowdeg(f):  # order of the pole/zero at t = 0
    n, d = GA.ptrim(list(f.num)), GA.ptrim(list(f.den))
    k1 = next(i for i, c in enumerate(n) if c != 0); k2 = next(i for i, c in enumerate(d) if c != 0)
    return k1 - k2
for u in [(2, 1, -1, 3), (1, 0, 0, 0), (3, 1, 1, 1), (1, 2, 2, 0)]:
    s_raw = rsig(p, u); s_R = radd(rsig(p, u), rsc(RF.const(-1), rsig(Z, u)), rlam(Z, Z, p, u))
    l_raw = rlam(ph, p, h, u); l_R = radd(rlam(ph, p, h, u), rsc(RF.const(-1), rlam(Z, Z, h, u)))
    print(u, dot(u,u), "decay sigma", maxdeg(s_raw), "sigma_R", maxdeg(s_R), "lam", maxdeg(l_raw), "lam_R", maxdeg(l_R),
          "IR sig0", min(lowdeg(c) for c in rsig(Z,u).values()), "IR lam0", min(lowdeg(c) for c in rlam(Z,Z,h,u).values()))
# Taylor: d/ds sigma(s p) at 0 = - p.lambda(0,0)
s = RF.var()
def rsig_s(p, l, m=M):
    ph_ = photon(l)
    out = []
    for n in range(4):
        a = vs(-1, l)
        num = radd({(i,): RF.const(Fr(a[i])) + s * RF.const(Fr(p[i])) for i in range(4)}, {(): RF.const(m)})
        q = RF.const(0)
        for i in range(4): q = q + RF.const(Fr(S[i])) * (RF.const(Fr(a[i])) + s * RF.const(Fr(p[i]))) * (RF.const(Fr(a[i])) + s * RF.const(Fr(p[i])))
        Sx = rsc(RF.const(1) / (q - RF.const(m * m)), num)
        out.append(rmul(rmul(lift(GU[n]), Sx), lift(G[n])))
    return rsc(RF.const(ph_), radd(*out))
ss = rsig_s(p, l)
der = {b: c.deriv() for b, c in ss.items()}
der0 = {b: c.deriv().eval(Fr(0)) for b, c in ss.items()}
der0 = {b: v for b, v in der0.items() if v != 0}
print("Taylor order 1:", GA.eq(der0, GA.neg(lam(Z, Z, p, l))))
val0 = {b: v for b, v in ((b, c.eval(Fr(0))) for b, c in ss.items()) if v != 0}
print("Taylor order 0:", GA.eq(val0, sig(Z, l)))
