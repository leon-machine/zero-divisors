"""A5 (no-go restatement). Two points x, y, two ladder modes per point (modes 0,1 at x; 2,3 at y), Jordan-Wigner.
(a) sector support of a vector cannot grow under a map that commutes with the point occupations N_x, N_y;
    a hop psi_2^dag psi_0 enlarges it.
(b) the Bogoliubov lift Gamma(u) of a bundle map u = u_x (+) u_y (rational rotations inside each fibre) keeps the
    Schmidt rank across x|y; the occupation-conserving cross-point sign (-1)^{N_0 N_2} (exp of J pi N_0 N_2, a
    product of the kind sigma_x sigma_y spans) raises it from 1 to 2 on an even product state."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
from fractions import Fraction as F
from itertools import product
import GA, fock

M = 4; d = 16
A = [fock.to_dense(fock.ann(j, M, fock.MSB), d) for j in range(M)]
def T(X): return [list(r) for r in zip(*X)]
Ad = [T(a) for a in A]
def mm(X, Y): return [[sum(X[i][t] * Y[t][j] for t in range(d) if X[i][t]) for j in range(d)] for i in range(d)]
def mv(X, v): return [sum(X[i][t] * v[t] for t in range(d) if X[i][t]) for i in range(d)]
def comm0(X, Y): return mm(X, Y) == mm(Y, X)
Nm = [mm(Ad[j], A[j]) for j in range(M)]
def addm(X, Y): return [[X[i][j] + Y[i][j] for j in range(d)] for i in range(d)]
Nx, Ny = addm(Nm[0], Nm[1]), addm(Nm[2], Nm[3])
vac = [F(1) if i == 0 else F(0) for i in range(d)]
GA.check("vacuum is annihilated", all(mv(A[j], vac) == [F(0)] * d for j in range(M)))
def occ_of(i):  # joint eigenvalues of (N_0..N_3) on basis vector i
    v = [F(1) if t == i else F(0) for t in range(d)]
    return tuple(int(mv(Nm[j], v)[i]) for j in range(M))
OCC = [occ_of(i) for i in range(d)]
def sector(i): o = OCC[i]; return (o[0] + o[1], o[2] + o[3])
def S(v): return {sector(i) for i in range(d) if v[i] != 0}

def create(mode_coeffs_list):
    """apply prod_k (sum_j c_kj psi_j^dag) to the vacuum, leftmost acting last"""
    v = vac
    for cs in reversed(mode_coeffs_list):
        w = [F(0)] * d
        for j, c in enumerate(cs):
            if c:
                u = mv(Ad[j], v); w = [w[t] + c * u[t] for t in range(d)]
        v = w
    return v
# even product state: (1 + psi_0^dag psi_1^dag)(1 + psi_2^dag psi_3^dag)|0>, coefficients 3,4 and 1,2
def pair(i, j, a, b):
    """a + b psi_i^dag psi_j^dag as a matrix"""
    P = mm(Ad[i], Ad[j]); I = [[F(1) if r == c else F(0) for c in range(d)] for r in range(d)]
    return [[a * I[r][c] + b * P[r][c] for c in range(d)] for r in range(d)]
psi = mv(pair(0, 1, F(3), F(4)), mv(pair(2, 3, F(1), F(2)), vac))

def schmidt_rank(v):
    # coefficient matrix C[x-part][y-part]; basis index bits (MSB order): modes 0,1 then 2,3
    C = [[F(0)] * 4 for _ in range(4)]
    for i in range(d):
        o = OCC[i]; C[2 * o[0] + o[1]][2 * o[2] + o[3]] = v[i]
    return GA.mat_rank(C)

# (a) support functional
CZ = [[(F(-1) if (OCC[i][0] and OCC[i][2]) else F(1)) if i == j else F(0) for j in range(d)] for i in range(d)]
HOP = mm(Ad[2], A[0])
GA.check("cross-point sign commutes with N_x and N_y", comm0(CZ, Nx) and comm0(CZ, Ny))
GA.check("hop psi_2^dag psi_0 does not commute with N_x", not comm0(HOP, Nx))
GA.check("sector support: S(CZ psi) within S(psi)", S(mv(CZ, psi)) <= S(psi))
one = mv(Ad[0], vac)  # sector (1,0)
GA.check("sector support grows under the hop: (1,0) -> (0,1) outside S", not (S(mv(HOP, one)) <= S(one)))
# converse on every basis vector: a map preserving the sector support of each basis vector is sector-diagonal
def preserves_support(X): return all(S(mv(X, [F(1) if t == i else F(0) for t in range(d)])) <= {sector(i)} for i in range(d))
GA.check("support-preserving on basis vectors <=> commutes with N_x, N_y (CZ, HOP)",
         preserves_support(CZ) == (comm0(CZ, Nx) and comm0(CZ, Ny)) and preserves_support(HOP) == (comm0(HOP, Nx) and comm0(HOP, Ny)))

# (b) Bogoliubov lift of a bundle map: rotate modes within each point, (3/5,4/5) at x and (5/13,12/13) at y
def rot(c, s): return [[c, -s], [s, c]]
ux, uy = rot(F(3, 5), F(4, 5)), rot(F(5, 13), F(12, 13))
U1 = [[F(0)] * 4 for _ in range(4)]
for i in range(2):
    for j in range(2):
        U1[i][j] = ux[i][j]; U1[2 + i][2 + j] = uy[i][j]
G = [[F(0)] * d for _ in range(d)]
for i in range(d):
    modes = [j for j in range(M) if OCC[i][j]]
    col = create([[U1[r][j] for r in range(M)] for j in modes])  # psi_j^dag -> sum_r U_rj psi_r^dag
    for t in range(d): G[t][i] = col[t]
GA.check("Gamma(u) is orthogonal (G^T G = 1)", mm(T(G), G) == [[F(1) if r == c else F(0) for c in range(d)] for r in range(d)])
GA.check("Gamma(u) commutes with N_x and N_y (a bundle map conserves point occupation)", comm0(G, Nx) and comm0(G, Ny))
r0, rG, rC = schmidt_rank(psi), schmidt_rank(mv(G, psi)), schmidt_rank(mv(CZ, psi))
print("Schmidt rank across x|y: initial", r0, "| after Gamma(u)", rG, "| after (-1)^{N_0 N_2}", rC)
GA.check("Gamma(u) keeps the Schmidt rank 1", r0 == 1 and rG == 1)
GA.check("occupation-conserving cross-point sign raises the Schmidt rank to 2", rC == 2)
print("FAILURES", GA.FAILURES)
