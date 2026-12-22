"""R1 independent recomputation (exact). Route 1: Hurwitz-Radon numbers rho(2^b) by the
8a+2^c rule, d(e) = least 2^b with rho(2^b) >= e. Route 2: exact rank of Cl(0,m) phi for the
proposal's idempotent extended to m = 6, 7 (the check stops at 5). Route 3: mod-2 height of
x_1+...+x_N in Z2[x]/(x^h)^{(x)N} by Lucas (binary digits of j split into N parts each < h)."""
import sys; sys.path.insert(0, 'lib'); sys.path.insert(0, 'colony/runs/2026-12-21-price/verify/R1')
from fractions import Fraction as Fr
import GA
import check as C

def rho(n):
    b = (n & -n).bit_length() - 1      # n = odd * 2^b
    a, c = divmod(b, 4)
    return 8 * a + 2 ** c

def d_hr(e):
    b = 0
    while rho(2 ** b) < e: b += 1
    return 2 ** b

print("d(e) by Hurwitz-Radon, e=2..10:", [d_hr(e) for e in range(2, 11)])
for m in (6, 7):
    ch, f = C.idempotent(m)
    print("m", m, "blades", ch, "exact rank", C.ideal_rank(m, f), "trace", 2**m * f.get((), Fr(0)))

def ht(h, N):
    j = 1
    while True:
        # nonzero iff the set bits of j can be distributed into N bins each of value < h
        bits = [1 << i for i in range(j.bit_length()) if j >> i & 1]
        def place(i, bins):
            if i == len(bits): return True
            for k in range(N):
                if bins[k] + bits[i] < h:
                    bins[k] += bits[i]
                    if place(i + 1, bins): return True
                    bins[k] -= bits[i]
            return False
        if not place(0, [0] * N): return j
        j += 1

for n in (4, 8, 9):
    print("RP^%d: ht(x1+..+xN), N=1..5:" % n, [ht(n + 1, N) for N in range(1, 6)], " d(n+1) =", d_hr(n + 1))
