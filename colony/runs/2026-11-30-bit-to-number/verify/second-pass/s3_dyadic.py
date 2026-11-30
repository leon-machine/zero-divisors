"""Second pass, entity 3: the new proved clause on extensions of omega_{1/2} to three modes, thresholds, nesting,
omega_{1/12}, and whether omega_{1/2} is the only two-mode weight of value 4. Exact; Clifford product from the
first referee's independent implementation (ra_algebra.py, no GA.py, no entity code)."""
import sys, random
from fractions import Fraction as F
from itertools import product
sys.path.insert(0, '../referee-R')
from ra_algebra import Cl, rank

def dyadic(q): d = F(q).denominator; return d & (d - 1) == 0
A2 = Cl(2); A2.setup_modes(); A3 = Cl(3); A3.setup_modes()
def setting(A):
    e1, f1, e2, f2 = A.e(0), A.f(0), A.e(1), A.f(1)
    p1, p2 = A.prod(f1, e1), A.prod(f2, e2)
    A1, Aa, B1, B2 = e1, p1, A.prod(e2, p1), p2
    C = A.add((1, A.prod(A1, B1)), (1, A.prod(A1, B2)), (1, A.prod(Aa, B1)), (-1, A.prod(Aa, B2)))
    K = A.prod(e1, f2)
    return C, K, (A1, Aa, B1, B2)
one = {0: F(1)}
C2, K2, SET2 = setting(A2); C3, K3, _ = setting(A3)
assert C2 == C3 and K2 == K3           # same blades (bitmasks on modes 1, 2)
def atom(A, r):
    y = A.add(*[(r[i], A.s[i]) for i in range(len(r)) if r[i]])
    return A.add((F(1, sum(c * c for c in r)), A.prod(y, A.dag(y))))
def om(A, r, x, K, C):   # omega_r(x) = <(1+K)(1+rC)x>_0
    return A.sc(A.prod(A.prod(A.add((1, one), (1, K)), A.add((1, one), (r, C))), x))
def w12(A, x, K, C): return A.sc(A.prod(A.add((1, one), (1, K), (1, C)), x))   # <(1+K+C)x>_0
assert all(w12(A2, {b: F(1)}, K2, C2) == om(A2, F(1, 2), {b: F(1)}, K2, C2) for b in range(16))

# ---- (iv) new clause ----
v, w = (1, 0, -1, 1), (1, 0, 0, 0)
rays = [v + w, v + tuple(-c for c in w), w + v, w + tuple(-c for c in v)]
atoms = [atom(A3, r) for r in rays]
for r, P in zip(rays, atoms):
    assert sum(c * c for c in r) == 4
    assert A3.prod(P, P) == P and A3.dag(P) == P, r             # projector
    assert all(dyadic(c) for c in P.values()), r                 # dyadic blade coefficients
    M = A3.mat(P); assert rank(M) == 1 and sum(M[i][i] for i in range(8)) == 1   # rank one
S = A3.add(*[(1, P) for P in atoms])
print("support of the sum of the four atoms (bitmasks):", sorted(S))
assert all(b < 16 for b in S), "sum not in the two-mode subalgebra"
S2 = {b: c for b, c in S.items()}                               # same element read in Cl(2,2)
val = w12(A2, S2, K2, C2)
print("omega_1/2(sum of four atoms) =", val)
assert val == F(-1, 4)
print("natural extension on each atom:", [w12(A3, P, K3, C3) for P in atoms])
# omega_1/2 on Pi_v and Pi_w in two modes
print("omega_1/2(Pi_v), omega_1/2(Pi_w):", w12(A2, atom(A2, v), K2, C2), w12(A2, atom(A2, w), K2, C2))
# random linear extensions: L = omega_1/2 on Cl(2,2) blades, random on the other 48 blades
random.seed(1)
for _ in range(20):
    ext = {b: (w12(A2, {b: F(1)}, K2, C2) if b < 16 else F(random.randint(-50, 50), random.randint(1, 9))) for b in range(64)}
    L = lambda x: sum(c * ext[b] for b, c in x.items())
    vals = [L(P) for P in atoms]
    assert sum(vals) == F(-1, 4) and min(vals) < 0
