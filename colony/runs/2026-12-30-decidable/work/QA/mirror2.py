"""Problem 2: interpolating form, sensitivities against x, thresholds (work script; the float part is the argued estimate)."""
from fractions import Fraction as Fr
import math
from mirror import species, gram, solve, equilibrium, dens, BLf, ch
def sp_x(x):
    """unified species list: fermions, H+, H0, W; the condensate adds weight 6x on the H0 charges."""
    sp = species("sym")
    def bos(nm, w, Y, T3):
        c = dict(B=0, L=0, Y=Y, T3=T3, Q=Y+T3, BL=0, ER=0)
        for g in range(3): c["L%d"%g] = 0
        sp.append((nm, Fr(w), c))
    bos("W", 4, 0, 1)
    bos("cond", 6*Fr(x), Fr(1,2), Fr(-1,2))
    return sp
for x in (Fr(0), Fr(1,2), Fr(1), Fr(2), Fr(10), Fr(10**9)):
    sp = sp_x(x); g = ["Y", "T3"]
    mu0 = equilibrium(sp, g + ["BL"], [0, 0, 1]); c = dens(sp, "B", mu0); ne0 = dens(sp, "ER", mu0)
    chieff = 1/solve(gram(sp, g + ["BL"]), [0, 0, 1])[2]
    muB = equilibrium(sp, g + [BLf(0), BLf(1), BLf(2), "ER"], [0, 0] + [Fr(1,3)]*3 + [ne0 + 1])
    k = dens(sp, "B", muB) - c
    print("x =", x if x < 100 else "1e9", " c =", c, " formula", 4*(77+27*x)/(869+333*x) == c, " chi_eff", chieff, (869+333*x)/(121+33*x) == chieff, " slope", -k/c if x < 100 else float(-k/c), " n_e^eq", -ne0 if x < 100 else float(-ne0))
# general flavour formula in the two phases
for phase, gauge in (("sym", ["Y", "T3"]), ("br", ["Q"])):
    sp = species(phase) if phase == "br" else sp_x(0)
    cons = gauge + [BLf(0), BLf(1), BLf(2), "ER"]
    coeffs = []
    for i in range(4):
        vals = [0]*len(gauge) + [0]*4; vals[len(gauge)+i] = 1
        coeffs.append(dens(sp, "B", equilibrium(sp, cons, vals)))
    print(phase, "n_B = %s D1 + %s D2 + %s D3 + %s n(e^c_1)"%tuple(coeffs))
# thresholds (argued): inputs from memory
g2, gp2, yt2, lam = 0.425, 0.128, 0.93, 0.129
gamma = (3*g2 + gp2 + 4*yt2 + 8*lam)/16
print("gamma (mean field, inputs from memory) = %.4f; N_crit = (79/4) sqrt(gamma) = %.3f"%(gamma, 79/4*math.sqrt(gamma)))
for bl in (2.45e-10, 2.68e-10):
    pref = 6*bl*(2*math.pi**2/45)*106.75
    Nc = 79/4*math.sqrt(gamma)
    print(" (B-L)/s = %.3g: N' xi^3 = %.4g; unbroken phase needs xi > %.4g; mu_(B-L)/T there = %.2f"%(bl, pref, (pref/Nc)**(1/3), Nc*11/79))
    for vt in (1.2, 1.5):
        x = vt*vt
        N_full = math.sqrt((79/88)*(gamma/2 + lam*x/2)*(869+333*x)**2/869)
        N_quad = math.sqrt((gamma + lam*x)*6241/16)
        print("   v/T = %.1f at the broken minimum (T >> T0): N = %.2f (exact form), %.2f (small-x form) -> xi = %.4g, %.4g"%(vt, N_full, N_quad, (pref/N_full)**(1/3), (pref/N_quad)**(1/3)))
