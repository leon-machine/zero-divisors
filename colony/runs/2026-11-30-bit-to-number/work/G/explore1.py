"""Target G2, exploration 1 (matrix level, exact).  The sixteen channels = even states of five modes.
f = so(10) (45 bilinears) + number generator 1.  Bracket on V* + f + V; Jacobi; Killing form; roots."""
import sys, itertools
sys.path.insert(0, "/home/claude/zero-divisors/lib")
from fractions import Fraction as F
import fock

NM = 5
CH = sorted([S for S in range(1 << NM) if fock.popcount(S) % 2 == 0], key=lambda S: (fock.popcount(S), S))
POS = {S: i for i, S in enumerate(CH)}
n = 16

def zero(): return [[F(0)] * n for _ in range(n)]
def one(): return [[F(int(i == j)) for j in range(n)] for i in range(n)]
def mm(A, B): return [[sum(A[i][l] * B[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
def lin(*pairs):
    out = zero()
    for c, X in pairs:
        for i in range(n):
            for j in range(n):
                if X[i][j]: out[i][j] += F(c) * X[i][j]
    return out
def tr(A): return sum(A[i][i] for i in range(n))
def comm(A, B): return lin((1, mm(A, B)), (-1, mm(B, A)))
def trprod(A, B): return sum(A[i][j] * B[j][i] for i in range(n) for j in range(n) if A[i][j])

def bil(kind, a, b):
    M = zero()
    for j, S in enumerate(CH):
        v = {S: F(1)}
        if kind == "ab": w = fock.cre_on(a, fock.ann_on(b, v))
        elif kind == "cc": w = fock.cre_on(a, fock.cre_on(b, v))
        else: w = fock.ann_on(a, fock.ann_on(b, v))
        for T, c in w.items(): M[POS[T]][j] += c
    return M

def so10():
    g = []
    for a in range(NM):
        for b in range(NM):
            M = bil("ab", a, b)
            if a == b: M = lin((1, M), (F(-1, 2), one()))
            g.append(M)
    for a in range(NM):
        for b in range(a + 1, NM):
            g.append(bil("cc", a, b)); g.append(bil("aa", a, b))
    return g

def inv(G):
    k = len(G)
    A = [list(r) + [F(int(i == j)) for j in range(k)] for i, r in enumerate(G)]
    for c in range(k):
        p = next(r for r in range(c, k) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]; A[c] = [x / pv for x in A[c]]
        for r in range(k):
            if r != c and A[r][c] != 0:
                f = A[r][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [r[k:] for r in A]

def dual(B):
    Gi = inv([[trprod(A, C) for C in B] for A in B])
    return [lin(*[(Gi[a][b], B[b]) for b in range(len(B)) if Gi[a][b]]) for a in range(len(B))]

def casimir_tensor(B, D):
    """C[x][y] = matrix over (z,u): C_{xy,zu} = sum_A D_A[x][y] B_A[z][u]"""
    C = {}
    for M, Md in zip(B, D):
        nzM = [(z, u, M[z][u]) for z in range(n) for u in range(n) if M[z][u]]
        for x in range(n):
            for y in range(n):
                d = Md[x][y]
                if d:
                    for z, u, c in nzM:
                        k = (x, y, z, u); C[k] = C.get(k, 0) + d * c
    return {k: v for k, v in C.items() if v}

def A_of(C):
    A = {}
    for (a, c, b, d), v in C.items():      # C_{ac,bd} contributes +A(a,b,c,d) and -A(a,b,d,c)
        A[(a, b, c, d)] = A.get((a, b, c, d), 0) + v
        A[(a, b, d, c)] = A.get((a, b, d, c), 0) - v
    return {k: v for k, v in A.items() if v}

SO = so10(); SOd = dual(SO)
Cso = casimir_tensor(SO, SOd)
CN = {(x, x, z, z): F(1, 16) for x in range(n) for z in range(n)}
Aso, AN = A_of(Cso), A_of(CN)
print("len Aso", len(Aso), "len AN", len(AN))
ratios = {Aso.get(k, 0) / AN[k] for k in AN}
print("Aso/AN on support of AN:", ratios, "support equal:", set(Aso) == set(AN))
# K
K = zero()
for M, Md in zip(SO, SOd): K = lin((1, K), (1, mm(Md, M)))
print("K_so =", K[0][0], all(K[i][j] == (K[0][0] if i == j else 0) for i in range(n) for j in range(n)))

# bracket coefficients kappa_so = 1/6, kappa_N = 1/2 (C_N = 1x1/16)
def Dmat(kso, kN):
    """D[x][t] = matrix of [e_x, e_t^*] = kso sum_A (M^A)_{t x} M_A + kN (1/16) delta_{tx} 1"""
    D = [[None] * n for _ in range(n)]
    for x in range(n):
        for t in range(n):
            pairs = [(kso * Md[t][x], M) for M, Md in zip(SO, SOd) if Md[t][x]]
            if t == x: pairs.append((kN * F(1, 16), one()))
            D[x][t] = lin(*pairs) if pairs else zero()
    return D
D = Dmat(F(1, 6), F(1, 2))
bad = 0
for x in range(n):
    for u in range(x + 1, n):
        for t in range(n):
            # D(x,t) e_u - D(u,t) e_x
            if any(D[x][t][w][u] != D[u][t][w][x] for w in range(n)): bad += 1
print("Jacobi (V,V,V*) failures with kappa = (1/6, 1/2):", bad)
D2 = Dmat(F(1, 6), F(1, 3))
bad2 = sum(1 for x in range(n) for u in range(x + 1, n) for t in range(n)
           if any(D2[x][t][w][u] != D2[u][t][w][x] for w in range(n)))
print("failures with kappa = (1/6, 1/3):", bad2)
# D is in f and [e_x,e_t*] component on 1: check trace
print("tr D(x,x) =", tr(D[0][0]), " D(0,0) diag:", [D[0][0][i][i] for i in range(n)])

# --- Killing form on g = V* + f + V, basis: f basis F_B (46), e_x (16), e_t^* (16)
FB = SO + [one()]; FBd = SOd + [lin((F(1, 16), one()))]
def coords(X):  # coordinates of X in FB via trace-dual
    return [trprod(Md, X) for Md in FBd]
# check reconstruct
X = comm(SO[3], SO[30]); cs = coords(X)
assert lin(*[(c, M) for c, M in zip(cs, FB) if c]) == X
dimg = 46 + 32
def bracket(u, v):
    """elements: (list46 coords, col vector 16, row vector 16)"""
    (a, s, t), (b, s2, t2) = u, v
    Xa = lin(*[(c, M) for c, M in zip(a, FB) if c]) if any(a) else zero()
    Xb = lin(*[(c, M) for c, M in zip(b, FB) if c]) if any(b) else zero()
    Z = comm(Xa, Xb)
    for x in range(n):
        for tt in range(n):
            c = s[x] * t2[tt] - s2[x] * t[tt]
            if c: Z = lin((1, Z), (c, D[x][tt]))
    sv = [sum(Xa[i][j] * s2[j] - Xb[i][j] * s[j] for j in range(n)) for i in range(n)]
    tv = [sum(-t2[i] * Xa[i][j] + t[i] * Xb[i][j] for i in range(n)) for j in range(n)]
    return (coords(Z), sv, tv)
def basis(i):
    a = [F(0)] * 46; s = [F(0)] * n; t = [F(0)] * n
    if i < 46: a[i] = F(1)
    elif i < 62: s[i - 46] = F(1)
    else: t[i - 62] = F(1)
    return (a, s, t)
def flat(u): return list(u[0]) + list(u[1]) + list(u[2])
import random
random.seed(1)
def rnd():
    return ([F(random.randint(-2, 2)) for _ in range(46)], [F(random.randint(-2, 2)) for _ in range(n)], [F(random.randint(-2, 2)) for _ in range(n)])
def addv(*us): return tuple([sum(c) for c in zip(*[u[k] for u in us])] for k in range(3))
for trial in range(3):
    u, v, w = rnd(), rnd(), rnd()
    J = addv(bracket(u, bracket(v, w)), bracket(v, bracket(w, u)), bracket(w, bracket(u, v)))
    print("random full Jacobi zero:", all(c == 0 for c in flat(J)))
