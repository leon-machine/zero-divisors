import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
from check import *
out=[]
for c, m1c, m2c in NULLS:
    k, m1 = vec(c), vec(m1c)
    f1 = wedge(k, m1)
    w = lambda B: cmul(cpair(f1, B), f1)
    w2 = lambda B: m(I4, w(B))
    bl = blades(BIV)
    out.append(sp(bl[0], w(bl[0])) ** 2 + sp(bl[0], w2(bl[0])) ** 2)
print(out)
