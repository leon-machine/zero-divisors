import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
from check import *
full = blades(BL)
for c, mm in OFF:
    a = sub(vec(c), GA.sc(mm))
    inv = scal(F(1) / (qf(c) - mm * mm), add(vec(c), GA.sc(mm)))
    print(GA.eq(m(a, inv), ONE), GA.eq(m(inv, a), ONE), len(kernel_of(lambda x: m(a, x), full)))
ca, sa = ROT_HALF
R = add(GA.sc(ca), scal(sa, m(E[1], E[2])))
for c, mm in MASSIVE:
    k = vec(c); a = sub(k, GA.sc(mm)); e = scal(HALF, add(ONE, scal(F(1, mm), k)))
    KL = kernel_of(lambda x: m(a, x), full)
    pinv = scal(F(1, 4 * mm * mm), a)
    kR = m(R, k, rev(R))
    print((len(KL), len(kernel_of(lambda x: m(a, x), blades(EVEN))), len(kernel_of(lambda x: m(a, x), blades(ODD)))),
          GA.eq(m(e, e), e), m(a, e) == {}, GA.eq(a, scal(-2 * mm, sub(ONE, e))), not all(GA.commutes(e, g, S) for g in E),
          same_span(KL, independent([m(e, x) for x in full])), GA.eq(m(a, pinv, a), a), GA.eq(m(pinv, a, pinv), pinv),
          not GA.eq(kR, k), GA.eq(scal(F(1, 4 * mm * mm), sub(kR, GA.sc(mm))), m(R, pinv, rev(R))))
s23, s14 = (1, -1, -1, -1, 1), (1, -1, -1, -1, -1)
i5 = {(0, 1, 2, 3, 4): F(1)}
print(mul(i5, i5, s23), mul(i5, i5, s14))
u = mul(I4, i5, s23)
even23 = blades(EVEN) + [mul(x, i5, s23) for x in blades(EVEN)]
print(u, mul(u, u, s23), all(GA.commutes(u, x, s23) for x in even23))
kk = vec(NULLS[1][0])
print(GA.eq(mul(kk, add(ONE, u), s23), mul(sub(ONE, u), kk, s23)))
# extra direction on the cone
ID = [[F(1) if a == b else F(0) for b in range(4)] for a in range(4)]
for c, _, _ in NULLS:
    k = vec(c)
    print([m(k, riem(ID, k, B)) == {} for B in blades(BIV)], any(riem(ID, k, B) for B in blades(BIV)),
          [ricci(ID, k, E[i]) for i in range(2)], k)
