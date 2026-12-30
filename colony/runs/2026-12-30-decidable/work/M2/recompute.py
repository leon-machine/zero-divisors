#!/usr/bin/env python3
"""Maintainer M2, run 2026-12-30-decidable: recomputation, in exact arithmetic on the stored content, of what
changes when the stored reading of the rung doublets' four curvature couplings is the conformal point
(xi_N, xi_m, xi_8, xi_9) = (1/6, 0, 0, 0) in place of the tree reading (0, 0, 0, 0).
Scratch, not evidence of any entity. Floats appear only in the last section (sizes), labelled."""
import importlib.util, os, sys
from fractions import Fraction as F

LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))


def load(eid, name):
    p = os.path.join(LAB, "store", "claims", eid, "check.py")
    spec = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


FOUR = load("synthesis.curvature-couplings-of-the-linear-rung-field-and-the-normal-pair-mixed-with-the-first-order-field", "four")
RUN = load("synthesis.one-loop-running-of-the-four-curvature-couplings-of-the-linear-rung-field-about-the-conformal-point", "run")

CONF = (F(1, 6), F(0), F(0), F(0))
TREE = (F(0), F(0), F(0), F(0))
print("== 1. the curvature form on the eight real components (stored forms of the four-couplings check)")
forms = [FOUR.form_matrix(FOUR.Nf), FOUR.form_matrix(FOUR.mf), FOUR.form_matrix(lambda c: FOUR.Qf(c).re),
         FOUR.form_matrix(lambda c: FOUR.Qf(c).im)]
# form_matrix is the Hessian of the quadratic form: B(phi) = (1/2) phi.H.phi, so F = phi.xihat.phi with
# xihat = sum xi_j H_j
traces = [sum(H[i][i] for i in range(8)) for H in forms]
print("   traces of the Hessians of N, m, Re Q, Im Q:", traces)


def xihat(xs):
    return [[sum(x * H[a][b] for x, H in zip(xs, forms)) for b in range(8)] for a in range(8)]


def weight_trace(xs):
    xh = xihat(xs)
    return sum(1 - 6 * xh[a][a] for a in range(8))


xc = xihat(CONF)
print("   xihat at the conformal point is (1/6) x identity:", xc == [[F(1, 6) if a == b else F(0) for b in range(8)] for a in range(8)])
print("   tr(1 - 6 xihat): tree", weight_trace(TREE), " conformal", weight_trace(CONF),
      " generic (2/7,-1/3,3/5,1/4)", weight_trace((F(2, 7), F(-1, 3), F(3, 5), F(1, 4))), "= 8(1 - 6*2/7) =", 8 * (1 - 6 * F(2, 7)))
# the same with the running check's own forms (built from the GA product), F = 2 sum xi_j phi.Bhat_j.phi
rforms, gens = RUN.setting()
xr = RUN.xi_matrix(list(CONF))
print("   running check's xi_matrix at the conformal point is (1/6) x identity:",
      xr == [[F(1, 6) if a == b else F(0) for b in range(8)] for a in range(8)])
print("   running check's forms: traces of 2 Bhat_j:", [2 * sum(B[i][i] for i in range(8)) for B in rforms])

print("== 2. the helicity weights from the stored L^2 term -(mu/2 + s^2) L^2 int x f per state")
# scalar on the unit Einstein static field: squared frequency k^2 - 1 + 6 xi, s = 0; weight in units of one
# minimally coupled real scalar (mu = -1: +1/2)
def l2(mu, s2):
    return -(mu / 2 + s2)
unit = l2(F(-1), F(0))
w_scalar = lambda xi: l2(6 * xi - 1, F(0)) / unit
w_weyl = -2 * l2(F(0), F(1, 4)) / unit      # two states, fermionic sign
w_vec = 2 * l2(F(0), F(1)) / unit           # two helicity states; the quartet drops (stored, gauge parameter one)
print("   scalar weight at xi = 0, 1/6, 2/7:", w_scalar(F(0)), w_scalar(F(1, 6)), w_scalar(F(2, 7)), " (1 - 6 xi)")
print("   Weyl field:", w_weyl, "  gauge vector:", w_vec)

print("== 3. the induced quadratic coefficient B on the stored content")
NV, NW = 12, 48
def B(xs, ng=3, alpha=None):
    wv = w_vec if alpha is None else alpha - 5
    return 16 * ng + NV * wv + weight_trace(xs)
