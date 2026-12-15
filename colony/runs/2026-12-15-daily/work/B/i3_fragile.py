"""I3, K3.4 and K3.1: what separates tau_c from a state at four modes.  Exact."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations, product
import GA
ONE = GA.sc(F(1)); n = 4; sq = GA.sig(n, n)
def prod(*xs):
    out = ONE
    for x in xs: out = GA.mul(out, x, sq)
    return out
def dagger(x):
    out = {}
    for b, c in x.items():
        g = len(b); s = F(-1) ** (g * (g - 1) // 2)
        for k in b: s *= sq[k]
        out[b] = s * c
    return out
def scalar(x): return x.get((), F(0))
e = [GA.gen(j) for j in range(n)]; f = [GA.gen(n + j) for j in range(n)]
v = [GA.scal(F(1, 2), GA.add(e[j], f[j])) for j in range(n)]
w = [GA.scal(F(1, 2), GA.sub(e[j], f[j])) for j in range(n)]
P0 = prod(*[GA.mul(w[j], v[j], sq) for j in range(n)])
def s(I): return prod(*[v[j] for j in I], P0)
Bm = prod(*f); Bp = prod(*e)
def tau(c, x): return scalar(GA.mul(GA.add(ONE, GA.scal(F(c), Bm)), x, sq))
b = [GA.mul(e[j], f[j], sq) for j in range(n)]
print('B- anticommutes with every e_j f_j:', all(GA.anticommutes(Bm, bj, sq) for bj in b))
print('B- dagger = B-:', GA.eq(dagger(Bm), Bm), ' B-^2 = 1:', GA.eq(GA.mul(Bm, Bm, sq), ONE))
# dagger = B- reverse B-
x = GA.add(e[0], GA.scal(F(2), f[1]), GA.mul(e[1], f[2], sq), prod(f[0], f[1], e[3]), GA.scal(F(3), prod(e[0], f[0], f[3], e[2])))
print('x^dagger = B- x~ B-:', GA.eq(dagger(x), prod(Bm, GA.reverse(x), Bm)))
# the flag with vacuum s_{} + s_12
us = [(1, -1, 0, 0), (1, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
ups = [(1, 1, 0, 0), (-1, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
def vec(c, off):
    out = {}
    for i, a in enumerate(c):
        if a: out = GA.add(out, GA.scal(F(a), GA.gen(off + i)))
    return out
bs = [GA.scal(1 / sum(F(a) * a for a in u), GA.mul(vec(u, 0), vec(up, n), sq)) for u, up in zip(us, ups)]
x0 = GA.add(s(()), s((0, 1)))
E0 = GA.scal(F(1, 2), GA.mul(x0, dagger(x0), sq))
found = None
for signs in product((1, -1), repeat=4):
    E = ONE
    for sg, bb in zip(signs, bs): E = GA.mul(E, GA.scal(F(1, 2), GA.add(ONE, GA.scal(F(sg), bb))), sq)
    if GA.eq(E, E0): found = signs
print('x0 x0^dagger/2 is the atom of signs', found, 'of a flag; tau_c on it for c = 0, 2:', tau(0, E0), tau(2, E0))
for sgn in (1, -1):
    y = GA.add(s(()), GA.scal(F(sgn), s((0, 1, 2, 3))))
    Pi = GA.scal(F(1, 2), GA.mul(y, dagger(y), sq))
    z = GA.sub(x0, y)
    zz = GA.mul(z, dagger(z), sq)
    nz = scalar(GA.mul(dagger(z), z, sq)) * 16  # <z,z> since <P0>_0 = 1/16
    U = GA.sub(ONE, GA.scal(2 / nz, zz))
    print('sign', sgn, '<z,z> =', nz, 'U even:', all(len(k) % 2 == 0 for k in U), 'U = U^dagger:', GA.eq(dagger(U), U),
          'U^2 = 1:', GA.eq(GA.mul(U, U, sq), ONE), 'U E U = Pi:', GA.eq(prod(U, E0, U), Pi),
          'tau_c(Pi) at c = -2..2:', [tau(c, Pi) for c in (-2, -1, 0, 1, 2)], 'terms of U', len(U))
# the quartic rotation
T = GA.sub(prod(*v), prod(w[3], w[2], w[1], w[0]))
T2 = GA.mul(T, T, sq)
print('T^dagger = -T:', GA.eq(dagger(T), GA.neg(T)), 'T^3 = -T:', GA.eq(GA.mul(T2, T, sq), GA.neg(T)))
for (a, bq, cq) in [(3, 4, 5), (5, 12, 13), (20, 21, 29), (119, 120, 169)]:
    cs, sn = F(a, cq), F(bq, cq)
    U = GA.add(ONE, GA.scal(1 - cs, T2), GA.scal(sn, T))
    ok = GA.eq(GA.mul(U, dagger(U), sq), ONE)
    val = lambda c: tau(c, prod(U, P0, dagger(U)))
    print('angle', (a, bq, cq), 'unitary', ok, 'tau_c(U P0 U^dagger) c=0,1,-2,2:', val(0), val(1), val(-2), val(2), '2ab/c^2', 2 * cs * sn)
# linear conditions
xs = [prod(s(()), dagger(s((0, 1, 2, 3)))), Bm, prod(e[0], f[1], f[2], f[3]), prod(f[0], f[1], f[2], f[3], e[0], e[1])]
print('tau_c(b1 x b1^-1) = tau_-c(x):', all(tau(2, prod(b[0], xx, b[0])) == tau(-2, xx) for xx in xs))
# block-diagonal part in the atoms of the standard flag
atoms = []
for signs in product((1, -1), repeat=4):
    E = ONE
    for sg, bb in zip(signs, b): E = GA.mul(E, GA.scal(F(1, 2), GA.add(ONE, GA.scal(F(sg), bb))), sq)
    atoms.append((signs, E))
tot = {}
for sg, E in atoms: tot = GA.add(tot, prod(E, Bm, E))
print('sum_E E B- E = 0:', GA.is_zero(tot))
print('B- E_eps = E_-eps B-:', all(GA.eq(GA.mul(Bm, E, sq), GA.mul(dict(atoms)[tuple(-q for q in sg)], Bm, sq)) for sg, E in atoms))
# parity sectors
Gam = prod(*[x for j in range(n) for x in (e[j], f[j])])
print('B- commutes with Gamma:', GA.commutes(Bm, Gam, sq), ' B+ B- = +-Gamma:', GA.eq(GA.mul(Bp, Bm, sq), Gam), GA.eq(GA.mul(Bp, Bm, sq), GA.neg(Gam)))
pim = GA.scal(F(1, 2), GA.sub(ONE, Bm))
print('pi_- idempotent self-adjoint:', GA.eq(GA.mul(pim, pim, sq), pim), GA.eq(dagger(pim), pim), 'tau_2(pi_-) =', tau(2, pim))
# locality: self-adjoint blades by bidegree; pairing with B- needs (0,m) parts with m = 0 or 3 mod 4
for m in range(0, 9):
    blade = tuple(range(n, n + m)) if m <= 4 else None
    if blade is not None:
        X = {blade: F(1)}
        print('  (0,%d) blade self-adjoint:' % m, GA.eq(dagger(X), X))
