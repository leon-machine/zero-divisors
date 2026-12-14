import sys
sys.path.insert(0, 'lib'); sys.path.insert(0, 'colony')
import types
tp = types.ModuleType('tp_premise'); tp.premise = lambda *a, **k: None; sys.modules['tp_premise'] = tp
sys.path.insert(0, 'store/claims/synthesis.tube-points-as-splits-central-rotation-adjoint-boundary-and-de-sitter-horizon-algebra')
from check import *
S = lambda d: {k: str(v) for k, v in co(d).items()}
RA, SA = ReX(XA, YA), ImX(XA, YA)
print('RA', S(RA)); print('SA', S(SA))
b1 = g.add(g.scal(F(3), RA), g.scal(F(4), SA)); b2 = g.sub(g.scal(F(3), SA), g.scal(F(4), RA))
print(Q(b1), Q(b2), ip(b1, b2), tube_of(g.add(b1, mul(I7, b2))) == (co(XA), co(YA)), tube_of(g.sub(b1, mul(I7, b2))) == (co(XA), co(g.neg(YA))))
perp = [NINF, e0, e1, e2, e3]
print('sig', g.congruence_signature([[ip(a, b) for b in perp] for a in perp]))
RB, SB = ReX(XB, YB), ImX(XB, YB); print(Q(YB), Q(RB), Q(SB), ip(RB, SB))
zA = Zm(XA, YA); print('zA', S(zA))
for x, y in [(XA, YA), (XB, YB), (ORIGIN, YU)]:
    print('rank ad', rank([comm(Zm(x, y), B) for B in BIV]))
seen = []
for Rr, Ri in rotors():
    x2, y2 = tube_of(mul(Rr, Xc(XA, YA), Ri)); seen.append(str(Q(y2))); print(eq(mul(Rr, zA, Ri), Zm(x2, y2)), y2.get((0,)))
print(seen)
print('dag base', [S(dagger(ORIGIN, e0, v)) for v in GEN])
J = mul(I7, Z0); print(eq(mul(J, J), ONE), eq(Xc(ORIGIN, e0), mul(nu, g.sub(ONE, J))), S(Xc(ORIGIN, e0)))
print('dag e0 YU', S(dagger(ORIGIN, YU, e0)), 'dag e0 A', S(dagger(XA, YA, e0)))
print(eq(dagger(XA, YA, mul(e0, e1, nu)), mul(dagger(XA, YA, nu), dagger(XA, YA, e1), dagger(XA, YA, e0))))
N = mul(T(XA), mul(YU, NO), Tinv(XA)); print('N', S(N)); dX = g.sub(YU, g.scal(ip(XA, YU), NINF))
print(eq(N, mul(dX, X(XA))), [[Q(X(XA)), ip(X(XA), dX)], [ip(dX, X(XA)), Q(dX)]])
other = mul(T(XA), mul(e0, NO), Tinv(XA)); print('other', S(other))
vol4 = mul(e1, e2, e3, em); print('vol4^2', S(mul(vol4, vol4)))
for s0 in (1,-1):
  for s1 in (1,-1):
    for s2 in (1,-1):
        Je0, Je1, Je3 = g.scal(s0, nu), g.scal(s1, e2), g.scal(s2, em)
        or4 = mul(e1, Je1, e3, Je3)
        print(s0,s1,s2, eq(g.scal(F(1, 2), comm(e0, Je0)), g.scal(s0, Z0)), eq(g.scal(s0, Z0), Zm(ORIGIN, g.scal(s0, e0))), eq(or4, g.scal(s1 * s2, vol4)), eq(mul(e0, Je0, or4), g.scal(s0 * s1 * s2, I6)))
Ks = [g.scal(F(1, 2), mul(w, a)) for a in (e0, nu) for w in (e1, e2, e3, em)]
br = [comm(Ks[i], Ks[j]) for i in range(8) for j in range(i + 1, 8)]
print('ranks', rank(Ks), rank(br), rank(Ks + br))
K = Ks[0]; D = comm(K, Z0); Lp = g.add(K, g.scal(F(1, 2), mul(I7, D))); Lm = g.sub(K, g.scal(F(1, 2), mul(I7, D)))
print(eq(comm(K, D), Z0), eq(comm(Z0, D), g.scal(4, K)), eq(comm(Z0, Lp), g.scal(2, mul(I7, Lp))), eq(comm(Z0, Lm), g.scal(-2, mul(I7, Lm))), eq(comm(Lm, Lp), mul(I7, Z0)), S(comm(Lm, Lp)))
r = F(2)
Bo = (g.add(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(e1, e0))), g.sub(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(e1, e0))))
Dl = (g.add(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(em, nu))), g.sub(g.sc((r + 1 / r) / 2), g.scal((r - 1 / r) / 2, mul(em, nu))))
gg = mul(T(XA), Dl[0], Bo[0]); gi = mul(Bo[1], Dl[1], Tinv(XA))
print(eq(mul(gg, gi), ONE), tube_of(mul(gg, Xc(ORIGIN, e0), gi)))
