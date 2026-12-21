#!/usr/bin/env python3
"""Scratch (floating point; NOT evidence). Numbers for K2, K3, K5 and the dilution bound.
Inputs flagged: A_s stored; (SR) and (DR) formulas are the named hypotheses, sources in the findings file."""
from math import pi, sqrt, log
Mbar = 2.435e18   # GeV, reduced Planck mass
As = 2.100e-9
g = 116.0
print("== fitted b and M (SR: Delta^2 = N^2 M^2/(24 pi^2 Mbar^2), b = Mbar^2/M^2)")
fit = {}
for N in (50, 54, 60):
    M2 = As*24*pi**2/N**2        # (M/Mbar)^2
    b = 1/M2
    M = sqrt(M2)*Mbar
    fit[N] = (b, M)
    print(N, "b=%.3e" % b, "M=%.3e GeV" % M, "n_s=%.4f r=%.4f" % (1-2/N, 12/N**2))
b54, M54 = fit[54]
print("== K2: temperatures, convention (pi^2/30) g T^4 = 3 Mbar^2 Gamma^2")
def T_of_Gamma(G): return (90/(pi**2*g))**0.25*sqrt(G*Mbar)
for N in (50, 54, 60):
    b, M = fit[N]
    G1 = M**3/(192*pi*Mbar**2)                 # (DR1) per real scalar at xi=0
    for ns in (8, 4):
        print(N, "xi=0, %d scalars: T=%.3e" % (ns, T_of_Gamma(ns*G1)))
    for s in (0.00706, 0.0286):                 # (DR2) anomaly factor s = sum b_i^2 alpha_i^2 N_i/(4 pi^2)
        print(N, "conformal scalars, anomaly only, s=%g: T=%.3e" % (s, T_of_Gamma(s*G1)))
T0 = T_of_Gamma(8*M54**3/(192*pi*Mbar**2))
x = (7.3e8/T0)**2
print("== (1-6xi)^2 needed for T<=7.3e8 with 8 scalars (N=54), neglecting anomaly: (1-6xi)^2 <=", x, " |xi-1/6| <=", sqrt(x)/6)
print("== heavy neutrino channel (DR3) Gamma = M m^2/(48 pi Mbar^2) per fermion species")
for m in (7.3e8, 7.3e10, 1e12, M54/2*0.999):
    GN = M54*m**2/(48*pi*Mbar**2)
    for label, Gtot in (("xi=0", 8*M54**3/(192*pi*Mbar**2)), ("anomaly s=.00706", 0.00706*M54**3/(192*pi*Mbar**2))):
        Br = GN/(Gtot+GN)
        T = T_of_Gamma(Gtot+GN)
        Y = 2*Br*3*T/(4*M54)
        print(" m=%.2e %s: Br=%.3e  T=%.3e  n_N/s=%.3e" % (m, label, Br, T, Y))
print("== K3: Delta N_eff")
x = (11/4)**(4/3)
Ntot = 8/7*x+3.044
print(" N_tot=%.4f ; xi cap for 0.3: %.4f ; for 0.5: %.4f ; rate ratio cap (xi^4): %.5f , %.5f" % (Ntot, (0.3/Ntot)**0.25, (0.5/Ntot)**0.25, 0.3/Ntot, 0.5/Ntot))
print(" nine-vector tower: Delta N = 2.202*18*xi^4; cap 0.3 -> xi<%.4f ; energy share rho_r/rho_vis < %.5f (g_vis=106.75), %.5f (g=116)" % ((0.3/(2.202*18))**0.25, 0.3/(2.202*18)*18/106.75, 0.3/(2.202*18)*18/116))
print("== dilution bound for a charge deposited before the end of the stage")
b, M = fit[54]
for (lab, Gam) in (("xi=0", 8*M**3/(192*pi*Mbar**2)), ("anom", 0.00706*M**3/(192*pi*Mbar**2))):
    T = T_of_Gamma(Gam)
    s = 2*pi**2/45*g*T**3
    rho_reh = pi**2/30*g*T**4
    rho_end = 3*Mbar**2*(M/2)**2      # H_end = M/2 (order one choice)
    vol = rho_end/rho_reh             # (a_reh/a_end)^3 for a dust-like oscillating phase
    n_end_needed = 8.7e-11*s*vol
    H = M*sqrt(54/3.0)                # H at 54 e-folds before the end: H^2 = M^2 N/3
    rho = 3*Mbar**2*H**2
    gdeg = 90.0
    nmax = (rho/(0.75*(6*pi**2/gdeg)**(1/3)))**0.75
    Nmax = log(nmax/n_end_needed)/3
    print(" %s: T=%.2e vol=%.2e n_end_needed=%.2e GeV^3; cap n<=%.2e at the pivot's exit; e-folds a deposit can precede the end: %.2f" % (lab, T, vol, n_end_needed, nmax, Nmax))
print("== K5 candidates (b = Mbar^2/M^2), target b in [%.2e, %.2e]" % (fit[50][0], fit[60][0]))
for lab, Mc in (("c1 ceiling 6e14", 6e14), ("c2 3.5e11", 3.5e11), ("c3 M_I 1.95e10", 1.95e10), ("c3' v_R 4.15e10", 4.15e10), ("c4 cap 7.3e8", 7.3e8), ("c5 M_U 1e16", 1e16)):
    bb = (Mbar/Mc)**2
    print(" %s: b=%.3e ; ratio to b(54)=%.3e" % (lab, bb, bb/b54))
print(" c6 induced: 8*5/(360*16*pi^2)*ln N(140) =", 8*5/(360*16*pi**2)*140)
lnN = 61*log(10); lnvH = log(2.1e44); lnMv = log(Mbar/246.0)
for N in (50, 54, 60):
    lb = log(fit[N][0])
    print(" c8 N=%d: p_N=%.4f p_vH=%.4f p_Mbar/v=%.4f" % (N, lb/lnN, lb/lnvH, lb/lnMv))
