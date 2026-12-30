"""Scratch for attack A1 (KB5): the conformal ratio 1/6 of the curvature term to the kinetic term in one loop's
logarithm, from the coefficients of the stored heat-kernel Fact (i): a_4 = (1/360) tr(60 R E + 180 E^2 + ...).
Exact arithmetic."""
from fractions import Fraction as F
# Weyl/Dirac loop: squared Dirac operator with a field-dependent mass M: E = -R/4 - M^2 - (gamma.dM)
# terms of a_4 * 360:  60 R E -> -60 R M^2 ;  180 E^2 -> 2 * 180 * (1/4) R M^2 + 180 (dM)^2
curv = F(-60 + 2 * 180 * F(1, 4), 360)      # coefficient of R M^2
kin = F(180, 360)                           # coefficient of (dM)^2
print("Weyl loop: R M^2 coefficient", curv, " (dM)^2 coefficient", kin, " ratio", curv / kin)
# conformal scalar Lagrangian (1/2)(d phi)^2 + (1/12) R phi^2: ratio (1/12)/(1/2)
print("conformal ratio", F(1, 12) / F(1, 2), " -> fixed:", curv / kin == F(1, 12) / F(1, 2))
# gauge loop, background 't Hooft gauge at gauge parameter one (first-derivative mixing cancelled):
# vector block E = -Ric - m^2 (weight 1/2):  (1/2)[ (1/2) 2 R m^2 - (4/6) R m^2 ] = (1/6) R m^2
vec = F(1, 2) * (F(1) - F(4, 6))
# ghosts E = -m^2 (weight -1): (-1) * (-(1/6) R m^2)
gh = F(-1) * F(-1, 6)
# mixed block E_{A phi} = 2 g T d phi (weight 1/2, appears twice in tr E^2): (1/2)(1/2) 2 * 4 = 2 per g^2 (d phi . C d phi)
kin_g = F(1, 2) * F(1, 2) * 2 * 4
print("gauge loop: direct R m^2", vec + gh, " kinetic", kin_g, " ratio", (vec + gh) / kin_g,
      " -> fixed:", (vec + gh) / kin_g == F(1, 6))
# first column of L by the Laplacian of the quartic (8 real components): Lap(A^2) = 24 A, Lap(AB) = 8(A+B),
# Lap|Q|^2 = 4(A+B), Lap(A ReQ) = 12 ReQ:  dX_N = 24(k1+k2) + 16 k3 + 8 k10, dX_m = 24(k1-k2), dX_8 = 12(k4+k6)
g2, gp2 = F(42, 100), F(128, 1000)
k1 = k2 = (g2 + gp2) / 32; k3 = (g2 - gp2) / 16; k10 = -g2 / 8
sc = 24 * (k1 + k2) + 16 * k3 + 8 * k10
print("D-term point, scalar loop on N:", sc, "= 3/2 g^2 + 1/2 g'^2:", sc == F(3, 2) * g2 + F(1, 2) * gp2,
      "; with gauge -9/2 g^2 - 3/2 g'^2:", sc - F(9, 2) * g2 - F(3, 2) * gp2 == -(3 * g2 + gp2))
