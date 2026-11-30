from common import *

NULLS = [((1, 0, 0, 1), [(0, 1, 0, 0), (0, 0, 1, 0)]),
         ((5, 3, 0, 4), [(0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))]),
         ((-5, 3, 0, 4), [(0, 0, 1, 0), (0, F(4, 5), 0, F(-3, 5))])]
VS = [(2, 3), (F(1, 2), -1), (-3, F(5, 7))]
ok_all = True
for k, (m1, m2) in NULLS:
    assert Q(k) == 0 and mdot(k, m1) == 0 and mdot(k, m2) == 0 and mdot(m1, m2) == 0
    eps = tt_maps(m1, m2)
    for (a1, a2) in VS:
        for ck in (0, 2):
            v = [a1 * m1[i] + a2 * m2[i] + ck * k[i] for i in range(4)]
            R = null_rotor(k, v)
            RRt = mul(R, GA.reverse(R), S)
            assert GA.eq(RRt, GA.sc(1)), RRt
            assert GA.eq(rotor_act_vec(R, vec(k)), vec(k))
            # the Lorentz map: a + (v.a) k - (k.a) v - Q(v)/2 (k.a) k
            for a in ([1, 2, 3, 4], [0, 1, 0, 0], [3, -1, 2, 5]):
                La = comps(rotor_act_vec(R, vec(a)))
                pred = [a[i] + mdot(v, a) * k[i] - mdot(k, a) * v[i] - F(1, 2) * Q(v) * mdot(k, a) * k[i] for i in range(4)]
                assert La == pred
            for e in eps:
                He = rotor_act_map(R, e)
                ev = mapvec(e, v)
                xi = [ev[i] + F(1, 2) * mdot(v, ev) * k[i] for i in range(4)]
                pred = madd(e, outer(k, xi))
                ok = He == pred
                ok_all = ok_all and ok
                # the curvature of the class is carried covariantly: R_k[eps'] = R_k[eps]
                B = wedge(vec([1, 2, 0, 1]), vec([0, 1, 3, -2]))
                assert GA.eq(riem(He, k, B), riem(e, k, B))
                assert mdot(xi, k) == 0
print("null rotation acts on TT maps by a displacement:", ok_all)

# which xi arise: for fixed k, the xi from eps_+ and eps_x span (m1, m2) modulo k
k, (m1, m2) = NULLS[1]
eps = tt_maps(m1, m2)
rows = []
for (a1, a2) in VS:
    v = [a1 * m1[i] + a2 * m2[i] for i in range(4)]
    for e in eps:
        ev = mapvec(e, v)
        rows.append([ev[i] + F(1, 2) * mdot(v, ev) * k[i] for i in range(4)])
print("rank of the displacement vectors xi:", rank(rows), " rank with k:", rank(rows + [list(map(F, k))]))

# covariant coupling: <D_k[xi], J> = 2 xi.J(k)
J = [[F(1), 2, 0, 1], [2, 3, -1, 0], [0, -1, 5, 2], [1, 0, 2, -4]]
for xi in rows[:3]:
    lhs = pair(outer(k, xi), J)
    Jk = mapvec(J, k)
    assert lhs == 2 * mdot(xi, Jk), (lhs, 2 * mdot(xi, Jk))
print("pairing of a displacement with J is 2 xi.J(k): ok")
# trace: <eps, id> = 0 ; <eps, k k> = 0
for e in eps:
    assert pair(e, idmat()) == 0 and pair(e, dyad(k)) == 0
print("mode blind to id and to k k")

# soft factor: A = sum s_n kappa_n p_n.eps(p_n)/(p_n.k);   2 -> 2 with rational momenta, masses
# p1 + p2 = p3 + p4 : build by a rotor-free construction: p1=(5,0,0,3) m^2=16 ; p2=(5,0,0,-3); p3=(5,3,0,0); p4=(5,-3,0,0)
P = [(5, 0, 0, 3), (5, 0, 0, -3), (5, 3, 0, 0), (5, -3, 0, 0)]
SGN = [1, 1, -1, -1]
tot = [sum(SGN[n] * P[n][i] for n in range(4)) for i in range(4)]
print("momentum conservation:", tot)
def soft(kap, eps_, k_, P_):
    return sum(SGN[n] * kap[n] * mdot(P_[n], mapvec(eps_, P_[n])) / mdot(P_[n], k_) for n in range(4))
for kap in ([1, 1, 1, 1], [1, 2, 1, 2], [1, 1, 2, 2], [1, 3, 1, 1], [0, 0, 0, 0]):
    out = []
    for (a1, a2) in VS:
        v = [a1 * m1[i] + a2 * m2[i] for i in range(4)]
        R = null_rotor(k, v)
        Pr = [comps(rotor_act_vec(R, vec(p))) for p in P]
        for e in eps:
            A0 = soft(kap, e, k, P)
            A1 = soft(kap, e, k, Pr)
            # predicted change: 2 xi(-v) . sum s kappa p
            vm = [-x for x in v]
            ev = mapvec(e, vm)
            xi = [ev[i] + F(1, 2) * mdot(vm, ev) * k[i] for i in range(4)]
            tot = [sum(SGN[n] * kap[n] * P[n][i] for n in range(4)) for i in range(4)]
            assert A1 - A0 == 2 * mdot(xi, tot), (A1 - A0, 2 * mdot(xi, tot))
            out.append((A0, A1 - A0))
    print(kap, out[:2])
