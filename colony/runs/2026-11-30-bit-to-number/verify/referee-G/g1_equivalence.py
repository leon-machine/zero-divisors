"""Referee G, script 1: clauses (i) and (ii) on examples of my own (not the sixteen, not the
entity's four families).  Exact rational arithmetic (fractions), my own code, no store imports.

g_C = V* + f + V with [X,Y]=XY-YX, [X,s]=Xs, [X,t*]=-t*X, [s,t*]=D_C(s,t*)=sum c^{AB}(t* M_A s) M_B.
For each family: solve A_{C_kappa}=0 exactly, test Jacobi on every basis triple for the solution and
for perturbed kappa, compute the Killing form, K_C, central sum.
"""
from fractions import Fraction as F
import itertools, sys

def zeros(n, m=None):
    m = n if m is None else m
    return [[F(0)] * m for _ in range(n)]

def E(n, a, b):
    M = zeros(n); M[a][b] = F(1); return M

def mm(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum((A[i][k] * B[k][j] for k in range(m) if A[i][k]), F(0)) for j in range(p)] for i in range(n)]

def add(*terms):
    n = len(terms[0][1]); R = zeros(n)
    for c, M in terms:
        for i in range(n):
            for j in range(n):
                R[i][j] += c * M[i][j]
    return R

def comm(A, B):
    return add((1, mm(A, B)), (-1, mm(B, A)))

def tr(A):
    return sum((A[i][i] for i in range(len(A))), F(0))

def inv(G):
    n = len(G); A = [row[:] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(G)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]; A[c] = [x / piv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]

def nullspace(rows, m):
    rows = [r[:] for r in rows if any(r)]
    piv = []; R = []
    for r in rows:
        r = r[:]
        for (c, pr) in zip(piv, R):
            if r[c]:
                f = r[c]; r = [x - f * y for x, y in zip(r, pr)]
        nz = [i for i in range(m) if r[i]]
        if not nz: continue
        c = nz[0]; r = [x / r[c] for x in r]
        for k in range(len(R)):
            if R[k][c]:
                f = R[k][c]; R[k] = [x - f * y for x, y in zip(R[k], r)]
        piv.append(c); R.append(r)
    free = [i for i in range(m) if i not in piv]
    basis = []
    for fcol in free:
        v = [F(0)] * m; v[fcol] = F(1)
        for c, r in zip(piv, R):
            v[c] = -r[fcol]
        basis.append(v)
    return basis

class Family:
    def __init__(self, n, ideals):
        self.n = n; self.ideals = ideals
        self.basis = [M for I in ideals for M in I]
        self.G = [[tr(mm(A, B)) for B in self.basis] for A in self.basis]
        self.Gi = inv(self.G)
        self.dim = len(self.basis)

    def coords(self, Z):
        b = [tr(mm(A, Z)) for A in self.basis]
        return [sum((self.Gi[i][j] * b[j] for j in range(self.dim)), F(0)) for i in range(self.dim)]

    def casimir_entries(self, i):
        """C_i entries C[x][y][z][u] = sum_{A,B in ideal i} (G_i^{-1})_{AB} (M_A)_{xy} (M_B)_{zu}"""
        I = self.ideals[i]; Gi = inv([[tr(mm(A, B)) for B in I] for A in I]); n = self.n
        C = {}
        for a, A in enumerate(I):
            for b, B in enumerate(I):
                if Gi[a][b] == 0: continue
                for x, y in itertools.product(range(n), repeat=2):
                    if A[x][y] == 0: continue
                    for z, u in itertools.product(range(n), repeat=2):
                        if B[z][u]:
                            k = (x, y, z, u); C[k] = C.get(k, F(0)) + Gi[a][b] * A[x][y] * B[z][u]
        return C

def A_of(C, n):
    g = lambda k: C.get(k, F(0))
    return {(a, b, c, d): g((a, c, b, d)) - g((a, d, b, c))
            for a, b, c, d in itertools.product(range(n), repeat=4)}

def K_of(C, n):
    return [[sum((C.get((x, y, y, u), F(0)) for y in range(n)), F(0)) for u in range(n)] for x in range(n)]

