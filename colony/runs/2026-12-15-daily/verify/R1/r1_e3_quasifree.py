#!/usr/bin/env python3
"""R1: does an even quasi-free map that does NOT respect the split (a hyperbolic rotation in the planes
(e1,f1) and (e2,f2), product of four rational vectors) expose c on flag atoms?  Four modes, Fock module."""
from fractions import Fraction as Fr
from itertools import product
import r1_e3_recompute as R
N, V, W, e, f = R.setup(4); I = R.eye(N)
mm, ma, ms, T = R.mmul, R.madd, R.msc, R.T
Bm = mm(mm(f[0], f[1]), mm(f[2], f[3]))
def tau(c, x): return (R.trace(x, N) + c * R.trace(mm(Bm, x), N)) / N
y1 = ma(ms(2, e[0]), f[0]); y3 = ma(ms(2, e[1]), f[1])   # Q = 4 - 1 = 3
g = mm(mm(y1, e[0]), mm(y3, e[1]))
ginv = mm(mm(e[1], ms(Fr(1, 3), y3)), mm(e[0], ms(Fr(1, 3), y1)))
assert mm(g, ginv) == I
# flags: standard, and one with u mixing (e1,e3), u' mixing (f2,f4)
flags = {
 'standard': [(e[j], f[j], Fr(1)) for j in range(4)],
 'mixed': [(ma(e[0], e[2]), ma(f[1], f[3]), Fr(2)), (ma(e[0], ms(-1, e[2])), ma(f[1], ms(-1, f[3])), Fr(2)),
           (e[1], f[0], Fr(1)), (e[3], f[2], Fr(1))],
}
for name, fl in flags.items():
    bs = [ms(1 / q, mm(u, up)) for (u, up, q) in fl]
    seen = []
    for eps in product((1, -1), repeat=4):
        A = I
        for i in range(4): A = mm(A, ms(Fr(1, 2), ma(I, ms(eps[i], bs[i]))))
        moved = mm(mm(g, A), ginv)
        w1, w0 = tau(Fr(1), moved), tau(Fr(0), moved)
        if w1 != w0: seen.append((eps, w0, w1 - w0))
    print(name, 'atoms whose weight after the even quasi-free map depends on c:', len(seen), seen[:3])
# a flag pairing (e1,f3), (e2,f4), (e3,f1), (e4,f2): its atoms have components along e1 e2 f3 f4
fl = [(e[0], f[2], Fr(1)), (e[1], f[3], Fr(1)), (e[2], f[0], Fr(1)), (e[3], f[1], Fr(1))]
bs = [ms(1 / q, mm(u, up)) for (u, up, q) in fl]
seen = []
for eps in product((1, -1), repeat=4):
    A = I
    for i in range(4): A = mm(A, ms(Fr(1, 2), ma(I, ms(eps[i], bs[i]))))
    moved = mm(mm(g, A), ginv)
    w1, w0 = tau(Fr(1), moved), tau(Fr(0), moved)
    if w1 != w0: seen.append((eps, w0, w1 - w0))
print('crossed flag: atoms whose weight after the map depends on c:', len(seen), [(s[0], str(s[1]), str(s[2])) for s in seen[:4]])
