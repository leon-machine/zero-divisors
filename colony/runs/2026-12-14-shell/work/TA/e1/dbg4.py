import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
from check import *
for c, m1c, m2c in NULLS:
    k, m1, m2 = vec(c), vec(m1c), vec(m2c)
    f1 = wedge(k, m1)
    w1 = lambda B: cmul(cpair(f1, B), f1)
    w2 = lambda B: m(I4, w1(B))
    P1 = lambda A, B: -HALF * sp(A, m(k, B, k))
    res = set()
    bl = blades(BIV)
    for A in bl[:3]:
        for B in bl:
            for C in bl[2:5]:
                for D in bl:
                    lhs = sp(A, w1(B)) * sp(C, w1(D)) + sp(A, w2(B)) * sp(C, w2(D))
                    r1 = P1(A, C) * P1(B, D); r2 = P1(m(I4, A), C) * P1(m(I4, B), D)
                    res.add((lhs == r1 - r2, lhs == r1 + r2, lhs == -r1 + r2))
    print(c, res)
