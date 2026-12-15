"""Scratch: tube point -> definite plane, central rotation, adjoint, boundary, de Sitter so(1,2).
Frame of synthesis.positive-conformal-energy-gives-positive-null-translations:
indices 0..3 = e0 (+1), e1,e2,e3 (-1); 4 = nu (+1); 5 = e_- (-1); 6 = e (+1), the adjoined vector, I7 = I6 e.
"""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
import GA as g

SQ = (1, -1, -1, -1, 1, -1, 1)
def vec(*c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}
E = [vec(*[1 if j == i else 0 for j in range(7)]) for i in range(7)]
e0, e1, e2, e3, nu, em, ee = E
def mul(*xs):
    r = xs[0]
    for x in xs[1:]:
        r = g.mul(r, x, SQ)
    return r
def ip(a, b): return g.dot(a, b, SQ)
def Q(a): return ip(a, a)
NINF = g.add(nu, em)
NO = g.scal(F(1, 2), g.sub(nu, em))
I4 = mul(e0, e1, e2, e3)
I6 = mul(I4, nu, em)
I7 = mul(I6, ee)
def st(x0, x1, x2, x3): return vec(x0, x1, x2, x3)
def X(x): return g.add(NO, x, g.scal(-Q(x) / 2, NINF))
def ReX(x, y): return g.add(X(x), g.scal(Q(y) / 2, NINF))
def ImX(x, y): return g.sub(y, g.scal(ip(x, y), NINF))
def Zm(x, y): return g.scal(1 / Q(y), mul(ImX(x, y), ReX(x, y)))
def P(a): return g.scal(F(1, 2), mul(a, NINF))
def T(x): return g.add(g.sc(1), P(x))
def Tinv(x): return g.sub(g.sc(1), P(x))
def grade(x, k): return {b: c for b, c in x.items() if len(b) == k and c != 0}
def clean(x): return {b: c for b, c in x.items() if c != 0}
def eq(a, b): return g.is_zero(g.sub(a, b))
def conj(A):
    """Clifford conjugation: -1 on vectors, anti-automorphism."""
    return {b: c * (-1) ** (len(b) * (len(b) + 1) // 2) for b, c in A.items()}

if __name__ == '__main__':
    print('I7^2', clean(mul(I7, I7)), 'I7 central', all(eq(mul(I7, v), mul(v, I7)) for v in E))
    Z = mul(e0, nu)
    samples = [(st(0, 0, 0, 0), st(1, 0, 0, 0)), (st(F(1, 2), 1, 0, F(-1, 3)), st(2, 1, 0, 0)),
               (st(3, -1, 2, 0), st(-3, 1, 1, 0)), (st(0, 0, 0, 0), st(F(5, 4), F(3, 4), 0, 0))]
    for x, y in samples:
        R, S = ReX(x, y), ImX(x, y)
        Xc = g.add(R, mul(I7, S))
        print('Q(y)', Q(y), 'Q(R)', Q(R), 'Q(S)', Q(S), 'R.S', ip(R, S), 'X^2', clean(mul(Xc, Xc)))
        z = Zm(x, y)
        print('  Z^2', clean(mul(z, z)), 'Zbar=-Z', eq(Zm(x, g.neg(y)), g.neg(z)))
        yinv = g.scal(1 / Q(y), y)
        form = mul(T(x), g.add(P(y), mul(yinv, NO)), Tinv(x))
        print('  Z = T(P_y + y^-1 n0)T^-1', eq(z, form))
        # adjoint: A -> Z conj(A) Z^{-1} on generators
        zi = g.neg(z)
        for v in [R, S]:
            assert eq(mul(z, conj(v), zi), v)
        # complement
        cnt = 0
        for v in E[:6]:
            vp = g.sub(v, g.add(g.scal(ip(v, R) / Q(R), R), g.scal(ip(v, S) / Q(S), S)))
            assert eq(mul(z, conj(vp), zi), g.neg(vp))
            cnt += 1
        print('  adjoint is blade inverse of the split: ok', cnt)
    print('Z base', eq(Zm(st(0,0,0,0), st(1,0,0,0)), Z))
