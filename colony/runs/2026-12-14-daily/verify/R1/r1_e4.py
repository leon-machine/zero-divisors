"""Referee R1, entity 4: the span of the atoms of rational flags of four modes, with flags of my own
(quaternion-type orthogonal frames of V+ and V- of equal norms, with permuted pairings), and one
element of my own on which tau_2(x x^dagger) < 0. Exact arithmetic (GA.py, Fractions)."""
import sys
from fractions import Fraction as F
from itertools import permutations, product
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA

SQ = (1, 1, 1, 1, -1, -1, -1, -1)        # e1..e4, f1..f4
def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out
ONE = GA.sc(1)
e = [GA.gen(i) for i in range(4)]
f = [GA.gen(i + 4) for i in range(4)]
def dag(x):
    out = {}
    for b, v in x.items():
        g = len(b); nf = sum(1 for i in b if i >= 4)
        out[b] = v * (-1) ** (g * (g - 1) // 2) * (-1) ** nf
    return out
BL = GA.all_blades(8)
def vec(x):
    return [x.get(b, F(0)) for b in BL]
def Lq(q):
    a, b, c, d = q
    return [(a, b, c, d), (-b, a, -d, c), (-c, d, a, -b), (-d, -c, b, a)]
def Rq(q):
    a, b, c, d = q
    return [(a, b, c, d), (-b, a, d, -c), (-c, -d, a, b), (-d, c, -b, a)]
def V(coef, gens):
    return GA.add(*[GA.scal(F(x), g) for x, g in zip(coef, gens) if x != 0])
def atoms(U, Up):
    """U, Up: lists of 4 coefficient rows (orthogonal, equal norms per index)"""
    bs = []
    for u, up in zip(U, Up):
        cu = sum(F(x) ** 2 for x in u); cup = sum(F(x) ** 2 for x in up)
        assert cu == cup
        uu = V(u, e); uup = V(up, f)
        bs.append(GA.scal(F(1) / cu, m(uu, uup)))
    for i in range(4):
        for j in range(4):
            if i != j:
                assert GA.commutes(bs[i], bs[j], SQ)
    out = []
    for eps in product((1, -1), repeat=4):
        x = ONE
        for s, b in zip(eps, bs):
            x = m(x, GA.scal(F(1, 2), GA.add(ONE, GA.scal(s, b))))
        out.append(x)
    return out
ok = True
def rep(label, cond):
    global ok
    ok &= bool(cond); GA.check(label, bool(cond))

ID = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
q1, q2, q3 = (1, 2, 3, 4), (4, -3, 2, 1), (2, 1, -4, 3)     # all of norm 30
r1, r2 = (1, 1, 1, 1), (2, 0, 0, 0)                          # norm 4
flags = [(ID, ID)]
flags += [(Lq(q1), Rq(q2)), (Rq(q1), Lq(q3)), (Lq(q2), Lq(q3))]
flags += [(Lq(r1), Rq(r2)), (Rq(r1), Lq(r1))]
for perm in [(1, 0, 2, 3), (2, 3, 0, 1), (3, 1, 2, 0)]:
    flags.append((Lq(q1), [Rq(q3)[p] for p in perm]))
flags.append((Rq(q2), [Lq(q1)[p] for p in (0, 2, 3, 1)]))
flags.append((Lq((1, 1, 0, 0)), [Rq((1, -1, 0, 0))[p] for p in (1, 0, 3, 2)]))
flags.append((Lq((1, 2, 2, 0)), Rq((0, 2, 1, 2))))           # norm 9, a different norm class
allatoms = []
good = True
for U, Up in flags:
    at = atoms(U, Up)
    good &= all(GA.eq(m(x, x), x) and GA.eq(dag(x), x) for x in at)
    good &= GA.eq(GA.add(*at), ONE)
    allatoms += at
rep(f'{len(flags)} flags of my own: atoms are self-adjoint idempotents summing to 1', good)
def bideg(b):
    return sum(1 for i in b if i < 4), sum(1 for i in b if i >= 4)
rep('every atom is balanced (blades with as many e as f)', all(bideg(b)[0] == bideg(b)[1] for x in allatoms for b in x))
rank = GA.rank_of_vectors([vec(x) for x in allatoms])
rep(f'rank of the {len(allatoms)} atoms is 70 (got {rank})', rank == 70)
nbal = sum(1 for b in BL if bideg(b)[0] == bideg(b)[1])
rep('the balanced part has dimension 70', nbal == 70)
# self-adjoint even elements: bidegree (k,l) with k - l = 0 mod 4 and k + l even -> 72
nsa = sum(1 for b in BL if (len(b) % 2 == 0) and GA.eq(dag({b: F(1)}), {b: F(1)}))
rep('self-adjoint even blades number 72', nsa == 72)

Bm = m(*f)
Bp = m(*e)
def tau(cc, x):
    return m(GA.add(ONE, GA.scal(cc, Bm)), x).get((), F(0))
rep('tau_c gives 1/16 on every atom of my flags for c = 2 and c = -1/3',
    all(tau(F(2), x) == F(1, 16) and tau(F(-1, 3), x) == F(1, 16) for x in allatoms))
x = m(GA.sub(ONE, Bm), GA.add(GA.sc(2), m(e[0], f[0]), GA.scal(3, m(e[1], e[2], f[0], f[3]))))
val = tau(F(2), m(x, dag(x)))
rep(f'my element x = (1 - f1f2f3f4)(2 + e1f1 + 3 e2e3f1f4): tau_2(x x^dagger) = {val} < 0', val < 0)
val1 = tau(F(1), m(x, dag(x)))
rep(f'and tau_1(x x^dagger) = {val1} >= 0 (tau_1 is a state)', val1 >= 0)
print('ALL OK' if ok else 'SOMETHING FAILED')
