"""Scratch cross-checks: (KF6) Y2 form = tr M_F M_F^dag; (KF3) flat limit at gauge parameter one reproduces (L)."""
import time
from common import *
QR, QIm, gens = C.setting()
y, yt = QI(F(2, 3), F(1, 5)), QI(F(-1, 2), F(3, 4))
ys = (y, yt, y, yt)
Y2 = C.y2_matrix(ys)
ok = True
for p in C.POINTS[:4]:
    M = C.yukawa(p, ys); MM = C.cmm(M, C.dag(M))
    tr = sum((MM[i][i] for i in range(12)), QI(0))
    ok &= (tr.im == 0 and tr.re == quad(Y2, p))
print("KF6: tr M_F M_F^dag = phi.Y2.phi at four points:", ok)
S = (y.conj()*y + yt.conj()*yt).re; z = y.conj()*yt
B, _ = forms()
print("Y2 = 12 S N + 24 Re(z conj Q):", all(quad(Y2, p) == 12*S*quad(B[0], p) + 24*(z.re*quad(B[2], p) + z.im*quad(B[3], p)) for p in C.POINTS[:4]))
# KF3: (1/2)[tr V''^2 + 3 tr MV^4 - 2 tr(G V'') - 2 tr(MM^dag)^2] + phi.(Y2 + 2 sum g^2 tt).grad V  ==  beta_V of (L)
k = [F(1,3), F(-2,5), F(1,2), F(3,7), F(-1,4), F(2,3), F(1,5), F(-1,6), F(2,7), F(5,4)]
g, gp = F(3,5), F(2,7)
lam = C.tensor_of(k)
gc = [g, g, g, gp]
t0 = time.time()
ok3 = True
for p in C.POINTS[:3]:
    V2, grad = C.derivs(lam, p)
    tphi = [[sum(t[i][j]*p[j] for j in range(8)) for i in range(8)] for t in gens]
    G = [[sum(gc[A]**2 * tphi[A][i]*tphi[A][j] for A in range(4)) for j in range(8)] for i in range(8)]
    trGV = sum(G[i][j]*V2[i][j] for i in range(8) for j in range(8))
    trH2 = sum(V2[e][f]**2 for e in range(8) for f in range(8))
    MV = [[gc[A]*gc[Bq]*sum(tphi[A][i]*tphi[Bq][i] for i in range(8)) for Bq in range(4)] for A in range(4)]
    trMV4 = sum(MV[A][Bq]*MV[Bq][A] for A in range(4) for Bq in range(4))
    M = C.yukawa(p, ys); MM = C.cmm(M, C.dag(M))
    trF = sum((MM[i][j]*MM[j][i] for i in range(12) for j in range(12)), QI(0)).re
    gam1 = gamma_L(g, gp, ys, gens, coef=2)
    mine = (trH2 + 3*trMV4 - 2*trGV - 2*trF)/2 + sum(p[a]*gam1[a][b]*grad[b] for a in range(8) for b in range(8))
    stored = C.beta_V(lam, p, gens, gc, ys, Y2)
    ok3 &= (mine == stored)
    # and with coefficient 3 or 1 in gamma it fails
    gam_bad = gamma_L(g, gp, ys, gens, coef=1)
    bad = (trH2 + 3*trMV4 - 2*trGV - 2*trF)/2 + sum(p[a]*gam_bad[a][b]*grad[b] for a in range(8) for b in range(8))
    ok3 &= (bad != stored)
print("KF3: flat limit at gauge parameter one with kinetic coefficient 2 equals the stored (L):", ok3, "time", round(time.time()-t0, 1))
t0 = time.time(); r = C.running(k, g, gp, ys); print("one call of running:", round(time.time()-t0, 1), "s")
