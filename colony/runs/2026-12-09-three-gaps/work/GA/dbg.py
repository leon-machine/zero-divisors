import sys, os
LAB='/home/claude/zero-divisors'
sys.path.insert(0, LAB+'/lib')
import tp_premise, GA
tp_premise.configure(LAB+'/store')
sys.path.insert(0, LAB+'/store/claims/synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole')
import check as C
from fractions import Fraction as F
print('rhos', [C.rho(p) for p in C.SYSTEMS])
one = (F(2, 3), [F(1, 3)], [[F(1)]], [[F(0)]], 1)
print(C.rho(one))
# (iii)
q=C.symm(C.GENERIC); p=C.MOMENTA[0]
qp=C.mapvec(q,p)
st=[q, C.mscal(C.trace(q), C.idmat()), C.mscal(C.Q(p), q), C.mscal(C.Q(p) * C.trace(q), C.idmat()),
                C.mscal(C.trace(q), C.dyad(p)), C.mscal(C.mdot(p, qp), C.idmat()), C.outer(p, qp)]
sol1 = C.madd(C.madd(st[2], st[5]), st[6], -1); sol2=C.madd(st[3], st[4], -1)
print(C.mapvec(sol1,p), C.mapvec(sol2,p), qp, C.mapvec(C.outer(p,qp),p))
print(C.einstein(q,p)); print(C.mscal(F(1,2), C.madd(sol2, sol1, -1)))
print(C.mapvec(C.dyad(p),p), C.Q(p), p)
# (vi)
gens=C.generators(); invs=C.invariants()
for t in gens:
    print('antisym', C.tr_(t)==[[-x for x in r] for r in t], [all(C.mm(S,t)[i][j]+C.mm(S,t)[j][i]==0 for i in range(8) for j in range(8)) for S in invs])
