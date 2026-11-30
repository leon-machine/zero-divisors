"""R4: the pre-registered integrality comparison (findings section 4). Exact: integers and Fractions; pi and ln 2
bracketed by rationals. A candidate 2^e (or 3) is a hit for a tested quantity T iff lo(T) <= candidate <= hi(T)."""
from fractions import Fraction as F
# record: Lambda in [1.00, 1.35] x 10^-52 m^-2 (the wide pre-registered interval); l_P^2 in m^2
LAM_LO, LAM_HI = F(100, 100) / 10**52, F(135, 100) / 10**52
LP2_LO, LP2_HI = F(26121, 10**4) / 10**70, F(26125, 10**4) / 10**70     # l_P^2 = 2.6123e-70 m^2 bracketed
PI_LO, PI_HI = F(333, 106), F(355, 113)
LN2_LO, LN2_HI = F(6931, 10**4), F(6932, 10**4)
N2_LO, N2_HI = 3 / (LAM_HI * LP2_HI), 3 / (LAM_LO * LP2_LO)
targets = {
    "|J| capacity = pi N^2/ln 2": (PI_LO * N2_LO / LN2_HI, PI_HI * N2_HI / LN2_LO),
    "one-nat count = pi N^2": (PI_LO * N2_LO, PI_HI * N2_HI),
    "area 4 pi N^2": (4 * PI_LO * N2_LO, 4 * PI_HI * N2_HI),
    "N^2": (N2_LO, N2_HI),
}
def isqrt_bounds(lo, hi):
    from math import isqrt  # integer square root only (exact)
    return F(isqrt(int(lo))), F(isqrt(int(hi)) + 1)
targets["N"] = isqrt_bounds(N2_LO, N2_HI)
def lg2_bracket(x):
    n = int(x)
    return n.bit_length() - 1
single = {
    "A base3 pairs": [3, 8, 256, 2**256], "A base3 states": [2**3, 2**8, 2**256], "A base3 algdim": [2**6, 2**16, 2**512],
    "A base2 pairs": [2, 4, 16, 65536, 2**65536], "A base2 algdim": [2**4, 2**8, 2**32, 2**131072],
    "B base3 pairs": [3, 4, 8, 128, 2**127], "B base3 states": [8, 16, 256, 2**128], "B base3 algdim": [2**6, 2**8, 2**16, 2**256],
    "literal pairs": [3],
}
cands = []
for k, xs in single.items():
    for x in xs:
        cands.append((k, x))
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            cands.append((k + " product", xs[i] * xs[j]))
# the next terms 2^(2^256), 2^(2^127 - 1), 2^(2^127), 2^(2^257), 2^(2^128) exceed every target (exponent > 2^100 > 410)
hits = []
for tn, (lo, hi) in targets.items():
    print("%-28s floor(log2 lo) = %d, floor(log2 hi) = %d   [%.4e, %.4e]" % (tn, lg2_bracket(lo), lg2_bracket(hi), float(lo), float(hi)))
    for k, x in cands:
        if lo <= x <= hi:
            hits.append((tn, k, x))
print("candidates:", len(cands), " hits:", hits)
exps = sorted(set(x.bit_length() - 1 for k, x in cands if x & (x - 1) == 0))
print("candidate exponents (powers of two):", [e for e in exps if e < 2000], "... and", [e for e in exps if e >= 2000])
print("whole powers of two inside a target interval:", [(tn, e) for tn, (lo, hi) in targets.items() for e in range(150, 450) if lo <= 2**e <= hi])
