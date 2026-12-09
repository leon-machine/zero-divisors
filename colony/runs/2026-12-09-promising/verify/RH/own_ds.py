"""Referee RH: independent check that the chart's Killing field is the static-patch time of de Sitter.
With u = H^2 rho^2/4, sigma = 1 + u, r(rho) = (1 - u)/(H(1 + u)): (i) Killing norm^2 (H rho/sigma)^2 = 1 - H^2 r^2;
(ii) proper radial length d rho/sigma equals dr/sqrt(1 - H^2 r^2) (checked squared, exact difference quotient
replaced by the exact derivative dr/drho = -H rho/(1+u)^2); (iii) r = 0 exactly at H rho = 2.
So t is the static time normalised at the geodesic r = 0 and kappa = H (static metric (1 - H^2 r^2)dt^2 - ...)."""
from fractions import Fraction as F
ok = True
for H in (F(1), F(2, 3), F(5)):
    for k in (F(1, 7), F(1, 2), F(1), F(2), F(3), F(10)):
        rho = k / H; u = H * H * rho * rho / 4; sg = 1 + u
        r = (1 - u) / (H * (1 + u))
        ok = ok and (H * rho / sg) ** 2 == 1 - H * H * r * r
        drdrho = -H * rho / (1 + u) ** 2
        ok = ok and drdrho ** 2 / (1 - H * H * r * r) == 1 / sg ** 2
        ok = ok and ((r == 0) == (H * rho == 2))
print("static-patch identification exact:", ok)
