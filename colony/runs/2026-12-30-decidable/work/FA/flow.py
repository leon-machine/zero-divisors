"""Scratch (floats, not evidence): one-loop flow of the couplings and of the departure X from the weak scale to
the stored ceiling, with the stored inputs at m_t (g = 0.648, g' = 0.358, g3 = 1.164, y_t = 0.936 -> yt = 0.662)
and the stored one-loop gauge coefficients (7, -3, -7); quartics start at the D-term point."""
import json, math, sys
from fractions import Fraction as F
d = json.load(open("beta_fit.json"))
n = 7
Q = {tuple(map(int, k.split(","))): [float(F(x)) for x in v] for k, v in d["Q"].items()}
T = [[float(F(x)) for x in r] for r in d["T"]]
PI2 = 16 * math.pi ** 2

def beta_k(k, g, gp, y, yt):
    s, t = g*g, gp*gp; w = 9*s + 3*t; S = y*y + yt*yt; z = y*yt
    G = 9/32*s*s + 3/16*s*t + 3/32*t*t
    cg = [G, G, 9/16*s*s - 3/8*s*t + 3/16*t*t, 0, 0, 0, 3/4*s*t]
    cY = [-6*(y**4 + yt**4)]*2 + [-24*z*z - 12*(y*y - yt*yt)**2, -24*S*z, -24*S*z, -24*z*z, -24*z*z + 12*(y*y - yt*yt)**2]
    out = []
    for c in range(n):
        q = sum(Q[(i, j)][c]*k[i]*k[j] for i in range(n) for j in range(i, n))
        out.append(q - w*k[c] + 24*S*k[c] + z*sum(T[i][c]*k[i] for i in range(n)) + cg[c] + cY[c])
    return out

def Lmat(k, g, gp, y, yt):
    k1, k2, k3, k4, k6, k8, k10 = k
    S = y*y + yt*yt; z = y*yt
    d0 = 12*S - (9*g*g + 3*gp*gp)/2
    # basis (N, m, ReQ) (ImQ decouples on the real subspace up to its own diagonal entry)
    return [[d0 + 24*(k1+k2) + 16*k3 + 8*k10, 24*(k1-k2), 12*(k4+k6) + 24*z],
            [24*(k1-k2), d0 + 24*(k1+k2) - 16*k3 - 8*k10, 12*(k4-k6)],
            [12*(k4+k6) + 24*z, 12*(k4-k6), d0 + 8*k3 + 16*k10 + 24*k8]]

def rhs(st):
    g, gp, g3, y, yt = st[:5]; k = st[5:12]; X = st[12:15]
    dg, dgp, dg3 = -3*g**3, 7*gp**3, -7*g3**3
    fac = (10*yt*yt - 8*g3*g3 - 9/4*g*g - 17/12*gp*gp)
    dyt, dy = yt*fac, y*fac
    bk = beta_k(k, g, gp, y, yt)
    L = Lmat(k, g, gp, y, yt)
    dX = [sum(L[i][j]*X[j] for j in range(3)) for i in range(3)]
    return [v/PI2 for v in [dg, dgp, dg3, dy, dyt] + bk + dX]

def rk4(st, h):
    k1 = rhs(st); k2 = rhs([a + h/2*b for a, b in zip(st, k1)]); k3 = rhs([a + h/2*b for a, b in zip(st, k2)]); k4 = rhs([a + h*b for a, b in zip(st, k3)])
    return [a + h/6*(b + 2*c + 2*d_ + e) for a, b, c, d_, e in zip(st, k1, k2, k3, k4)]

def run(yb=2.75/246, tmax=math.log(6e14/173.0), h=0.002, X0=(-1/6, 0.0, 0.0), verbose=True, kstart=None):
    g, gp, g3, yt = 0.648, 0.358, 1.164, 0.662
    s, t = g*g, gp*gp
    k = kstart or [(s+t)/32, (s+t)/32, (s-t)/16, 0.0, 0.0, 0.0, -s/8]
    st = [g, gp, g3, yb, yt] + k + list(X0)
    tt = 0.0; theta = 0.0; delta_int = 0.0; traj = []
    nsteps = int(round(tmax/h))
    for i in range(nsteps + 1):
        g, gp, g3, y, yt_ = st[:5]; kk = st[5:12]; X = st[12:15]
        L = Lmat(kk, g, gp, y, yt_)
        a = L[0][0]; b = math.hypot(L[0][1], L[0][2])
        # largest eigenvalue of D - a on (m, ReQ)
        d11, d22, d12 = L[1][1]-a, L[2][2]-a, L[1][2]
        dl = (d11+d22)/2 + math.sqrt(((d11-d22)/2)**2 + d12**2)
        traj.append((tt, st[:], a, b, dl))
        if i < nsteps:
            st = rk4(st, h); tt += h
    return traj

if __name__ == "__main__":
    traj = run()
    h = 0.002
    # Theta(t) = int_0^t b(s) exp(int_s^t delta^+) ds / (16 pi^2), accumulated: Theta' = b + delta^+ Theta
    theta = 0.0; rmax = 0.0; xn_max = -1e9
    print(" t      mu/GeV     g     g'    yt     k1      k3      k4       k8      k10     a      |b|   dl      X_N       X_m       X_8      r=|u|/|X_N|  Theta")
    for i, (tt, st, a, b, dl) in enumerate(traj):
        X = st[12:15]
        r = math.hypot(X[1], X[2]) / abs(X[0]); rmax = max(rmax, r); xn_max = max(xn_max, X[0])
        if i % 1000 == 0 or i == len(traj) - 1:
            k = st[5:12]
            print(f"{tt:5.2f} {173*math.exp(tt):10.3g} {st[0]:.3f} {st[1]:.3f} {st[4]:.3f} {k[0]:7.4f} {k[2]:7.4f} {k[3]:8.5f} {k[5]:8.5f} {k[6]:7.4f} {a:6.2f} {b:5.3f} {dl:6.2f} {X[0]:9.5f} {X[1]:9.2e} {X[2]:9.2e} {r:9.5f} {theta:9.5f}")
        theta += h * (b + max(dl, 0.0) * theta) / PI2
    print("max X_N over the range:", xn_max, " max r:", rmax, " Theta at the ceiling:", theta)
    print("xi_N at the ceiling if zero at m_t:", 1/6 + traj[-1][1][12])
    # tree reading imposed at the ceiling, read at the weak scale: solve the linear system backwards = invert the propagator
    cols = []
    for e in ((1.0, 0, 0), (0, 1.0, 0), (0, 0, 1.0)):
        tr2 = run(X0=e); cols.append(tr2[-1][1][12:15])
    import itertools
    M = [[cols[j][i] for j in range(3)] for i in range(3)]   # X(ceil) = M X(weak)
    # solve M x = (-1/6, 0, 0)
    def det3(m): return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    D = det3(M); rhsv = [-1/6, 0, 0]; sol = []
    for c in range(3):
        mc = [[rhsv[i] if j == c else M[i][j] for j in range(3)] for i in range(3)]
        sol.append(det3(mc)/D)
    print("propagator weak->ceiling:", [[round(x, 5) for x in r] for r in M])
    print("tree reading at the ceiling read at m_t: X =", sol, " xi_N =", 1/6 + sol[0], " xi_8 =", sol[2])
    # sensitivity: both family couplings of top size (an extreme, not the stored content)
    tr3 = run(yb=0.662)
    print("extreme y = yt = 0.662: X at ceiling", tr3[-1][1][12:15], " max X_N", max(s_[1][12] for s_ in tr3))
