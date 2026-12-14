import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations
import GA
from GA import add, sub, mul, scal, gen, reverse

S6 = GA.sig(2, 4)            # e0, nu | e1, e2, e3, e_minus
def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S6)
    return out
e0, nu, e1, e2, e3, em = [gen(i) for i in range(6)]
I6 = m(e0, e1, e2, e3, nu, em)       # I4 E, E = nu e_-
print('I6^2', m(I6, I6))
a = m(e0, nu, e1, e2); b = m(e0, nu, e3, em)
print('a^2', m(a, a), 'b^2', m(b, b), 'comm', GA.commutes(a, b, S6))
P = scal(F(1, 4), m(add(GA.sc(1), a), add(GA.sc(1), b)))
print('P^2=P', GA.eq(m(P, P), P), 'rev P = P', GA.eq(reverse(P), P))
even = [bl for bl in GA.all_blades(6) if len(bl) % 2 == 0]
blades = GA.all_blades(6)
cands = [m({bl: F(1)}, P) for bl in even]
# pick independent
basis = []
for c in cands:
    trial = basis + [c]
    if GA.rank_of_vectors([GA.basis_vector_of(x, blades) for x in trial]) == len(trial):
        basis.append(c)
print('dim CS', len(basis), [list(even[i]) for i, c in enumerate(cands) if any(c is bb for bb in basis)])

def coords(x):
    # solve x = sum c_i basis_i
    M = [GA.basis_vector_of(bb, blades) for bb in basis]
    # least squares via gaussian elimination on transposed system
    n = len(basis)
    rows = [[M[j][i] for j in range(n)] + [x.get(bl, F(0))] for i, bl in enumerate(blades)]
    # eliminate
    r = 0
    piv = []
    for col in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
        if p is None: raise Exception('dep')
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][col]
        rows[r] = [v / pv for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [u - f * v for u, v in zip(rows[i], rows[r])]
        r += 1
    assert all(rows[i][n] == 0 for i in range(n, len(rows)))
    return [rows[i][n] for i in range(n)]

def lmat(X):
    cols = [coords(m(X, bb)) for bb in basis]
    return [[cols[j][i] for j in range(8)] for i in range(8)]

def hval(psi, phi):
    z = m(reverse(psi), phi)
    # z = (s + t I6) P
    s = 4 * z.get((), F(0))
    zi = m(z, I6)
    t = -4 * zi.get((), F(0))
    assert GA.eq(z, m(add(GA.sc(s), scal(t, I6)), P)), 'not in span'
    return s, t
Sg = [[hval(x, y)[0] for y in basis] for x in basis]
Tg = [[hval(x, y)[1] for y in basis] for x in basis]
print('S sym', all(Sg[i][j] == Sg[j][i] for i in range(8) for j in range(8)), 'sig', GA.congruence_signature(Sg))
print('T antisym', all(Tg[i][j] == -Tg[j][i] for i in range(8) for j in range(8)), 'rank', GA.mat_rank(Tg))
for r in Sg: print(r)
biv = [m(gen(i), gen(j)) for i, j in combinations(range(6), 2)]
L = [lmat(B) for B in biv]
LI = lmat(I6)
def tr(M): return [[M[j][i] for j in range(8)] for i in range(8)]
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
def madd(A, B): return [[A[i][j] + B[i][j] for j in range(8)] for i in range(8)]
zero = [[F(0)] * 8 for _ in range(8)]
print('S invariant', all(madd(mm(tr(X), Sg), mm(Sg, X)) == zero for X in L + [LI]))
print('T invariant', all(madd(mm(tr(X), Tg), mm(Tg, X)) == zero for X in L + [LI]))
# invariant bilinear forms under bivectors: unknown 8x8 B, X^T B + B X = 0
def inv_forms(gens):
    rows = []
    for X in gens:
        for i in range(8):
            for j in range(8):
                row = [F(0)] * 64
                # (X^T B)_{ij} = sum_k X[k][i] B[k][j];  (B X)_{ij} = sum_k B[i][k] X[k][j]
                for k in range(8):
                    row[k * 8 + j] += X[k][i]
                    row[i * 8 + k] += X[k][j]
                rows.append(row)
    return 64 - GA.rank_of_vectors(rows)
def commutant(gens):
    rows = []
    for X in gens:
        for i in range(8):
            for j in range(8):
                row = [F(0)] * 64
                for k in range(8):
                    row[k * 8 + j] += X[i][k]
                    row[i * 8 + k] -= X[k][j]
                rows.append(row)
    return 64 - GA.rank_of_vectors(rows)
print('inv forms under 15 bivectors', inv_forms(L), ' commutant', commutant(L))
# maximal compact: bivectors commuting with Z = e0 nu
Z = m(e0, nu)
Kc = [lmat(B) for B in biv if GA.commutes(B, Z, S6)]
print('compact gens', len(Kc), 'inv forms', inv_forms(Kc), 'commutant', commutant(Kc))
LZ = lmat(Z)
print('Z^2', m(Z, Z))
# Z vs I6 on CS: Z psi = -/+ psi I6 ; T+ where S positive?
ZI = mm(LZ, LI)   # (Z I6) has square +1; eigen +1 => Z = -I6
import pprint
# S restricted to eigenspaces of Z I6
def eigproj(sgn):
    return [[(F(1) if i == j else 0) / 2 + sgn * ZI[i][j] / 2 for j in range(8)] for i in range(8)]
for sgn in (1, -1):
    Pm = eigproj(sgn)
    G = mm(tr(Pm), mm(Sg, Pm))
    print('ZI6 =', sgn, 'rank', GA.mat_rank(Pm), 'S signature there', GA.congruence_signature(G))