print("20 random extensions: four values sum to -1/4, min negative: ok")
# perturbation: change one ray entry -> no longer dyadic or sum no longer in two modes / not -1/4
bad = [v + w, v + tuple(-c for c in w), w + v, w + v]   # fourth ray duplicated instead of (w,-v)
Sb = A3.add(*[(1, atom(A3, r)) for r in bad])
print("perturbed (w,v) twice: support in two modes?", all(b < 16 for b in Sb))
bad2 = [v + w, v + tuple(-c for c in w), w + v, (0, 1, 0, 0) + v]
Sb2 = A3.add(*[(1, atom(A3, r)) for r in bad2])
print("perturbed fourth ray (0,1,0,0|v): support in two modes?", all(b < 16 for b in Sb2))

# ---- (iii) thresholds and nesting ----
rays2 = [r for r in product((-1, 0, 1), repeat=4) if any(r) and next(c for c in r if c) > 0 and sum(c * c for c in r) in (1, 2, 4)]
assert len(rays2) == 24
at2 = [atom(A2, r) for r in rays2]
def rho(r): return A2.add((F(1, 4), one), (F(1, 4), K2), (F(r, 2), C2))
def is_W(r): return all(om(A2, r, P, K2, C2) >= 0 for P in at2)
def is_S(r): return dyadic(r) and 8 * r * r < 1      # (b), the stored criterion, re-derived by the entity
def is_M(r): return dyadic(r) and abs(r) <= F(1, 4)
# W threshold exact: weights linear in r on 24 atoms
grid = [F(j, 64) for j in range(-48, 49)]
for r in grid:
    assert is_W(r) == (abs(r) <= F(1, 2)), r
    assert (not is_M(r)) or is_S(r)
    assert (not is_S(r)) or is_W(r)
print("on r = j/64: counts M, S, W =", sum(map(is_M, grid)), sum(map(is_S, grid)), sum(map(is_W, grid)))
# mixtures: rho_r = (1/2+2r) rho_{1/4} + (1/2-2r) rho_{-1/4}; rho_{+-1/4} half-sums of atoms
assert rho(F(1, 4)) == A2.add((F(1, 2), atom(A2, (0, 1, -1, 0))), (F(1, 2), atom(A2, (1, -1, 1, 1))))
assert rho(F(-1, 4)) == A2.add((F(1, 2), atom(A2, (1, 0, 0, 1))), (F(1, 2), atom(A2, (1, 1, -1, 1))))
r = F(1, 12)
assert rho(r) == A2.add((F(2, 3), rho(F(1, 4))), (F(1, 3), rho(F(-1, 4))))
print("omega_1/12(C) =", om(A2, r, C2, K2, C2), " a mixture of four dyadic atoms with weights 1/3,1/3,1/6,1/6")
# 8 r^2 < 1 boundary for dyadic r: largest dyadic below 1/(2 sqrt 2)
for r in (F(5, 16), F(45, 128), F(181, 512)):
    print("r =", r, " 8r^2 =", 8 * r * r, "<1:", 8 * r * r < 1)

# ---- is omega_1/2 the only weight with L(C) = 4 on two modes? ----
# L(x) = sum rho_ij m(x)_ij with rho symmetric (10 unknowns). L(C) = 4 forces L(s_ij A_i B_j) = 1, so L = 0 on the
# atoms below (1 - s_ij A_i B_j)/2.  Solve the affine system and test the nonnegativity on the 24 atoms.
idx = [(i, j) for i in range(4) for j in range(i, 4)]
def row(x):
    M = A2.mat(x); return [M[i][j] + (M[j][i] if i != j else 0) for i, j in idx]
A1, Aa, B1, B2 = SET2
sg = {(0, 0): 1, (0, 1): 1, (1, 0): 1, (1, 1): -1}
eqs = [row(one) + [F(1)]]
for (i, j), s in sg.items():
    X = A2.prod([A1, Aa][i], [B1, B2][j])
    Ep = A2.add((F(1, 2), one), (-F(s, 2), X))
    for P in at2:
        if A2.prod(Ep, P) == P: eqs.append(row(P) + [F(0)])
Mrows = [e[:-1] for e in eqs]
print("equations:", len(eqs), " rank:", rank(Mrows), " (10 unknowns; rank 10 means omega_1/2 is the only weight of value 4)")
