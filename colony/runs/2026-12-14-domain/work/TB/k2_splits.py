"""K2 scratch: splits of R^{2,4} against tube points; adapted splits; floors. Exact (Fractions)."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations
import GA

# Cl(2,4): e0 (+), e1,e2,e3 (-), nu (+), em (-)
SQ = (1, -1, -1, -1, 1, -1)
E = [GA.gen(i) for i in range(6)]
NU, EM = E[4], E[5]
NINF = GA.add(NU, EM)
N0 = GA.scal(F(1, 2), GA.sub(NU, EM))
def mul(a, b): return GA.mul(a, b, SQ)
def vec(c): return GA.add(*[GA.scal(F(c[i]), E[i]) for i in range(len(c))])
def co(v): return [v.get((i,), F(0)) for i in range(6)]
def dot(a, b): return sum(SQ[i]*x*y for i, (x, y) in enumerate(zip(co(a), co(b))))
def Qm(x): return sum(SQ[i]*x[i]*x[i] for i in range(4))
def dm(x, y): return sum(SQ[i]*x[i]*y[i] for i in range(4))

def plane_of(x, y):
    """Re X(m), Im X(m) for m = x + I y; X = n0 + m - Q(m)/2 ninf."""
    a = GA.add(N0, vec(list(x)+[0, 0]), GA.scal(-F(1, 2)*(Qm(x)-Qm(y)), NINF))
    b = GA.add(vec(list(y)+[0, 0]), GA.scal(-dm(x, y), NINF))
    return a, b

def tube_of(a, b):
    """inverse: positive plane with oriented orthogonal basis a, b, Q(a)=Q(b): X = a + I b, normalise n0-coeff to 1."""
    # n0 coefficient of v = v . ninf (since n0.ninf = 1, ninf null)
    al, be = dot(a, NINF), dot(b, NINF)
    den = al*al + be*be
    assert den != 0
    # (a + I b)/(al + I be) = ((a al + b be) + I (b al - a be))/den
    re = GA.scal(1/den, GA.add(GA.scal(al, a), GA.scal(be, b)))
    im = GA.scal(1/den, GA.sub(GA.scal(al, b), GA.scal(be, a)))
    return co(re)[:4], co(im)[:4]

pts = [((0, 0, 0, 0), (1, 0, 0, 0)), ((F(1, 2), 3, -1, 2), (2, 1, 0, F(1, 3))), ((5, 0, 7, -2), (3, -1, 2, 1))]
for x, y in pts:
    x = tuple(F(t) for t in x); y = tuple(F(t) for t in y)
    a, b = plane_of(x, y)
    assert dot(a, a) == dot(b, b) == Qm(y) and dot(a, b) == 0, (dot(a, a), dot(b, b), Qm(y))
    x2, y2 = tube_of(a, b)
    assert tuple(x2) == x and tuple(y2) == y
    # conjugate point: same plane, opposite orientation
    a2, b2 = plane_of(x, tuple(-t for t in y))
    assert GA.eq(a2, a) and GA.eq(b2, GA.neg(b))
    Zm = GA.scal(1/Qm(y), mul(b, a))
    assert GA.eq(mul(Zm, Zm), GA.sc(F(-1)))
print('tube point <-> oriented positive plane: ok on', len(pts), 'rational points; conjugate point = same plane reversed')
a, b = plane_of((0, 0, 0, 0), (1, 0, 0, 0))
print('m = I e0: Re X =', co(a), 'Im X =', co(b), ' b a =', mul(b, a))

# a positive plane never lies in ninf-perp: on ninf-perp = span(e0,e1,e2,e3,ninf) the form has positive index 1
G = [[dot(u, v) for v in (E[0], E[1], E[2], E[3], NINF)] for u in (E[0], E[1], E[2], E[3], NINF)]
print('signature of ninf-perp:', GA.congruence_signature(G))

# ---- adapted splits in Cl(2,4): W = span(n0, b), W' = span(ninf/2, b*), b = (e0+e1)/2, b* = (e0-e1)/2
v1, w1 = N0, GA.scal(F(1, 2), NINF)
v2, w2 = GA.scal(F(1, 2), GA.add(E[0], E[1])), GA.scal(F(1, 2), GA.sub(E[0], E[1]))
assert dot(v1, w1) == F(1, 2) and dot(v2, w2) == F(1, 2) and dot(v1, v2) == 0 and dot(v1, w2) == 0
def adapted(A):
    """dual bases v' = A v, w' = A^{-T} w; split plane V+ = span(v'_j + w'_j)."""
    (p, q), (r, s) = A
    det = p*s - q*r
    Ai = [[s/det, -q/det], [-r/det, p/det]]   # A^{-1}
    vp = [GA.add(GA.scal(A[0][j], v1), GA.scal(A[1][j], v2)) for j in range(2)]
    wp = [GA.add(GA.scal(Ai[j][0], w1), GA.scal(Ai[j][1], w2)) for j in range(2)]
    return [GA.add(vp[j], wp[j]) for j in range(2)], [GA.sub(vp[j], wp[j]) for j in range(2)]
for A in ([[F(1), F(0)], [F(0), F(1)]], [[F(2), F(0)], [F(0), F(1)]], [[F(1), F(0)], [F(0), F(3)]], [[F(1), F(1)], [F(0), F(1)]], [[F(2), F(1)], [F(1), F(3)]]):
    ep, fp = adapted(A)
    g = [[dot(u, v) for v in ep] for u in ep]
    assert g == [[1, 0], [0, 1]], g
    x, y = tube_of(ep[0], ep[1])
    print('A =', [[str(t) for t in r] for r in A], ' -> m: x =', [str(t) for t in x], ' y =', [str(t) for t in y], ' Q(y) =', Qm(y))
