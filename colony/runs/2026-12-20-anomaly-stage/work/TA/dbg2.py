import sys
sys.path.insert(0, 'lib')
import tp_premise, GA, series
tp_premise.configure('store')
import importlib.util
p = 'store/claims/synthesis.end-of-the-curvature-squared-stage-for-the-stored-content-and-premise-r/check.py'
spec = importlib.util.spec_from_file_location("c", p); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
Mbar = tp_premise.quantity("quantity.reduced-planck-mass")
f = lambda x: float(x)**0.25
t_lo = c.tr4_over_mbar4(F(64,116), c.N0_HI, c.PI_LO)*Mbar**4
t_hi = c.tr4_over_mbar4(F(64,116), c.N0_LO, c.PI_HI)*Mbar**4
print('T_r', f(t_lo), f(t_hi), f(t_lo)/7.3e8, f(t_hi)/7.3e8)
def tgp4(n, N0, pi):
    return F(45, 1000)**4*F(n*n, 116)*(24*pi*pi*c.AS)**3/N0**6*Mbar**4
print('ratio', f(tgp4(8, c.N0_HI, c.PI_LO)/t_lo), 'lowest', f(tgp4(4, c.N0_HI, c.PI_LO)), f(tgp4(4, c.N0_HI, c.PI_LO))/7.3e8)
print('mean_h four', f(t_lo*F(4,9)*F(1,4)))
print('xi window', 7.3e8/f(t_hi)/6, 7.3e8/f(t_lo)/6)
c_lo = c.tr4_over_mbar4(c.S_LO**2/116, c.N0C_HI, c.PI_LO)*Mbar**4
c_hi = c.tr4_over_mbar4(c.S_HI**2/116, c.N0C_LO, c.PI_HI)*Mbar**4
print('conf', f(c_lo), f(c_hi), f(c_lo)/7.3e8, f(c_hi)/7.3e8)
for N0 in (F(535,10), F(538,10), F(5387,100), F(5395,100), F(543,10)):
    z = c.matching(N0, F(8), F(8)); print(float(N0), float(z[0]), float(z[1]))
for N0 in (F(524,10), F(527,10), F(529,10), F(532,10)):
    z = c.matching(N0, c.S_LO, c.S_HI); print('conf', float(N0), float(z[0]), float(z[1]))
ns_lo, ns_hi = 1-2/c.N0_LO, 1-2/c.N0_HI
print(ns_lo, ns_hi, float(ns_lo), float(ns_hi), float(12/c.N0_HI**2), float(12/c.N0_LO**2), float(-2/c.N0_LO**2), float(-2/c.N0_HI**2))
print((0.9649-float(ns_hi))/0.0042, (0.9649-float(ns_lo))/0.0042, (0.9743-float(ns_hi))/0.0034, (0.9743-float(ns_lo))/0.0034)
b_lo = c.N0_LO**2/(24*c.PI_HI**2*c.AS); b_hi = c.N0_HI**2/(24*c.PI_LO**2*c.AS)
print(float(b_lo), float(b_hi), float(b_lo/(1+F(30,2100))), float(b_hi/(1-F(30,2100))))
nc_lo, nc_hi = 1-2/c.N0C_LO, 1-2/c.N0C_HI
print(float(nc_lo), float(nc_hi), (0.9649-float(nc_lo))/0.0042)
