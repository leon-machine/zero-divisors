"""Scratch: the stored heat-kernel Fact applied to the gauge and scalar block at gauge parameter one (referee's
optional point 9): E, Omega with the mixing as a connection; compare with (1/2) B of clause (iii)."""
from common import *
import importlib.util
p = os.path.join(LAB, "store/claims/synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point/check.py")
spec = importlib.util.spec_from_file_location("chk", p); K = importlib.util.module_from_spec(spec); spec.loader.exec_module(K)
n = 24
def zeros(): return [[F(0)] * n for _ in range(n)]
def mmn(a, b): return [[sum(a[i][k] * b[k][j] for k in range(n) if a[i][k] != 0) for j in range(n)] for i in range(n)]
def trn(a): return sum((a[i][i] for i in range(n)), F(0))
def trpn(a, b): return sum((a[i][j] * b[j][i] for i in range(n) for j in range(n) if a[i][j] != 0), F(0))

def integrand(N, NNt, S, Rs, static):
    """(1/2) tr E^2 + (Rs/6) tr E + (1/12) tr Omega_{mu nu} Omega_{mu nu} on the unit Einstein static field
    (static=True: Ricci diag(0,2,2,2) on the vector index, Rs = 6, Riemann of the unit three-sphere) or flat."""
    om = []
    for mu in range(4):
        w = zeros()
        for A in range(4):
            for a in range(8):
                w[4 * A + mu][16 + a] = -N[A][a] / 2
                w[16 + a][4 * A + mu] = N[A][a] / 2
        om.append(w)
    W = zeros()
    for A in range(4):
        for B in range(4):
            for nu in range(4):
                W[4 * A + nu][4 * B + nu] = NNt[A][B]
    for a in range(8):
        for b in range(8):
            W[16 + a][16 + b] = S[a][b]
    ric = [0, 2, 2, 2] if static else [0, 0, 0, 0]
    E = zeros()
    ww = zeros()
    for mu in range(4):
        m2 = mmn(om[mu], om[mu])
        ww = [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(ww, m2)]
    for i in range(n):
        for j in range(n):
            E[i][j] = -W[i][j] - ww[i][j]
    for A in range(4):
        for nu in range(4):
            E[4 * A + nu][4 * A + nu] -= ric[nu]
    tot = trpn(E, E) / 2 + Rs / 6 * trn(E)
    for mu in range(4):
        for nu in range(4):
            if mu == nu: continue
            a_, b_ = mmn(om[mu], om[nu]), mmn(om[nu], om[mu])
            Om = [[x - y for x, y in zip(r1, r2)] for r1, r2 in zip(a_, b_)]
            if static and mu > 0 and nu > 0:
                # Riemann of the unit sphere on the vector index: (Omega_{mu nu})^alpha_beta = d^alpha_mu d_{beta nu} - d^alpha_nu d_{beta mu}
                for A in range(4):
                    Om[4 * A + mu][4 * A + nu] += 1
                    Om[4 * A + nu][4 * A + mu] -= 1
            tot += trpn(Om, Om) / 12
    return tot

gc = [K.G_GEN] * 3 + [K.GP_GEN]
lam = K.tensor_of(K.K_GEN)
xh = K.xi_matrix(K.XI_GEN)
Z8 = [[F(0)] * 8 for _ in range(8)]
for static, Rs in ((False, F(0)), (True, F(6))):
    S0 = [[Rs * xh[a][b] for b in range(8)] for a in range(8)]
    I0 = integrand([[F(0)] * 8 for _ in range(4)], [[F(0)] * 4 for _ in range(4)], S0, Rs, static)
    B0 = K.trp(S0, S0) - 2 * (Rs / 6) * K.tr(S0)
    for phi in K.POINTS[:2]:
        V2, _ = K.derivs(lam, phi)
        S = [[V2[a][b] + Rs * xh[a][b] for b in range(8)] for a in range(8)]
        N, NNt, G = K.gauge_data(phi, gc)
        I = integrand(N, NNt, S, Rs, static)
        c = Rs / 6
        Bb = K.trp(S, S) - 2 * c * K.tr(S) + 3 * K.trp(NNt, NNt) + 6 * c * K.tr(NNt) - 2 * K.trp(G, S)
        print("static" if static else "flat", "heat-kernel integrand - (1/2) bosonic B (field-dependent part):", I - I0 - (Bb - B0) / 2)
