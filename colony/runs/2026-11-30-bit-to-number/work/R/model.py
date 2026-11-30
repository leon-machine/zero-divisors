"""Two-mode matrix model in the stored matrix units; exact."""
import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations, product
import GA

ONE = GA.sc(F(1))

def clean(x): return {b: c for b, c in x.items() if c != 0}

class Modes:
    def __init__(self, l):
        self.l = l
        self.SQ = tuple([1, -1] * l)
        self.e = [GA.gen(2 * j) for j in range(l)]
        self.f = [GA.gen(2 * j + 1) for j in range(l)]
        self.p = [self.prod(self.f[j], self.e[j]) for j in range(l)]
        h = F(1, 2)
        self.v = [self.lin((h, self.e[j]), (h, self.f[j])) for j in range(l)]
        self.w = [self.lin((h, self.e[j]), (-h, self.f[j])) for j in range(l)]
        P0 = ONE
        for j in range(l):
            P0 = self.prod(P0, self.w[j], self.v[j])
        self.P0 = P0
        # s_S = v_{i1} v_{i2} ... P0 for subsets S in binary order: index = sum 2^j (j in S), product in increasing j
        self.s = []
        for idx in range(2 ** l):
            x = P0
            for j in reversed(range(l)):
                if idx >> j & 1:
                    x = self.prod(self.v[j], x)
            self.s.append(x)
        self.blades = [ONE] + [{tuple(c): F(1)} for r in range(1, 2 * l + 1) for c in combinations(range(2 * l), r)]
    def prod(self, *xs):
        r = ONE
        for x in xs:
            r = GA.mul(r, x, self.SQ)
        return clean(r)
    def lin(self, *terms):
        r = {}
        for c, x in terms:
            r = GA.add(r, GA.scal(F(c), x))
        return clean(r)
    def dsign(self, b):
        g = len(b)
        s = (-1) ** (g * (g - 1) // 2)
        for i in b:
            s *= self.SQ[i]
        return s
    def dagger(self, x):
        return {b: c * self.dsign(b) for b, c in x.items()}
    def mat(self, x):
        n = 2 ** self.l
        c0 = self.P0[()]
        M = [[None] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                y = self.prod(self.dagger(self.s[i]), x, self.s[j])
                # y = m_ij P0
                M[i][j] = y.get((), F(0)) / c0
                assert y == clean(GA.scal(M[i][j], self.P0))
        return M
    def unmat(self, M):
        n = 2 ** self.l
        r = {}
        for i in range(n):
            for j in range(n):
                if M[i][j] != 0:
                    r = GA.add(r, GA.scal(F(M[i][j]), self.prod(self.s[i], self.dagger(self.s[j]))))
        return clean(r)
