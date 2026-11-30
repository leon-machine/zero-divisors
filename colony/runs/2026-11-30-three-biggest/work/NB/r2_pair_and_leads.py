"""R2/R1 scratch: (a) the stored clock's advance toward a wall on the radiation and dust fields (exact, by
differentiating the antiderivative as a rational function); (b) the anomaly-corrected de Sitter roots with Lambda
restored; (c) the zero-point L^4 coefficient of the stored content."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "lib")
import GA
RF = GA.RF
c = RF.const
# (a) radiation a = t^(1/2): with t = s^2, the stored density k(E - 24 u^-2) = k (4/3)[L(r-3p) - r(r+3p)] is
# -(8/3) r^2 for radiation, r = 3 H^2 = 3/(4 t^2); times a^3 dt = s^3 * 2 s ds
s = RF.var()
r = c(F(3, 4)) / (s ** 4) if hasattr(s, "__pow__") else c(F(3, 4)) / (s * s * s * s)
integrand_rad = c(F(-8, 3)) * r * r * (s * s * s) * c(2) * s
anti_rad = c(1) / (s * s * s)                       # t^(-3/2)
print("radiation: d/ds s^-3 == integrand:", all((anti_rad.deriv().eval(F(x)) == integrand_rad.eval(F(x))) for x in (F(1, 2), F(3), F(7, 5))))
# dust a = t^(2/3): r = 4/(3 t^2), density (4/3) r (L - r), a^3 = t^2
t = RF.var()
Lam = F(5, 7)
rd = c(F(4, 3)) / (t * t)
integrand_dust = c(F(4, 3)) * rd * (c(Lam) - rd) * (t * t)
anti_dust = c(F(16, 9)) * (c(Lam) * t + c(F(4, 3)) / t)
print("dust: antiderivative ok:", all((anti_dust.deriv().eval(F(x)) == integrand_dust.eval(F(x))) for x in (F(1, 2), F(3), F(7, 5))))
print("dust advance from t1 to 1 at t1 = 1/10^k:", [str(anti_dust.eval(F(1)) - anti_dust.eval(F(1, 10 ** k))) for k in (1, 3)])
# (b) anomaly with Lambda: 3 Mb^2 H^2 (1 - 2 alpha H^2/Mb^2) = Lambda Mb^2, alpha = 127/(720 pi^2):
# real roots iff Lambda <= 3 Mb^2/(8 alpha), i.e. G Lambda <= 3/(64 pi alpha) = 135 pi/508, N^2 = 3/(G Lambda) >= 508/(45 pi)
for pi in (F(223, 71), F(22, 7)):
    alpha = F(127, 720) / (pi * pi)
    print("N^2 lower bound 64 pi alpha =", float(64 * pi * alpha), " = 508/(45 pi):", 64 * pi * alpha == F(508, 45) / pi)
# (c) zero-point L^4 coefficient (1/2)(2 N_V + N_S - 2 N_W) for 12 vectors, 8 real scalars, 48 Weyl
print("L^4 coefficient:", F(1, 2) * (2 * 12 + 8 - 2 * 48))
