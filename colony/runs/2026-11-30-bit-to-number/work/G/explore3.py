"""Target G2(b),(c): the solution space of sum kappa A = 0 for families of invariant quadratic tensors.
Small test cases of the general theorem, then the stored subalgebras on the sixteen channels."""
import sys, itertools
sys.path.insert(0, "/home/claude/zero-divisors/lib")
from fractions import Fraction as F
import fock

def zero(n): return [[F(0)] * n for _ in range(n)]
def one(n): return [[F(int(i == j)) for j in range(n)] for i in range(n)]
def mm(A, B):
    n = len(A)
    return [[sum(A[i][l] * B[l][j] for l in range(n) if A[i][l]) for j in range(n)] for i in range(n)]
def lin(n, *pairs):
    out = zero(n)
    for c, X in pairs:
        for i in range(n):
            for j in range(n):
                if X[i][j]: out[i][j] += F(c) * X[i][j]
    return out
def comm(A, B): n = len(A); return lin(n, (1, mm(A, B)), (-1, mm(B, A)))
def trprod(A, B): n = len(A); return sum(A[i][j] * B[j][i] for i in range(n) for j in range(n) if A[i][j])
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
    n = len(B[0])
    Gi = inv([[trprod(A, C) for C in B] for A in B])
    return [lin(n, *[(Gi[a][b], B[b]) for b in range(len(B)) if Gi[a][b]]) for a in range(len(B))]
def tensor(B, D):
    n = len(B[0]); C = {}
    for M, Md in zip(B, D):
        nz = [(z, u, M[z][u]) for z in range(n) for u in range(n) if M[z][u]]
        for x in range(n):
            for y in range(n):
                d = Md[x][y]
                if d:
                    for z, u, c in nz:
                        k = (x, y, z, u); C[k] = C.get(k, 0) + d * c
    return {k: v for k, v in C.items() if v}
def cas(B): return tensor(B, dual(B))
def ptensor(P, Q):
    """P (x) Q + Q (x) P for diagonal projectors given as index sets (once if equal)"""
    C = {}
    for x in P:
        for z in Q:
            C[(x, x, z, z)] = C.get((x, x, z, z), 0) + F(1)
    if P is not Q:
        for x in Q:
            for z in P:
                C[(x, x, z, z)] = C.get((x, x, z, z), 0) + F(1)
    return C
def A_of(C):
    A = {}
    for (a, c, b, d), v in C.items():
        A[(a, b, c, d)] = A.get((a, b, c, d), 0) + v
        A[(a, b, d, c)] = A.get((a, b, d, c), 0) - v
    return {k: v for k, v in A.items() if v}
def K_of(C, n):
    K = zero(n)
    for (x, y, z, u), v in C.items():
        if y == z: K[x][u] += v
    return K
def lam(B, X=None):
    D = dual(B); n = len(B[0]); X = X or B[0]
    acc = zero(n)
    for M, Md in zip(B, D): acc = lin(n, (1, acc), (1, comm(Md, comm(M, X))))
    vals = {acc[i][j] / X[i][j] for i in range(n) for j in range(n) if X[i][j]}
    ok = all(acc[i][j] == 0 for i in range(n) for j in range(n) if not X[i][j])
    return vals.pop() if len(vals) == 1 and ok else None
def nullspace(rows, m):
    """rows: list of length-m lists. returns basis of {k : rows k = 0}"""
    R = [list(r) for r in rows]; piv = []; r = 0
    for c in range(m):
        p = next((i for i in range(r, len(R)) if R[i][c] != 0), None)
        if p is None: continue
        R[r], R[p] = R[p], R[r]
        pv = R[r][c]; R[r] = [x / pv for x in R[r]]
        for i in range(len(R)):
            if i != r and R[i][c] != 0:
                f = R[i][c]; R[i] = [x - f * y for x, y in zip(R[i], R[r])]
        piv.append(c); r += 1
    free = [c for c in range(m) if c not in piv]
    out = []
    for fc in free:
        v = [F(0)] * m; v[fc] = F(1)
        for i, pc in enumerate(piv): v[pc] = -R[i][fc]
        out.append(v)
    return out
def solve(tensors):
    As = [A_of(C) for C in tensors]
    keys = set().union(*[set(A) for A in As])
    rows = {tuple(A.get(k, F(0)) for A in As) for k in keys}
    return nullspace([list(r) for r in rows], len(tensors))

