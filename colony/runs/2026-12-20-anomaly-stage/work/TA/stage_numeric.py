"""Scratch (floating point; nothing here is evidence). Units M = 1 unless said.
1. The stage of 2 H H'' + 6 H^2 H' - H'^2 + H^2 = 0 in the variable w, w^2 = H:
   w'' + 3 w^2 w' + w/4 = 0.  J(h) = lim [ln a(t)/a(0) - (2/3) ln t] for a start on the slow curve at H = h.
2. Two-fluid decay: rho_phi' + 3 H rho_phi = -G rho_phi, rho_r' + 4 H rho_r = G rho_phi.
3. The matching equation for N0 = 3 H_k^2/M^2 at the pivot.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

def run_stage(h, tmax=4000.0):
    u0 = 1.0/(216*h*h)
    Hd = -1.0/6 + u0
    w0 = np.sqrt(h); wd0 = Hd/(2*w0)
    def f(t, y):
        w, wd, lna = y
        return [wd, -3*w*w*wd - w/4, w*w]
    sol = solve_ivp(f, [0, tmax], [w0, wd0, 0.0], rtol=1e-11, atol=1e-13, dense_output=True, max_step=0.05)
    return sol

def J_of(h):
    tmax = 6*h + 6000.0
    sol = run_stage(h, tmax)
    ts = np.linspace(tmax-2000, tmax, 400001)
    y = sol.sol(ts)
    vals = y[2] - (2.0/3)*np.log(ts)
    # average over oscillations (period 2 pi in t for H), remove 1/t drift by Richardson on two windows
    n = len(ts)//2
    m1, m2 = vals[:n].mean(), vals[n:].mean()
    t1, t2 = ts[:n].mean(), ts[n:].mean()
    # model vals = J + c/t
    c = (m1 - m2)/(1/t1 - 1/t2)
    return m2 - c/t2, sol

print("h, J(h), J - 3h^2 - ln(h)/6, efolds to eps_H=1, H at eps_H=1")
for h in (3.0, 4.0, 4.2, 4.3, 4.5, 5.0, 6.0):
    J, sol = J_of(h)
    # end of stage: first time -Hdot = H^2
    ts = np.linspace(0, 6*h+20, 200001)
    y = sol.sol(ts)
    H = y[0]**2; Hd = 2*y[0]*y[1]
    idx = np.argmax(-Hd >= H*H)
    print(h, J, J - 3*h*h - np.log(h)/6, y[2][idx], H[idx], "t_end", ts[idx], "6(h-Hend)", 6*(h-H[idx]))

# check H(t) late: A^2 = 4/(3 t): mean of H t -> 2/3
J, sol = J_of(4.3)
ts = np.linspace(3000, 6000, 600001)
y = sol.sol(ts)
print("mean H t late:", (y[0]**2*ts).mean(), " max H t:", (y[0]**2*ts).max())

# 2. two-fluid. units Gamma = 1, Mbar = 1. early: a = K t^(2/3), rho_phi = 4/(3 t^2)
def twofluid():
    t0 = 1e-8
    K = 1.0
    a0 = K*t0**(2.0/3)
    rphi0 = 4.0/(3*t0*t0)
    rr0 = (3.0/5)*t0*rphi0          # early solution rho_r = (3/5) G t rho_phi
    def f(lnt, y):
        t = np.exp(lnt)
        lna, lrphi, x = y           # x = rho_r a^4
        a = np.exp(lna); rphi = np.exp(lrphi)
        rr = x/a**4
        H = np.sqrt((rphi + rr)/3.0)
        return [t*H, t*(-3*H - 1.0), t*(rphi*a**4)]
    sol = solve_ivp(f, [np.log(t0), np.log(200.0)], [np.log(a0), np.log(rphi0), rr0*a0**4],
                    rtol=1e-12, atol=1e-30, dense_output=True)
    return sol
sol = twofluid()
lnts = np.linspace(np.log(1e-3), np.log(200.0), 400001)
y = sol.sol(lnts)
a = np.exp(y[0]); rphi = np.exp(y[1]); rr = y[2]/a**4
cR = y[2][-1]
print("c_R = rho_r a^4 / (Mbar^2 K^4 Gamma^(-2/3)) late:", cR, " instantaneous at H = Gamma:", 3*(2.0/3)**(8.0/3))
i = np.argmax(rr >= rphi)
H = np.sqrt((rphi+rr)/3)
print("equality of densities at Gamma t =", np.exp(lnts[i]), " rho_r/(Gamma^2 Mbar^2) =", rr[i], " H/Gamma =", H[i])
print("GP-type coefficient (30*rho_r/pi^2)^(1/4)/(192 pi)^(1/2):", (30*rr[i]/np.pi**2)**0.25/np.sqrt(192*np.pi),
      " registered convention:", (90/np.pi**2)**0.25/np.sqrt(192*np.pi))

# 3. matching
Mbar = 2.435e18          # GeV (stored quantity, to be read exactly in the check)
As = 2.100e-9
T0 = 2.7255*8.617333e-14 # GeV
Mpc_inv = 1.97327e-14/3.085678e22*1e-0   # GeV: hbar c = 1.97327e-14 GeV cm?? fix below
hbarc = 1.973269804e-16  # GeV m
Mpc = 3.0856775814e22    # m
kphys = 0.05*hbarc/Mpc   # GeV
gs0 = 43.0/11

hs = np.linspace(3.0, 6.0, 31)
Js = np.array([J_of(h)[0] for h in hs])
kap = Js - 3*hs*hs - np.log(hs)/6
def kappa(h):
    return np.interp(h, hs, kap)

def solve_N0(nsc=8, g=116.0, As=As, cR=cR, verbose=False):
    def F(N0):
        h = np.sqrt(N0/3.0)
        M = np.sqrt(24*np.pi**2*As)/N0*Mbar
        Hk = h*M
        Gam = nsc*M**3/(192*np.pi*Mbar**2)
        J = N0 + np.log(h)/6 + kappa(h)
        rhs = np.log(Hk/kphys) + 0.25*np.log((np.pi**2/30)*g**(-1.0/3)*gs0**(4.0/3)*T0**4*Gam**(2.0/3)
                                                 /(cR*Mbar**2*M**(8.0/3)))
        return J - rhs
    N0 = brentq(F, 30, 80)
    h = np.sqrt(N0/3.0); M = np.sqrt(24*np.pi**2*As)/N0*Mbar
    Gam = nsc*M**3/(192*np.pi*Mbar**2)
    Tr = (90/(np.pi**2*g))**0.25*np.sqrt(Gam*Mbar)
    b = (Mbar/M)**2
    return N0, M, Gam, Tr, b
for nsc, g in ((8, 116.0), (4, 116.0), (8, 106.75), (4, 106.75)):
    N0, M, Gam, Tr, b = solve_N0(nsc, g)
    print(f"n_scal={nsc} g={g}: N0={N0:.3f} M={M:.4e} GeV M/Mbar={M/Mbar:.4e} |b|={b:.4e} Gamma={Gam:.4e} GeV "
          f"T_r={Tr:.4e} GeV  T_r*(2/3)^.5={Tr*np.sqrt(2/3):.3e} T_GP={0.045*g**-0.25*np.sqrt(nsc*M**3/Mbar):.3e} "
          f"n_s={1-2/N0:.5f} r={12/N0**2:.5f} run={-2/N0**2:.6f} x_alpha={2*(127/(720*np.pi**2))*N0/(3*b):.3e}")
for cRv in (cR, 3*(2.0/3)**(8.0/3)):
    print("cR", cRv, solve_N0(8, 116.0, cR=cRv)[0])
for A in (2.07e-9, 2.13e-9):
    print("As", A, solve_N0(8, 116.0, As=A)[:5])
