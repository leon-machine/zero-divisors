"""Scratch: the gauge-sector mode matrix on the Einstein static field at gauge parameter one, and the static
logarithm assembled from the spectra against the conformal-combination formula."""
from common import *

def det(M):
    M = [r[:] for r in M]; n = len(M); d = F(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None: return F(0)
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            if M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return d

QR, QIm, gens = C.setting()
B, _ = forms()
k = [F(1,3), F(-2,5), F(1,2), F(3,7), F(-1,4), F(2,3), F(1,5), F(-1,6), F(2,7), F(5,4)]
g, gp = F(3,5), F(2,7); gc = [g, g, g, gp]
lam = C.tensor_of(k)
xi = [F(2,7), F(-1,3), F(3,5), F(1,4)]             # xi_N, xi_m, xi_8, xi_9
xihat = [[2*sum(xi[j]*B[j][a][b] for j in range(4)) for b in range(8)] for a in range(8)]
phi = C.POINTS[0]
V2, grad = C.derivs(lam, phi)
R = F(6)
S = [[V2[a][b] + R*xihat[a][b] for b in range(8)] for a in range(8)]
N = [[gc[A]*sum(gens[A][a][j]*phi[j] for j in range(8)) for a in range(8)] for A in range(4)]   # 4 x 8
NNt = [[sum(N[A][a]*N[Bq][a] for a in range(8)) for Bq in range(4)] for A in range(4)]
G = [[sum(N[A][a]*N[A][b] for A in range(4)) for b in range(8)] for a in range(8)]
GS = mm(G, S)
def block(om, ka):
    p2 = om*om + ka*ka
    M = [[F(0)]*16 for _ in range(16)]
    for A in range(4):
        for Bq in range(4):
            M[A][Bq] = NNt[A][Bq] + (p2 if A == Bq else 0)
            M[4+A][4+Bq] = NNt[A][Bq] + (p2 if A == Bq else 0)
        for a in range(8):
            M[A][8+a] = M[8+a][A] = om*N[A][a]
            M[4+A][8+a] = M[8+a][4+A] = -ka*N[A][a]
    for a in range(8):
        for b in range(8):
            M[8+a][8+b] = S[a][b] + (p2 if a == b else 0)
    return M, p2
ok = True
for om, ka in [(F(1,2), F(3)), (F(2), F(1,3)), (F(5,7), F(5,7)), (F(3), F(0))]:
    M, p2 = block(om, ka)
    lhs = det(M)
    d1 = det([[NNt[A][Bq] + (p2 if A == Bq else 0) for Bq in range(4)] for A in range(4)])
    d2 = det([[p2*p2*(1 if a == b else 0) + p2*S[a][b] + GS[a][b] for b in range(8)] for a in range(8)])
    ok &= (lhs * p2**4 == d1 * d2)
print("mode determinant = det(p^2 + M_V^2) det(p^4 + p^2 S + G S) / p^8 at four (omega, kappa):", ok)
# k = 1 block (no exact part)
om = F(3, 2)
M1 = [[F(0)]*12 for _ in range(12)]
for A in range(4):
    for Bq in range(4): M1[A][Bq] = NNt[A][Bq] + (om*om if A == Bq else 0)
    for a in range(8): M1[A][4+a] = M1[4+a][A] = om*N[A][a]
for a in range(8):
    for b in range(8): M1[4+a][4+b] = S[a][b] + (om*om if a == b else 0)
d2 = det([[om**4*(1 if a == b else 0) + om*om*S[a][b] + GS[a][b] for b in range(8)] for a in range(8)])
print("lowest harmonic:", det(M1) * om**8 == d2)
# static logarithm and the conformal combination
tr = lambda A: sum(A[i][i] for i in range(len(A)))
def trprod(A, Bm): return sum(A[i][j]*Bm[j][i] for i in range(len(A)) for j in range(len(A)))
y, yt = QI(F(2,3), F(1,5)), QI(F(-1,2), F(3,4)); ys = (y, yt, y, yt)
Y2 = C.y2_matrix(ys)
def static_B(phi):
    V2, grad = C.derivs(lam, phi)
    S = [[V2[a][b] + R*xihat[a][b] for b in range(8)] for a in range(8)]
    N = [[gc[A]*sum(gens[A][a][j]*phi[j] for j in range(8)) for a in range(8)] for A in range(4)]
    NNt = [[sum(N[A][a]*N[Bq][a] for a in range(8)) for Bq in range(4)] for A in range(4)]
    G = [[sum(N[A][a]*N[A][b] for A in range(4)) for b in range(8)] for a in range(8)]
    # roots: scalar-type roots mu (omega^2 = k^2 - 1 + mu), power sums
    s1 = tr(NNt) + tr(S); s2 = trprod(NNt, NNt) + trprod(S, S) - 2*trprod(G, S)
    scal_type = s2 - 2*s1 + 16            # sum (mu - 1)^2 over 16 roots
    ghosts = -8                            # 2 x 4 roots at mu = 0, fermionic sign
    transverse = 2*(trprod(NNt, NNt) + 4*tr(NNt))
    Mf = C.yukawa(phi, ys); MM = C.cmm(Mf, C.dag(Mf))
    t1 = sum((MM[i][i] for i in range(12)), QI(0)).re
    t2 = sum((MM[i][j]*MM[j][i] for i in range(12) for j in range(12)), QI(0)).re
    ferm = -2*(t2 + t1)
    return scal_type + ghosts + transverse + ferm, V2, grad
Xhat = [[xihat[a][b] - (F(1,6) if a == b else 0) for b in range(8)] for a in range(8)]
gam1 = gamma_L(g, gp, ys, gens, coef=2); gamL = gamma_L(g, gp, ys, gens, coef=3)
vals = []
for phi in C.POINTS[:4]:
    Bst, V2, grad = static_B(phi)
    gradU = [grad[a] + R*sum(xihat[a][b]*phi[b] for b in range(8)) for a in range(8)]
    lhs = Bst/2 + sum(phi[a]*gam1[a][b]*gradU[b] for a in range(8) for b in range(8))
    bV = C.beta_V(lam, phi, gens, gc, ys, Y2)
    bF = 2*trprod(V2, Xhat) + 2*quad(mm(gamL, Xhat), phi)
    vals.append(lhs - bV - (R/2)*bF)
print("(1/2) B + phi.gamma_1.grad U - beta_V - (R/2) beta_F at four points:", [str(v) for v in vals], " 18 tr Xhat^2 =", 18*trprod(Xhat, Xhat))
