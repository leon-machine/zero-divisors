import sys
sys.path.insert(0, '/home/claude/phys-graph/lib')
import GA
from GA import mul, add, sub, scal, sc, gen, eq, is_zero
from fractions import Fraction as F
from itertools import combinations
# base Cl(2,4): 0 (+, gamma0), 1,2,3 (-), 4 (+, e_plus), 5 (-, e_minus); rungs: 6..10 (+), 11..15 (-)
sq = tuple([1, -1, -1, -1, 1, -1] + [1]*5 + [-1]*5)
M = lambda x, y: mul(x, y, sq)
comm = lambda x, y: sub(M(x, y), M(y, x))
acomm = lambda x, y: add(M(x, y), M(y, x))
v = [scal(F(1, 2), add(gen(6+k), gen(11+k))) for k in range(5)]
w = [scal(F(1, 2), sub(gen(6+k), gen(11+k))) for k in range(5)]
half = F(1, 2)
biv = [M(gen(a), gen(b)) for a, b in combinations(range(6), 2)]
print(len(biv), all(is_zero(comm(b, x)) for b in biv for x in v+w))
I4 = M(M(gen(0), gen(1)), M(gen(2), gen(3)))
print('I4 commutes with rungs', all(is_zero(comm(I4, x)) for x in v+w), M(I4,I4))
# half turn rotor and 2pi
J = M(gen(1), gen(2)); print('J^2', M(J, J))
B = M(gen(3), gen(0)); print('B^2', M(B,B))
# spectator slots
for g, name in [(add(gen(0), gen(3)), 'k'), (sub(gen(0), gen(3)), 'm'), (gen(1), 'g1'), (gen(4), 'e+')]:
    s = M(v[3], g)
    adB = scal(half, comm(B, s))
    adJ2 = scal(F(1,4), comm(J, comm(J, s)))
    print(name, 'adB = +s', eq(adB, s), 'adB=-s', eq(adB, scal(-1, s)), 'adB=0', is_zero(adB), 'adJ^2 = -s', eq(adJ2, scal(-1, s)), 'adJ2=0', is_zero(adJ2))
# spinor value: Lambda = (1+B)/2, left mult by B/2
L = scal(half, add(sc(1), B)); print('B/2 L = L/2', eq(scal(half, M(B, L)), scal(half, L)))
print('(J/2)^2 = -1/4', M(scal(half,J), scal(half,J)))
# blades implementing the grading on the floor: sign pattern by counting
def sign(bl, g):
    return (-1)**(len(bl) - (1 if g in bl else 0))
import itertools
rung = list(range(6, 16)); cnt = {}
impl = []
for r in range(17):
    for bl in combinations(range(16), r):
        if all(sign(bl, g) == -1 for g in rung):
            impl.append(bl)
print(len(impl))
base_only = [bl for bl in impl if not set(bl) & set(rung)]
with_all = [bl for bl in impl if set(rung) <= set(bl)]
print(len(base_only), len(with_all), all(len(b) % 2 == 1 for b in base_only), all((len(b)-10) % 2 == 0 for b in with_all))
even_base = [bl for r in range(0, 7, 2) for bl in combinations(range(6), r)]
print(len(even_base), all(sign(bl, g) == 1 for bl in even_base for g in rung))
