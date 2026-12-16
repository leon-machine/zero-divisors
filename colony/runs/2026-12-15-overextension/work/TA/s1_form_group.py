"""Scratch 1: the form on W, the axes, the three reflections as versors of Cl(W), the group relations, the action on u."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA
from GA import add, gen, mul, scal, sub

# W = R^3 velocities of the logarithmic scales. G(x,y) = sum x_l y_l - (sum x)(sum y).
def Gf(x, y):
    return sum(F(a) * F(b) for a, b in zip(x, y)) - sum(map(F, x)) * sum(map(F, y))

T = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
print('Gram of axes under G:', [[Gf(s, t) for t in T] for s in T])
print('signature of G:', GA.congruence_signature([[Gf(s, t) for t in T] for s in T]))
# orthogonal frame for GA.py: E = (-1,1,1), CP = (0,-1,1), CM = (0,1,1)
FR = [(-1, 1, 1), (0, -1, 1), (0, 1, 1)]
print('Gram of frame:', [[Gf(s, t) for t in FR] for s in FR])
for lam, name in ((F(1), 'G'), (F(1, 2), 'G/2 = -C')):
    SQ = tuple(lam * Gf(v, v) for v in FR)
    print('==== form', name, 'squares', SQ)
    E, CP, CM = gen(0), gen(1), gen(2)
    def vec(x):
        # x in axis coordinates -> element of Cl(W); t1 = -E + CM, t2 = (CM - CP)/2, t3 = (CM + CP)/2
        t1 = add(scal(-1, E), CM); t2 = scal(F(1, 2), sub(CM, CP)); t3 = scal(F(1, 2), add(CM, CP))
        return add(scal(x[0], t1), scal(x[1], t2), scal(x[2], t3))
    def coords(v):
        e, cp, cm = v.get((0,), F(0)), v.get((1,), F(0)), v.get((2,), F(0))
        # v = e E + cp CP + cm CM, E=(-1,1,1), CP=(0,-1,1), CM=(0,1,1)
        return (-e, e - cp + cm, e + cp + cm)
    def m(*xs):
        r = GA.sc(1)
        for x in xs:
            r = mul(r, x, SQ)
        return r
    def Q(v):
        r = m(v, v); assert set(r) <= {()}; return r.get((), F(0))
    def refl(a, v):
        return scal(-1 / Q(a), m(a, v, a))
    for x in T + FR:
        assert coords(vec(x)) == tuple(map(F, x))
        assert Q(vec(x)) == lam * Gf(x, x)
    a, b, c = (1, -1, -1), (-1, 1, 0), (0, -1, 1)
    A, B, C = vec(a), vec(b), vec(c)
    print('Q(a),Q(b),Q(c):', Q(A), Q(B), Q(C), ' dots ab, bc, ac:', GA.dot(A, B, SQ), GA.dot(B, C, SQ), GA.dot(A, C, SQ))
    mats = {}
    for nm, R in (('a', A), ('b', B), ('c', C)):
        mats[nm] = [list(coords(refl(R, vec(t)))) for t in T]  # rows = images of axes
        print('s_%s images of axes:' % nm, mats[nm])
    # stored law: p' = (-p1, p2+2p1, p3+2p1)/(1+2p1)
    for p in [(F(-2, 7), F(3, 7), F(6, 7)), (F(-3, 13), F(4, 13), F(12, 13))]:
        img = coords(refl(A, vec(p)))
        print('  s_a p =', img, 'law numerator', (-p[0], p[1] + 2 * p[0], p[2] + 2 * p[0]))
    # N(u)
    def N(u):
        u = F(u); return (-u, 1 + u, u * (1 + u))
    for u in [F(3, 2), F(7, 3), F(5), F(-4, 9)]:
        v = vec(N(u))
        assert Q(v) == 0
        ia, ib, ic = coords(refl(A, v)), coords(refl(B, v)), coords(refl(C, v))
        def par(x):
            # find u' with x proportional to N(u'): x = k(-u', 1+u', u'(1+u')), k = x1+x2
            k = x[0] + x[1]
            if k == 0: return 'inf'
            return -x[0] / k
        print('  u =', u, ' s_a ->', par(ia), ' s_b ->', par(ib), ' s_c ->', par(ic))
    # the model
    n0 = vec(T[1])
    for beta in (F(1), F(2)):
        ninf = scal(beta, vec(T[2]))
        print(' beta', beta, 'B(n0,ninf)=', GA.dot(n0, ninf, SQ), ' Q(E)=', Q(E), 'coords E', coords(E))
        for u in [F(3, 2), F(-5, 7), F(4)]:
            X = add(n0, scal(u, E), scal(F(1, 2) * Q(scal(u, E)), ninf))
            print('    X(uE) =', coords(X), ' N(u) =', N(u), ' equal:', coords(X) == N(u))
        ep = scal(-1, sub(n0, scal(F(1, 2), ninf)))
        print('    e_+ coords', coords(ep), 'Q(e_+)', Q(ep), ' c coords', c)
