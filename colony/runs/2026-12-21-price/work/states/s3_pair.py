# T2: the stored pure pair state (thermofield-double form) fails the product rule over rungs, even over Q.
from common import *
k = 2; sq, e, f = setup(k); E, Fs, P, p = copies(k, sq, e, f); one = GA.sc(1)
v = [GA.scal(F(1, 2), GA.add(e[j], f[j])) for j in range(2)]
w = [GA.scal(F(1, 2), GA.sub(e[j], f[j])) for j in range(2)]
def pair(c, s):
    r = c * c - s * s
    t = GA.scal(F(1, 4), M(GA.add(one, M(p[0], p[1], sq=sq)), GA.add(one, GA.scal(r, p[0])), sq=sq))
    return GA.add(t, GA.scal(c * s, GA.add(M(w[0], w[1], sq=sq), M(v[1], v[0], sq=sq))))
def msa(om):
    loc = [[one, E[j], P[j]] for j in range(2)]
    for idx in product(range(3), repeat=2):
        xs = [loc[j][idx[j]] for j in range(2)]
        r = F(1)
        for x in xs: r *= om(x)
        if om(M(*xs, sq=sq)) != r: return False
    return True
res = []
for (c, s) in [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(1), F(0)), (F(0), F(1))]:
    rho = pair(c, s)
    om = omega_from_rho(rho, 2, sq)
    pure = GA.eq(M(rho, rho, sq=sq), rho) and om(one) == 1
    res.append(pure and is_state(om, 2, sq) and (msa(om) == (c * s == 0)))
GA.check("pair states c|00> + s|11> (pure, even, states) obey the product rule on local observables over Q iff cs = 0", all(res))
om = omega_from_rho(pair(F(3, 5), F(4, 5)), 2, sq)
GA.check("for (3/5, 4/5): omega(P1 P2) = 1 while omega(P1) omega(P2) = (r)^2 = 49/625",
         om(M(P[0], P[1], sq=sq)) == 1 and om(P[0]) * om(P[1]) == F(49, 625))
print("FAILURES:", GA.FAILURES)
