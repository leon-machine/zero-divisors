"""Scratch: the sum over the two free directions at null k of <T1,e><e,T2>, on sources conserved at k,
against B(T1,T2) = <T1,T2> - 1/2 tr T1 tr T2; and with a seventh (scalar) state: the admixture."""
import sys, importlib.util
from fractions import Fraction as F
sys.path.insert(0,'lib')
import tp_premise; tp_premise.configure('store')
spec = importlib.util.spec_from_file_location('ck','store/claims/synthesis.first-order-field-with-one-scalar-mixing-in-two-frames/check.py')
ck = importlib.util.module_from_spec(spec); spec.loader.exec_module(ck)
globals().update(vars(ck))
import itertools
ok=True
for k,(m1,m2) in NULLS:
    ep, ex = madd(dyad(m1),dyad(m2),-1), outer(m1,m2)
    # sources conserved at k: symmetric T with T(k)=0: solve linear system
    sb=sym_basis()
    rows=[[mapvec(H,k)[n] for H in sb] for n in range(4)]
    # nullspace by brute force: build from vectors orthogonal to k: span{k,m1,m2}: T = sum of outer products
    perp=[list(k),list(m1),list(m2)]
    Ts=[outer(a,b) for a,b in itertools.combinations_with_replacement(perp,2)]
    assert all(mapvec(T,k)==[0]*4 for T in Ts)
    for T1 in Ts:
        for T2 in Ts:
            lhs=F(1,2)*(pair(T1,ep)*pair(ep,T2)+pair(T1,ex)*pair(ex,T2))
            ok&= lhs==bilinear(T1,T2)
    print(k, ok, 10-rank([flat(H) for H in sb if False] or [[0]]), rank(rows))
print(ok)
