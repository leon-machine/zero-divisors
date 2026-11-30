"""Referee R: independent Clifford algebra of l modes (bitmask blades, Fractions). No use of GA.py."""
from fractions import Fraction as F

class Cl:
    def __init__(self, l):
        self.l = l; self.n = 2*l
        self.sq = [1 if i % 2 == 0 else -1 for i in range(self.n)]   # e_j at 2j, f_j at 2j+1
    def bmul(self, a, b):
        # sign of reordering e_a e_b: count swaps
        s = 1; x = a >> 1
        while x:
            if bin(x & b).count('1') % 2: pass
            x >>= 1
        # canonical: sign = (-1)^{#pairs (i in a, j in b, i>j)}
        cnt = 0
        for i in range(self.n):
            if a >> i & 1:
                cnt += bin(b & ((1 << i) - 1)).count('1')
        s = -1 if cnt % 2 else 1
        for i in range(self.n):
            if (a >> i & 1) and (b >> i & 1):
                s *= self.sq[i]
        return s, a ^ b
    def mul(self, x, y):
        out = {}
        for a, ca in x.items():
            for b, cb in y.items():
                s, c = self.bmul(a, b)
                out[c] = out.get(c, 0) + s*ca*cb
        return {k: v for k, v in out.items() if v != 0}
    def prod(self, *xs):
        r = {0: F(1)}
        for x in xs: r = self.mul(r, x)
        return r
    def add(self, *terms):
        out = {}
        for c, x in terms:
            for k, v in x.items(): out[k] = out.get(k, 0) + F(c)*v
        return {k: v for k, v in out.items() if v != 0}
    def g(self, i): return {1 << i: F(1)}
    def e(self, j): return self.g(2*j)
    def f(self, j): return self.g(2*j+1)
    def dag(self, x):
        out = {}
        for b, c in x.items():
            k = bin(b).count('1'); s = (-1)**(k*(k-1)//2)
            for i in range(self.n):
                if b >> i & 1: s *= self.sq[i]
            out[b] = s*c
        return out
    def sc(self, x): return x.get(0, F(0))
    def setup_modes(self):
        h = F(1, 2)
        self.v = [self.add((h, self.e(j)), (h, self.f(j))) for j in range(self.l)]
        self.w = [self.add((h, self.e(j)), (-h, self.f(j))) for j in range(self.l)]
        P0 = {0: F(1)}
        for j in range(self.l): P0 = self.prod(P0, self.w[j], self.v[j])
        self.P0 = P0
        self.s = []
        for idx in range(2**self.l):
            x = P0
            for j in reversed(range(self.l)):
                if idx >> j & 1: x = self.prod(self.v[j], x)
            self.s.append(x)
        self.sd = [self.dag(x) for x in self.s]
    def mat(self, x):
        N = 2**self.l; c0 = self.P0[0]
        M = [[None]*N for _ in range(N)]
        for i in range(N):
            for j in range(N):
                y = self.prod(self.sd[i], x, self.s[j])
                m = self.sc(y)/c0
                assert y == {k: m*v for k, v in self.P0.items() if m*v != 0}, (i, j)
                M[i][j] = m
        return M
    def from_mat(self, M):
        N = 2**self.l
        return self.add(*[(M[i][j], self.prod(self.s[i], self.sd[j])) for i in range(N) for j in range(N) if M[i][j] != 0])

def det(rows):
    m = [[F(c) for c in r] for r in rows]; n = len(m); d = F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None: return F(0)
        if p != c: m[c], m[p] = m[p], m[c]; d = -d
        d *= m[c][c]
        for r in range(c+1, n):
            f = m[r][c]/m[c][c]
            if f: m[r] = [a - f*b for a, b in zip(m[r], m[c])]
    return d

def rank(rows):
    m = [[F(c) for c in r] for r in rows]; rk = 0; ncol = len(m[0]) if m else 0
    for c in range(ncol):
        p = next((r for r in range(rk, len(m)) if m[r][c] != 0), None)
        if p is None: continue
        m[rk], m[p] = m[p], m[rk]
        for r in range(len(m)):
            if r != rk and m[r][c] != 0:
                f = m[r][c]/m[rk][c]; m[r] = [a - f*b for a, b in zip(m[r], m[rk])]
        rk += 1
    return rk
