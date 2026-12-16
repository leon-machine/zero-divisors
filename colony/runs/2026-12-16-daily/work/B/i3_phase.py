"""I3 scratch (B): with I_4 a scalar, the phase flow of two mode numbers for a quarter period,
followed by a rational-flag record, separates tau_c.  Cl_Q(4,4) x Cl(1,3): generators
e1..e4 (idx 0..3, +1), f1..f4 (idx 4..7, -1), g0 (idx 8, +1), g1..g3 (idx 9..11, -1)."""
import sys
sys.path.insert(0, "/home/claude/zero-divisors/lib")
from fractions import Fraction as F
from itertools import product
import GA
SQ = tuple([1]*4 + [-1]*4 + [1] + [-1]*3)
ONE = GA.sc(1)
def P(*xs):
    out = ONE
    for x in xs: out = GA.mul(out, x, SQ)
    return out
def dag(x):
    out = {}
    for b, c in x.items():
        g = len(b); s = F(-1)**(g*(g-1)//2)
        for k in b: s *= SQ[k]
        out[b] = s*c
    return out
e = [GA.gen(i) for i in range(4)]; f = [GA.gen(4+i) for i in range(4)]
I4 = P(*[GA.gen(8+i) for i in range(4)])
Bm = P(*f)
b = [P(e[i], f[i]) for i in range(4)]
def tau(c, x):
    return P(GA.add(ONE, GA.scal(c, Bm)), x).get((), F(0))
# u = (1 + I4 b1)(1 + I4 b2)/2 = exp(I4 (b1+b2) pi/4)
u = GA.scal(F(1,2), P(GA.add(ONE, P(I4, b[0])), GA.add(ONE, P(I4, b[1]))))
print("u u^dag = 1:", GA.eq(P(u, dag(u)), ONE))
print("u e1 u^dag:", P(u, e[0], dag(u)), " -I4 f1:", GA.neg(P(I4, f[0])))
# rational flag: modes (e1,f3),(e2,f4),(e3,f1),(e4,f2)
bs = [P(e[0], f[2]), P(e[1], f[3]), P(e[2], f[0]), P(e[3], f[1])]
vals = {}
for eps in product((1,-1), repeat=4):
    E = ONE
    for s, bb in zip(eps, bs): E = P(E, GA.scal(F(1,2), GA.add(ONE, GA.scal(s, bb))))
    UE = P(u, E, dag(u))
    for c in (F(2), F(-2), F(1,2)):
        vals.setdefault(c, []).append(tau(c, UE))
    assert tau(F(2), E) == F(1,16)
for c, v in vals.items(): print("c =", c, sorted(set(v)), "sum", sum(v))
print("u^dag Bm u:", P(dag(u), Bm, u))
# general rational angle: u_t = (C + S I4 b1)(C + S I4 b2), C^2+S^2=1
for (a_, b_, h_) in [(3,4,5),(20,21,29)]:
    C, S = F(a_,h_), F(b_,h_)
    ut = P(GA.add(GA.sc(C), GA.scal(S, P(I4, b[0]))), GA.add(GA.sc(C), GA.scal(S, P(I4, b[1]))))
    E = ONE
    for s, bb in zip((1,1,1,1), bs): E = P(E, GA.scal(F(1,2), GA.add(ONE, GA.scal(s, bb))))
    print(a_, b_, h_, "tau_2:", tau(F(2), P(ut, E, dag(ut))), " (2CS)^2 =", (2*C*S)**2)
