"""R5 scratch: the de Sitter rate of the coupled vacuum against the frozen point's norm. Exact (Fractions).
Units: k8 := 8 pi G = 1/Mbar^2 kept rational; Nbar := Mbar/H (N^2 = 8 pi Nbar^2)."""
import sys
from fractions import Fraction as F
sys.path.insert(0, "lib")
import GA, gtg

GC, GP = F(2, 3), F(1, 2)

def vac(H2, xi, kappa, w0):
    """stored vacuum on the lift family for W = w0 + kappa N^2: m*, N*, V_D*, V*."""
    mstar = GP * GP * xi / (GC * GC + GP * GP + 8 * kappa)
    n2 = mstar * mstar + H2 * H2          # N*^2
    return mstar, n2

def vstar(H2, xi, kappa, w0):
    mstar, n2 = vac(H2, xi, kappa, w0)
    vd = (GC * GC * mstar ** 2 + GP * GP * (mstar - xi) ** 2) / 8
    return vd, vd + kappa * n2 + w0

xi = F(171808, 9); kappa = F(1, 5)
for name, H in (("A", 48), ("B", 63)):
    H2 = F(H * H)
    mstar, n2 = vac(H2, xi, kappa, 0)
    vd, vs = vstar(H2, xi, kappa, 0)
    print(name, "m*", mstar, "N*^2", n2, "V_D*", vd, float(vd), "V*", vs, float(vs))
# pure D-term closed form: V_D* = g^2 g'^2 xi^2 / (8 (g^2+g'^2)) at kappa = 0
xi0 = F(7)
m0 = GP * GP * xi0 / (GC * GC + GP * GP)
vd0 = (GC * GC * m0 ** 2 + GP * GP * (m0 - xi0) ** 2) / 8
print("pure D closed form ok:", vd0 == GC**2 * GP**2 * xi0**2 / (8 * (GC**2 + GP**2)))
# in tree masses: M_W^2 = g^2 N/2, M_Z^2 = (g^2+g'^2) N/2 with N = m* (H -> 0): V_D* = M_W^2 M_Z^2 N /(4 (M_Z^2 - M_W^2))
mw2, mz2 = GC**2 * m0 / 2, (GC**2 + GP**2) * m0 / 2
print("in tree masses ok:", vd0 == mw2 * mz2 * m0 / (4 * (mz2 - mw2)))

# de Sitter field of rate Hd solves G(a) + Lam_b a + k8 T(a) = 0 with T(a) = V a  iff 3 Hd^2 = Lam_b + k8 V
def ds_residual(Hd2, lam_b, k8, V):
    R = gtg.op_const(Hd2)
    out = []
    for a in range(4):
        res = gtg.m_add(gtg.einstein(R, GA.gen(a)), gtg.m_scal(lam_b + k8 * V, GA.gen(a)))
        out.append(res)
    return out
print("dS residual zero:", all(not any(r.values()) for r in ds_residual(F(5), F(9), F(1, 2), F(12))))
print("dS residual nonzero if V dropped:", any(any(r.values()) for r in ds_residual(F(5), F(9), F(1, 2), F(0))))
