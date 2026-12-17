import sys, time, importlib.util
sys.path.insert(0, 'lib')
spec = importlib.util.spec_from_file_location('c', 'store/claims/synthesis.wave-of-the-two-free-directions-crossing-a-plane-fronted-field-at-first-order/check.py')
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
from fractions import Fraction as F
H = c.H
xis = ([F(1), F(2), F(-1), F(3)], [F(0), F(1), F(0), F(0)], [F(2), F(0), F(1), F(1)])
B = c.antisymmetric_map({(0, 1): F(1), (1, 2): F(2), (0, 3): F(-1), (2, 3): F(3), (0, 2): F(1, 2), (1, 3): F(-2)})
print("B antisym:", c.madd(B, c.transpose(B)) == [[0]*4]*4)
for omega, q1, q2, lam in ((1, 2, 1, F(5, 4)), (3, 1, -2, F(5, 12)), (1, 2, 1, F(1))):
    base, kl = c.einstein_matrix(omega, q1, q2, lam)
    print(base, kl)
    for xi in xis:
        print(' s', c.einstein_matrix(omega, q1, q2, lam, shock=lambda k1, xi=xi: c.madd(c.mscal(-H, c.P_K), c.outer_map(xi, k1), -1))[0])
        print(' w', c.einstein_matrix(omega, q1, q2, lam, wave_of=lambda e, l, xi=xi: c.madd(c.mscal(-H, e), c.outer_map(xi, l), -1))[0])
    print(' sB', c.einstein_matrix(omega, q1, q2, lam, shock=lambda k1: c.madd(c.mscal(-H, c.P_K), B))[0])
    print(' wB', c.einstein_matrix(omega, q1, q2, lam, wave_of=lambda e, l: c.madd(c.mscal(-H, e), B))[0])
l, q, k1, p, kl, outs = c.kinematics(1, 2, 1, F(1))
xi = xis[0]
disp = c.madd(c.outer_map(xi, k1), c.outer_map(k1, xi))
Rd = c.curvature_symbol(k1, disp)
print('flat', all(not Rd(c.gwedge(c.E[a], c.E[b])) for a in range(4) for b in range(a + 1, 4)))
C = c.cross(c.mscal(-H, c.P_K), k1, c.mscal(-H, c.INS[0]), l)
print('cons', c.mapply(C, p), c.vdot(p, p))
lbar = [F(1), F(0), F(0), F(-1)]
others = (c.outer_map(c.M1, c.M1), c.madd(c.outer_map(c.M1, lbar), c.outer_map(lbar, c.M1)))
l, q, k1, p, kl, outs = c.kinematics(1, 2, 1, F(5, 4))
print([[c.pairm(eo, c.cross(c.mscal(-H, c.P_K), k1, c.mscal(-H, w), l)) / kl ** 2 for w in others] for eo in outs])
for f in (c.check_first_order_symbol_is_symmetric_and_scales_the_outgoing_free_directions, c.check_einstein_cross_term_is_minus_the_square_of_k_dot_l_times_the_identity, c.check_curvature_squared_cross_term_is_trace_free_on_the_cone_plus_a_front_term, c.check_equation_along_the_front_pole_part_and_the_logarithmic_profile):
    t = time.time(); f(); print('time', round(time.time() - t, 1))
