# Entity 3 clause (iii): energy of the Bogoliubov quanta over a THERMAL reference (the stored deposit has
# thermal occupations, N < aT/k), against the stated bound 2.4e-98 which holds for a pure reference (N = 0).
from fractions import Fraction as F
beta2max = F(20449, 576)                 # (t - 1/t)^2/4 at t = 12
assert beta2max < 36
y = 8 * F(2, 10**26)                     # k_2/(a_d T_d) < 1.6e-25 (k_2 = 8 k_*)
PI_LO = 3
# pure reference: rho_add <= n k2^4/(8 pi^2 a^4); ratio to pi^2 T^4/30 = n y^4 * 30/(8 pi^4)
pure = 36 * y**4 * F(30, 8 * PI_LO**4)
print('pure-reference share <', float(pure), ' stated bound 36 y^4 =', float(36 * y**4))
# thermal reference: added occupation (2N+1) beta^2 with N < aT/k:
# rho_add <= 36/(2 pi^2 a^4) * (2 aT k2^3/3 + k2^4/4); ratio to pi^2 T^4/30:
therm = F(540, PI_LO**4) * (F(2, 3) * y**3 + y**4 / 4)
print('thermal-reference share <', float(therm), ' below 2e-74:', therm < F(2, 10**74))
# lower estimate of the thermal share with N ~ aT/k near the ends of the laws, to show 2.4e-98 is exceeded:
# at least the part of the shell 3k_* <= k <= 4k_* where t^2 = 9 (k/k_*)^2 >= 81, beta^2 >= (9 - 1/9)^2/4
b2 = (F(9) - F(1, 9))**2 / 4
yk = F(19, 10**27)                       # k_*/(aT) > 1.9e-27 per the check's bracket
# N >= aT/k - 1/2 ; take N >= aT/(2k) for k << aT ; rho >= (1/2pi^2) int_{3k*}^{4k*} k^3 * 2N b2 dk >= (1/2pi^2) b2 aT int k^2 dk
lower = F(30, 2) / F(22, 7)**4 * b2 * (F(64 - 27, 3)) * yk**3       # (30/pi^2)(1/(2 pi^2)) b2 (37/3) y*^3
print('thermal-reference share >', float(lower), ' exceeds 2.4e-98:', lower > F(24, 10**99))