def combo(Cs, kap):
    R = {}
    for C, k in zip(Cs, kap):
        for key, v in C.items():
            R[key] = R.get(key, F(0)) + k * v
    return R

def solve_kappa(fam):
    n = fam.n; Cs = [fam.casimir_entries(i) for i in range(len(fam.ideals))]
    As = [A_of(C, n) for C in Cs]
    keys = list(As[0].keys())
    rows = [[A[k] for A in As] for k in keys]
    return Cs, nullspace(rows, len(Cs))

class Algebra:
    """g_C; vectors are lists of length n + dim f + n: (t* coords, f coords, s coords)."""
    def __init__(self, fam, C):
        self.f = fam; self.C = C; n = fam.n; d = fam.dim
        self.N = 2 * n + d
        # D(e_x, e_t*) as f-coordinates: matrix with (w,u) entry C_{tx,wu}
        self.D = {}
        for x in range(n):
            for t in range(n):
                M = [[C.get((t, x, w, u), F(0)) for u in range(n)] for w in range(n)]
                self.D[(x, t)] = fam.coords(M)
                # check D lies in f
                back = add(*[(c, B) for c, B in zip(self.D[(x, t)], fam.basis)]) if any(self.D[(x, t)]) else zeros(n)
                assert back == M, "D_C(s,t*) not in f"

    def split(self, v):
        n, d = self.f.n, self.f.dim
        return v[:n], v[n:n + d], v[n + d:]

    def mat(self, fc):
        return add(*[(c, B) for c, B in zip(fc, self.f.basis)]) if any(fc) else zeros(self.f.n)

    def br(self, u, v):
        n, d = self.f.n, self.f.dim
        t1, X1, s1 = self.split(u); t2, X2, s2 = self.split(v)
        M1, M2 = self.mat(X1), self.mat(X2)
        out_t = [F(0)] * n; out_f = [F(0)] * d; out_s = [F(0)] * n
        # f,f
        if any(X1) and any(X2):
            out_f = [a + b for a, b in zip(out_f, self.f.coords(comm(M1, M2)))]
        # [X1, s2] = X1 s2 ; [s1, X2] = -X2 s1
        for i in range(n):
            out_s[i] += sum((M1[i][j] * s2[j] for j in range(n)), F(0)) - sum((M2[i][j] * s1[j] for j in range(n)), F(0))
        # [X1, t2] = -t2 X1 ; [t1, X2] = t1 X2
        for j in range(n):
            out_t[j] += -sum((t2[i] * M1[i][j] for i in range(n)), F(0)) + sum((t1[i] * M2[i][j] for i in range(n)), F(0))
        # [s1, t2] = D(s1, t2) ; [t1, s2] = -D(s2, t1)
        for x in range(n):
            for t in range(n):
                c = s1[x] * t2[t] - s2[x] * t1[t]
                if c:
                    out_f = [a + c * b for a, b in zip(out_f, self.D[(x, t)])]
        return out_t + out_f + out_s

    def unit(self, i):
        v = [F(0)] * self.N; v[i] = F(1); return v

    def jacobi_failures(self):
        N = self.N; bad = 0; U = [self.unit(i) for i in range(N)]
        B = [[None] * N for _ in range(N)]
        for i in range(N):
            for j in range(N):
                B[i][j] = self.br(U[i], U[j])
        for i, j, k in itertools.combinations(range(N), 3):
            s = [a + b + c for a, b, c in zip(self.br(B[i][j], U[k]), self.br(B[j][k], U[i]), self.br(B[k][i], U[j]))]
            if any(s): bad += 1
        return bad

    def ad(self, v):
        cols = [self.br(v, self.unit(j)) for j in range(self.N)]
        return [[cols[j][i] for j in range(self.N)] for i in range(self.N)]

    def killing(self, u, v):
        return tr(mm(self.ad(u), self.ad(v)))


