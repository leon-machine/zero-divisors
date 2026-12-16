"""I3: a number-diagonal unitary that is not quasi-free, followed by a flag record.  Exact."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import product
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
Bm = prod(*f)
def tau(c, x): return scalar(GA.mul(GA.add(ONE, GA.scal(F(c), Bm)), x, sq))
full = s((0, 1, 2, 3)); Efull = GA.mul(full, dagger(full), sq)
U = GA.sub(ONE, GA.scal(F(2), Efull))
print('U = 1 - 2 E_1234: U^2 = 1', GA.eq(GA.mul(U, U, sq), ONE), 'self-adjoint', GA.eq(dagger(U), U), 'even', all(len(k) % 2 == 0 for k in U))
num = [GA.mul(v[j], w[j], sq) for j in range(n)]
print('commutes with every number element v_j w_j:', all(GA.commutes(U, x, sq) for x in num))
print('E_1234 = n1 n2 n3 n4:', GA.eq(Efull, prod(*num)))
for sg in (1, -1):
    x = GA.add(s(()), s((0, 1)), GA.scal(F(sg), s((2, 3))), GA.scal(F(sg), s((0, 1, 2, 3))))
    nx = scalar(GA.mul(dagger(x), x, sq)) * 16
    E = GA.scal(1 / nx, GA.mul(x, dagger(x), sq))
    # is E an atom of a flag?  modes (e1-e2, f1+f2), (e1+e2, f2-f1), (e3-+e4, f3+-f4), (e3+-e4, f4-+f3)
    us = [(1, -1, 0, 0), (1, 1, 0, 0), (0, 0, 1, -sg), (0, 0, 1, sg)]
    ups = [(1, 1, 0, 0), (-1, 1, 0, 0), (0, 0, 1, sg), (0, 0, -sg, 1)]
    def vec(c, off):
        out = {}
        for i, a in enumerate(c):
            if a: out = GA.add(out, GA.scal(F(a), GA.gen(off + i)))
        return out
    bs = [GA.scal(F(1, 2), GA.mul(vec(u, 0), vec(up, n), sq)) for u, up in zip(us, ups)]
    hit = None
    for signs in product((1, -1), repeat=4):
        A = ONE
        for q, b in zip(signs, bs): A = GA.mul(A, GA.scal(F(1, 2), GA.add(ONE, GA.scal(F(q), b))), sq)
        if GA.eq(A, E): hit = signs
    moved = prod(U, E, U)
    print('sign', sg, 'norm', nx, 'atom of a flag with signs', hit, 'tau_c(E) c=2:', tau(2, E), 'tau_c(U E U) at c = -2, 0, 1, 2:', [tau(c, moved) for c in (-2, 0, 1, 2)])
# quasi-freeness: the truncated four-point function
print('tau_c(f1 f2 f3 f4) at c = 2:', tau(2, Bm), ' two-point values tau_2(f_i f_j), i<j:', [tau(2, GA.mul(f[i], f[j], sq)) for i in range(4) for j in range(i + 1, 4)])
