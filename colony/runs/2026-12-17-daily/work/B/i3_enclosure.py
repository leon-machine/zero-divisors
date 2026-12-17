"""I3, attacker B: the published low-temperature washout by exchange of a heavy singlet, converted to the stored
conventions, with an exact rational enclosure.

Published (Buchmuller, Di Bari, Plumacher, hep-ph/0401240, eqs. (3), (5), (21), (130), (131), read in session):
  Delta W(z) = (omega / z^2) (M_1 / 10^10 GeV) (mbar / eV)^2,   W = Gamma_W / (H z),  z = M_1 / T,
  omega = 9 sqrt5 M_Pl 10^-8 GeV^3 / (4 pi^(9/2) g_l sqrt(g_*) v^4) ~ 0.186,   v = 174 GeV, g_l = 2,
  H = sqrt(8 pi^3 g_* / 90) T^2 / M_Pl,   m_* = 16 pi^(5/2) sqrt(g_*) v^2 / (3 sqrt5 M_Pl) ~ 1.08e-3 eV.
So Gamma_W / H = z Delta W = T / T_W with
  T_W = 4 pi^(9/2) g_l sqrt(g_*) v_174^4 / (9 sqrt5 M_Pl mbar^2)
      = pi^(9/2) g_l sqrt(g_*) v^4 / (9 sqrt5 M_Pl mbar^2)           with the stored v = sqrt2 v_174
      = pi^2 m_* v^2 / (12 mbar^2)   (g_l = 2)                        through the equilibrium mass.
Everything below is Fractions: irrational factors are enclosed between rationals.
"""
from fractions import Fraction as F
from math import isqrt   # integer square root only (exact)


def sqrt_bounds(x, digits=12):
    """rational lower and upper bounds of sqrt(x), x a positive Fraction"""
    s = 10 ** digits
    n = x.numerator * s * s // x.denominator
    r = isqrt(n)
    return F(r, s), F(r + 1, s)


PI_LO, PI_HI = F(314159265358, 10 ** 11), F(314159265359, 10 ** 11)
SQPI = (sqrt_bounds(PI_LO)[0], sqrt_bounds(PI_HI)[1])
PI92 = (PI_LO ** 4 * SQPI[0], PI_HI ** 4 * SQPI[1])
SQ5 = sqrt_bounds(F(5))
GSTAR = F(427, 4)                                   # quantity.sm-relativistic-degrees-of-freedom@1
SQG = sqrt_bounds(GSTAR)
V = F(24622, 100)                                   # GeV, quantity.fermi-scale@1 (v = 246.22 GeV)
MP = (F(1220876, 10 ** 6) * 10 ** 19, F(1220904, 10 ** 6) * 10 ** 19)   # GeV, quantity.planck-mass@1, +-0.000014e19
EV = F(1, 10 ** 9)                                  # GeV
M3 = (F(494, 10 ** 4) * EV, F(506, 10 ** 4) * EV)   # quantity.heaviest-neutrino-mass@1: 0.050 +- 0.0006 eV
GL = 2


def tw(mbar2_lo, mbar2_hi):
    lo = PI92[0] * GL * SQG[0] * V ** 4 / (9 * SQ5[1] * MP[1] * mbar2_hi)
    hi = PI92[1] * GL * SQG[1] * V ** 4 / (9 * SQ5[0] * MP[0] * mbar2_lo)
    return lo, hi


def sci(x):
    e = 0
    y = x
    while y >= 10:
        y /= 10; e += 1
    while y < 1:
        y *= 10; e -= 1
    return "%d.%03de%d" % (y.numerator // y.denominator, (y.numerator * 1000 // y.denominator) % 1000, e)


CAP = F(73, 10) * 10 ** 8                           # GeV, synthesis.untuned-fit-caps-lightest-heavy-neutrino@2
print("omega with v_174 = v/sqrt2, M_Pl, g_* as stored: between",
      sci(9 * SQ5[0] * MP[0] * F(1, 10 ** 8) * 4 / (4 * PI92[1] * GL * SQG[1] * V ** 4)), "and",
      sci(9 * SQ5[1] * MP[1] * F(1, 10 ** 8) * 4 / (4 * PI92[0] * GL * SQG[0] * V ** 4)), "(published: 0.186)")
mstar = (16 * PI_LO ** 2 * SQPI[0] * SQG[0] * V ** 2 / 2 / (3 * SQ5[1] * MP[1]) / EV,
         16 * PI_HI ** 2 * SQPI[1] * SQG[1] * V ** 2 / 2 / (3 * SQ5[0] * MP[0]) / EV)
print("m_* from stored v, M_P, g_*: between", sci(mstar[0]), "and", sci(mstar[1]), "eV (published 1.08e-3; stored bracket (1.06, 1.15) meV)")

cases = {
    "rank-one branch, mbar^2 = m_3^2 (lightest two massless at leading order)": (M3[0] ** 2, M3[1] ** 2),
    "stored floor: m_3^2 <= mbar^2 <= (sum)^2, sum <= 0.060 eV": (M3[0] ** 2, (F(60, 1000) * EV) ** 2),
    "no store: mbar^2 <= 3 (0.12 eV)^2 (published cosmological bound per mass)": (M3[0] ** 2, 3 * (F(12, 100) * EV) ** 2),
}
for name, (a, b) in cases.items():
    lo, hi = tw(a, b)
    print(name)
    print("   T_W between", sci(lo), "and", sci(hi), "GeV;  T_W(lower)/cap =", sci(lo / CAP),
          "; lost fraction at T_R = cap at most T_R/T_W <=", sci(CAP / lo))
    for alpha in (F(89, 10) * 10 ** 11, F(154, 10) * 10 ** 11, F(292, 10) * 10 ** 11):
        print("      tuned row alpha <", sci(alpha), "GeV:  T_R/T_W at T_R = alpha up to", sci(alpha / lo))

# through the stored equilibrium-mass bracket and K: T_W = pi^2 m_* v^2 / (12 mbar^2)
for ms in (F(106, 100), F(115, 100)):
    msg = ms * F(1, 1000) * EV
    lo = PI_LO ** 2 * msg * V ** 2 / (12 * M3[1] ** 2)
    hi = PI_HI ** 2 * msg * V ** 2 / (12 * M3[0] ** 2)
    print("through m_* =", ms, "meV (stored bracket end), mbar = m_3: T_W between", sci(lo), "and", sci(hi), "GeV")
