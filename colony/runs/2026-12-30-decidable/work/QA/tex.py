"""Float model of the real texture with no 120 (exploration only; not evidence)."""
import numpy as np
J = np.ones((3,3)); E = np.zeros((3,3)); E[2,2] = 1
O1 = np.diag([1.,-1.,0.]); O2 = np.array([[0,0,1.],[0,0,-1.],[1.,-1.,0]])
Pi = np.eye(3) - J/3
# stored ranges
R21 = (7.3e-5, 7.7e-5); R31 = (2.45e-3, 2.55e-3)
S12 = (0.275, 0.345); S23 = (0.430, 0.597); S13 = (0.02023, 0.02409)
RMT = (0.0594, 0.0596); REM = (0.00483, 0.00484)

def mats(p):
    a0,a1,a2,b0,b1,b2,rho = p
    Me = J + a0*E + a1*O1 + a2*O2
    G = J + b0*E + b1*O1 + b2*O2
    N = G @ (Pi + J/(3*rho)) @ G
    return Me, G, N

def obs(p, ordering='NO'):
    Me, G, N = mats(p)
    we, Xe = np.linalg.eigh(Me); ie = np.argsort(abs(we)); we = we[ie]; Xe = Xe[:,ie]
    wn, Xn = np.linalg.eigh(N); i_n = np.argsort(abs(wn)); wn = wn[i_n]; Xn = Xn[:,i_n]
    mu = abs(wn)
    if ordering == 'NO':
        m1,m2,m3 = mu; X = Xn
        r = (m2**2-m1**2)/(m3**2-m1**2)
        light = m1; D21 = m2**2-m1**2; D31 = m3**2-m1**2
    else:
        # inverted: m3 lightest, m1<m2 the heavy pair
        m3,m1,m2 = mu; X = Xn[:,[1,2,0]]
        r = (m2**2-m1**2)/(m2**2-m3**2)   # Dm21/|Dm32|
        light = m3; D21 = m2**2-m1**2; D31 = m2**2-m3**2
    U = Xe.T @ X
    s13 = U[0,2]**2; s12 = U[0,1]**2/(1-s13); s23 = U[1,2]**2/(1-s13)
    me, mm, mt = abs(we)
    # absolute scale: s^2 in (max(lo21/D21, lo31/D31), min(hi21/D21, hi31/D31)); lightest mass in eV uses s^2 lower end
    s2lo = max(R21[0]/D21, R31[0]/D31); s2hi = min(R21[1]/D21, R31[1]/D31)
    mlight_min = light*np.sqrt(s2lo)   # smallest lightest mass (eV) compatible with the splitting ranges
    msum_lo = (mu.sum())*np.sqrt(s2lo); msum_hi = mu.sum()*np.sqrt(max(s2hi, s2lo))
    return dict(em=me/mm, mt=mm/mt, r=r, s12=s12, s23=s23, s13=s13, light=mlight_min, feas_scale=s2hi>=s2lo,
                signs=np.sign(wn), U=U, mu=mu, sum=(msum_lo, msum_hi),
                jarl=0.0)

RR = (R21[0]/R31[1], R21[1]/R31[0])
def inrange(o, tol=0.0):
    ok = (REM[0] <= o['em'] <= REM[1]) and (RMT[0] <= o['mt'] <= RMT[1]) and (RR[0] <= o['r'] <= RR[1]) \
        and (S12[0] <= o['s12'] <= S12[1]) and (S23[0] <= o['s23'] <= S23[1]) and (S13[0] <= o['s13'] <= S13[1])
    return ok

def resid(p, ordering='NO', tgt=None):
    o = obs(p, ordering)
    if tgt is None:
        tgt = dict(em=0.004835, mt=0.0595, r=0.03, s12=0.31, s23=0.51, s13=0.0222)
    return np.array([np.log(o['em']/tgt['em']), np.log(o['mt']/tgt['mt']), np.log(o['r']/tgt['r']),
                     np.log(o['s12']/tgt['s12']), np.log(o['s23']/tgt['s23']), np.log(o['s13']/tgt['s13'])])
