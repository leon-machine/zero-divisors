"""RU: own derivation of the even-form mode operator on a RW field and its Pauli triple over R_{I sigma_3}."""
import sys; sys.path.insert(0, 'lib')
from fractions import Fraction as F
import GA
from GA import mul, add, neg, scal, sc, gen
S = GA.sig(1, 3); g = [gen(i) for i in range(4)]
def P(*xs):
    r = sc(1)
    for x in xs: r = mul(r, x, S)
    return r
I4 = P(*g); Is3 = P(g[2], g[1]); Iinv = neg(Is3)
EV = [{b: F(1)} for b in GA.all_blades(4) if len(b) % 2 == 0]
ok = True
for kv, M in (((F(3), F(-1), F(2)), F(4)), ((F(1, 2), F(5), F(0)), F(-3))):
    kap = add(*[scal(kv[i], g[i + 1]) for i in range(3)]); k2 = sum(c * c for c in kv)
    # own derivation: chi = phi e^{-Is3 k.x} (Euclidean k.x), grad chi Is3 = M chi g0  =>
    # phi' = g0 (M phi g0 + kap phi) Is3^{-1}
    G = lambda x: P(g[0], add(scal(M, P(x, g[0])), P(kap, x)), Iinv)
    # verify the derivation by direct differentiation of a plane wave at x=0 with phi' := G(phi):
    # grad chi = g0 phi' e + sum_i g^i phi (-Is3 k_i) e ; g^i = -g_i
    for x in EV:
        grad = add(P(g[0], G(x)), *[P(scal(-1, g[i + 1]), x, scal(-kv[i], Is3)) for i in range(3)])
        ok = ok and GA.eq(P(grad, Is3), scal(M, P(x, g[0])))
    H = lambda x: P(G(x), Is3)        # I u' = H u with I = R_{Is3}
    H3 = lambda x: P(g[0], x, g[0])   # mass part
    H1 = lambda x: P(g[0], kap, x)    # momentum part (sign opposite to the patch's B_k: convention of k)
    H2 = lambda x: P(H3(H1(x)), Iinv)
    for x in EV:
        ok = ok and GA.eq(H(x), add(scal(M, H3(x)), H1(x)))
        ok = ok and GA.eq(H3(H3(x)), x) and GA.eq(H1(H1(x)), scal(k2, x)) and GA.eq(H2(H2(x)), scal(k2, x))
        ok = ok and GA.eq(H3(H1(x)), neg(H1(H3(x)))) and GA.eq(H2(H1(x)), neg(H1(H2(x)))) and GA.eq(H2(H3(x)), neg(H3(H2(x))))
        # orientation: H1 H2 H3 = k^2 * (unit) ; i.e. sigma1 sigma2 sigma3 = I after normalising
        ok = ok and GA.eq(H1(H2(H3(x))), scal(k2, P(x, Is3)))
        # unit commutes with all, left I4 anticommutes with the mass part
        ok = ok and GA.eq(H3(P(x, Is3)), P(H3(x), Is3)) and GA.eq(H1(P(x, Is3)), P(H1(x), Is3))
        ok = ok and GA.eq(H3(P(I4, x)), neg(P(I4, H3(x)))) and GA.eq(H1(P(I4, x)), P(I4, H1(x)))
GA.check("own derivation: mode operator, Pauli triple over R_Is3 with sigma1 sigma2 sigma3 = I (orientation), left I4 fails", ok)
# adiabatic gap, exact at a rational point: delta = (0, k M'/(2E^3), 0) with E^2 = k^2 + M^2 solves hhat' = 2 h x delta
k, M, M1 = F(7), F(2), F(3)
E2 = k * k + M * M
# hhat' = M1 (-kM, 0, k^2)/E^3 ; with delta = (0, k M1/(2 E^3), 0): 2 h x delta = 2 (k,0,M) x (0,d,0) = 2(-M d, 0, k d)
d_E3 = k * M1 / 2  # d * E^3
lhs = (-k * M * M1, F(0), k * k * M1)  # hhat' * E^3
rhs = (2 * (-M * d_E3), F(0), 2 * k * d_E3)
GA.check("first adiabatic correction (times E^3) matches: %s %s" % (lhs, rhs), lhs == rhs)
print("FAILURES", GA.FAILURES)
