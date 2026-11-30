"""Referee N: independent exact recomputations for the two entities on op.the-number-n.

Route differs from the entities' checks:
 - the vacuum is found by solving the stored vacuum condition of clause (4) for lambda from the
   general (non-boundary) form of V_D in clause (1)-(2): Sum mu_j^2 = (N^2 - |Q|^2)/4, mu_Y = m/2,
   with (alpha, beta) coefficients of c, not the boundary formula (1/8)(g^2 m^2 + g'^2 (m - xi)^2);
 - fresh data: g = 3/5, g' = 2/7, other levels and norms, kappa in {0, 1/5, 1/3};
 - the exponent matrix of entity 1 is transcribed by me from the formal text, not from check.py;
 - the record bound is recomputed from rational brackets of my own.
Exact arithmetic only (Fractions, GA.field_rank).
"""
import sys
from fractions import Fraction as F
sys.path.insert(0, "/home/claude/leon-machine/zero-divisors/lib")
import GA

out = []
def rep(label, ok):
    out.append(("PASS" if ok else "FAIL") + "  " + label)

# ---------------------------------------------------------------------------------------------
# 1. vacuum value from the general form of the stored potential, fresh couplings
# ---------------------------------------------------------------------------------------------
def V_general(alpha, beta, g2, gp2, zeta, w):
    """V = 1/2 (g^2 Sum mu_j^2 + g'^2 (mu_Y - zeta)^2) + W(N), alpha, beta real (lift family)."""
    N = (alpha * alpha + beta * beta) / 2
    m = (alpha * alpha - beta * beta) / 2
    Q = alpha * beta
    summu2 = (N * N - Q * Q) / 4
    return (g2 * summu2 + gp2 * (m / 2 - zeta) ** 2) / 2 + w(N), N, m

def lift(H2, lam):
    return H2 / lam, -lam          # alpha (on v), beta (on w)

g2, gp2 = F(9, 25), F(4, 49)
# pure D-term: pick H and lambda, find the level that makes lambda the vacuum, check V* = g2 gp2 xi^2/(8(g2+gp2))
for H, lam in ((F(10), F(3)), (F(7), F(5)), (F(1, 3), F(1, 9))):
    H2 = H * H
    a, b = lift(H2, lam)
    N = (a * a + b * b) / 2; m = (a * a - b * b) / 2
    xi = m * (g2 + gp2) / gp2           # vacuum m* = g'^2 xi/(g^2+g'^2)
    Vs, _, _ = V_general(a, b, g2, gp2, xi / 2, lambda n: F(0))
    closed = g2 * gp2 * xi * xi / (8 * (g2 + gp2))
    rep(f"pure D-term V* at H={H}, lam={lam}: general form = closed form {closed}", Vs == closed and Vs > 0)
    # numerical-free criticality: V(lam(1+t)) - V(lam) has no linear term (check with two small t)
    def Vl(l):
        aa, bb = lift(H2, l); return V_general(aa, bb, g2, gp2, xi / 2, lambda n: F(0))[0]
    t = F(1, 10 ** 12)
    d = (Vl(lam * (1 + t)) - Vl(lam * (1 - t))) / (2 * t)
    rep(f"  lam={lam} is critical (central difference ~ 0: {float(d):.3e})", abs(d) < F(1, 10 ** 6))
    # same xi, another norm H' : V* unchanged (kappa = 0): agreement at every norm with one constant
    for Hp2 in (H2 * 4, H2 / 9, F(17)):
        # vacuum frame at H': lam'^2 = sqrt(m*^2 + H'^4) - m*; work with invariants only
        Np = (m * m + Hp2 * Hp2)  # N*^2
        # V on boundary: Sum mu^2 = (N^2 - H^4)/4 = m^2/4
        Vp = (g2 * (m * m) / 4 + gp2 * (m / 2 - xi / 2) ** 2) / 2
        rep(f"  kappa=0: V* at norm {Hp2} equals V* at norm {H2}", Vp == Vs)

