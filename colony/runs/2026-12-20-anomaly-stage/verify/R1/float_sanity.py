# R1 scratch: floating-point sanity of the numerical constants (not evidence; exact recomputation is separate)
import numpy as np
from scipy.integrate import solve_ivp
from math import log, gamma, pi, sqrt
# w-equation at alpha=C=0, M=1: w'' + 3 w^2 w' + w/4 = 0 ; ln a' = w^2
def rhs(t,y):
    w,wd,la=y
    return [wd, -3*w*w*wd - w/4, w*w]
def run(Hk, Tend=3000.0):
    u = 1/(216*Hk*Hk); Hd = -1/6 + u
    w0 = sqrt(Hk); wd0 = Hd/(2*w0)
    ev = lambda t,y: (-(2*y[0]*y[1]) - y[0]**4)  # -Hdot - H^2 = 0  (Hdot = 2 w wd)
    ev.terminal=False; ev.direction=0
    s = solve_ivp(rhs,[0,Tend],[w0,wd0,0.0],rtol=1e-11,atol=1e-13,events=ev,dense_output=True,max_step=0.05)
    te = s.t_events[0][0]; we = s.sol(te)[0]
    # mean over late window of ln a - (2/3) ln t  (t measured from 0: origin irrelevant asymptotically)
    ts = np.linspace(Tend-400, Tend, 40001)
    Y = s.sol(ts)
    val = np.mean(Y[2] - (2/3)*np.log(ts))
    N0 = 3*Hk*Hk
    c = val - N0 - log(Hk)/6
    meanHt = np.mean(Y[0]**2*ts)
    return we**2, c, meanHt
for Hk in (3.0, 4.3, 6.0):
    print(Hk, run(Hk))
# c_R: two-fluid transfer started on a = K t^(2/3), units Gamma = 1, Mbar = 1
def tf(t,y):
    ro, rr, la = y
    H = sqrt((ro+rr)/3)
    return [-3*H*ro - ro, -4*H*rr + ro, H]
t0=1e-8; ro0 = (4/3)/t0**2; la0=(2/3)*log(t0)  # K = 1
s = solve_ivp(tf,[t0,200],[ro0,0.0,la0],method='LSODA',rtol=1e-11,atol=1e-30)
ro,rr,la = s.y[:,-1]
print('c_R', rr*np.exp(4*la), 'inst', 3*(2/3)**(8/3), 'Gamma(5/3)*4/3', 4/3*gamma(5/3))