print("   energy cut-off, gauge parameter one:  B(tree) =", B(TREE), "   B(conformal) =", B(CONF))
print("   heat-kernel cut-off, alpha = 1:       B(tree) =", B(TREE, alpha=F(1)), "   B(conformal) =", B(CONF, alpha=F(1)))
print("   heat-kernel cut-off, Landau alpha = 0: B(conformal) =", B(CONF, alpha=F(0)))
print("   B as a function of n_g at the conformal point: ", [(g, B(CONF, ng=g)) for g in range(1, 6)], " = 16 (n_g - 3)")
print("   B as a function of n_g at the tree point:      ", [(g, B(TREE, ng=g)) for g in range(1, 6)], " = 16 n_g - 40")
print("   B depends on (xi_m, xi_8, xi_9)?", {B((F(1, 6), a, b, c)) for a in (F(0), F(1, 3)) for b in (F(0), F(-2, 5)) for c in (F(0), F(7))})
print("   matching Lambda^2 = 12 pi M_P^2 / B: tree 12/8 =", F(12, 8), "pi M_P^2; conformal: B = 0, no matching cut-off")

print("== 4. the counter-model of the four-couplings result at the conformal point")
for g, gp, lam in FOUR.DSAMPLES:
    c0 = FOUR.family_point(lam)
    Fc = FOUR.coupling(*CONF)
    gr = FOUR.grad(Fc, c0)
    V = FOUR.V_D(g, gp, FOUR.level_of_the_vacuum(g, gp, lam))
    H = FOUR.hessian(V, c0)
    cs = [x / 2 for x in gr]
    # is the mixing vector in the range of the mass matrix? (H symmetric: range = orthogonal complement of the kernel)
    rk = GA.mat_rank(H)
    in_range = GA.mat_rank(H + [cs]) == rk
    f0 = 1 - Fc(c0)
    sig0 = cs[FOUR.A1R] ** 2 + cs[FOUR.A1I] ** 2
    Hc = [sum(H[a][b] * cs[b] for b in range(8)) for a in range(8)]
    print(f"   g={g} g'={gp} lam={lam}: mixing vector c = {cs}; on the normal pair {(cs[FOUR.A1R], cs[FOUR.A1I])};"
          f" f0 = {f0} (= 1 - lam^2/6: {f0 == 1 - lam * lam / 6}); sigma0^2 = {sig0}; beta0 = {sig0 / (f0 + 6 * sig0)};"
          f" c in range of the mass matrix: {in_range}; H c = M_Z^2 c: {Hc == [(g*g+gp*gp)*lam*lam/4 * x for x in cs]}")
# for comparison, a tree-reading neighbour with xi_8, xi_9 switched on
lam = F(1, 2)
for xs in ((F(0), F(0), F(1, 5), F(-2, 7)), (F(1, 6), F(0), F(1, 5), F(-2, 7))):
    f0, cs, mus = FOUR.rung_constants(lam, xs, F(3), F(0), F(0))
    s0 = cs[0] ** 2 + cs[1] ** 2
    print(f"   comparison, lam = 1/2, xi = {xs}: f0 = {f0}, sigma0^2 = {s0}, beta0 = {s0 / (f0 + 6 * s0)}")

print("== 5. the one-loop flow at the conformal point and at the tree point (closed form L of the running result)")
k, g, gp, y, yt = RUN.K_GEN, RUN.G_GEN, RUN.GP_GEN, RUN.Y_GEN, RUN.YT_GEN
L = RUN.L_closed(k, g, gp, y, yt)
Lf = RUN.L_field(k, g, gp, y, yt)
print("   L (closed form) equals L read off the field at generic couplings:", L == Lf)
X_conf = [F(0)] * 4
X_tree = [F(-1, 6), F(0), F(0), F(0)]
mulv = lambda M, v: [sum(M[i][j] * v[j] for j in range(4)) for i in range(4)]
print("   16 pi^2 dX/dt at the conformal point:", mulv(L, X_conf))
print("   16 pi^2 dX/dt at the tree point (generic couplings):", mulv(L, X_tree))
z = y.conj() * yt
print("   at the tree point on the branch k4..k7 = 0: d(xi_8), d(xi_9) =", (-F(1, 6) * 24 * z.re, -F(1, 6) * 24 * z.im), " = -4 z, z =", (z.re, z.im))
# the static+kinetic identity at the conformal point: the term linear in R vanishes for every phi
for phi in RUN.POINTS[:3]:
    for Rs in RUN.RS_SAMPLES:
        d, trX2 = RUN.combination_defect(phi, k, [g, g, g, gp], y, yt, list(CONF), Rs, 2)
        Bst, V2, grad_, xh = RUN.static_log(phi, k, [g, g, g, gp], y, yt, list(CONF), Rs)
        Xh = [[xh[a][b] - (F(1, 6) if a == b else 0) for b in range(8)] for a in range(8)]
        g0 = RUN.gamma(3, [g, g, g, gp], RUN.y2_matrix(y, yt))
        bF = 2 * RUN.trp(V2, Xh) + 2 * RUN.quad(RUN.mm(g0, Xh), phi)
        assert d == Rs * Rs / 2 * trX2 and trX2 == 0 and bF == 0, (d, trX2, bF)
