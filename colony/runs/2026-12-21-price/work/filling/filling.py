"""T3 'filling': exact comparison of the exterior-degree split parameter with the
Boltzmann factor of the incidence vacua. Exact arithmetic only (Fractions, GA.py)."""
import sys, os
from fractions import Fraction as F
from itertools import combinations
from math import comb
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
import GA

def basis(Q):
    return [frozenset(S) for b in range(Q + 1) for S in combinations(range(Q), b)]

def L(i, st): return GA.ext_wedge(i, st)
def D(j, Q, st): return GA.ext_contract([F(1) if k == j else F(0) for k in range(Q)], st)
def addst(x, y):
    o = dict(x)
    for k, c in y.items(): o[k] = o.get(k, F(0)) + c
    return {k: c for k, c in o.items() if c != 0}

# 1. Their identity D_j L_i + L_i D_j = delta_ij is the CAR on Lambda k^Q (Q = 1..4).
ok = True
for Q in range(1, 5):
    for S in basis(Q):
        st = {S: F(1)}
        for i in range(Q):
            for j in range(Q):
                lhs = addst(D(j, Q, L(i, st)), L(i, D(j, Q, st)))
                ok &= lhs == (st if i == j else {})
GA.check("CAR: D_j L_i + L_i D_j = delta_ij on Lambda k^Q, Q = 1..4 (common ground)", ok)

# 2. Q copies of one ascent mode, each Gibbs with Boltzmann factor z: level weights by
#    summing basis states (not by formula), and p_{b+1}/p_b = z * R_+/R exactly.
zs = [F(1, 4), F(1, 2), F(1), F(3), F(9, 7)]
ok = True
for Q in range(1, 7):
    for z in zs:
        p = [F(0)] * (Q + 1)
        for S in basis(Q):
            p[len(S)] += z ** len(S) / (1 + z) ** Q
        ok &= sum(p) == 1
        for b in range(Q):
            ok &= p[b + 1] / p[b] == z * F(comb(Q, b + 1), comb(Q, b))
            ok &= F(comb(Q, b + 1), comb(Q, b)) == F(Q - b, b + 1)
GA.check("level ratio of the Q-mode Gibbs state = z * (Q-b)/(b+1), Q = 1..6, five z", ok)

# 3. R4: at Q = 1 their dimension ratio is 1 at b = 0, for every z; the whole odds is z.
GA.check("Q = 1: R_+/R = 1, so the one-mode odds p_1/p_0 = z is pure weight, no dimension",
         F(comb(1, 1), comb(1, 0)) == 1)

def mode(Q, z):
    # a mode of the binomial level weights comb(Q,b) z^b: floor((Q+1) z/(1+z)), certified
    # below by the neighbour-ratio conditions, which are exactly the modal sandwich
    x = (Q + 1) * z / (1 + z)
    b = x.numerator // x.denominator
    return min(b, Q)

# 4. Modal sandwich R_-/R <= z <= R/R_+ at b*, and the window shrinks in log_Q.
ok = True
for Q in range(2, 60):
    for z in zs:
        b = mode(Q, z)
        if Q < 12:
            w = [comb(Q, k) * z ** k for k in range(Q + 1)]
            ok &= w[b] == max(w)
        Rp = F(Q - b, b + 1)
        Rm = F(b, Q - b + 1)
        ok &= Rm <= z and z * (Q - b) <= b + 1
GA.check("modal sandwich b/(Q-b+1) <= z <= (b+1)/(Q-b), Q = 2..59, five z", ok)

# s(Q,z) := log_Q (R_+/R at b*). For fixed z, |s| <= 1/k once Q is large: test
# (R_+/R)^k <= Q and (R/R_+)^k <= Q exactly for z = 1/4 at k = 2, 4, 8.
z = F(1, 4)
rows = []
for Q, k in [(10**2, 2), (10**4, 4), (10**8, 8)]:
    b = mode(Q, z); Rp = F(Q - b, b + 1)
    rows.append((Q, b, Rp, Rp ** k <= Q and (1 / Rp) ** k <= Q))
for r in rows: print("  Q=%d b*=%d R+/R=%s |s|<=1/k:%s" % (r[0], r[1], r[2], r[3]))
GA.check("fixed z = 1/4: |s(Q)| <= 1/k at (Q,k) = (1e2,2), (1e4,4), (1e8,8): s -> 0",
         all(r[3] for r in rows) and rows[0][2] != rows[1][2])

