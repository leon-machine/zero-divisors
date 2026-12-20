"""Scratch (floating point). (a) N0 and T for the two readings of the doublets' coupling; (b) under (A) exactly
(no decay) the radiation share falls after the stage: the equation with C > 0, alpha = 0."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
Mbar = 2.435e18; As = 2.100e-9; T0 = 2.7255*8.617333262e-14
kphys = 0.05*1.973269804e-16/3.0856775814913673e22
gs0 = 43.0/11; kap = -1.1437; cR = 1.1063
def solve_N0(neff, g=116.0, As=As):
    def F(N0):
        h = np.sqrt(N0/3.0); M = np.sqrt(24*np.pi**2*As)/N0*Mbar
        Gam = neff*M**3/(192*np.pi*Mbar**2)
        return N0 + np.log(h)/6 + kap - np.log(h*M/kphys) - 0.25*np.log((np.pi**2/30)*g**(-1/3)*gs0**(4/3)*T0**4
                    * Gam**(2/3)/(cR*Mbar**2*M**(8/3)))
    N0 = brentq(F, 30, 80)
    M = np.sqrt(24*np.pi**2*As)/N0*Mbar; Gam = neff*M**3/(192*np.pi*Mbar**2)
    return N0, M, Gam, (90/(np.pi**2*g))**0.25*np.sqrt(Gam*Mbar), (Mbar/M)**2
for neff in (8, 4, 0.029, 0.0080, 0.0070):
    N0, M, Gam, Tr, b = solve_N0(neff)
    print(f"neff={neff}: N0={N0:.3f} M={M:.4e} |b|={b:.4e} Gamma={Gam:.3e} T_r={Tr:.3e} T/cap={Tr/7.3e8:.3f} n_s={1-2/N0:.5f} "
          f"sig={(0.9649-(1-2/N0))/0.0042:.2f} sigACT={(0.9743-(1-2/N0))/0.0034:.2f} r={12/N0**2:.5f} run={-2/N0**2:.6f}")
# coupling window for the cap with the scalar channel alone
N0, M, Gam, Tr, b = solve_N0(8)
print("cap/T_r:", 7.3e8/Tr, " |1-6xi| <", 7.3e8/Tr, " |xi-1/6| <", 7.3e8/Tr/6)
# (b) no decay, C > 0: w'' + 3 w^2 w' + w/4 = c/(12 a^4 w^3), c = M^2 C/Mbar^2 ... units M = 1, rho_r/(3 Mbar^2) = c3/a^4
def run(h, om0):
    # om0 = radiation share of 3 H^2 at start: rho_r/(3 Mbar^2 H^2) = om0 -> M^2 C/(12 Mbar^2 a^4) = om0 h^2/4 at a=1
    k = om0*h*h/4
    u0 = 1.0/(216*h*h) + om0/6
    w0 = np.sqrt(h); wd0 = (-1.0/6 + u0)/(2*w0)
    def f(t, y):
        w, wd, lna = y
        return [wd, -3*w*w*wd - w/4 + k*np.exp(-4*lna)/w**3, w*w]
    return solve_ivp(f, [0, 6*h+3000], [w0, wd0, 0.0], rtol=1e-10, atol=1e-14, dense_output=True, max_step=0.05), k
sol, k = run(2.0, 1e-3)
for t in (0, 5, 10, 12, 20, 100, 1000, 3000):
    w, wd, lna = sol.sol(t)
    H = w*w
    ts = np.linspace(max(t-6.3, 0), t+6.3, 2001); y = sol.sol(ts)
    share = (4*k*np.exp(-4*y[2])/(y[0]**4)).mean() if t > 15 else 4*k*np.exp(-4*lna)/H**2
    print(f"t={t}: H={H:.4e} ln a={lna:.3f} rho_r a^3-scaled share (local mean) = {share:.3e}  rho_r/(3Mbar^2)={4*k*np.exp(-4*lna):.3e} meanH^2~{(y[0]**4).mean():.3e}")
