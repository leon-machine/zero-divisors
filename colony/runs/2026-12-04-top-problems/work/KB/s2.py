import sys
sys.path.insert(0, '/home/claude/phys-graph/lib')
from fractions import Fraction as F
import GA
SQ = GA.sig(1, 3)
def vec(c): return GA.add(*[GA.scal(F(c[m]), GA.gen(m)) for m in range(4)])
def comp(v): return [v.get((m,), F(0)) for m in range(4)]
def dot(u, w): return GA.dot(u, w, SQ)
def outer(u, w): return [[a*b for b in comp(w)] for a in comp(u)]
def tadd(*Ts): return [[sum(T[m][n] for T in Ts) for n in range(4)] for m in range(4)]
def tscal(c, T): return [[c*x for x in r] for r in T]
GINV = [[F(SQ[m]) if m == n else F(0) for n in range(4)] for m in range(4)]   # contravariant metric components
def c1(k, M): return [sum(SQ[m]*comp(k)[m]*M[m][n] for m in range(4)) for n in range(4)]
def c2(M, k): return [sum(SQ[n]*comp(k)[n]*M[m][n] for n in range(4)) for m in range(4)]
def amp(p, pp, k1, k2, lam):
    """Scalar line p -> pp with two gluons out. Returns (M_S, M_A): coefficient tensors of {X_a,X_b}/2... see text.
    colour: X_b X_a t + X_a X_b u - {X_a,X_b} g + lam [X_a,X_b] s."""
    D1 = dot(GA.sub(p, k1), GA.sub(p, k1)) - dot(p, p)
    D2 = dot(GA.sub(p, k2), GA.sub(p, k2)) - dot(p, p)
    two = F(2)
    t = tscal(1/D1, outer(GA.sub(GA.scal(two, p), k1), GA.add(GA.scal(two, pp), k2)))   # slot1 = gluon 1, slot 2 = gluon 2
    u = tscal(1/D2, outer(GA.add(GA.scal(two, pp), k1), GA.sub(GA.scal(two, p), k2)))
    P = GA.add(p, pp)
    q = GA.neg(GA.add(k1, k2)); q2 = dot(q, q)
    # P^rho V_{rho mu nu}(q,k1,k2), V = g_{rho mu}(q-k1)_nu + g_{mu nu}(k1-k2)_rho + g_{nu rho}(k2-q)_mu
    s = tadd(outer(P, GA.sub(q, k1)), tscal(dot(P, GA.sub(k1, k2)), GINV), outer(GA.sub(k2, q), P))
    s = tscal(1/q2, s)
    # X_bX_a t + X_aX_b u = {a,b}(t+u)/2 + [X_a,X_b](u-t)/2
    MS = tadd(tscal(F(1, 2), tadd(t, u)), tscal(F(-1), GINV))
    MA = tadd(tscal(F(1, 2), tadd(u, tscal(F(-1), t))), tscal(lam, s))
    return MS, MA, P, q2
p = vec((5, 1, 2, 2)); pp = vec((-5, 1, 2, 2)); k1 = vec((5, 3, 4, 0)); k2 = vec((5, -3, -4, 0))
print(dot(p,p), dot(pp,pp), comp(GA.sub(GA.sub(p, pp), GA.add(k1, k2))))
for lam in (F(-1), F(1), F(0)):
    MS, MA, P, q2 = amp(p, pp, k1, k2, lam)
    print('lam', lam)
    print(' k1.MS', c1(k1, MS), 'MS.k2', c2(MS, k2))
    print(' k1.MA', c1(k1, MA), 'MA.k2', c2(MA, k2), 'P.k2/q2', dot(P, k2)/q2, 'P.k1/q2', dot(P, k1)/q2)
MS, MA, P, q2 = amp(p, pp, k1, k2, F(-1))
MM = sum(SQ[m]*SQ[n]*MA[m][n]**2 for m in range(4) for n in range(4))
E1 = GA.gen(3); E2 = vec((0, F(4, 5), F(-3, 5), 0))
tt = F(0)
for a in (E1, E2):
    for b in (E1, E2):
        tt += sum(SQ[m]*SQ[n]*comp(a)[m]*comp(b)[n]*MA[m][n] for m in range(4) for n in range(4))**2
print(MM, tt)
MMs = sum(SQ[m]*SQ[n]*MS[m][n]**2 for m in range(4) for n in range(4))
tts = F(0)
for a in (E1, E2):
    for b in (E1, E2):
        tts += sum(SQ[m]*SQ[n]*comp(a)[m]*comp(b)[n]*MS[m][n] for m in range(4) for n in range(4))**2
print(MMs, tts)
