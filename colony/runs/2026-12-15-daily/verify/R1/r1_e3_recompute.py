#!/usr/bin/env python3
"""R1 own recomputation for E3, in the spin (Fock) module, not by bidegree.

Cl_Q(l,l) acts on the 2^l Fock space by Jordan-Wigner: v_j = (e_j + f_j)/2 annihilates, w_j = (e_j - f_j)/2
creates, so e_j = v_j + w_j, f_j = v_j - w_j (real matrices; the adjoint is the transpose; the scalar part
is trace / 2^l since the module is the full matrix algebra).
(a) m = 2 (l = 8): omega_c(E) = <E>_0 = 2^-8 on atoms of a flag whose modes mix the two copies, with
    distinct rational rotations on V+ and V- (so u_i and u'_i lie in different copies); c symbolic (coefficients
    of 1, c, c^2 computed separately).
(b) l = 4: U_pm = 1 - z z^T, z = s_12 -+ s_1234: even, symmetric, U^2 = 1, U E0 U = Pi_pm, tau_c = (1 pm c)/16.
(c) alpha_g for g = (e1 + 2 e3)(f2 - f4)(3 f1 + f3): tau_c(g x g^-1) = tau_{-c}(x) on random-ish x.
"""
import sys, os
from fractions import Fraction as Fr
from itertools import product
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../lib'))
import GA  # noqa: F401  (exact helpers available; matrices here are sparse dicts of Fractions)

def ops(l):
    """sparse matrices as dict (row, col) -> Fr, basis states = bitmasks (bit j = mode j occupied)."""
    N = 1 << l
    V = []
    for j in range(l):
        M = {}
        for s in range(N):
            if s >> j & 1:
                sign = -1 if bin(s & ((1 << j) - 1)).count('1') % 2 else 1
                M[(s ^ (1 << j), s)] = Fr(sign)
        V.append(M)
    return N, V
def T(M): return {(c, r): v for (r, c), v in M.items()}
def madd(*Ms):
    out = {}
    for M in Ms:
        for k, v in M.items(): out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}
def msc(c, M): return {k: c * v for k, v in M.items() if c * v != 0}
def mmul(A, Bm):
    rowsB = {}
    for (r, c), v in Bm.items(): rowsB.setdefault(r, []).append((c, v))
    out = {}
    for (r, k), v in A.items():
        for c, w in rowsB.get(k, ()):
            out[(r, c)] = out.get((r, c), 0) + v * w
    return {k: v for k, v in out.items() if v != 0}
def eye(N): return {(i, i): Fr(1) for i in range(N)}
def trace(M, N): return sum(v for (r, c), v in M.items() if r == c)

def setup(l):
    N, V = ops(l)
    W = [T(v) for v in V]
    e = [madd(V[j], W[j]) for j in range(l)]
    f = [madd(V[j], msc(-1, W[j])) for j in range(l)]
    return N, V, W, e, f

def part_a():
    l = 8; N, V, W, e, f = setup(l)
    I = eye(N)
    # check generators: e^2 = 1, f^2 = -1
    assert mmul(e[0], e[0]) == I and mmul(f[0], f[0]) == msc(-1, I)
    def comb(vs, cs): return madd(*[msc(Fr(c), v) for v, c in zip(vs, cs) if c != 0])
    # V+ orthonormal basis mixing copies: rotate (e1,e5) by (3/5,4/5), (e2,e6) by (5/13,12/13); keep the rest
    up = [comb([e[0], e[4]], [Fr(3, 5), Fr(4, 5)]), comb([e[0], e[4]], [Fr(-4, 5), Fr(3, 5)]),
          comb([e[1], e[5]], [Fr(5, 13), Fr(12, 13)]), comb([e[1], e[5]], [Fr(12, 13), Fr(-5, 13)]),
          e[2], e[3], e[6], e[7]]
    # V- orthonormal basis mixing copies differently: (f1,f7) by (8/17,15/17), (f3,f6) by (7/25,24/25), (f2, f8) swapped
    um = [comb([f[0], f[6]], [Fr(8, 17), Fr(15, 17)]), comb([f[2], f[5]], [Fr(7, 25), Fr(24, 25)]),
          f[7], comb([f[0], f[6]], [Fr(15, 17), Fr(-8, 17)]), f[3], comb([f[2], f[5]], [Fr(24, 25), Fr(-7, 25)]),
          f[1], f[4]]
    # Q(u) = 1, Q(u') = -1 ; b = u u' / Q(u)
    for u in up: assert mmul(u, u) == I
    for u in um: assert mmul(u, u) == msc(-1, I)
    bs = [mmul(up[i], um[i]) for i in range(8)]
    for i in range(8):
        assert mmul(bs[i], bs[i]) == I
        for jj in range(i):
            assert mmul(bs[i], bs[jj]) == mmul(bs[jj], bs[i])
    B1 = mmul(mmul(f[0], f[1]), mmul(f[2], f[3]))
    B2 = mmul(mmul(f[4], f[5]), mmul(f[6], f[7]))
    B12 = mmul(B1, B2)
    ok = True
    halves = [msc(Fr(1, 2), madd(I, bs[i])) for i in range(8)]
    halvesm = [msc(Fr(1, 2), madd(I, msc(-1, bs[i]))) for i in range(8)]
    tested = 0
    for eps in [(1,) * 8, (1, -1, 1, 1, -1, -1, 1, -1), (-1, -1, 1, -1, 1, 1, -1, 1)]:
        Eat = I
        for i in range(8): Eat = mmul(Eat, halves[i] if eps[i] > 0 else halvesm[i])
        t0 = trace(Eat, N) / N
        t1 = (trace(mmul(B1, Eat), N) + trace(mmul(B2, Eat), N)) / N
        t2 = trace(mmul(B12, Eat), N) / N
        ok &= (t0, t1, t2) == (Fr(1, 256), 0, 0); tested += 1
    # a coarse sector projector: modes 1,3,6 occupied-pattern (+,-,+), the other five summed over
    Es = mmul(mmul(halves[0], halvesm[2]), halves[5])
    ok &= (trace(Es, N) / N, (trace(mmul(B1, Es), N) + trace(mmul(B2, Es), N)) / N, trace(mmul(B12, Es), N) / N) == (Fr(1, 8), 0, 0)
    # control: the element (1/2)(1 + B1) is not a sector projector and is seen: weight of c is 1/2
    ctrl = msc(Fr(1, 2), madd(I, B1))
    ok &= trace(mmul(B1, ctrl), N) / N == Fr(1, 2)
    print('(a) m = 2 mixing flag: atoms tested', tested, '+ one coarse sector; omega_c = trace weight, no c-term:', ok)
    return ok

