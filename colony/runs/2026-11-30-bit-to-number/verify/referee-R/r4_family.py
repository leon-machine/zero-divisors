from fractions import Fraction as F
from itertools import product, combinations
import pickle
from ra_algebra import Cl, rank
A = Cl(2); A.setup_modes()
e1, f1, e2, f2 = A.e(0), A.f(0), A.e(1), A.f(1)
p1, p2 = A.prod(f1, e1), A.prod(f2, e2)
A1, A2, B1, B2 = e1, p1, A.prod(e2, p1), p2
C = A.add((1, A.prod(A1, B1)), (1, A.prod(A1, B2)), (1, A.prod(A2, B1)), (-1, A.prod(A2, B2)))
K = A.prod(e1, f2); one = {0: F(1)}; PK = A.add((F(1, 2), one), (F(1, 2), K))
def omega(r, x): return A.sc(A.prod(A.prod(A.add((1, one), (1, K)), A.add((1, one), (r, C))), x))
def rho(r): return A.add((F(1, 2), PK), (F(r, 2), C))
assert all(omega(F(3, 7), {b: F(1)}) == 4*A.sc(A.prod(rho(F(3, 7)), {b: F(1)})) for b in range(16))
print("omega_r(C) = 8r:", omega(F(3, 7), C) == 8*F(3, 7))
def atom(r):
    y = A.add(*[(r[i], A.s[i]) for i in range(len(r))]); return A.add((F(1, sum(c*c for c in r)), A.prod(y, A.dag(y))))
rays = [r for r in product((-1, 0, 1), repeat=4) if any(r) and next(c for c in r if c) > 0 and sum(c*c for c in r) in (1, 2, 4)]
# (a) identities
print("rho_1/4 = (Pi(0,1,-1,0)+Pi(1,-1,1,1))/2:", rho(F(1, 4)) == A.add((F(1, 2), atom((0, 1, -1, 0))), (F(1, 2), atom((1, -1, 1, 1)))))
print("rho_-1/4 = (Pi(1,0,0,1)+Pi(1,1,-1,1))/2:", rho(F(-1, 4)) == A.add((F(1, 2), atom((1, 0, 0, 1))), (F(1, 2), atom((1, 1, -1, 1)))))
# (b) PSD threshold: density D_r = m(rho_r); test by exact LDL positivity
def psd(M):
    n = len(M); M = [[F(c) for c in r] for r in M]
    # PSD test: all principal minors >= 0 (n=4, 15 minors)
    from ra_algebra import det
    return all(det([[M[i][j] for j in S] for i in S]) >= 0 for k in range(1, n+1) for S in combinations(range(n), k))
for r in (F(1, 4), F(5, 16), F(35, 100), F(353, 1000), F(354, 1000), F(36, 100), F(1, 2)):
    print("  r =", r, "8r^2<=1:", 8*r*r <= 1, " density PSD:", psd(A.mat(rho(r))), " omega dyadic on blades:", all((omega(r, {b: F(1)}).denominator & (omega(r, {b: F(1)}).denominator-1)) == 0 for b in range(16)))
# 16 rho = h^2 + 4(1-8r^2) P_K
r = F(5, 16); h = A.add((2, PK), (2*r, C))
print("16 rho = h^2 + 4(1-8r^2)PK at r=5/16:", A.add((16, rho(r))) == A.add((1, A.prod(h, h)), (4*(1-8*r*r), PK)), " omega(C) =", omega(r, C))
# (c) weights on ALL dyadic projectors: E = (1 - X)/2, X symmetric dyadic orthogonal
units, G, obs = pickle.load(open("group.pkl", "rb"))
projs = []
for X in obs:
    E = [[(F(1) if i == j else F(0) - 0) for j in range(4)] for i in range(4)]
    E = [[(F(1 if i == j else 0) - X[i][j])/2 for j in range(4)] for i in range(4)]
    projs.append(A.from_mat(E))
print("dyadic projectors:", len(projs), " all idempotent & self-adjoint:", all(A.prod(P, P) == P and A.dag(P) == P for P in projs))
lo, hi = F(-10**6), F(10**6)
for P in projs:
    a = omega(0, P); b = omega(1, P) - a     # affine in r
    assert omega(F(1, 3), P) == a + b/3
    if b > 0: lo = max(lo, -a/b)
    elif b < 0: hi = min(hi, -a/b)
    else: assert a >= 0
print("omega_r >= 0 on all 140 dyadic projectors exactly for r in [", lo, ",", hi, "]")
w = sorted(omega(F(1, 2), atom(r)) for r in rays); from collections import Counter; print("weights of omega_1/2 on 24 atoms:", sorted(Counter(w).items()))
print("omega_1/2 on A_iB_j:", [omega(F(1, 2), A.prod(x, y)) for x in (A1, A2) for y in (B1, B2)], " on C:", omega(F(1, 2), C))
print("omega_1/2(Pi(1,0,-1,1)) =", omega(F(1, 2), atom((1, 0, -1, 1))))
# additive functions: frames, equal-sum space, rank of symmetric span
def d(a, b): return sum(x*y for x, y in zip(a, b))
frames = [fr for fr in combinations(rays, 4) if all(d(fr[i], fr[j]) == 0 for i in range(4) for j in range(i))]
inc = [[1 if r in fr else 0 for r in rays] for fr in frames]
print("contexts:", len(frames), " each ray in:", set(sum(r in fr for fr in frames) for r in rays))
diff = [[x - y for x, y in zip(row, inc[0])] for row in inc[1:]]
print("dim of functions on 24 rays with equal context sums:", 24 - rank(diff), "; rank of {rr^T/r.r}:", rank([[F(r[i]*r[j], d(r, r)) for i in range(4) for j in range(i, 4)] for r in rays]), "; rank of incidence:", rank(inc))
# non-nesting of (M) and (S) as defined: mixture with rational weights 1/3, 2/3
mix = A.add((F(1, 3), atom((1, 0, 0, 0))), (F(2, 3), atom((0, 1, 0, 0))))
print("mixture 1/3,2/3 of dyadic atoms has value", 4*A.sc(A.prod(mix, atom((1, 0, 0, 0)))), "on a dyadic projector (not dyadic, so not (S))")
print("r=1/12: mixture (|r|<=1/4) with omega(C) =", omega(F(1, 12), C))
