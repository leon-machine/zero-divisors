import sys, os
sys.path.insert(0, 'lib')
import tp_premise, GA, series
tp_premise.configure('store')
import importlib.util
p = 'store/claims/synthesis.curvature-squared-stage-of-the-anomaly-corrected-equation-at-negative-free-coefficient/check.py'
spec = importlib.util.spec_from_file_location("c", p); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
N = c.N
# check 2 pieces
for w in c.SAMPLES:
    H = c._m(w, w); a = c._scale_factor(H, F(3,2)); wd, wdd = c._d(w), c._d(c._d(w))
    for (M2, al, cc) in ((F(1), F(0), F(0)), (F(9,4), F(1,7), F(2,3))):
        lhs = c._sc(F(M2)/3, c._stored_residual(H, a, M2, al, cc))
        a4inv = GA.ps_inv(c._m(a,a,a,a), N)
        osc = c._add(wdd, c._sc(3, c._m(w,w,wd)), c._sc(F(M2)/4, c._sub(w, c._sc(2*al, c._m(w,w,w,w,w)))))
        rhs = c._sub(c._sc(4, c._m(w,w,w,osc)), c._sc(F(M2)*cc/3, a4inv))
        d = c._sub(lhs, rhs)
        print('w-id', [x == 0 for x in d])
        mu2 = F(M2)
        lhs_p = c._sc(-mu2/3, c._add(c._sc(3, c._m(H,H)), c._sc(-1/mu2, c._free_term(H))))
        osc_p = c._add(wdd, c._sc(3, c._m(w,w,wd)), c._sc(-mu2/4, w))
        print('w-id+', [x == 0 for x in c._sub(lhs_p, c._sc(4, c._m(w,w,w,osc_p)))])
H, a = c.solve_stage(F(4), F(-1,6)+F(1,3456), 1, 0, 0)
print('res', [x==0 for x in c._stored_residual(H, a, 1, 0, 0)])
print('H1', H[1], 'L0', H[1]**2/(8*H[0]) + H[0]/8, '2H2', 2*H[2], c._udot(F(1,3456), F(4), 1, 0, 0))
print(c._udot(F(1,200), F(1), 1, 0, 0), c._udot(F(1,250), F(1), 1, 0, 0))
def slope(kappa, Hh):
    g = kappa/Hh**2
    return c._udot(g, Hh, 1, 0, 0) + 2*kappa*(g - F(1,6))/Hh**3
print(slope(F(1,200), F(1)), float(slope(F(1,250), F(10))), [float(slope(F(1,200), h)) for h in (F(1,2),F(1),F(2),F(5),F(10))])
lo, hi = series.log_bounds((F(21)-F(3,100))/(F(1)-F(3,100)))
print(float(60 + F(9,100)*lo), float(60+F(9,100)*hi), 60/(1-F(6,200)))
for (h0, hd0, M2, al, cc, a0) in ((F(4), F(-1, 6) + F(1, 3456), F(1), F(0), F(0), F(1)),
                                 (F(4), F(-1, 6) + F(1, 3000), F(1), F(1, 10 ** 6), F(1, 1000), F(1)),
                                 (F(25, 4), F(-3, 8), F(9, 4), F(1, 7), F(2, 3), F(3, 2))):
    H, a = c.solve_stage(h0, hd0, M2, al, cc, a0)
    print('res', [x==0 for x in c._stored_residual(H, a, M2, al, cc)])
# check 5
for h0 in (F(4), F(9,2), F(6)):
    N0 = 3*h0*h0
    H, a = c.solve_stage(h0, F(-1,6)+1/(216*h0*h0), 1, 0, 0)
    Fs, Q = c._weight_series(H)
    epsH = -H[1]/(H[0]*H[0]); qQ = c._d(Q)[0]/(H[0]*Q[0]); f = -1 - (1+epsH)*(2+qQ)
    rQ = Q[0]*N0/2; rF = Fs[0]/(4*h0*h0)
    amp = h0*h0/(4*Q[0]); ten = 2*h0*h0/Fs[0]
    print(float(N0), 'rQ', float(rQ), float((rQ-1)*N0), 'rF', float(rF), float((rF-1)*N0), 'eps', float((epsH-1/(2*N0))*N0**2),
          'f', float(f), float((f+3+2/N0)*N0**2), 'amp', float((amp/(N0*N0/24)-1)*N0), 'r', float(((ten/amp)/(12/N0**2)-1)*N0))
    if h0 == 4: print(rQ, epsH)
As = F(2100, 10**12)
plo, phi = series.pi_bounds()
for N0 in (50, 54, 60):
    print(N0, float(F(N0*N0)/(24*phi*phi*As)), float(F(N0*N0)/(24*plo*plo*As)))
print(54*54/(24*As))
Mbar = tp_premise.quantity("quantity.reduced-planck-mass")
b = F(54*54)/(24*phi*phi*As)
print('M', float(Mbar)/float(b)**.5, 'Hk', float(Mbar)*(18/float(b))**.5)
print(float(F(127,45)*As/54), 2*F(127,720)*21*24*As/F(54)**2 / As, float(2*F(127,720)*21*24*As/F(54)**2))
