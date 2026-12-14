import sys
LAB='/home/claude/zero-divisors'
sys.path.insert(0, LAB+'/lib')
import tp_premise, GA
tp_premise.configure(LAB+'/store')
sys.path.insert(0, LAB+'/store/claims/synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole')
import check as C
from check import *
k, v, w = vec((1, 0, 0, 1)), vec((0, 2, -1, 0)), vec((1, 3, 0, 2))
kv = mul(k, v, S)
print(dot(k,k), dot(k,v), clean(mul(kv,kv,S)))
M0 = add(add(wedge(E[0], E[2]), scal(F(3), E[1])), scal(F(2), wedge(E[1], E[3])))
M1 = add(wedge(E[2], E[3]), scal(F(-1), E[0]))
u = vec((2, 1, 0, 1))
Om = {0: add(scal(F(1, 2), wedge(E[0], E[1])), wedge(E[1], E[2])), 1: scal(F(3), wedge(E[0], E[3])),
      2: add(wedge(E[1], E[3]), scal(F(-2), wedge(E[0], E[2]))), 3: scal(F(1, 3), wedge(E[2], E[3]))}
phi0=F(2,3)
for mu_ in range(4):
    a=REC[mu_]; aw,au=dot(a,w),dot(a,u)
    U=lambda s: add({(): F(1)}, scal(F(1, 2) * (phi0 + s * aw), kv))
    Ut=lambda s: add({(): F(1)}, scal(F(-1, 2) * (phi0 + s * aw), kv))
    Mf=lambda s: add(M0, scal(F(5) + s * au, M1))
    Mp=lambda s: mul(mul(U(s), Mf(s), S), Ut(s), S)
    print(mu_, aw, au, clean(sub(mul(U(F(1)), Ut(F(1)), S), {(): F(1)})))
    dMp = scal(F(1, 12), sub(scal(F(8), sub(Mp(F(1)), Mp(F(-1)))), sub(Mp(F(2)), Mp(F(-2)))))
    dM = scal(au, M1); dU = scal(F(1, 2) * aw, kv)
    for coeff in (F(-2),F(-1),F(2)):
        Omp = add(mul(mul(U(0), Om[mu_], S), Ut(0), S), scal(coeff, mul(dU, Ut(0), S)))
        lhs = add(dMp, cross(Omp, Mp(0)))
        rhs = mul(mul(U(0), add(dM, cross(Om[mu_], Mf(0))), S), Ut(0), S)
        print('  ',coeff, clean(sub(lhs, rhs)) == {})
