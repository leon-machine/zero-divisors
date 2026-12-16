"""I1 scratch: dictionary bivectors of Cl(2,4) <-> field operators of day 2; lowest-level types."""
import sys, os, importlib.util, time
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
from fractions import Fraction as F
p = os.path.join(LAB, "store/claims/synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point/check.py")
spec = importlib.util.spec_from_file_location("d2", p); d2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(d2)

# Cl(2,4): order e0, e1, e2, e3, nu, em ; squares + - - - + -
SQ = (1, -1, -1, -1, 1, -1)
g = [GA.gen(i) for i in range(6)]
mul = lambda *xs: __import__("functools").reduce(lambda a, b: GA.mul(a, b, SQ), xs)
comm = lambda a, b: GA.sub(mul(a, b), mul(b, a))
NINF = GA.add(g[4], g[5]); NO = GA.scal(F(1, 2), GA.sub(g[4], g[5]))
I6 = mul(*g)
Z = mul(g[0], g[4])
W4 = mul(g[1], g[2], g[3], g[5])
print("I6^2", mul(I6, I6), "Z^2", mul(Z, Z), "W4^2", mul(W4, W4))
print("W4 == Z I6 ?", GA.eq(W4, mul(Z, I6)), " W4 == -Z I6 ?", GA.eq(W4, GA.neg(mul(Z, I6))))
def vec(a): return GA.add(*[GA.scal(F(a[i]), g[i]) for i in range(4) if a[i]])
def p_(a): return GA.scal(F(1, 2), mul(vec(a), NINF))
def k_(a): return GA.scal(-1, mul(vec(a), NO))
d_ = GA.scal(F(1, 2), mul(g[4], g[5]))
def m_(B): return GA.scal(F(-1, 2), B)
fr = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
print("Z/2 == (p_e0 - k_e0)/2:", GA.eq(GA.scal(F(1,2), Z), GA.scal(F(1,2), GA.sub(p_(fr[0]), k_(fr[0])))))
for j in (1,2,3):
    print("e_j e_- == p_j + k_j:", GA.eq(mul(g[j], g[5]), GA.add(p_(fr[j]), k_(fr[j]))))
# brackets in Cl(2,4)
eta = (1,-1,-1,-1)
ok = True
for a in range(4):
    ok &= GA.eq(comm(d_, p_(fr[a])), GA.neg(p_(fr[a]))) and GA.eq(comm(d_, k_(fr[a])), k_(fr[a]))
    for b in range(4):
        ab = GA.scal(F(1,2), GA.sub(mul(g[a], g[b]), mul(g[b], g[a])))
        rhs = GA.sub(GA.scal(2*(eta[a] if a==b else 0), d_), GA.scal(2, m_(ab)))
        ok &= GA.eq(comm(k_(fr[a]), p_(fr[b])), rhs)
        ok &= GA.is_zero(comm(p_(fr[a]), p_(fr[b]))) and GA.is_zero(comm(k_(fr[a]), k_(fr[b])))
print("bracket relations D,P,K in Cl(2,4):", ok)

# field side: which t has the lowest level killed by lambda(e_i e_j + eps e_k e_-)?
t0 = time.time()
E = d2.E; S = d2.S
def rot(i, j): return GA.mul(E[i], E[j], S)
vals = d2.value_basis(2)
for sgn in (1, -1):
    for eps in (1, -1):
        allz = True
        for (i, j, k) in ((1, 2, 3), (2, 3, 1), (3, 1, 2)):
            B = rot(i, j)
            a = fr[k]
            for iv in (0, 3, 7):
                v = vals[iv]
                num, q, pw = d2.cayley(v, 0, sgn)
                mpart = d2.rat_apply(lambda W: d2.Mrot(B, W), lambda c: d2._vf_M(B, c), num, q, pw)
                ppart = d2.rat_apply(lambda W: d2.P(a, W), lambda c: d2._vf_P(a, c), num, q, pw)
                kpart = d2.rat_apply(lambda W: d2.K(a, W), lambda c: d2._vf_K(a, c), num, q, pw)
                tot = d2.fadd(d2.fscal(-2, mpart), d2.fscal(eps, d2.fadd(ppart, kpart)))
                allz &= d2.fzero(tot)
        print("t = %+d I4, lambda(e_i e_j + (%+d) e_k e_-) kills lowest level:" % (sgn, eps), allz)
print("time", time.time() - t0)
