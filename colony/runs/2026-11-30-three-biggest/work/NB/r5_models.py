"""R5 scratch 2: exact models, the bound, the instanton action, the record numbers. Fractions only."""
from fractions import Fraction as F
GC, GP = F(2, 3), F(1, 2)
MB2 = F(1008 ** 2)            # reduced Planck mass squared, 8 pi G = 1/MB2

def model(H, xi, kappa, w0):
    H2 = F(H) ** 2
    mstar = GP**2 * xi / (GC**2 + GP**2 + 8 * kappa)
    n2 = mstar**2 + H2**2
    vd = (GC**2 * mstar**2 + GP**2 * (mstar - xi)**2) / 8
    vs = vd + kappa * n2 + w0
    Hd2 = H2 + vs / (3 * MB2)
    return dict(H2=H2, mstar=mstar, n2=n2, vd=vd, vs=vs, Hd2=Hd2, NbI2=MB2 / H2, Nbd2=(MB2 / Hd2 if Hd2 > 0 else None))

xi, kappa = F(171808, 9), F(1, 5)
A = model(48, xi, kappa, 0); B = model(63, xi, kappa, 0)
for nm, M in (("A", A), ("B", B)):
    print(nm, {k: (str(v), float(v)) for k, v in M.items() if k in ("vs", "Hd2", "NbI2", "Nbd2")})
# sup of Nbar_dS over H_I > 0 at w0 = 0: H -> 0
lim = model(0, xi, kappa, 0) if False else None
vs0 = A["vd"] + kappa * A["mstar"]**2
print("sup Nbar_dS^2 =", 3 * MB2**2 / vs0, float(3 * MB2**2 / vs0))
# a model with large Nbar_I: H = 1
C = model(1, xi, kappa, 0); print("H=1:", float(C["NbI2"]), float(C["Nbd2"]))
# w0 tuned so that V* = 0 in A: then equal rates in A; in B (same action) not equal
w0A = -(A["vd"] + kappa * A["n2"])
A0 = model(48, xi, kappa, w0A); B0 = model(63, xi, kappa, w0A)
print("tuned in A: w0 =", w0A, "A rates equal:", A0["Hd2"] == A0["H2"], "B:", B0["Hd2"], B0["H2"], B0["vs"], "= kappa (63^4-48^4):", B0["vs"] == kappa * (63**4 - 48**4))
# same N_dS, different N_I: pick target Hd2 and solve w0 for each H
target = F(4096)
for H in (48, 63):
    M = model(H, xi, kappa, 0)
    w0 = 3 * MB2 * (target - M["H2"]) - M["vs"]
    M2 = model(H, xi, kappa, w0)
    print("H", H, "w0", w0, float(w0), "Hd2", M2["Hd2"], "N*^2", M2["n2"], "Nbd2", M2["Nbd2"], "NbI2", M2["NbI2"])
# instanton action over pi/G... in reduced units: I/(8 pi^2) = Nbar_I^2 - Nbar_dS^2
for nm, M in (("A", A), ("B", B)):
    print(nm, "I/(8 pi^2) =", M["NbI2"] - M["Nbd2"], float(M["NbI2"] - M["Nbd2"]))
# cross-check of the instanton algebra: (pi/G) [ (Hd2-Hb2)^2/(Hb2 Hd2^2) + (Hd2-Hb2)/Hd2^2 ] = (pi/G)(1/Hb2 - 1/Hd2)
Hb2, Hd2 = F(7), F(11)
grav = (Hd2 - Hb2)**2 / (Hb2 * Hd2**2); mat = (Hd2 - Hb2) / Hd2**2
print("instanton algebra:", grav + mat == 1 / Hb2 - 1 / Hd2)
# EH part and GB part separately: I_EH(Lam_b) on S4 radius 1/Hd: -(1/(16 pi G)) (12 Hd2 - 6 Hb2) (8 pi^2/3) Hd2^-2 = -(pi/G)(2 Hd2 - Hb2)/Hd2^2 ; GB: + (pi/G)/Hb2
print("EH+GB = grav:", -(2 * Hd2 - Hb2) / Hd2**2 + 1 / Hb2 == grav)
# record numbers (rational brackets), GeV
v_lo, v_hi = F(24622, 100) - F(1, 100), F(24622, 100) + F(1, 100)
mw, mz = F(803692, 10000), F(911880, 10000)
MP_lo, MP_hi = F(1220876, 10**6) * 10**19, F(1220904, 10**6) * 10**19
vd_lo = v_lo**2 * mw**2 * mz**2 / (8 * (mz**2 - mw**2))
print("V_D* (pure D-term, GeV^4) >=", float(vd_lo), "fourth root", float(vd_lo) ** 0.25)
pi_lo, pi_hi = F(223, 71), F(22, 7)
N2max = 3 * MP_hi**4 / (8 * pi_lo * vd_lo)
print("N_dS^2 <", float(N2max), " N_dS <", float(N2max) ** 0.5)
