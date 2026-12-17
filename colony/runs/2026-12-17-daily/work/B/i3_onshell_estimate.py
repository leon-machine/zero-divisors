"""I3, attacker B: NUMERICAL ESTIMATE (floating point; not evidence, not for a check): the exponent of the
on-shell washout by inverse decays after reheating at T_R = M / z_R,
    E(z_R) = (K/4) * integral_{z_R}^infinity z^3 K_1(z) dz        (published form W_ID = (1/4) K z^3 K_1(z)),
per unit K.  K_1 from its integral representation."""
import math

def K1(z, n=4000, tmax=12.0):
    h = tmax / n
    s = 0.0
    for i in range(n + 1):
        t = i * h
        w = 0.5 if i in (0, n) else 1.0
        s += w * math.exp(-z * math.cosh(t)) * math.cosh(t)
    return s * h

def tail(zr, zmax=80.0, n=4000):
    h = (zmax - zr) / n
    s = 0.0
    for i in range(n + 1):
        z = zr + i * h
        w = 0.5 if i in (0, n) else 1.0
        s += w * z ** 3 * K1(z, 400)
    return s * h / 4.0

print("total (z_R -> 0): exact 3 pi / 8 =", 3 * math.pi / 8)
for zr in (0.01, 1, 2, 5, 8, 10, 12, 13, 15, 20):
    e = tail(zr)
    print("z_R = %5.2f   E/K = %.3e   exponent at K = 45: %.3e   at K = 8: %.3e" % (zr, e, 45 * e, 8 * e))