def run(name, n, ideals, expect_pass, extra_bad=True):
    fam = Family(n, ideals)
    Cs, sols = solve_kappa(fam)
    lam = []
    for I in ideals:
        Gi = inv([[tr(mm(A, B)) for B in I] for A in I])
        dual = [add(*[(Gi[a][b], I[b]) for b in range(len(I))]) for a in range(len(I))]
        X = I[0]
        acc = add(*[(1, comm(Md, comm(M, X))) for M, Md in zip(I, dual)])
        # lambda: acc = lam X
        idx = next((i, j) for i in range(n) for j in range(n) if X[i][j])
        l = acc[idx[0]][idx[1]] / X[idx[0]][idx[1]]
        assert acc == add((l, X)), "Casimir not scalar on ideal"
        lam.append(l)
    print(f"== {name}: n={n}, dim f={fam.dim}, lambda={[str(l) for l in lam]}, solution space dim={len(sols)}")
    has_one = any(len(I) == 1 and I[0] == add((1, add(*[(1, E(n, i, i)) for i in range(n)]))) for I in ideals)
    if expect_pass:
        assert len(sols) == 1, sols
        s = sols[0]
        sig = [F(1) / (2 + l) for l in lam]
        r = s[-1] / sig[-1]
        assert all(si == r * gi for si, gi in zip(s, sig)), (s, sig)
        C = combo(Cs, sig)
        assert all(v == 0 for v in A_of(C, n).values())
        K = K_of(C, n)
        assert K == add((F(1, 2), add(*[(1, E(n, i, i)) for i in range(n)]))), "K != 1/2"
        csum = sum((2 * len(I) / (2 + l) for I, l in zip(ideals, lam)), F(0))
        assert csum == n
        g = Algebra(fam, C)
        jf = g.jacobi_failures()
        assert jf == 0
        # Killing form on each ideal = (2+lam) tr ; on (s, t*) = t* s
        off = n
        for I, l in zip(ideals, lam):
            for a in range(len(I)):
                for b in range(len(I)):
                    u = g.unit(off + a); v = g.unit(off + b)
                    assert g.killing(u, v) == (2 + l) * tr(mm(I[a], I[b]))
            off += len(I)
        for x in range(n):
            for t in range(n):
                assert g.killing(g.unit(n + fam.dim + x), g.unit(t)) == (1 if x == t else 0)
        # Killing nondegenerate (dimension of a semisimple algebra)
        Bm = [[g.killing(g.unit(i), g.unit(j)) for j in range(g.N)] for i in range(g.N)]
        rank = g.N - len(nullspace(Bm, g.N))
        print(f"   sigma={[str(x) for x in sig]} A=0, K=1/2, central sum={csum}=n, Jacobi failures 0 on all triples,"
              f" Killing=(2+lam)tr and t*s, dim g={g.N}, rank of Killing={rank}")
        # perturbation: off-Sugawara ratio (if more than one ideal) must fail Jacobi
        if len(ideals) > 1:
            bad = sig[:]; bad[0] = bad[0] * 2
            gb = Algebra(fam, combo(Cs, bad))
            print(f"   perturbed kappa {[str(x) for x in bad]}: Jacobi failures {gb.jacobi_failures()}")
        return True
    else:
        assert sols == [], sols
        sig = [F(1) / (2 + l) for l in lam]
        C = combo(Cs, sig)
        nzA = sum(1 for v in A_of(C, n).values() if v)
        g = Algebra(fam, C)
        jf = g.jacobi_failures()
        assert nzA > 0 and jf > 0
        K = K_of(C, n)
        print(f"   no solution; at sigma: nonzero A entries {nzA}, Jacobi failures {jf}, K diag={K[0][0]}"
              f" (central sum {sum((2*len(I)/(2+l) for I,l in zip(ideals,lam)),F(0))} vs n={n})")
        return False


def one(n):
    return add(*[(1, E(n, i, i)) for i in range(n)])

def so(n):
    return [add((1, E(n, a, b)), (-1, E(n, b, a))) for a in range(n) for b in range(a + 1, n)]

def sl(n):
    B = [E(n, a, b) for a in range(n) for b in range(n) if a != b]
    B += [add((1, E(n, a, a)), (-1, E(n, a + 1, a + 1))) for a in range(n - 1)]
    return B