def part_b():
    l = 4; N, V, W, e, f = setup(l)
    I = eye(N)
    P0 = I
    for j in range(4): P0 = mmul(P0, mmul(W[j], V[j]))
    def s(Iset):
        M = I
        for i in Iset: M = mmul(M, V[i])
        return mmul(M, P0)
    Bm = mmul(mmul(f[0], f[1]), mmul(f[2], f[3]))
    def tau(c, x): return (trace(x, N) + c * trace(mmul(Bm, x), N)) / N
    x0 = madd(s([]), s([0, 1]))
    E0 = msc(Fr(1, 2), mmul(x0, T(x0)))
    ok = mmul(E0, E0) == E0
    # E0 is the atom of the flag (e1-e2, f1+f2), (e1+e2, f2-f1), (e3,f3), (e4,f4) for some signs: find it
    modes = [(madd(e[0], msc(-1, e[1])), madd(f[0], f[1])), (madd(e[0], e[1]), madd(f[1], msc(-1, f[0]))), (e[2], f[2]), (e[3], f[3])]
    bs = []
    for (u, up) in modes:
        Qu = Fr(2) if u is not e[2] and u is not e[3] else Fr(1)
        bs.append(msc(1 / Qu, mmul(u, up)))
    found = []
    for eps in product((1, -1), repeat=4):
        A = I
        for i in range(4): A = mmul(A, msc(Fr(1, 2), madd(I, msc(eps[i], bs[i]))))
        if A == E0: found.append(eps)
    ok &= len(found) == 1
    # parity of U: even iff commutes with the total parity Gamma = prod (1 - 2 N_j) (diagonal)
    G = {(s_, s_): Fr(-1) ** bin(s_).count('1') for s_ in range(N)}
    for sg in (1, -1):
        z = madd(s([0, 1]), msc(-sg, s([0, 1, 2, 3])))
        U = madd(I, msc(-1, mmul(z, T(z))))
        y = madd(s([]), msc(sg, s([0, 1, 2, 3])))
        Pi = msc(Fr(1, 2), mmul(y, T(y)))
        r = (mmul(U, G) == mmul(G, U), T(U) == U, mmul(U, U) == I, mmul(mmul(U, E0), T(U)) == Pi,
             tau(Fr(7, 3), mmul(mmul(U, E0), T(U))) == (1 + sg * Fr(7, 3)) / 16)
        print('(b) sign', sg, ': even, self-adjoint, U^2 = 1, U E0 U^T = Pi, tau_{7/3} = (1 pm 7/3)/16 :', r)
        ok &= all(r)
    print('(b) E0 is an atom of the stated flag (sign pattern', found, ')')
    # (c) alpha_g
    g = mmul(mmul(madd(e[0], msc(2, e[2])), madd(f[1], msc(-1, f[3]))), madd(msc(3, f[0]), f[2]))
    # inverse of a product of vectors: reverse product of y / Q(y)
    ginv = mmul(mmul(msc(Fr(1, -10), madd(msc(3, f[0]), f[2])), msc(Fr(1, -2), madd(f[1], msc(-1, f[3])))),
                msc(Fr(1, 5), madd(e[0], msc(2, e[2]))))
    assert mmul(g, ginv) == I
    xs = [E0, mmul(e[0], f[3]), madd(Bm, mmul(e[1], e[2])), mmul(mmul(V[0], W[2]), f[1])]
    okc = all(tau(Fr(5, 2), mmul(mmul(g, x), ginv)) == tau(Fr(5, 2), x) for x in xs)
    g2 = mmul(madd(e[0], msc(2, e[2])), madd(f[1], msc(-1, f[3])))
    g2inv = mmul(msc(Fr(1, -2), madd(f[1], msc(-1, f[3]))), msc(Fr(1, 5), madd(e[0], msc(2, e[2]))))
    assert mmul(g2, g2inv) == I
    okc2 = all(tau(Fr(5, 2), mmul(mmul(g2, x), g2inv)) == tau(Fr(-5, 2), x) for x in xs)
    seen = tau(Fr(5, 2), xs[2]) != tau(Fr(-5, 2), xs[2])
    print('(c) two factors in V-: tau_c o alpha_g = tau_c:', okc, '; one factor in V-: = tau_{-c}:', okc2, '; test element sees c:', seen)
    ok &= okc and okc2 and seen
    return ok

if __name__ == '__main__':
    a = part_a(); b = part_b()
    print('ALL OK' if a and b else 'SOMETHING FAILED')
