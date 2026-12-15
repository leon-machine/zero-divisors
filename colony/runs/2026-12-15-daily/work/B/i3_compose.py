"""I3, K3.2: two copies of four modes; flags of eight modes that mix the copies.  Exact."""
import sys, time
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations, product
import GA

ONE = GA.sc(F(1))
def prod(sq, *xs):
    out = ONE
    for x in xs:
        out = GA.mul(out, x, sq)
    return out
def vector(coeffs, offset):
    out = {}
    for i, c in enumerate(coeffs):
        if c:
            out = GA.add(out, GA.scal(F(c), GA.gen(offset + i)))
    return out
def norm2(c): return sum(F(x) * F(x) for x in c)
def reflect(x, a):
    xa = sum(F(p) * F(q) for p, q in zip(x, a))
    return [F(p) - 2 * xa / norm2(a) * F(q) for p, q in zip(x, a)]
def frame(count, reflections):
    fr = [[F(int(i == j)) for j in range(count)] for i in range(count)]
    for a in reflections:
        fr = [reflect(x, a) for x in fr]
    return fr
def scalar(x): return x.get((), F(0))

n = 8
sq = GA.sig(n, n)
B1 = prod(sq, *[GA.gen(n + j) for j in range(4)])
B2 = prod(sq, *[GA.gen(n + j) for j in range(4, 8)])
B12 = GA.mul(B1, B2, sq)
A1 = prod(sq, *[GA.gen(j) for j in range(4)])
A2 = prod(sq, *[GA.gen(j) for j in range(4, 8)])
A12 = GA.mul(A1, A2, sq)
print('B1B2 commute', GA.commutes(B1, B2, sq))
# mixing frames: V_+ frame reflected in vectors with support in both copies; V_- frame likewise, differently
cases = [
  ([(1,0,0,0,1,0,0,0)], [(0,1,0,0,0,1,0,0)]),
  ([(1,1,0,0,1,0,0,0)], [(1,0,1,0,0,1,0,1)]),
  ([(1,2,0,0,0,0,2,0), (0,0,1,0,0,1,0,0)], [(1,1,1,1,1,1,1,1)]),
]
t0 = time.time()
for ru, rup in cases:
    us, ups = frame(n, ru), frame(n, rup)
    bs = []
    for u, up in zip(us, ups):
        c = norm2(u); assert norm2(up) == c
        bs.append(GA.scal(1 / c, GA.mul(vector(u, 0), vector(up, n), sq)))
    mixes = sum(1 for u in us if any(u[:4]) and any(u[4:])) + sum(1 for u in ups if any(u[:4]) and any(u[4:]))
    # a few atoms
    bad = 0; cnt = 0
    for signs in [(1,)*8, (-1,)*8, (1,-1,1,-1,1,-1,1,-1), (1,1,1,1,-1,-1,-1,-1), (1,-1,-1,1,1,1,-1,1)]:
        E = ONE
        for s, b in zip(signs, bs):
            E = GA.mul(E, GA.scal(F(1, 2), GA.add(ONE, GA.scal(F(s), b))), sq)
        vals = [scalar(GA.mul(X, E, sq)) for X in (B1, B2, B12, A1, A2, A12)]
        tr = scalar(E)
        cnt += 1
        if any(v != 0 for v in vals) or tr != F(1, 256):
            bad += 1
        print('  atom', signs, 'terms', len(E), 'trace', tr, 'pairings', vals, 'time', round(time.time() - t0, 1))
    print('flag', ru, rup, 'mixing vectors', mixes, 'atoms', cnt, 'bad', bad)