if __name__ == "__main__":
    # ---------------- small cases
    def E(n, a, b): M = zero(n); M[a][b] = F(1); return M
    for n in (2, 3):
        su = [E(n, a, b) for a in range(n) for b in range(n) if a != b] + [lin(n, (1, E(n, a, a)), (-1, E(n, a + 1, a + 1))) for a in range(n - 1)]
        sol = solve([cas(su), cas([one(n)])])
        print("gl(%d): lambda" % n, lam(su), "solutions", sol, "expected ratio", F(1, 2) * (2 + lam(su)))
    # so(3) on C^3
    so3 = [lin(3, (1, E(3, a, b)), (-1, E(3, b, a))) for a in range(3) for b in range(a + 1, 3)]
    print("so(3)+1 on C^3: lambda", lam(so3), "solutions", solve([cas(so3), cas([one(3)])]))
    # su(2) on Sym^3 (dim 4): e, f, h
    e = zero(4); f = zero(4); h = zero(4)
    for i in range(3): e[i][i + 1] = F(i + 1); f[i + 1][i] = F(3 - i)
    for i in range(4): h[i][i] = F(3 - 2 * i)
    assert comm(e, f) == h
    print("su(2)+1 on Sym^3: lambda", lam([e, f, h]), "solutions", solve([cas([e, f, h]), cas([one(4)])]))
    # su(2)+su(2)+1 on 2x2
    def kron(A, B):
        n = len(A) * len(B); M = zero(n)
        for i in range(len(A)):
            for j in range(len(A)):
                for k in range(len(B)):
                    for l in range(len(B)):
                        M[i * len(B) + k][j * len(B) + l] = A[i][j] * B[k][l]
        return M
    s2 = [E(2, 0, 1), E(2, 1, 0), lin(2, (1, E(2, 0, 0)), (-1, E(2, 1, 1)))]
    L = [kron(X, one(2)) for X in s2]; R = [kron(one(2), X) for X in s2]
    print("su2+su2+1 on 2x2: lambdas", lam(L), lam(R), "solutions", solve([cas(L), cas(R), cas([one(4)])]))
    # su(2)+su(3)+1 on 2x3
    s3 = [E(3, a, b) for a in range(3) for b in range(3) if a != b] + [lin(3, (1, E(3, a, a)), (-1, E(3, a + 1, a + 1))) for a in range(2)]
    L = [kron(X, one(3)) for X in s2]; R = [kron(one(2), X) for X in s3]
    print("su2+su3+1 on 2x3: lambdas", lam(L), lam(R), "solutions", solve([cas(L), cas(R), cas([one(6)])]))

    # ---------------- the sixteen channels
    NM = 5
    CH = sorted([S for S in range(1 << NM) if fock.popcount(S) % 2 == 0], key=lambda S: (fock.popcount(S), S))
    POS = {S: i for i, S in enumerate(CH)}
    def bil(kind, a, b):
        M = zero(16)
        for j, S in enumerate(CH):
            v = {S: F(1)}
            if kind == "ab": w = fock.cre_on(a, fock.ann_on(b, v))
            elif kind == "cc": w = fock.cre_on(a, fock.cre_on(b, v))
            else: w = fock.ann_on(a, fock.ann_on(b, v))
            for T, c in w.items(): M[POS[T]][j] += c
        return M
    def allbil(modes):
        g = []
        for a in modes:
            for b in modes:
                M = bil("ab", a, b)
                if a == b: M = lin(16, (1, M), (F(-1, 2), one(16)))
                g.append(M)
        for a in modes:
            for b in modes:
                if a < b: g.append(bil("cc", a, b)); g.append(bil("aa", a, b))
        return g
    def sl(modes):
        g = [bil("ab", a, b) for a in modes for b in modes if a != b]
        g += [lin(16, (1, bil("ab", modes[i], modes[i])), (-1, bil("ab", modes[i + 1], modes[i + 1]))) for i in range(len(modes) - 1)]
        return g
    slot, pair = (0, 1), (2, 3, 4)
    def classes(key):
        d = {}
        for S in CH: d.setdefault(key(S), []).append(POS[S])
        return [d[k] for k in sorted(d)]
    nslot = lambda S: fock.popcount(S & 3); npair = lambda S: fock.popcount(S >> 2)
    def family(name, ideals, projs):
        tens = [cas(B) for B in ideals]
        labels = ["ideal%d(dim %d)" % (i, len(B)) for i, B in enumerate(ideals)]
        for i in range(len(projs)):
            for j in range(i, len(projs)):
                tens.append(ptensor(projs[i], projs[j])); labels.append("P%dxP%d" % (len(projs[i]), len(projs[j])) + ("" if i != j else "(same)"))
        sol = solve(tens)
        print("\n%s: ideals %s lambdas %s, multiplets %s" % (name, [len(B) for B in ideals], [str(lam(B)) for B in ideals], [len(p) for p in projs]))
        print("  unknowns %d, solution space dimension %d" % (len(tens), len(sol)))
        for v in sol:
            print("   ", {labels[i]: str(c) for i, c in enumerate(v) if c})
        # check trace-orthogonality and that ideals commute
        return sol
    family("gl(16)", [[ [[F(int((i, j) == (a, b))) for j in range(16)] for i in range(16)] for a in range(16) for b in range(16) if a != b] +
                      [[[F(int(i == j == a)) - F(int(i == j == a + 1)) for j in range(16)] for i in range(16)] for a in range(15)]], [list(range(16))])
    family("so(10)", [allbil(range(5))], [list(range(16))])
    family("su(5)", [sl((0, 1, 2, 3, 4))], classes(lambda S: fock.popcount(S)))
    family("Pati-Salam so(6)+so(4)", [allbil(pair), allbil(slot)], classes(lambda S: nslot(S) % 2))
    # so(4) = su(2)_L + su(2)_R : L = number-conserving slot bilinears, R = pair-creating ones
    suL = sl(slot)
    suR = [bil("cc", 0, 1), bil("aa", 0, 1), lin(16, (1, bil("ab", 0, 0)), (1, bil("ab", 1, 1)), (-1, one(16)))]
    assert all(comm(X, Y) == zero(16) for X in suL for Y in suR)
    family("Pati-Salam su(4)+su(2)L+su(2)R", [allbil(pair), suL, suR], classes(lambda S: nslot(S) % 2))
    family("left-right su(3)+su(2)L+su(2)R", [sl(pair), suL, suR], classes(lambda S: (nslot(S) % 2, npair(S))))
    family("Standard Model su(3)+su(2)", [sl(pair), suL], classes(lambda S: (nslot(S), npair(S))))
