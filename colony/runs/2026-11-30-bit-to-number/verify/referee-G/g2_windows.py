"""Referee G, script 2: the window side of clause (i)/(ii) on my own families, exact.
Fock space of n channels x L levels by Jordan-Wigner, integer sparse matrices (scipy, int64);
rational tensors are scaled by a common denominator, so all comparisons are exact.
Checks: (a) the stored lemma Phi(C) = sum K (2l+1) c*c - Q(A)/2 for random symmetric (non-invariant) C;
(b) passing families: H == sum Phi(C_i)/(2+lam_i) on every vector; (c) off-Sugawara kappa and failing
families: Phi(C) is not a one-body operator (so (c) => (b) is tested in the contrapositive)."""
import itertools, random, sys, math
from fractions import Fraction as F
import numpy as np
import scipy.sparse as sp
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from g1_equivalence import Family, so, sl, sp4, one, kron, combo, A_of, K_of, inv, mm, tr, add, comm

def fock(nm):
    D = 1 << nm
    ops = []
    for a in range(nm):
        rows, cols, vals = [], [], []
        for s in range(D):
            if s >> a & 1:
                sign = -1 if bin(s & ((1 << a) - 1)).count('1') % 2 else 1
                rows.append(s ^ (1 << a)); cols.append(s); vals.append(sign)
        ops.append(sp.csr_matrix((np.array(vals, dtype=np.int64), (rows, cols)), shape=(D, D)))
    return ops

class Window:
    def __init__(self, n, L):
        self.n, self.L = n, L; self.nm = n * L
        self.c = fock(self.nm); self.cd = [x.T.tocsr() for x in self.c]
        self.D = 1 << self.nm
    def i(self, x, k): return x * self.L + k
    def j(self, x, y, m):
        R = sp.csr_matrix((self.D, self.D), dtype=np.int64)
        for k in range(self.L):
            if 0 <= k + m < self.L:
                R = R + self.cd[self.i(x, k)] @ self.c[self.i(y, k + m)]
        return R
    def H2(self):   # 2H, integer
        R = sp.csr_matrix((self.D, self.D), dtype=np.int64)
        for x in range(self.n):
            for k in range(self.L):
                R = R + (2 * k + 1) * (self.cd[self.i(x, k)] @ self.c[self.i(x, k)])
        return R
    def phi(self, Cint):
        """Phi for an integer tensor dict"""
        n, L = self.n, self.L
        J = {}
        def j(x, y, m):
            if (x, y, m) not in J: J[(x, y, m)] = self.j(x, y, m)
            return J[(x, y, m)]
        R = sp.csr_matrix((self.D, self.D), dtype=np.int64)
        for (x, y, z, u), v in Cint.items():
            if not v: continue
            T = j(x, y, 0) @ j(z, u, 0)
            for q in range(1, L):
                T = T + 2 * (j(x, y, -q) @ j(z, u, q))
            R = R + int(v) * T
        return R
    def onebody_part(self, O):
        """matrix o from the one-particle sector, and the operator sum o_ab c*_a c_b (requires O|0>=0 part handled)"""
        vac = O[0, 0]
        R = sp.csr_matrix((self.D, self.D), dtype=np.int64)
        for a in range(self.nm):
            for b in range(self.nm):
                v = O[1 << a, 1 << b] - (vac if a == b else 0)
                if v:
                    R = R + int(v) * (self.cd[a] @ self.c[b])
        return R + vac * sp.identity(self.D, dtype=np.int64, format='csr')
    def is_onebody(self, O):
        return (O - self.onebody_part(O)).count_nonzero() == 0 if hasattr(O, 'count_nonzero') else None

def lcm_den(*vals):
    d = 1
    for v in vals: d = d * v.denominator // math.gcd(d, v.denominator)
    return d

def scaled(C, s):
    out = {}
    for k, v in C.items():
        w = v * s; assert w.denominator == 1; out[k] = int(w)
    return out