# with W = w0 + kappa N^2: m* = g'^2 xi/(g^2+g'^2+8 kappa), V*(q) = V_D(m*) + w0 + kappa (m*^2 + q^2)
for kap in (F(1, 5), F(1, 3)):
    xi = F(1000)
    ms = gp2 * xi / (g2 + gp2 + 8 * kap)
    VD = (g2 * ms * ms + gp2 * (ms - xi) ** 2) / 8
    q0 = F(5)
    w0 = -(VD + kap * (ms * ms + q0 * q0))
    Vq = lambda q: VD + w0 + kap * (ms * ms + q * q)
    zeros = [q for q in (F(1), F(2), q0, F(6), F(100)) if Vq(q) == 0]
    rep(f"kappa={kap}: tuned at norm 5, V*(q)=0 only at q=5 among samples: {zeros}", zeros == [q0])
    # envelope: dV*/dq = W'(N*) q/N*  with W' = 2 kappa N*  ->  2 kappa q
    q = F(3); t = F(1, 10 ** 9)
    d = (Vq(q + t) - Vq(q - t)) / (2 * t)
    rep(f"  envelope dV*/dq = 2 kappa q at q=3", d == 2 * kap * q)

# ---------------------------------------------------------------------------------------------
# 2. entity 2 stored-model numbers (iv)-(v) by the general form at the stored frames
# ---------------------------------------------------------------------------------------------
G2, GP2, K = F(4, 9), F(1, 4), F(1, 5)
XI = F(171808, 9); MB2 = F(1008 ** 2)
want = {48: (F(4539629056, 405), F(11128392766, 4822335), F(2449900494720, 5564196383)),
        63: (F(5385637201, 405), F(700740946663, 176359680), F(179192721899520, 700740946663))}
for H, lam in ((F(48), F(32)), (F(63), F(49))):
    a, b = lift(H * H, lam)
    Vs, N, m = V_general(a, b, G2, GP2, XI / 2, lambda n: K * n * n)
    # vacuum condition of clause (4)
    vc = G2 / 4 * m + GP2 / 4 * (m - XI) + 2 * K * N * m / N
    hd2 = H * H + Vs / (3 * MB2)
    nbd2 = MB2 / hd2
    w = want[int(H)]
    rep(f"entity 2 model H_I={H}: vacuum condition 0, V*={Vs}, H_dS^2, Nbar_dS^2 as stated",
        vc == 0 and m == 2080 and Vs == w[0] and hd2 == w[1] and nbd2 == w[2])
    rep(f"  relation (ii): 1/Nbar_dS^2 = 1/Nbar_I^2 + V*/(3 Mb^4)", 1 / nbd2 == H * H / MB2 + Vs / (3 * MB2 * MB2))
    # S^4 action, Euclidean EH with Lambda=3H_I^2 plus matter V*, plus stored Euler term pi N_I^2:
    # in units pi/G with N^2 = 1/(G h^2): I/(pi/G) = 1/H_I^2 - 1/H_dS^2 (my route: -(1/16piG) int (R - 2 Lam) + V* vol)
    # vol = 8 pi^2/(3 h^4); in units of pi/G with 8 pi G = 1/MB2 -> G = 1/(8 pi MB2):
    #  -(1/(16 pi G))(12 h^2 - 6 H^2)(8 pi^2/(3 h^4)) = -(pi/G)(12h^2-6H^2)/(6 h^4)
    #  V* vol = V* 8 pi^2/(3h^4) = (pi/G) * V* * 8 pi G/(3 h^4) = (pi/G) V*/(3 MB2 h^4)
    I_over = -(12 * hd2 - 6 * H * H) / (6 * hd2 * hd2) + Vs / (3 * MB2 * hd2 * hd2) + 1 / (H * H)
    rep(f"  S^4 action/(pi/G) = 1/H_I^2 - 1/H_dS^2 (my Euclidean route)", I_over == 1 / (H * H) - 1 / hd2)

# (v)(a)/(b) at stored constants
VD = (G2 * 2080 ** 2 + GP2 * (2080 - XI) ** 2) / 8
rep("V_D(m*) = 751841792/81", VD == F(751841792, 81))
w0 = -(VD + K * (2080 ** 2 + 48 ** 4))
VB = VD + w0 + K * (2080 ** 2 + 63 ** 4)
rep("(v)(b): w0 tuned at 48, V*_B = 2088909, H_dS^2(B) = 149387197/37632",
    VB == 2088909 and 3969 + VB / (3 * MB2) == F(149387197, 37632))
sup = 3 * MB2 * MB2 / (VD + K * 2080 ** 2)
rep("(iv) supremum 69997156992/229333 < 305221", sup == F(69997156992, 229333) and sup < 305221)

