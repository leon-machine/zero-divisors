"""I2 scratch (B), K2.4: the gauge parts of the three-quantum vertex by the second-variation route, with
derived signs, exact.  Signature (+,-,-,-); invariant tensor averaging (second and fourth moments).
Gamma_1 = 1/2 Tr ln K - Tr ln M:  third order:  1/6 Tr (D W)^3 - 1/2 Tr (D W D K_2) - 1/3 Tr (M0^-1 M1)^3,
W = second variation of the cubic term (symbol -kap g f V), K_2 from the quartic term, M0 = kap^2 Q,
M1 = kap g f (q + k).u.  Tree function: -kap g f_123 V(1,2,3).  kap^2 = -1.
Ratios to the tree function (derivation in the findings file):
   triangle        = -1/4 (A(1,2,3) - A(1,3,2)) / V          per unit of C
   quartic-cubic   = -3/4 sum_i X_i / V  (with the colour sum done by hand: 3/2 C f)
   ghost triangle  = -1/2 (J(1,2,3) - J(1,3,2)) / V
"""
from fractions import Fraction as F
ETA = (1, -1, -1, -1)
def dot(a, b): return sum(F(x) * F(y) * g for x, y, g in zip(a, b, ETA))
def add(*vs): return tuple(sum(F(v[i]) for v in vs) for i in range(4))
def sc(c, v): return tuple(F(c) * F(x) for x in v)
def neg(v): return sc(-1, v)
ZERO = (0, 0, 0, 0)
E = [tuple(1 if i == j else 0 for j in range(4)) for i in range(4)]
ER = [sc(ETA[i], E[i]) for i in range(4)]
def V(u1, k1, u2, k2, u3, k3):
    return (dot(u1, u2) * dot(add(k1, neg(k2)), u3) + dot(u2, u3) * dot(add(k2, neg(k3)), u1)
            + dot(u3, u1) * dot(add(k3, neg(k1)), u2))
def avg2(Nf):  # N(l1, l2) bilinear, scalar
    return sum(Nf(E[m], ER[m]) for m in range(4)) / 4
def avg4(Nf):
    s = F(0)
    for m in range(4):
        for n in range(4):
            s += Nf(E[m], ER[m], E[n], ER[n]) + Nf(E[m], E[n], ER[m], ER[n]) + Nf(E[m], E[n], ER[n], ER[m])
    return s / 24

def triangle_avg(u, k):
    """A(1,2,3): average of the degree -4 part of sum_frames V1 V2 V3 / (Q(l) Q(l+k1) Q(l-k3))"""
    u1, u2, u3 = u; k1, k2, k3 = k
    tot = F(0)
    for a in range(4):
        for b in range(4):
            for c in range(4):
                eA, rA, eB, rB, eC, rC = E[a], ER[a], E[b], ER[b], E[c], ER[c]
                # vertex i as (L_i(l), K_i): linear part in l and the part without l
                L1 = lambda l: V(eA, l, eB, neg(l), u1, ZERO)
                K1 = V(eA, ZERO, eB, neg(k1), u1, k1)
                L2 = lambda l: V(rB, l, eC, neg(l), u2, ZERO)
                K2 = V(rB, k1, eC, neg(add(k1, k2)), u2, k2)
                L3 = lambda l: V(rC, l, rA, neg(l), u3, ZERO)
                K3 = V(rC, neg(k3), rA, ZERO, u3, k3)
                tot += avg2(lambda x, y: K1 * L2(x) * L3(y) + L1(x) * K2 * L3(y) + L1(x) * L2(y) * K3)
                tot += avg4(lambda x, y, z, t: L1(x) * L2(y) * L3(z) * (-2 * dot(t, k1) + 2 * dot(t, k3)))
    return tot
def ghost_avg(u, k):
    u1, u2, u3 = u; k1, k2, k3 = k
    a2 = avg2(lambda x, y: -dot(x, u1) * dot(k1, u2) * dot(y, u3) + dot(x, u1) * dot(y, u2) * dot(k3, u3))
    a4 = avg4(lambda x, y, z, t: dot(x, u1) * dot(y, u2) * dot(z, u3) * (2 * dot(t, k1) - 2 * dot(t, k3)))
    return a2 + a4
def quartic_cubic_X(u, k, i):
    j, kk = (i + 1) % 3, (i + 2) % 3
    def half(uj, uk):
        Kp = V(uj, ZERO, uk, neg(k[i]), u[i], k[i])
        Lp = lambda l: V(uj, l, uk, neg(l), u[i], ZERO)
        return Kp + avg2(lambda x, y: Lp(x) * (-2 * dot(y, k[i])))
    return half(u[j], u[kk]) - half(u[kk], u[j])

ok = True
for (u, k12) in [(((1, 2, 0, 1), (0, 1, 1, 0), (2, 0, 1, 1)), ((1, 0, 2, 0), (0, 3, 1, 1))),
                 (((1, 0, 0, 0), (0, 1, 0, 0), (0, 1, 2, 0)), ((2, 1, 0, 0), (1, 0, 1, 3)))]:
    k = (k12[0], k12[1], neg(add(k12[0], k12[1])))
    tree = V(u[0], k[0], u[1], k[1], u[2], k[2])
    us, ks = (u[0], u[2], u[1]), (k[0], k[2], k[1])
    tri = -F(1, 4) * (triangle_avg(u, k) - triangle_avg(us, ks)) / tree
    gh = -F(1, 2) * (ghost_avg(u, k) - ghost_avg(us, ks)) / tree
    qc = -F(3, 4) * sum(quartic_cubic_X(u, k, i) for i in range(3)) / tree
    print("tree", tree, " triangle", tri, " quartic-cubic", qc, " ghost triangle", gh, " sum", tri + qc + gh)
    ok = ok and (tri, qc, gh) == (F(13, 8), F(-9, 4), F(-1, 24))
print("stored 13/8, -9/4, -1/24 reproduced:", ok)