def lemma_check(n, L, seed):
    random.seed(seed); W = Window(n, L)
    C = {}
    for x, y, z, u in itertools.product(range(n), repeat=4):
        if (z, u, x, y) in C: C[(x, y, z, u)] = C[(z, u, x, y)]
        else: C[(x, y, z, u)] = F(random.randint(-2, 2))
    lhs = W.phi(scaled(C, 1))
    K = K_of(C, n); A = A_of(C, n)
    rhs2 = sp.csr_matrix((W.D, W.D), dtype=np.int64)   # 2 * rhs
    for x in range(n):
        for u in range(n):
            if K[x][u]:
                for l in range(L):
                    rhs2 = rhs2 + 2 * int(K[x][u]) * (2 * l + 1) * (W.cd[W.i(x, l)] @ W.c[W.i(u, l)])
    # Q(A) over mode quadruples with k_a + k_b = k_c + k_d
    modes = [(x, k) for x in range(n) for k in range(L)]
    Q = sp.csr_matrix((W.D, W.D), dtype=np.int64)
    for al, be, ga, de in itertools.product(modes, repeat=4):
        if al[1] + be[1] != ga[1] + de[1]: continue
        v = A[(al[0], be[0], ga[0], de[0])]
        if v:
            Q = Q + int(v) * (W.cd[W.i(*al)] @ W.cd[W.i(*be)] @ W.c[W.i(*ga)] @ W.c[W.i(*de)])
    rhs2 = rhs2 - Q
    assert (2 * lhs - rhs2).count_nonzero() == 0
    print(f"stored lemma (premise) recomputed: random symmetric C, n={n}, L={L}: exact")

def family_window(name, n, L, ideals, expect):
    fam = Family(n, ideals); W = Window(n, L)
    Cs = [fam.casimir_entries(i) for i in range(len(ideals))]
    lam = []
    for I in ideals:
        Gi = inv([[tr(mm(A, B)) for B in I] for A in I])
        dual = [add(*[(Gi[a][b], I[b]) for b in range(len(I))]) for a in range(len(I))]
        X = I[0]; acc = add(*[(1, comm(Md, comm(M, X))) for M, Md in zip(I, dual)])
        i0 = next((i, j) for i in range(n) for j in range(n) if X[i][j]); lam.append(acc[i0[0]][i0[1]] / X[i0[0]][i0[1]])
    sig = [F(1) / (2 + l) for l in lam]
    C = combo(Cs, sig)
    s = lcm_den(*C.values()); s = s * 2 // math.gcd(s, 2)
    P = W.phi(scaled(C, s))              # s * Phi(C_sigma)
    H2 = W.H2()                          # 2H
    diff = 2 * P - s * H2                # 2s (Phi(C_sigma) - H)
    ob = W.is_onebody(P)
    print(f"== {name}, window n={n}, L={L} (Fock dim {W.D}): Phi(C_sigma)==H on every vector: {diff.count_nonzero() == 0};"
          f" Phi(C_sigma) one-body: {ob}")
    assert (diff.count_nonzero() == 0) == expect and ob == expect
    if expect and len(ideals) > 1:
        bad = sig[:]; bad[0] *= 2
        Cb = combo(Cs, bad); sb = lcm_den(*Cb.values())
        Pb = W.phi(scaled(Cb, sb))
        print(f"   off-Sugawara kappa {[str(x) for x in bad]}: one-body: {W.is_onebody(Pb)}")
        assert not W.is_onebody(Pb)

if __name__ == "__main__":
    lemma_check(2, 3, 7)
    lemma_check(3, 2, 8)
    I2 = one(2)
    family_window("sl(2)+sl(2)+1", 4, 2, [[kron(X, I2) for X in sl(2)], [kron(I2, Y) for Y in sl(2)], [one(4)]], True)
    family_window("sl(2)+sl(2)+1", 4, 3, [[kron(X, I2) for X in sl(2)], [kron(I2, Y) for Y in sl(2)], [one(4)]], True)
    family_window("sl(2)+sl(2) no number", 4, 2, [[kron(X, I2) for X in sl(2)], [kron(I2, Y) for Y in sl(2)]], False)
    family_window("sp(4)+1", 4, 2, [sp4(), [one(4)]], False)
    family_window("sp(4)+1", 4, 1, [sp4(), [one(4)]], False)     # one level suffices for (c) => (b)
    family_window("so(5)+1", 5, 2, [so(5), [one(5)]], True)
    print("ALL OK")
