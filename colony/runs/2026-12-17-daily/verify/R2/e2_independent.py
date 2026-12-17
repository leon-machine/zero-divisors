"""Referee R2, E2: independent exact recomputations (Fractions and GA.py; no floats).

(1) The chiral spin factor by a different route: the real trace of operators on the 16-dimensional algebra.
    The chirality element is Gamma5 = L_{I4} R_{I4} (I4 inside the product, the unit I4 as right multiplication
    in front).  The left-regular module is two copies of the Dirac module (8 real dimensions each, complex for
    the right unit), so the complex trace over the Dirac module has real part Tr_16 / 4.
(2) The cross-section coefficient by integrating the angular dependence exactly: for massless two-body phase
    space int dPhi_2 f = (1/(16 pi)) int_{-1}^{1} f d(cos theta).
(3) The reaction density by the Bessel route gamma = (T/(64 pi^4)) int ds s^{1/2} K_1(s^{1/2}/T) sigma_hat(s),
    sigma_hat = 2 s sigma for massless initial particles, using int_0^inf u^mu K_nu(u) du =
    2^{mu-1} Gamma((1+mu+nu)/2) Gamma((1+mu-nu)/2) (standard, from memory).
(4) The kinetic equation per flavour by enumeration: dL_a/dt is NOT -Gamma_a L_a in general; it is
    -(3 T^3/(8 pi^3)) sum_b |kappa_ab|^2 (L_a + L_b).  Only the total is sum_a Gamma_a L_a.
(5) T_W enclosure with my own bounds 314159/100000 < pi < 314160/100000 and squares only.
"""
import sys
from fractions import Fraction as F
from math import factorial
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import GA
from GA import mul, add, scal

S = GA.sig(1, 3)
E = [GA.gen(i) for i in range(4)]
I4 = mul(mul(E[0], E[1], S), mul(E[2], E[3], S), S)
BL = GA.all_blades(4)


def vec(c):
    return add(*[scal(F(x), E[i]) for i, x in enumerate(c)])


def op_matrix(f):
    cols = []
    for b in BL:
        y = f({b: F(1)})
        cols.append([y.get(bb, F(0)) for bb in BL])
    return [[cols[j][i] for j in range(16)] for i in range(16)]


def trace(M):
    return sum(M[i][i] for i in range(16))


ok = True
# (1) spin factor
p1, p2 = vec((5, 3, 4, 0)), vec((7, 2, -3, 6))       # null: 25 = 9 + 16, 49 = 4 + 9 + 36
assert mul(p1, p1, S) == {} or GA.is_zero(mul(p1, p1, S))
assert GA.is_zero(mul(p2, p2, S))
dot12 = mul(p1, p2, S).get((), F(0))


def Pminus(x):   # (1 - Gamma5)/2 applied to x, Gamma5 x = I4 x I4
    return add(scal(F(1, 2), x), scal(F(-1, 2), mul(mul(I4, x, S), I4, S)))


M = op_matrix(lambda x: Pminus(mul(p1, mul(p2, x, S), S)))
spin = F(trace(M), 4)
ok1 = spin == 2 * dot12
print("(1) Re Tr_Dirac(P_- p1 p2) =", spin, " 2 p1.p2 =", 2 * dot12, ok1)
ok &= ok1

# (2) cross-sections per |kappa|^2 in units 1/pi: sigma = 1/(2s) int dPhi |M|^2
#     class A: |M|^2 summed = 12 s (no angle), with 1/2 for the identical final pair
#     class B: |M|^2 summed = 12 * 2 p1.p3 = 12 * (s/2)(1 - c)
def integ_poly(coeffs):   # int_{-1}^{1} sum coeffs[k] c^k dc
    return sum(F(coeffs[k]) * (F(1) - F((-1) ** (k + 1))) / (k + 1) for k in range(len(coeffs)))


s = F(1)
sigA = F(1, 2) / (2 * s) * F(1, 16) * integ_poly([12 * s])           # times 1/pi
sigB = F(1) / (2 * s) * F(1, 16) * integ_poly([6 * s, -6 * s])
ok2 = sigA == F(3, 8) and sigB == F(3, 8) and sigA * 4 == F(3, 2)
print("(2) sigma_A, sigma_B per |kappa|^2 (x 1/pi):", sigA, sigB, "; per |m|^2/v^4:", sigA * 4, ok2)
ok &= ok2


