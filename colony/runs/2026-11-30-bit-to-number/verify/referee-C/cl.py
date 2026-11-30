"""Referee C: independent Clifford arithmetic (no GA.py, no store formulas).
Blade products by explicit bubble sort of generator words; squares of generators from a sign list.
Elements are dicts {mask: Fraction}. Generator i is bit i; negative generators are the LAST q (as stored)
unless a custom sign list is given."""
from fractions import Fraction as F
from functools import lru_cache

def gens_of(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]

def word_product(word, sq):
    """reduce a word of generator indices to (sign, mask) by bubble sort and contraction"""
    w = list(word); sign = 1
    changed = True
    while changed:
        changed = False
        for k in range(len(w) - 1):
            if w[k] > w[k + 1]:
                w[k], w[k + 1] = w[k + 1], w[k]; sign = -sign; changed = True
            elif w[k] == w[k + 1]:
                sign *= sq[w[k]]; del w[k:k + 2]; changed = True; break
    m = 0
    for g in w: m |= 1 << g
    return sign, m

class Alg:
    def __init__(self, sq):
        self.sq = list(sq); self.n = len(sq)
        N = 1 << self.n
        self.tab = [[word_product(gens_of(a) + gens_of(b), self.sq) for b in range(N)] for a in range(N)]
    def mul(self, x, y, mod=None):
        out = {}
        for a, ca in x.items():
            row = self.tab[a]
            for b, cb in y.items():
                s, m = row[b]
                out[m] = out.get(m, 0) + s * ca * cb
        if mod is not None:
            out = {k: v % mod for k, v in out.items()}
        return {k: v for k, v in out.items() if v != 0}
    def blade(self, m): return {m: F(1)}
    def sqsign(self, m): return self.tab[m][m][0]
    def commute(self, a, b):
        return self.tab[a][b][0] == self.tab[b][a][0]

def sig(p, q): return Alg([1] * p + [-1] * q)

def add(*xs):
    out = {}
    for x in xs:
        for k, v in x.items(): out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}

def scal(c, x): return {k: c * v for k, v in x.items() if c * v != 0}
