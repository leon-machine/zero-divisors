"""Scratch (QB): outgoing-sector edge condition. Exact arithmetic. Run: python3 outgoing.py"""
import sys
from fractions import Fraction as F
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import GA
SQ = GA.sig(1, 3)
def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out
G0, G1, G2, G3 = (GA.gen(i) for i in range(4))
J = m(G2, G1)                       # right unit I sigma_3 = gamma_2 gamma_1
I4 = m(G0, G1, G2, G3)
print("J^2 =", m(J, J), " I4^2 =", m(I4, I4), " rev J == -J:", GA.eq(GA.reverse(J), GA.neg(J)))
def z(a, b, unit=J):
    return GA.add(GA.sc(F(a)), GA.scal(F(b), unit))
def conj(x, unit=J):
    a = x.get((), F(0)); rest = GA.sub(x, GA.sc(a)); return GA.sub(GA.sc(a), rest)
def sc(x): return x.get((), F(0))
def mix(tau, rho, n1, n2, unit=J):
    # b1 = tau a1 + rho a2 ; b2 = -conj(rho) a1 + conj(tau) a2 ; omega(a_i^* a_j) = n_i delta_ij
    U = [[tau, rho], [GA.neg(conj(rho, unit)), conj(tau, unit)]]
    n = [n1, n2]
    out = [[GA.add(*[GA.scal(n[j], m(conj(U[k][j], unit), U[l][j])) for j in range(2)]) for l in range(2)] for k in range(2)]
    return U, out
# a unitary row: tau = (3/5)(3/5 + 4/5 J), rho = (4/5)(5/13 - 12/13 J)
tau = GA.scal(F(3, 5), z(F(3, 5), F(4, 5))); rho = GA.scal(F(4, 5), z(F(5, 13), F(-12, 13)))
Gam = sc(m(conj(tau), tau)); print("Gamma =", Gam, " |rho|^2 =", sc(m(conj(rho), rho)))
nF = F(1, 5)
for (n1, n2, lab) in ((nF, F(0), "outgoing thermal, no ingoing"), (nF, nF, "equilibrium"), (nF / (1 - Gam), F(0), "future-horizon thermal, no ingoing")):
    U, out = mix(tau, rho, n1, n2)
    print(lab, ": n_inf =", sc(out[0][0]), " n_h+ =", sc(out[1][1]), " cross =", out[0][1])
    assert GA.is_zero(GA.sub(out[0][0], GA.sc(Gam * n1 + (1 - Gam) * n2)))
    assert GA.is_zero(GA.sub(out[1][1], GA.sc((1 - Gam) * n1 + Gam * n2)))
# (F)+(B): n_h+ = nF, n_i = 0 -> n_h = nF/(1-Gam), n_inf = Gam nF/(1-Gam)
print("flux under (F)+(B):", Gam * nF / (1 - Gam), " vs Gamma nF =", Gam * nF, " difference =", Gam * nF / (1 - Gam) - Gam * nF, "= Gam^2 nF/(1-Gam) =", Gam**2 * nF / (1 - Gam))
# unsatisfiable where nF > 1 - Gam
for (g, nf) in ((F(3, 4), F(1, 3)), (F(9, 25), F(1, 5))):
    print("Gam", g, "nF", nf, "n_h needed", nf / (1 - g), "admissible:", nf / (1 - g) <= 1)
# two horizons
nb, nc = F(1, 4), F(2, 5)
U, out = mix(tau, rho, nb, nc)   # b1 -> cosmological future horizon, b2 -> hole future horizon
print("two horizons: n(H_c^+) =", sc(out[0][0]), "= nc - Gam(nc-nb) =", nc - Gam * (nc - nb), "; n(H_b^+) =", sc(out[1][1]), "= nb + Gam(nc-nb) =", nb + Gam * (nc - nb))
# purity lemma instance: S = [[1, eps],[eps, d]] : 1 - S has principal minor (0)(1-d) - eps^2 < 0 ; S=[[0,eps],[eps,d]]: minor -eps^2
for p in (0, 1):
    for eps in (F(1, 10), F(-1, 3)):
        d = F(1, 2)
        minS = p * d - eps * eps; min1S = (1 - p) * (1 - d) - eps * eps
        print("p", p, "eps", eps, "det S", minS, "det(1-S)", min1S, "-> not a state" if (minS < 0 or min1S < 0) else "state")
# Kruskal functions on the PG field: dU/U*(1-rho) = -(rho drho + kappa (1-rho) dv) ; f dv - 2 dr
M = F(3, 2); kap = 1 / (4 * M)
for r in (F(1), F(2), F(3), F(4), F(7)):
    rho_ = r / (2 * M); f = 1 - 2 * M / r
    for dv, dr in ((F(1), F(1, 5)), (F(2), F(-3)), (F(0), F(-1)), (F(1), f / 2)):
        w = -(rho_ * dr / (2 * M) + kap * (1 - rho_) * dv)      # = (1-rho) dU/U
        assert w == rho_ / (4 * M) * (f * dv - 2 * dr), (r, dv, dr)
        Qg = dv * (f * dv - 2 * dr)
        assert Qg == dv * w * 4 * M / rho_
print("dU = (rho e^{rho - kappa v}/4M)(f dv - 2 dr): ok;  F = 16 M^2 e^{-rho}/rho")
# Cauchy surface V(V+U) = 1/2: points, UV < 1, spacelike
for p in (F(1, 10), F(1, 2), F(1), F(3), F(1, 1000)):
    Uc = 1 / (2 * p) - p
    assert p * (p + Uc) == F(1, 2) and Uc * p == F(1, 2) - p * p < 1
    dUdV = -(1 / (2 * p * p) + 1)
    assert dUdV < 0
    # g(U) U < 1/2 : V U = 1/2 - V^2
print("Sigma: U V = 1/2 - V^2 < 1/2, dU/dV = -(1 + 1/(2V^2)) < 0")