# (3) Bessel route: gamma = T/(64 pi^4) * int ds sqrt(s) K1(sqrt(s)/T) * 2 s sigma, sigma constant
#     s = T^2 u^2: int = 2 T^5 int u^4 K1(u) du = 2 T^5 * 2^3 Gamma(3) Gamma(2)
def mellin_K(mu, nu):  # integer half-arguments here
    a, b = (1 + mu + nu), (1 + mu - nu)
    assert a % 2 == 0 and b % 2 == 0
    return F(2) ** (mu - 1) * factorial(a // 2 - 1) * factorial(b // 2 - 1)


I = 2 * mellin_K(4, 1)                       # times T^5
gamma_per_sigma = F(1, 64) * 2 * I           # gamma = gamma_per_sigma * sigma * T^6 / pi^4
gB = gamma_per_sigma * sigB                  # times |kappa|^2 T^6 / pi^5
gA = F(1, 2) * gamma_per_sigma * sigA * 2    # sigma_A carried the final 1/2; initial identical pair 1/2 of ordered
# careful: per ordered (a, b) the density of class A is 1/4 of the ordered-label sum of |M|^2-integrals, i.e.
# (1/2 initial)(1/2 final) x 12 s -> the same as (1/2) x sigmaA-with-final-1/2 x ... computed directly:
gA_direct = F(1, 4) * 12 * F(1, 8) * F(1, 2)  # (1/4)(12)(phase 1/(8 pi))(thermal 1/(2 pi^4)) in T^6/pi^5
ok3 = gamma_per_sigma == 1 and gB == F(3, 8) and gA_direct == F(3, 16) and gA_direct * 2 == gB
print("(3) Bessel route: gamma = sigma T^6/pi^4 for constant sigma (coefficient", gamma_per_sigma,
      "); gamma_B =", gB, ", gamma_A =", gA_direct, ok3)
ok &= ok3

# (4) per-flavour kinetic equation by enumeration on an example (units T^6/pi^5 and mu/T)
Y = [[F(1), F(2)], [F(-1), F(1, 2)], [F(3), F(0)]]
MR = [F(5), F(7)]
kap = [[sum(Y[a][i] * Y[b][i] / MR[i] for i in range(2)) for b in range(3)] for a in range(3)]
EPS = [[0, 1], [-1, 0]]


def iso(a, b, c, d):
    return EPS[a][b] * EPS[c][d] + EPS[a][d] * EPS[c][b]


lep = [(f, c) for f in range(3) for c in range(2)]
MU = [F(2), F(-3), F(5)]
dL = [F(0)] * 3
for i, (fa, ca) in enumerate(lep):              # l l <-> Hbar Hbar and conjugates: each lowers L_fa, L_fb by 1
    for (fb, cb) in lep[i:]:
        sin = F(1, 2) if (fa, ca) == (fb, cb) else F(1)
        for b in range(2):
            for d in range(b, 2):
                sout = F(1, 2) if b == d else F(1)
                r = sin * sout * (kap[fa][fb] * iso(ca, b, cb, d)) ** 2 * F(1, 16)
                net = -2 * (MU[fa] + MU[fb]) * r      # (e^x - e^-x) -> 2x, one unit per lepton
                dL[fa] += net
                dL[fb] += net
for (fa, ca) in lep:                             # l_a H -> lbar_b Hbar and conjugate
    for b in range(2):
        for (fb, cb) in lep:
            for d in range(2):
                r = (kap[fa][fb] * iso(ca, b, cb, d)) ** 2 * F(1, 32)
                net = -2 * MU[fa] * r
                dL[fa] += net
                dL[fb] += net
# L_a = 4 mu_a T^2/pi^2 -> mu_a/T = pi^2 L_a/(4 T^3); rate matrix in T^3/pi^3
Lv = [4 * m for m in MU]                         # L_a in units T^3/pi^2 (mu in units T)
pred = [-F(3, 8) * sum(kap[a][b] ** 2 * (Lv[a] + Lv[b]) for b in range(3)) for a in range(3)]
# dL in units T^6/pi^5 * (mu/T); convert: dL_a/dt [T^6/pi^5] vs pred [T^3/pi^3 * T^3/pi^2] -> same units
gam = [F(3, 4) * sum(kap[a][b] ** 2 for b in range(3)) for a in range(3)]
naive = [-gam[a] * Lv[a] for a in range(3)]
ok4 = dL == pred and sum(dL) == sum(naive) and dL != naive
print("(4) per flavour dL_a/dt =", dL, "\n    -(3/8) sum_b k_ab^2 (L_a+L_b):", pred,
      "\n    naive -Gamma_a L_a:", naive, "\n    totals agree:", sum(dL) == sum(naive), " per-flavour differ:",
      dL != naive, ok4)
ok &= ok4

# (5) T_W enclosure
pl, ph = F(314159, 100000), F(314160, 100000)
v = F(24622, 100)
mp = F(1220890) * 10 ** 13
g = F(427, 4)
ev = F(1, 10 ** 9)


def tw2(pi, mb):
    return 4 * pi ** 9 * g * v ** 8 / (405 * mp ** 2 * mb ** 4)


lo, hi = tw2(pl, F(60, 1000) * ev), tw2(ph, F(50, 1000) * ev)
ok5 = (F(148) * 10 ** 11) ** 2 < lo and hi < (F(214) * 10 ** 11) ** 2 and lo > (20000 * F(73) * 10 ** 7) ** 2
# tighter readout: find 3-digit bounds
def bracket(x):
    k = 100
    while (F(k + 1) * 10 ** 11) ** 2 < x:
        k += 1
    return k
print("(5) T_W in (", bracket(lo), "..", bracket(lo) + 1, ") x 10^11 to (", bracket(hi), "..", bracket(hi) + 1,
      ") x 10^11 GeV; > 20000 x cap:", lo > (20000 * F(73) * 10 ** 7) ** 2,
      "; > 20200 x cap:", lo > (20200 * F(73) * 10 ** 7) ** 2, ok5)
# the published coefficient omega = 9 sqrt5 M_P 1e-8 /(4 pi^(9/2) g_l sqrt(g*) v0^4), v0 = 174 GeV, g* = 106.75:
# omega^2 = 81*5*M_P^2*1e-16/(16 pi^9 4 g* v0^8); enclose against the quoted 0.186
v0 = F(174)
om2_lo = 405 * mp ** 2 * F(1, 10 ** 16) / (16 * ph ** 9 * 4 * g * v0 ** 8)
om2_hi = 405 * mp ** 2 * F(1, 10 ** 16) / (16 * pl ** 9 * 4 * g * v0 ** 8)
print("    published omega^2 in (", om2_lo > F(185, 1000) ** 2, om2_hi < F(190, 1000) ** 2,
      ") i.e. 0.185 < omega < 0.190 at v0 = 174 GeV, g* = 106.75 (quoted 0.186)")
ok &= ok5
print("ALL:", ok)