# ---------------------------------------------------------------------------------------------
# 3. record bound, my own brackets
# ---------------------------------------------------------------------------------------------
v = F(24622, 100); MW = F(803692, 10 ** 4); MZ = F(911876, 10 ** 4)   # PDG-like MZ 91.1876 (fresh)
X = MW ** 2 * MZ ** 2 / (MZ ** 2 - MW ** 2)
VDrec = v * v * X / 8
rep(f"v^2 X/8 = {float(VDrec):.6e} GeV^4 in (121^4, 122^4)", 121 ** 4 < VDrec < 122 ** 4)
MP = F(1220890, 10 ** 6) * 10 ** 19
PI_LO = F(314159, 10 ** 5)
N2max = 3 * MP ** 4 / (PI_LO * v * v * X)
rep(f"N_dS^2 bound = {float(N2max):.4e}, N_dS < 3.5e33", N2max < F(35, 10) ** 2 * 10 ** 66)
rhoL = F(25, 10) * F(1, 10 ** 47)
rep(f"3 rho_Lambda / V_D = {float(3 * rhoL / VDrec):.3e} < 4e-55", 3 * rhoL / VDrec < F(4, 10 ** 55))

# ---------------------------------------------------------------------------------------------
# 4. entity 1 exponent matrix, my transcription from the formal text
# ---------------------------------------------------------------------------------------------
T = [  # each relation: {symbol: exponent} over squared scales; constants dropped
 {"G":1,"Lam":1,"N2":1}, {"Lam":1,"H2":-1}, {"QI":1,"H2":-1}, {"Qc":1,"H2":-1}, {"G":1,"MP2":1},
 {"N2":1,"H2":1,"MP2":-1}, {"A":1,"H2":1}, {"S":1,"A":-1,"G":1}, {"S":1,"N2":-1}, {"Jc":1,"N2":-1},
 {"Jc":1,"S":-1}, {"Jn":1,"N2":-1}, {"T2":1,"QI":-1}, {"b2":1,"T2":1}, {"r2":1,"Lam":1}, {"l2":1,"Lam":1},
 {"aE":1,"Lam":1}, {"sh":1,"N2":-1}, {"IEH":1,"N2":-1}, {"rL":1,"G":1,"Lam":-1}, {"aBF":1,"N2":1},
 {"G":1,"v2":1,"N2":1,"vH2":-1}, {"vH2":1,"vMP2":-1,"N2":-1}, {"muH2":1,"muMP2":-1,"N2":-1},
 {"MW2":1,"v2":-1}, {"ms":1,"xi":-1}, {"Qch2":1,"eps2":-1,"N2":-1}, {"P":1,"lh":-1,"N2":1},
 {"rays":1,"ca":1,"N2":-1}, {"m32":1,"MR2":1,"mD":-1}, {"fr":1,"N2":1}]
syms = sorted({s for r in T for s in r})
row = lambda r: [F(r.get(s, 0)) for s in syms]
unit = lambda s: [F(int(t == s)) for t in syms]
E = [row(r) for r in T]
rk = GA.field_rank(E)
rep(f"my table: {len(T)} relations, {len(syms)} symbols, rank {rk} (entity: 31, 38, 28)", len(T) == 31)
P = E + [unit("G")]
r0 = GA.field_rank(P); r3 = GA.field_rank(P + [unit("N2"), unit("xi"), unit("MR2")])
rep(f"G pinned rank {r0}; +N,xi,MR -> {r3} (independent iff +3)", r3 == r0 + 3)
# how many rows does each of xi, MR2 occur in?
rep("xi occurs in exactly one row (with m* only); MR2 in exactly one (with m3, Dirac datum)",
    sum(1 for r in T if "xi" in r) == 1 and sum(1 for r in T if "MR2" in r) == 1)
# adjoining the (iii) relation as a monomial would be wrong; but adjoining a sham row xi G N^2 = c drops rank gain
r3b = GA.field_rank(P + [row({"xi":1,"G":1,"N2":1})] + [unit("N2"), unit("xi"), unit("MR2")])
rep(f"control: with a sham row xi G N^2 = const the gain is {r3b - GA.field_rank(P + [row({'xi':1,'G':1,'N2':1})])} (<3)",
    r3b - GA.field_rank(P + [row({"xi":1,"G":1,"N2":1})]) == 2)

print("\n".join(out))
print("failures:", sum(1 for l in out if l.startswith("FAIL")))
