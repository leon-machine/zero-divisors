"""A4 (T1): the mod-2 lower bound ht(w1) on a Cartesian product of projective walls, dying line L1 (x) L2.
H*(RP^a x RP^b; F2) = F2[x1,x2]/(x1^{a+1}, x2^{b+1}); w1(L1 (x) L2) = x1 + x2. ht = least j with (x1+x2)^j = 0.
Single projective wall RP^a with tautological line: ht = a + 1 = k (stored: synthesis.wall-rung-count-is-height-of-dying-line-class)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
from math import comb
import GA

def ht_sum(a, b):
    j = 1
    while True:
        nonzero = any(comb(j, i) % 2 == 1 for i in range(max(0, j - b), min(a, j) + 1))
        if not nonzero:
            return j
        j += 1

tab = {}
for a in range(1, 9):
    for b in range(1, 9):
        tab[(a, b)] = ht_sum(a, b)
print("ht(x1+x2) on RP^a x RP^b (rows a=1..8, cols b=1..8); single-factor heights are a+1, b+1")
for a in range(1, 9):
    print(a, [tab[(a, b)] for b in range(1, 9)])
GA.check("RP^1 x RP^1: ht = 2 = max(2,2) < 4", tab[(1, 1)] == 2)
GA.check("RP^2 x RP^2: ht = 4, strictly between max 3 and sum 6", tab[(2, 2)] == 4)
add = [(a, b) for (a, b), h in tab.items() if h == (a + 1) + (b + 1) - 1]
mx = [(a, b) for (a, b), h in tab.items() if h == max(a, b) + 1]
print("cases equal to ht1+ht2-1 (the binomial ceiling):", add)
print("cases equal to max(ht1,ht2):", mx)
GA.check("never additive (ht1+ht2)", all(h < a + b + 2 for (a, b), h in tab.items()))
print("FAILURES", GA.FAILURES)
