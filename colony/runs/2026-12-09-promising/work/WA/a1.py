import sys
sys.path.insert(0, 'lib')
from fractions import Fraction as F
import GA, gtg
from gtg import Jet, Field

S13 = gtg.S13
def g(i): return GA.gen(i)

def powerlaw_spacelike(p, base):
    # labels (t, s, x2, x3); normal gamma_1; exponents p = (p0, p2, p3)
    D = 1
    from math import gcd
    for x in p:
        D = D * F(x).denominator // gcd(D, F(x).denominator)
    s0 = F(base) ** D
    s = Jet.var(1, s0, 4, 3)
    TH = [[F(0)] * 4 for _ in range(4)]
    TH[0][0] = s.pw(p[0]); TH[1][1] = Jet.const(1, 4); TH[2][2] = s.pw(p[1]); TH[3][3] = s.pw(p[2])
    return s0, Field(TH)

def ric_components(fld):
    Rc = fld.curvature()
    out = []
    for a in range(4):
        v = gtg.ricci(Rc, g(a))
        out.append(v)
    return out, gtg.ricci_scalar(Rc)

for p in [(F(-1,2),F(1,2),F(1,2)), (F(-1,3),F(2,3),F(2,3)), (F(1,2),F(1,3),F(-1,4)), (F(1),F(0),F(0)), (F(2),F(1),F(-1))]:
    s0, fld = powerlaw_spacelike(p, 2)
    ric, sc = ric_components(fld)
    S1 = sum(p); S2 = sum(x*x for x in p)
    exp = [ -p[0]*(S1-1)/s0**2, -(S2-S1)/s0**2, -p[1]*(S1-1)/s0**2, -p[2]*(S1-1)/s0**2]
    ok = all(GA.eq(ric[a], GA.scal(exp[a], g(a))) for a in range(4))
    print(p, 'ricci formula', ok, 'scalar', sc == -(S2+S1*S1-2*S1)/s0**2, [fld.omega(c) for c in range(4)], s0)
