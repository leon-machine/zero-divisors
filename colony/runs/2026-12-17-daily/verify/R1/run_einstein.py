import sys, time
sys.path.insert(0, '.')
from einstein_cross_term import *

t0 = time.time()
# Test A: one wave, stored second-order theorem clause (vii) at r = 0: coefficient of eps^2 B^2 is (3/2) P_l
l0 = vec([1, 0, 0, -1]); e1, e2 = E[1], E[2]
R = Ring(0, 2)
H = map_fields(lambda a: scal(F(-1, 2), nplus(e1, e2)(a)), (1, 0, 1))
G = einstein(H, vec([0, 0, 0, 0]), l0, R)
coef = [G[b].get((2, 0, 2), {}) for b in range(D)]
want = [scal(F(3, 2), Pmap(l0)(E[b])) for b in range(D)]
print("A  stored (vii) one wave, eps^2 e^{2 l.x} coefficient = (3/2) P_l :", all(GA.eq(coef[b], want[b]) for b in range(D)))
first = [G[b].get((1, 0, 1), {}) for b in range(D)]
print("A' first order of a free wave vanishes:", all(not x for x in first))

# Test B/C: generic configuration
k = scal(3, vec([1, 1, 0, 0])); l = scal(2, vec([1, -1, 0, 0]))
m1 = vec([0, 0, F(3, 5), F(4, 5)]); m2 = vec([0, 0, F(-4, 5), F(3, 5)])
kl = dot(k, l)
print("k.l =", kl, " Q(m1), Q(m2), m1.m2 =", dot(m1, m1), dot(m2, m2), dot(m1, m2))
R = Ring(1, 1)
for (q1, q2, lam_off) in ((F(1), F(-2), F(1, 3)), (F(2), F(3), F(-1, 2))):
    q = add(scal(q1, m1), scal(q2, m2))
    Qq = dot(q, q)
    lam0 = -Qq / (2 * kl)
    for lam in (lam0, lam_off):
        k1 = add(q, scal(lam, k))
        p = add(l, k1)
        mp = [sub(m, scal(dot(m, q) / kl, k)) for m in (m1, m2)]
        outs = [nplus(*mp), ncross(*mp)]
        ins = [nplus(m1, m2), ncross(m1, m2)]
        Mx = []
        for nb in ins:
            Hs = map_fields(lambda a: scal(F(-1, 2), Pmap(k)(a)), (1, 1, 0))
            Hw = map_fields(lambda a, nb=nb: scal(F(-1, 2), nb(a)), (1, 0, 1))
            Hsum = [fadd(Hs[a], Hw[a]) for a in range(D)]
            G = einstein(Hsum, k1, l, R)
            C = [G[b].get((2, 1, 1), {}) for b in range(D)]
            G1s = [G[b].get((1, 1, 0), {}) for b in range(D)]
            ok1 = all(GA.eq(G1s[b], scal(F(1, 2) * Qq, Pmap(k)(E[b]))) for b in range(D))
            Mx.append([pair_map_field(na, C) for na in outs])
            annih = sum(scal(dot(p, EUP[b]), C[b]) for b in range(D)) if False else None
        M = [[Mx[b][a] for b in range(2)] for a in range(2)]
        print("q=(%s,%s) lam=%s Q(p)=%s  first order of P_k leg = Q(q)/2 P_k: %s   M^E =" % (q1, q2, lam, dot(p, p), ok1), M,
              " expected", -kl ** 2)
print("time", round(time.time() - t0, 1), "s")