def sp4():
    n = 4; Om = add((1, E(4, 0, 2)), (1, E(4, 1, 3)), (-1, E(4, 2, 0)), (-1, E(4, 3, 1)))
    out = []
    for a in range(4):
        for b in range(a, 4):
            S = add((1, E(4, a, b)), (1, E(4, b, a))) if a != b else E(4, a, a)
            X = mm(Om, S)
            Om_ok = add((1, mm([list(r) for r in zip(*X)], Om)), (1, mm(Om, X)))
            assert Om_ok == zeros(4)
            out.append(X)
    return out

def kron(A, B):
    n, m = len(A), len(B)
    return [[A[i // m][j // m] * B[i % m][j % m] for j in range(n * m)] for i in range(n * m)]

if __name__ == "__main__":
    # 1. so(5) + 1 on C^5: complex grading of so(7) (Hermitian symmetric so(7)/so(5)xso(2)); dim 5+10+1+5 = 21
    run("so(5)+1 on C^5", 5, [so(5), [one(5)]], True)
    # 2. sp(4) + 1 on C^4: not the isotropy of a Hermitian symmetric space; must fail
    run("sp(4)+1 on C^4", 4, [sp4(), [one(4)]], False)
    # 3. sl(2)+sl(3)+1 on C^2 (x) C^3: s(u(2)+u(3)) in su(5); dim 6+3+8+1+6 = 24
    I2, I3 = one(2), one(3)
    run("sl(2)+sl(3)+1 on C^2xC^3", 6, [[kron(X, I3) for X in sl(2)], [kron(I2, Y) for Y in sl(3)], [one(6)]], True)
    # 4. sl(2)+sl(2) on C^2 (x) C^2 without the number generator: must have no solution; with it, so(6)
    run("sl(2)+sl(2) on C^2xC^2 (no number)", 4, [[kron(X, I2) for X in sl(2)], [kron(I2, Y) for Y in sl(2)]], False)
    run("sl(2)+sl(2)+1 on C^2xC^2", 4, [[kron(X, I2) for X in sl(2)], [kron(I2, Y) for Y in sl(2)], [one(4)]], True)
    # 5. sl(3) alone on C^3 (no number): fails; gl(3) = sl(3)+1 passes (su(4))
    run("sl(3) on C^3 (no number)", 3, [sl(3)], False)
    run("sl(3)+1 on C^3", 3, [sl(3), [one(3)]], True)
    # 6. (i) beyond (ii): f = sl(2) on C^2 + torus span(P1, P2) on C^2 + C^1, general invariant tensor
    n = 3; P1 = add((1, E(3, 0, 0)), (1, E(3, 1, 1))); P2 = E(3, 2, 2)
    s2 = [add(*[(X[i][j], E(3, i, j)) for i in range(2) for j in range(2)]) for X in sl(2)]
    fam = Family(3, [s2, [P1, P2]])
    Cs = [fam.casimir_entries(0)]
    def pt(P, Q):
        C = {}
        for x, y, z, u in itertools.product(range(3), repeat=4):
            v = P[x][y] * Q[z][u] + Q[x][y] * P[z][u]
            if v: C[(x, y, z, u)] = v
        return C
    Cs += [{k: v / 2 for k, v in pt(P1, P1).items()}, pt(P1, P2), {k: v / 2 for k, v in pt(P2, P2).items()}]
    As = [A_of(C, 3) for C in Cs]
    sols = nullspace([[A[k] for A in As] for k in As[0]], 4)
    print(f"== (i) only: sl(2)+torus on C^2+C^1, 4 unknowns, solution space dim {len(sols)}: {[[str(x) for x in s] for s in sols]}")
    import random
    random.seed(1)
    for trial in range(4):
        kap = [F(random.randint(-3, 3), random.randint(1, 3)) for _ in range(4)]
        C = combo(Cs, kap)
        Aval = any(v for v in A_of(C, 3).values())
        jf = Algebra(fam, C).jacobi_failures()
        assert (jf == 0) == (not Aval)
        print(f"   random kappa {[str(x) for x in kap]}: A=0? {not Aval}; Jacobi failures {jf}")
    for s in sols:
        C = combo(Cs, s)
        assert not any(A_of(C, 3).values()) and Algebra(fam, C).jacobi_failures() == 0
    print("   on the solution basis: A=0 and Jacobi holds; elsewhere A!=0 and Jacobi fails (both directions)")
    print("ALL OK")
