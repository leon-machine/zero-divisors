import sys, importlib.util
sys.path.insert(0, 'lib')
spec = importlib.util.spec_from_file_location('c', 'store/claims/synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order/check.py')
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
print(c.other_identification())
vw = [F(2), F(1), F(-3), F(5)]
for omega, q1, q2, lam in ((1, 2, 1, F(1)), (3, 1, -2, F(1, 3)), (1, 3, 4, F(-25, 4)), (2, 1, 1, F(0))):
    l, q, k1, p, kl, outs = c.kinematics(omega, q1, q2, lam)
    for n in outs:
        print(c.pairm(n, c.madd(c.outer_map(c.K, vw), c.outer_map(vw, c.K))), c.pairm(n, c.P_K), c.pairm(n, c.madd(c.outer_map(l, vw), c.outer_map(vw, l))), 2 * c.vdot(vw, c.mapply(n, l)))
print(c.pairm(c.kinematics(1, 2, 1, F(1))[5][0], c.madd(c.outer_map([F(1), F(0), F(0), F(-1)], vw), c.outer_map(vw, [F(1), F(0), F(0), F(-1)]))))
spec = importlib.util.spec_from_file_location('c2', 'store/claims/synthesis.washout-of-b-minus-l-by-heavy-singlet-exchange-at-low-energy-in-a-thermal-plasma/check.py')
c2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(c2)
kap=c2.kappa(); k2=[[kap[a][b]**2 for b in range(3)] for a in range(3)]
ga,gb,flow=c2.enumerate_flows(lambda a,b:k2[a][b], lambda a,b:k2[a][b])
kk=[sum(k2[a]) for a in range(3)]
print('flow',flow,'want',[-F(3,2)*sum(k2[a][b]*(c2.MU[a]+c2.MU[b]) for b in range(3)) for a in range(3)],'naive',[-3*kk[a]*c2.MU[a] for a in range(3)])
sec=c2.enumerate_flows(lambda a,b:F(0), lambda a,b:c2.WEIGHT[a][b])[2]
print('second',sec,[-F(3,4)*sum(c2.WEIGHT[a][b]*c2.MU[a]+c2.WEIGHT[b][a]*c2.MU[b] for b in range(3)) for a in range(3)])
