import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
from check import *
print(scalar_part_symmetric(S), scalar_part_symmetric((1, -1, -1, -1, -1)), scalar_part_symmetric(S6))
A = add(E6[0], scal(2, m6(E6[1], E6[4])), scal(-3, m6(E6[2], E6[3], E6[5])))
Bb = add(scal(5, E6[0]), m6(E6[1], E6[4]), m6(E6[2], E6[3], E6[5]), E6[5])
print(m6(A, Bb).get((), F(0)), sub(m6(A, Bb), m6(Bb, A)).get((), F(0)))
gram = [[acomm(vec(a), vec(b)).get((), F(0)) for b, _, _ in NULLS] for a, _, _ in NULLS]
print(gram)
for a in BIV[:2]:
    for b in BIV[:3]:
        A_, Bb_ = {a: F(1)}, {b: F(1)}
        print(a, b, acomm(A_, Bb_), cmul(tuple(2 * x for x in cpair(A_, Bb_)), ONE))
for c, m1c, m2c in NULLS:
    k, ks, m1, m2 = vec(c), partner(c), vec(m1c), vec(m2c)
    B = comm(k, ks)
    f1, f2, g1, g2 = m(k, m1), m(k, m2), m(ks, m1), m(ks, m2)
    s = [x for x in (1, -1) if GA.eq(f2, scal(x, m(I4, f1)))]
    print(s, acomm(f2, g1), cpair(f1, g1), GA.eq(comm(f1, g1), B), GA.eq(m(g1, f1), m(ks, k)),
          rank([comp(x) for x in (f1, f2, g1, g2, B, m(I4, B))]), GA.eq(comm(B, f1), scal(2, f1)), GA.eq(comm(B, g1), scal(-2, g1)))
