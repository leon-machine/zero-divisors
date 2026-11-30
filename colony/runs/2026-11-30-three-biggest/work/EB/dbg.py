import sys, importlib.util
sys.path.insert(0, 'lib')
import tp_premise
tp_premise.configure('store')
spec = importlib.util.spec_from_file_location('chk', 'store/claims/synthesis.source-of-the-gravitational-field-what-the-helicity-two-mode-fixes-and-four-models/check.py')
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
F = c.F
# (ii)
J = [[F(x) for x in row] for row in c.GENERIC]
for k, (m1, m2) in c.NULLS[:3]:
    eps = c.tt_maps(m1, m2); Jk = c.mapvec(J, k); seen = 0
    for e in eps:
        print(' id, kk:', c.pair(e, c.idmat()), c.pair(e, c.dyad(k)))
        for (a1, a2) in c.TRANSVERSE:
            v = c.transverse_vector(k, m1, m2, a1, a2, 0)
            xi = c.displacement_vector(e, k, v)
            change = c.pair(c.rotor_on_map(c.null_rotor(k, v), e), J) - c.pair(e, J)
            seen += 1 if change != 0 else 0
            Jc = c.madd(c.madd(J, c.outer(k, [F(1, 2) * x for x in c.mapvec(J, c.unit(0))]), -1 / c.mdot(k, c.unit(0))), c.idmat(), 7)
            Jck = c.mapvec(Jc, k)
            print(k, change, 2 * c.mdot(xi, Jk), 'Jck', Jck, c.pair(c.rotor_on_map(c.null_rotor(k, v), e), Jc) - c.pair(e, Jc))
    print('seen', seen, c.rank([Jk, [F(x) for x in k]]))
# (iii)
k, (m1, m2) = c.NULLS[1]
eps = c.tt_maps(m1, m2)
light = (5, -4, 3, 0)
print('light', c.Q(light), c.trace(c.dyad(light)), c.mdot(light, c.mapvec(eps[0], light)))
for kappas in ([1, 1, 1, 1], [1, 2, 1, 2], [1, 1, 2, 2], [1, 3, 1, 1]):
    ch = []
    for (a1, a2) in c.TRANSVERSE:
        v = c.transverse_vector(k, m1, m2, a1, a2, 0)
        R = c.null_rotor(k, v)
        moved = [c.comps(c.rotor_on_vector(R, c.vec(p))) for p in c.MOMENTA]
        for e in eps:
            ch.append(c.soft_factor(kappas, e, k, moved) - c.soft_factor(kappas, e, k, c.MOMENTA))
    print(kappas, c.soft_factor(kappas, eps[0], k, c.MOMENTA), ch[:2])
# (v)
p = c.TIMELIKE
T = c.conserved_part([[F(x) for x in row] for row in c.GENERIC], p)
print('trace T', c.trace(T), c.is_symmetric(T), c.mapvec(T, p))
print(c.einstein(c.field_of(T, p), p) == T, c.einstein_closed(c.field_of(T, p), p) == T)
PL = c.scalar_source(T, p)
psi = c.trace(T) / (3 * c.Q(p))
print(PL == c.mscal(psi, c.madd(c.mscal(c.Q(p), c.idmat()), c.dyad(p), -1)), PL == c.mscal(-psi, c.einstein(c.idmat(), p)))
A = c.mscal(7, c.dyad(c.unit(0))); B = c.mscal(11, c.dyad(c.unit(0)))
print('base', F(1, 2) * c.pair(A, c.field_of(B, c.STATIC)))
