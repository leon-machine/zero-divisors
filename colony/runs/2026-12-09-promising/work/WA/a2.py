import sys
sys.path.insert(0, 'lib')
from fractions import Fraction as F
import GA, gtg
from gtg import Jet, Field
S13 = gtg.S13
def g(i): return GA.gen(i)
SIG = GA.mul(g(1), g(0), S13)

def charged(r0, w, lam, Q, order=1):
    M = gtg.mass_for_root(r0, w, lam, Q)
    f = gtg.f_static(M, lam, Q)
    return M, gtg.static_field(F(r0), F(3,5), F(4,5), f, order)

for (r0, w, lam, Q) in [(F(1,2), F(3), F(0), F(1)), (F(1,3), F(5,2), F(3,7), F(2,3)), (F(1,5), F(7), F(-1,2), F(3,2)), (F(2), F(1,3), F(1,5), F(1,2))]:
    M, fld = charged(r0, w, lam, Q)
    q = Q*Q
    Rc = fld.curvature()
    ok = True
    for a in range(4):
        lhs = gtg.einstein_residual(Rc, g(a), lam)
        rhs = GA.scal(q / r0**4, GA.mul(GA.mul(SIG, g(a), S13), SIG, S13))
        ok = ok and GA.eq(lhs, rhs)
    # Maxwell: F = (1/r^2) gamma1 gamma0 (jet field)
    r = Jet.var(1, r0, 4, 2)
    Fj = {(0, 1): -(1 / (r * r))}
    div = {}; curl = {}
    for a in range(4):
        A = [F(0)]*4; A[a] = F(1)
        DaF = fld.cov_phys(A, Fj)
        div = GA.add(div, gtg.inner_vb(gtg.er(a), DaF))
        curl = GA.add(curl, gtg.outer(gtg.er(a), DaF))
    N = q - 2*M*r0 + r0*r0 - lam*r0**4/3
    print('M', M, 'einstein-maxwell', ok, 'div', div, 'curl', curl, 'om', [fld.omega(c) for c in range(4)], 'w', w, N, (w*r0)**2)
