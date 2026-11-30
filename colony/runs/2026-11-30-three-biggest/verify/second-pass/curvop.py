# Entity 4, clause (vi) curvature-operator candidate: exact check of
#  (1) commutant of the Lorentz action on linear maps of bivectors of Cl(1,3): dimension 2 (identity, duality)
#  (2) maps satisfying the cyclic identity d_a ^ R(a^b) = 0: dimension 20 of 36
#  (3) Lorentz-invariant linear functionals restricted to that space: dimension 1 (the scalar)
import sys; sys.path.insert(0, '../../../../../lib')
from fractions import Fraction as F
from itertools import combinations
import GA
S = (1, -1, -1, -1)
biv = list(combinations(range(4), 2))
def vec_of(x, blades): return [x.get(b, F(0)) for b in blades]
def bl(b): return {b: F(1)}
# adjoint of generator L on bivectors: 6x6 matrix A_L[i][j] = coeff of biv i in [L, biv j]
def ad(L):
    cols = [vec_of(GA.sub(GA.mul(bl(L), bl(b), S), GA.mul(bl(b), bl(L), S)), biv) for b in biv]
    return [[cols[j][i] for j in range(6)] for i in range(6)]
ADS = [ad(L) for L in biv]
# unknown M as 36-vector, M[i][j] -> index 6i+j
def rows_commutant():
    rows = []
    for A in ADS:
        # (A M - M A)[i][j] = sum_k A[i][k] M[k][j] - M[i][k] A[k][j]
        for i in range(6):
            for j in range(6):
                r = [F(0)] * 36
                for k in range(6):
                    r[6*k + j] += A[i][k]
                    r[6*i + k] -= A[k][j]
                rows.append(r)
    return rows
def nullspace(rows, n):
    # exact RREF nullspace
    R = [r[:] for r in rows]; piv = []; rr = 0
    for c in range(n):
        p = next((i for i in range(rr, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[rr], R[p] = R[p], R[rr]; pv = R[rr][c]; R[rr] = [x / pv for x in R[rr]]
        for i in range(len(R)):
            if i != rr and R[i][c] != 0:
                f = R[i][c]; R[i] = [a - f*b for a, b in zip(R[i], R[rr])]
        piv.append(c); rr += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [F(0)] * n; v[fc] = F(1)
        for i, pc in enumerate(piv): v[pc] = -R[i][fc]
        basis.append(v)
    return basis
comm = nullspace(rows_commutant(), 36)
print('commutant dimension', len(comm))
I4 = {(0, 1, 2, 3): F(1)}
dual = [vec_of(GA.mul(I4, bl(b), S), biv) for b in biv]   # columns of B -> I4 B
dualM = [[dual[j][i] for j in range(6)] for i in range(6)]
ident = [F(int(i == j)) for i in range(6) for j in range(6)]
print('identity and duality in commutant:', GA.rank_of_vectors(comm + [ident]) == 2, GA.rank_of_vectors(comm + [sum(dualM, [])]) == 2)
# cyclic identity: for each b, sum_a e^a ^ R(e_a ^ e_b) = 0 (grade-3 part)
tri = list(combinations(range(4), 3))
rows = []
for b in range(4):
    for t in tri:
        r = [F(0)] * 36
        for a in range(4):
            if a == b: continue
            # e_a ^ e_b as a bivector blade with sign
            s, blade = GA.blade_mul((a,), (b,), S); j = biv.index(blade)
            for i, bi in enumerate(biv):
                # R(blade_j) has component M[i][j] on biv i ; e^a = e_a / S[a]
                w = GA.mul(bl((a,)), bl(bi), S)
                coef = w.get(t, F(0)) / S[a]
                r[6*i + j] += s * coef
        rows.append(r)
cyc = nullspace(rows, 36)
print('cyclic-identity space dimension', len(cyc))
# symmetric w.r.t. the bivector metric? check that every cyclic map is self-adjoint: <A, R(B)> = <R(A), B>
G = [[ (GA.mul(bl(x), bl(y), S).get((), F(0))) for y in biv] for x in biv]
def isym(v):
    M = [[v[6*i+j] for j in range(6)] for i in range(6)]
    GM = [[sum(G[i][k]*M[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
    return all(GM[i][j] == GM[j][i] for i in range(6) for j in range(6))
print('every cyclic map self-adjoint:', all(isym(v) for v in cyc))
# invariant functionals phi_C(M) = tr(C M), C in commutant; restrict to cyc
def tr(Cv, Mv):
    C = [[Cv[6*i+j] for j in range(6)] for i in range(6)]; M = [[Mv[6*i+j] for j in range(6)] for i in range(6)]
    return sum(C[i][k]*M[k][i] for i in range(6) for k in range(6))
restr = [[tr(C, M) for M in cyc] for C in comm]
print('rank of invariant functionals on the cyclic space', GA.rank_of_vectors(restr))
print('duality trace vanishes on cyclic space:', all(tr(sum(dualM, []), M) == 0 for M in cyc))
