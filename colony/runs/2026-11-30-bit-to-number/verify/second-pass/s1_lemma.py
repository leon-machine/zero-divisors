"""Second pass, entity 1: the corrected lemma (ii). Exact: B_2 values and c = -12 B_2 = 1 - 12(delta-1/2)^2.
Numerical (exploration only, mpmath 40 digits): both ends, including twist 0 and the prefactor term."""
from fractions import Fraction as F
import mpmath as mp
B2 = lambda a: a * a - a + F(1, 6)
for d in (F(1, 2), F(1, 3), F(1, 4), F(1, 6), F(0)):
    assert -12 * B2(d) == 1 - 12 * (d - F(1, 2)) ** 2
    print(d, -12 * B2(d))
mp.mp.dps = 40
def lnPhi(r, D):
    d = mp.mpf(D.numerator) / D.denominator; b = B2(D)
    q = mp.e ** (-2 * mp.pi / r); s = (mp.mpf(b.numerator) / b.denominator) / 2 * mp.log(q)
    k = 0
    while True:
        t = mp.log(1 + q ** (k + d)) + mp.log(1 + q ** (k + 1 - d))
        s += t; k += 1
        if abs(t) < mp.mpf(10) ** -35 and k > 5: break
        if k > 200000: break
    return s
for d in (F(0), F(1, 6), F(1, 3)):
    dd = mp.mpf(d.numerator) / d.denominator
    for r in (mp.mpf('0.05'), mp.mpf('0.02')):
        print('delta', d, 'r', r, ' r lnPhi =', mp.nstr(r * lnPhi(r, d), 12), ' -pi B2 =', mp.nstr(-mp.pi * float(B2(d)), 12))
    for r in (mp.mpf(20), mp.mpf(40)):
        print('delta', d, 'r', r, ' lnPhi/r - pi/12 =', mp.nstr(lnPhi(r, d) / r - mp.pi / 12, 6))
# twist 0: Phi_0(r) = f_1(r)^2 with x = e^{-pi r}
r = mp.mpf('0.8'); x = mp.e ** (-mp.pi * r)
f1 = x ** (-mp.mpf(1) / 24) * mp.nprod(lambda n: 1 - x ** (2 * n - 1), [1, mp.inf])
print('Phi_0 - f_1^2 at 0.8:', mp.nstr(mp.e ** lnPhi(r, F(0)) - f1 ** 2, 5))
