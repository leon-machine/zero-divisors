# attack on KA (ii): all bilinear forms (not only symmetric) on vectors invariant under the stabiliser algebra of a null k,
# and of a timelike p; plus semidefiniteness scan of alpha g + beta k k.
import sys
sys.path.insert(0, '/home/claude/phys-graph/lib')
from fractions import Fraction as F
import GA
SQ = GA.sig(1, 3)
def vec(c): return GA.add(*[GA.scal(F(c[m]), GA.gen(m)) for m in range(4)])
def comp(v): return [v.get((m,), F(0)) for m in range(4)]
def commv(B, v):   # B x v = (Bv - vB)/2, a vector
    return GA.scal(F(1, 2), GA.sub(GA.mul(B, v, SQ), GA.mul(v, B, SQ)))
biv = [GA.mul(GA.gen(a), GA.gen(b), SQ) for a in range(4) for b in range(a+1, 4)]
def stab(k):
    # bivectors B = sum x_i biv_i with B x k = 0
    rows = [[comp(commv(b, k))[m] for b in biv] for m in range(4)]
    return [GA.add(*[GA.scal(c, b) for c, b in zip(sol, biv) if c != 0]) for sol in GA.field_kernel(rows)]
def invariant_forms(k):
    S = stab(k)
    # W(Bxu, w) + W(u, Bxw) = 0 ; unknown W[m][n] (16)
    rows = []
    for B in S:
        A = [comp(commv(B, GA.gen(j))) for j in range(4)]   # A[j][m]: (B x e_j)^m
        for a in range(4):
            for b in range(4):
                row = [F(0)]*16
                for m in range(4):
                    row[4*m+b] += A[a][m]
                    row[4*a+m] += A[b][m]
                rows.append(row)
    return len(S), GA.field_kernel(rows)
for k in (vec((5, 3, 4, 0)), vec((5, 4, 0, 0)), vec((0, 0, 0, 0))):
    n, forms = invariant_forms(k)
    sym = all(f[4*a+b] == f[4*b+a] for f in forms for a in range(4) for b in range(4))
    print(comp(k), 'stabiliser dim', n, 'invariant bilinear forms', len(forms), 'all symmetric', sym)
