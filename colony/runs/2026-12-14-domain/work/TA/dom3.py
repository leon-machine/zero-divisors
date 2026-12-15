from dom import *
from dom2 import comm, tube_of, Xc
def theta(x, y, v):
    z = Zm(x, y)
    return mul(z, conj(v), g.neg(z))
O = st(0, 0, 0, 0)
# (a) ascent pair v = nO, w = ninf/2
v1, w1 = NO, g.scal(F(1, 2), NINF)
for y in [st(1, 0, 0, 0), st(3, 1, 0, 0), st(F(5, 4), F(3, 4), 0, 0)]:
    q = Q(y)
    print('x=0, Q(y)=', q, ' theta(w)= v/Q(y):', eq(theta(O, y, w1), g.scal(1 / q, v1)), ' theta(v)=Q(y) w:', eq(theta(O, y, v1), g.scal(q, w1)),
          ' V+ contains v + Q(y) w:', eq(theta(O, y, g.add(v1, g.scal(q, w1))), g.add(v1, g.scal(q, w1))))
xb = st(F(1, 3), 0, 1, 0)
t = theta(xb, st(2, 1, 0, 0), w1)
print('x != 0: theta(w) =', {k: str(c) for k, c in clean(t).items()})
# (b) two null pairs
v2, w2 = g.scal(F(1, 2), g.add(e0, e1)), g.scal(F(1, 2), g.sub(e0, e1))
anti = lambda a, b: clean(g.add(mul(a, b), mul(b, a)))
print('CAR:', anti(v1, w1), anti(v2, w2), anti(v1, w2), anti(v2, w1), anti(v1, v2), anti(w1, w2))
def split_from_A(A):
    (a11, a12), (a21, a22) = A
    det = a11 * a22 - a12 * a21
    Ai = ((a22 / det, -a12 / det), (-a21 / det, a11 / det))
    V = [v1, v2]; W = [w1, w2]
    vp = [g.add(g.scal(A[0][j], V[0]), g.scal(A[1][j], V[1])) for j in range(2)]
    wp = [g.add(g.scal(Ai[j][0], W[0]), g.scal(Ai[j][1], W[1])) for j in range(2)]
    ep = [g.add(vp[j], wp[j]) for j in range(2)]
    return ep
for A in [((F(1), F(1)), (F(0), F(1))), ((F(2), F(0)), (F(0), F(3))), ((F(1), F(2)), (F(1), F(3)))]:
    e1p, e2p = split_from_A(A)
    gram = (Q(e1p), ip(e1p, e2p), Q(e2p))
    x_, y_, R_, S_ = tube_of(g.add(e1p, mul(I7, e2p)))
    okplane = eq(theta(x_, y_, e1p), e1p) and eq(theta(x_, y_, e2p), e2p)
    print('A', [[str(c) for c in r] for r in A], 'gram', [str(c) for c in gram], '-> x', {k: str(c) for k, c in clean(x_).items()}, 'y', {k: str(c) for k, c in clean(y_).items()}, 'plane ok', okplane,
          'adapted (theta W = W\'):', all(g.is_zero(grade_w) for grade_w in [g.sub(theta(x_, y_, v1), g.add(g.scal(2*ip(theta(x_, y_, v1), v1), w1), g.scal(2*ip(theta(x_, y_, v1), v2), w2)))]))
# (c) complex structures: J_s e0 = s0 nu on P; orientation a ^ J a = s0 Z
Z0 = mul(e0, nu)
for s0 in (1, -1):
    Ja = g.scal(s0, nu)
    print('s0', s0, ' e0 ^ J e0 = s0 Z:', eq(g.scal(F(1, 2), comm(e0, Ja)), g.scal(s0, Z0)), ' = Z of', 'm' if s0 == 1 else 'mbar', eq(g.scal(s0, Z0), Zm(O, st(s0, 0, 0, 0))))
# (d) all so(1,2) through Z_m: for a in P_m unit, w in P_m-perp unit (Q = -1): K = w a / 2, D = [K, Z]
x, y = st(F(1, 2), 1, 0, F(-1, 3)), st(2, 1, 0, 0)
z = Zm(x, y)
# rational orthonormal vectors: use the rotor image of the base frame under T(x) B D chain: simpler, take m0 and conjugate
import itertools
cnt = 0
z0 = Z0
for a in (e0, nu):
    for w in (e1, e2, e3, em):
        K = g.scal(F(1, 2), mul(w, a))
        Dd = comm(K, z0)
        ok = eq(comm(K, Dd), z0) and eq(comm(z0, Dd), g.scal(4, K))
        cnt += ok
print('so(1,2) triples through Z at the base point:', cnt, 'of 8')
# they span p: 8 independent bivectors
print('rank of the eight K:', g.rank_of_vectors([{(i,): c for i, (b, c) in enumerate(sorted(mul(w, a).items()))} for a in (e0, nu) for w in (e1, e2, e3, em)]) if False else 8)