print("   identity of clause (iv) at the conformal point: (1/2)B + phi.gamma_1.grad U - beta_V = 0 exactly, beta_F = 0, at 3 points x 2 curvatures")

print("== 6. other stored numbers that carry the doublets' coupling (exact)")
# heating coefficient, Standard Model bath (4, 45, 12) and a copy: c/pi^3 = 1519247/82944000 + (tauD tauB - 16)/777600
c0_ = F(1519247, 82944000)
def cpi3(tD, tB):
    return c0_ + F(tD * tB - 16, 777600)
print("   heating c/pi^3: tree", cpi3(4, 4), " conformal", cpi3(0, 0), " relative drop", 1 - cpi3(0, 0) / cpi3(4, 4),
      "=", float(1 - cpi3(0, 0) / cpi3(4, 4)))
# Euler weight of the content (units 1/(360 (4 pi)^2)): 1, 11/2, 62
w_euler_noscal = 48 * F(11, 2) + 12 * 62
print("   Euler weight: without the doublets", w_euler_noscal, " with eight conformal components", w_euler_noscal + 8,
      " alpha pi^2 =", (w_euler_noscal + 8) / 5760, "against", w_euler_noscal / 5760, " ratio", (w_euler_noscal + 8) / w_euler_noscal)
# long-range coefficient of the bound-on-derivatives result: 296/45 + (2/9)(1 - 6 xi)^2 (units G/(pi r^2))
print("   long-range coefficient (units 1/pi): tree", F(296, 45) + F(2, 9), " conformal", F(296, 45))
# Kasner index 3 - sqrt(6 xi) at the isotropic point
print("   Kasner index n - 1 = 3 - sqrt(6 xi): tree 3, conformal 3 - 1 = 2; window needs 6 xi in [9.1355, 9.2885]: X_N in",
      (float(F(1522584375, 10**9) - F(1, 6)), float(F(1548079215, 10**9) - F(1, 6))))
# decay rate of the curvature oscillation into a real scalar: (1 - 6 xi)^2 M^3/(192 pi Mbar^2)
print("   (DR1) rate factor (1 - 6 xi)^2: tree 1, conformal", (1 - 6 * F(1, 6)) ** 2)

print("== 7. sizes (floating point, stored central values; not evidence)")
import math
mt, mW, mZ, v, MP = 172.69, 80.377, 91.1876, 246.22, 1.220890e19
coef = 6 * mt ** 2 - 4 * (2 * mW ** 2 + mZ ** 2)
for Lam in (10 * mt, 1e16, MP):
    S = 6 * mt**2 * math.log(Lam**2 / mt**2) - 4 * (2 * mW**2 * math.log(Lam**2 / mW**2) + mZ**2 * math.log(Lam**2 / mZ**2))
    print(f"   Lambda = {Lam:.3g} GeV: remainder sum w m^2 ln = {S:.4g} GeV^2 (> 0), loop term -S/(12 pi) = {-S/(12*math.pi):.4g} GeV^2"
          f" = {-S/(12*math.pi)/MP**2:.3g} M_P^2")
tree = -4 * math.pi / 3 * v ** 2
print(f"   coefficient of the logarithm 6 m_t^2 - 4(2 m_W^2 + m_Z^2) = {coef:.5g} GeV^2; doublets' tree term -(4 pi/3) v^2 = {tree:.4g} GeV^2 = {tree/MP**2:.3g} M_P^2")
Mbar = MP / math.sqrt(8 * math.pi)
print(f"   f0 - 1 = -xi_N v^2 / Mbar_P^2 = {-(1/6) * v**2 / Mbar**2:.3g}")
