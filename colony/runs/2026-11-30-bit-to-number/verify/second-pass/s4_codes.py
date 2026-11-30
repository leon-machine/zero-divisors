"""Second pass, entity 4: idempotents of Cl(0,1), Cl(0,2) over Z/p (brute force), the splitting statement,
and the cross-check with entity 3: the idempotents of the maximal codes of Cl(2,2) against the 24 dyadic atoms."""
import sys
from fractions import Fraction as F
from itertools import product, combinations
sys.path.insert(0, '../referee-R')
from ra_algebra import Cl, rank

def mul02(x, y, p):   # Cl(0,2): basis 1, e1, e2, e12; e1^2 = e2^2 = -1, e12^2 = -1
    a0, a1, a2, a3 = x; b0, b1, b2, b3 = y
    return ((a0*b0 - a1*b1 - a2*b2 - a3*b3) % p, (a0*b1 + a1*b0 + a2*b3 - a3*b2) % p,
            (a0*b2 + a2*b0 - a1*b3 + a3*b1) % p, (a0*b3 + a3*b0 + a1*b2 - a2*b1) % p)
def mul01(x, y, p):
    return ((x[0]*y[0] - x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0]) % p)
for p in (3, 5, 7, 11):
    i01 = [x for x in product(range(p), repeat=2) if mul01(x, x, p) == x and x not in ((0, 0), (1, 0))]
    i02 = [x for x in product(range(p), repeat=4) if mul02(x, x, p) == x and x not in ((0,)*4, (1, 0, 0, 0))]
    print(f"Z/{p}: Cl(0,1) nontrivial idempotents {len(i01)}, Cl(0,2) {len(i02)} (p(p+1) = {p*(p+1)})")
    assert len(i02) == p * (p + 1)
assert mul02((2, 2, 2, 0), (2, 2, 2, 0), 3) == (2, 2, 2, 0)
# associativity sanity of mul02 (it is the quaternion product with i = e1, j = e2, k = e12)
assert all(mul02(mul02(a, b, 7), c, 7) == mul02(a, mul02(b, c, 7), 7)
           for a in [(1,2,3,4),(0,1,0,0)] for b in [(5,1,0,2),(0,0,1,0)] for c in [(3,3,1,6),(0,0,0,1)])

# ---- cross-check with entity 3 ----
A = Cl(2); A.setup_modes()
sq = {b: A.sc(A.prod({b: F(1)}, {b: F(1)})) for b in range(16)}
def comm(a, b): return A.prod({a: F(1)}, {b: F(1)}) == A.prod({b: F(1)}, {a: F(1)})
plus = [b for b in range(1, 16) if sq[b] == 1]
codes = set()
for a, b in combinations(plus, 2):
    c = a ^ b
    if comm(a, b) and c in plus:
        codes.add(frozenset((0, a, b, c)))
print("maximal totally singular codes of Cl(2,2):", len(codes))
idem = set()
for code in codes:
    a, b = sorted(code - {0})[:2]
    for s1, s2 in product((1, -1), repeat=2):
        P = A.prod(A.add((F(1, 2), {0: F(1)}), (F(s1, 2), {a: F(1)})), A.add((F(1, 2), {0: F(1)}), (F(s2, 2), {b: F(1)})))
        assert A.prod(P, P) == P and A.dag(P) == P
        M = A.mat(P); assert rank(M) == 1
        idem.add(tuple(sorted(P.items())))
rays = [r for r in product((-1, 0, 1), repeat=4) if any(r) and next(c for c in r if c) > 0 and sum(c*c for c in r) in (1, 2, 4)]
def atom(r):
    y = A.add(*[(r[i], A.s[i]) for i in range(4) if r[i]])
    return A.add((F(1, sum(c*c for c in r)), A.prod(y, A.dag(y))))
atoms = {tuple(sorted(atom(r).items())) for r in rays}
print("distinct code idempotents:", len(idem), " dyadic atoms:", len(atoms), " equal sets:", idem == atoms)
