"""A3 (T3): the exterior level of the source's interpolation as the modal occupation of Q fermion modes.
P(b) ~ C(Q,b) x^b (Q independent modes, Boltzmann factor x). Exact ratios; Q-dependence of s."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
from fractions import Fraction as F
from math import comb
import GA

ok = True
for Q in range(2, 13):
    for b in range(0, Q):
        # dimension ratio of neighbouring exterior powers = grand-canonical odds ratio / x
        ok = ok and F(comb(Q, b + 1), comb(Q, b)) == F(Q - b, b + 1)
GA.check("C(Q,b+1)/C(Q,b) = (Q-b)/(b+1) for Q <= 12", ok)

def modal(Q, x):
    w = [comb(Q, b) * x ** b for b in range(Q + 1)]
    m = max(w); return [b for b in range(Q + 1) if w[b] == m]

# x = Q^{-s} with s = 1/2 needs Q a square; s = 1 gives x = 1/Q.
rows = []
for Q, s_num, s_den in [(4, 1, 2), (9, 1, 2), (16, 1, 2), (64, 1, 2), (8, 1, 3), (64, 1, 3), (64, 2, 3), (16, 1, 1)]:
    r = round(Q ** (F(s_num, s_den)))  # Q^s exact integer for the chosen Q
    GA.check(f"Q={Q}, s={s_num}/{s_den}: Q^s = {r} is exact", F(r) ** s_den == F(Q) ** s_num)
    x = F(1, r)
    their_b = Q // r if s_num else Q // 2  # floor(Q^{1-s})
    mb = modal(Q, x)
    rows.append((Q, f"{s_num}/{s_den}", their_b, mb, F(Q - their_b, their_b + 1), r))
for row in rows:
    print("Q=%d s=%s: source level b=floor(Q^(1-s))=%d, modal occupation at x=Q^-s: %s, ratio (Q-b)/(b+1)=%s vs Q^s=%d" % row)
# fixed physical Boltzmann factor x = 1/2, Q = 2^j: Q^s = 1/x forces s = 1/j exactly
for j in range(1, 7):
    Q = 2 ** j
    GA.check(f"Q=2^{j}: Q^(1/{j}) = 2 = 1/x", F(Q) == F(2) ** j)
print("fixed x = 1/2: s(Q=2^j) = 1/j -> 0; the source's s in (0,1] needs x = Q^-s -> 0 (filling b/Q ~ Q^-s -> 0)")
print("FAILURES", GA.FAILURES)
