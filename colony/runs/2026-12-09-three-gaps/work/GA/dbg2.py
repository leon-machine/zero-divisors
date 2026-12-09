import sys
LAB='/home/claude/zero-divisors'
sys.path.insert(0, LAB+'/lib')
import tp_premise, GA
tp_premise.configure(LAB+'/store')
sys.path.insert(0, LAB+'/store/claims/synthesis.fields-that-can-mix-with-the-first-order-gravitational-field-and-the-null-pole')
import check as C
from fractions import Fraction as F
gens=C.generators(); invs=C.invariants()
def comm(a,b):
    ab,ba=C.mm(a,b),C.mm(b,a); return [[ab[i][j]-ba[i][j] for j in range(8)] for i in range(8)]
neg=lambda t:[[-x for x in r] for r in t]
print(comm(gens[0],gens[1])==neg(gens[2]), comm(gens[0],gens[1])==gens[2], [comm(gens[3],gens[j])==[[0]*8]*8 for j in range(3)])
vacua = [[F(3), F(0), F(0), F(0), F(2), F(0), F(0), F(0)],[F(3), F(1), F(0), F(2), F(2), F(-1), F(1), F(0)]]
res=[];od=[]
for v in vacua:
    grads = [[2 * x for x in C.mv(Sm, v)] for Sm in invs]
    tvs = [C.mv(t, v) for t in gens]; od.append(C.rank(tvs))
    print(all(C.vv(g, tv) == 0 for g in grads for tv in tvs), 'gradrank', C.rank(grads))
    for weights in ((1, 2, 0, 0), (1, 2, 3, 5), (0, 0, 0, 0)):
        mu = [[sum(F(w) * g[i] * g[j] for w, g in zip(weights, grads)) for j in range(8)] for i in range(8)]
        for coup in ((1, 0, 0, 0), (1, 1, 0, 0), (0, 0, 1, 0), (2, 0, 0, 1)):
            c = [sum(F(f) * g[i] for f, g in zip(coup, grads)) for i in range(8)]
            res.append((C.rank(mu), C.rank(mu + [c]) == C.rank(mu)))
print(od); print(res)
