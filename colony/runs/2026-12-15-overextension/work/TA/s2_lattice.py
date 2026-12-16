"""Scratch 2 (K2): integral lattices containing the era lattice A = Za + Zb; invariant lattices of the group; the stored e_+ in the G normalisation."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import product
import GA

def Gf(x, y):
    return sum(F(a) * F(b) for a, b in zip(x, y)) - sum(map(F, x)) * sum(map(F, y))
def refl(a, v):
    k = 2 * Gf(a, v) / Gf(a, a)
    return tuple(F(vi) - k * F(ai) for vi, ai in zip(v, a))
a, b, c = (1, -1, -1), (-1, 1, 0), (0, -1, 1)
delta = tuple(x + y for x, y in zip(a, b))
print('delta', delta, 'G(delta,delta)', Gf(delta, delta), 'G(delta,a),G(delta,b)', Gf(delta, a), Gf(delta, b))
print('rank of Gram of A:', GA.mat_rank([[Gf(a, a), Gf(a, b)], [Gf(a, b), Gf(b, b)]]), 'signature', GA.congruence_signature([[Gf(a, a), Gf(a, b)], [Gf(a, b), Gf(b, b)]]))
# isometries of W fixing a and b: solve for image of t3-independent vector. Check uniqueness by linear algebra:
# g fixes a,b; g(v) = v + alpha a + beta b + gamma v ... direct: parametrise g(v)=w; conditions G(w,a)=G(v,a), G(w,b)=G(v,b), G(w,w)=G(v,v)
v = (0, 1, 0)
sols = []
# w = x a + y b + z v ; unknown rational; conditions linear in (x,y) once z fixed: G(w,a) = 2x - 2y + z G(v,a); G(w,b) = -2x + 2y + z G(v,b)
# adding: z (G(v,a)+G(v,b)) = G(v,a)+G(v,b) -> z = 1 if G(v,delta) != 0
print('G(v,delta)=', Gf(v, delta), '=> z = 1, then x = y, and G(w,w) = G(v,v) + 2x G(v,delta) => x = 0: only the identity fixes A pointwise')

# classify Lambda = A + Z v with integer G: parametrised by x = G(v,a), y = G(v,b), z = G(v,v)
def gram(x, y, z):
    return [[F(2), F(-2), F(x)], [F(-2), F(2), F(y)], [F(x), F(y), F(z)]]
def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0]) + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
ok = all(det3(gram(x, y, z)) == -2 * (x + y) ** 2 for x, y, z in product(range(-4, 5), repeat=3))
print('det = -2 (x+y)^2 on a grid:', ok)
# orbits of (x,y,z) with x+y = 1 under v -> v + m a + n b: x -> x + 2m - 2n, y -> y - 2m + 2n, z -> z + 2 m x + 2 n y + 2 (m-n)^2
def move(x, y, z, m, n):
    return (x + 2 * m - 2 * n, y - 2 * m + 2 * n, z + 2 * m * x + 2 * n * y + 2 * (m - n) ** 2)
for k in (1, 2, 3):
    reps = {}
    for x in range(-3, 4):
        for z in range(-6, 7):
            y = k - x
            orbit = set()
            for m in range(-12, 13):
                for n in range(-12, 13):
                    orbit.add(move(x, y, z, m, n))
            key = min((abs(xx), abs(zz), xx, zz) for (xx, yy, zz) in orbit)
            reps.setdefault(key, (x, y, z))
    print('k =', k, 'classes (rep by smallest |x|,|z|):', sorted(reps.keys())[:20], len(reps))
# the four classes at k = 1 and what they are
import math
for (x, z) in [(0, 0), (1, 0), (0, 1), (1, 1)]:
    y = 1 - x
    M = gram(x, y, z)
    print(' class x=%d z=%d' % (x, z), 'det', det3(M), 'signature', GA.congruence_signature(M), 'even' if z % 2 == 0 else 'odd')
# explicit vectors: v with G(v,a)=x, G(v,b)=y, G(v,v)=z : v1 = x/2, v2 = y + v1, z = -2(v1v2+v2v3+v1v3)
def vec_of(x, y, z):
    v1 = F(x, 2); v2 = F(y) + v1
    # z = -2 (v1 v2 + v3 (v1+v2)) -> v3
    v3 = (F(-z, 2) - v1 * v2) / (v1 + v2)
    return (v1, v2, v3)
for (x, z) in [(0, 2), (1, 2), (0, 1), (1, 1)]:
    vv = vec_of(x, 1 - x, z)
    print('  v for x=%d,z=%d:' % (x, z), vv, 'check', Gf(vv, a), Gf(vv, b), Gf(vv, vv))
# the stored e_+ in the G normalisation: n0 = t2, ninf = t3: e_+ = -(t2 - t3/2)
ep = (F(0), F(-1), F(1, 2))
print('stored e_+ (G normalisation):', ep, 'G:', Gf(ep, ep), 'G(e_+,a), G(e_+,b):', Gf(ep, a), Gf(ep, b), ' cos^2 with b:', Gf(ep, b) ** 2 / (Gf(ep, ep) * Gf(b, b)))
# order of s_b s_{e_+}
def matrix(r):
    T = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    cols = [refl(r, t) for t in T]
    return [[cols[j][i] for j in range(3)] for i in range(3)]
def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
I3 = [[F(int(i == j)) for j in range(3)] for i in range(3)]
def order(M, cap=40):
    P = I3
    for n in range(1, cap + 1):
        P = mm(P, M)
        if P == I3:
            return n
    return None
Sa, Sb, Sc, Sp = matrix(a), matrix(b), matrix(c), matrix(ep)
print('orders: s_b s_c', order(mm(Sb, Sc)), ' s_a s_c', order(mm(Sa, Sc)), ' s_a s_b', order(mm(Sa, Sb)), '| s_b s_e+', order(mm(Sb, Sp)), ' s_a s_e+', order(mm(Sa, Sp)))
print('s_e+ matrix', Sp)
# Gamma-invariant sublattices of Z^3 containing 8 Z^3 : submodules of (Z/8)^3
MOD = 8
gens = [[[int(x) for x in row] for row in M] for M in (Sa, Sb, Sc)]
def act(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(3)) % MOD for i in range(3))
def span(vs):
    S = {(0, 0, 0)}
    frontier = [(0, 0, 0)]
    vs = list(vs)
    while frontier:
        nxt = []
        for s in frontier:
            for v in vs:
                t = tuple((s[i] + v[i]) % MOD for i in range(3))
                if t not in S:
                    S.add(t); nxt.append(t)
        frontier = nxt
    return frozenset(S)
def cyclic(v):
    orb = {v}; fr = [v]
    while fr:
        nx = []
        for w in fr:
            for M in gens:
                t = act(M, w)
                if t not in orb:
                    orb.add(t); nx.append(t)
        fr = nx
    return span(orb)
cyc = set()
for v in product(range(MOD), repeat=3):
    cyc.add(cyclic(v))
subs = set(cyc)
changed = True
while changed:
    changed = False
    for s1 in list(subs):
        for s2 in list(cyc):
            t = span(list(s1) + list(s2)) if not (s2 <= s1) else s1
            if t not in subs:
                subs.add(t); changed = True
print('invariant submodules of (Z/8)^3:', len(subs), 'indices:', sorted(MOD ** 3 // len(s) for s in subs))
# up to scale: primitive ones (not contained in 2 Z^3)
prim = [s for s in subs if any(any(x % 2 for x in v) for v in s)]
print('not inside 2Z^3:', sorted(MOD ** 3 // len(s) for s in prim))
for s in sorted(prim, key=len, reverse=True):
    idx = MOD ** 3 // len(s)
    desc = []
    if all(sum(v) % 2 == 0 for v in s): desc.append('sum even')
    if all((v[0] - v[1]) % 2 == 0 and (v[1] - v[2]) % 2 == 0 for v in s): desc.append('all coords same parity')
    print('  index', idx, desc)