# 5. Q-independence: a g with R_+/R(Q,b*) = Q^g(z) would give r(4)^1 = r(2)^2, r(9) = r(3)^2.
ok = True; samples = []
for z in zs:
    r = {Q: F(Q - mode(Q, z), mode(Q, z) + 1) for Q in (2, 3, 4, 9)}
    samples.append((z, r[2] ** 2 == r[4], r[3] ** 2 == r[9]))
    ok &= not (r[2] ** 2 == r[4] and r[3] ** 2 == r[9])
print("  (z, r2^2==r4, r3^2==r9):", samples)
GA.check("no z among five has r(2)^2 = r(4) and r(3)^2 = r(9): no Q-free exponent", ok)

# The only Q-free identification is the scaled family z = Q^(-s): at z_Q = 1/Q (s = 1/... )
# check the mode level and ratio for Q = 4, 9, 16 with z = Q^(-1/2) rational.
ok = True
for Q, zq in [(4, F(1, 2)), (9, F(1, 3)), (16, F(1, 4)), (100, F(1, 10))]:
    b = mode(Q, zq)
    ok &= F(b, Q - b + 1) <= zq and zq * (Q - b) <= b + 1
GA.check("scaled family z = Q^(-1/2): modal sandwich holds; s = 1/2 needs z to depend on Q", ok)

# 6. R2 on the incidence line, Fock module of modes a (0), b (1), c (2), Hermitian
#    structure making the exterior basis orthonormal. Omega = (1 - u a* b*)|0>_+,
#    Psi = (b* - v a*)|0>_-, |0>_- = c*|0>_+. Odds of the ascent mode for A, B real weights.
def vac(): return {frozenset(): F(1)}
def ad(i, st): return L(i, st)
def a_(i, st): return D(i, 3, st)
def scale(c, st): return {k: c * x for k, x in st.items() if c * x != 0}
def ip(x, y): return sum(c * y.get(k, F(0)) for k, c in x.items())
def omega(u): return addst(vac(), scale(-u, ad(0, ad(1, vac()))))
def psi(v):
    m = ad(2, vac()); return addst(ad(1, m), scale(-v, ad(0, m)))
def occ(st):
    nst = ad(0, a_(0, st)); return ip(st, nst) / ip(st, st)
ok = True
for (u, v) in [(F(1, 2), F(8)), (F(1, 3), F(2)), (F(2), F(5, 3))]:
    for (lam, mu) in [(F(1), F(1)), (F(2), F(1, 3)), (F(1), F(0)), (F(0), F(1))]:
        phi = addst(scale(lam, omega(u)), scale(mu, psi(v)))
        n = occ(phi); A, B = lam * lam, mu * mu
        ok &= n / (1 - n) == (A * u * u + B * v * v) / (A + B)
GA.check("on L_x the ascent odds is the convex mixture (A u^2 + B v^2)/(A + B)", ok)

# boost-stationary weights A|u| = B|v| give odds |uv| = geometric mean (theta = 1/2);
# the mixing weight there (probability of the Psi sector) is not 1/2.
u, v = F(1, 2), F(8)
A, B = v, u   # A|u| = B|v|
phi_odds = (A * u * u + B * v * v) / (A + B)
pPsi = B * (1 + v * v) / (A * (1 + u * u) + B * (1 + v * v))
print("  u=1/2, v=8: odds", phi_odds, " Psi-sector probability", pPsi, " B/(A+B)", B / (A + B))
GA.check("boost-stationary odds = |uv| = 4 = sqrt(u^2 v^2) (theta = 1/2)", phi_odds == 4)
GA.check("its Psi-sector probability 13/17 and weight B/(A+B) = 1/17 are not 1/2", pPsi != F(1, 2) and B / (A + B) != F(1, 2))
# theta = 1/3 with u^2 = 1, v^2 = 8: z = 2, weight B/(A+B) = (z - u^2)/(v^2 - u^2) = 1/7.
u2, v2, zt = F(1), F(8), F(2)
w = (zt - u2) / (v2 - u2)
pP = w * (1 + v2) / ((1 - w) * (1 + u2) + w * (1 + v2))
GA.check("theta = 1/3 (z = 2 between 1 and 8): weights 1/7 and 3/7, neither is 1/3",
         w == F(1, 7) and pP == F(3, 7))

print("FAILURES:", GA.FAILURES)
sys.exit(1 if GA.FAILURES else 0)
