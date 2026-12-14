import sys, time, itertools
sys.path.insert(0, '/home/claude/zero-divisors/lib')
sys.path.insert(0, '.')
from fractions import Fraction as F
import tp_premise
tp_premise.configure('/home/claude/zero-divisors/store')
import check as C
import GA
t = time.time()
four = C.Four()
print('Four()', time.time() - t)
print('L subsets', [four.subsets[i] for i in four.L], 'Lp', [four.subsets[i] for i in four.Lp])
n = 4
# candidates: for each pair (i,j) which of w_k (kind 0), v_k (kind 1), k=0..2 kills both basis vectors
cand = {}
for i, j in itertools.combinations(range(n), 2):
    for kind in (0, 1):
        for k in range(3):
            plus = [F(0)] * 4; minus = [F(0)] * 4
            plus[k] = F(1, 2); minus[k] = F(1, 2) if kind else F(-1, 2)
            y = four.vec_matrix(plus, minus)
            unit = [[int(a == b) for b in range(n)] for a in range(n)]
            if not any(C.apply(y, four.in_L(unit[i]))) and not any(C.apply(y, four.in_L(unit[j]))):
                cand[(i, j)] = (kind, k)
print(cand)
keys = sorted(cand)
for signs in itertools.product((1, -1), repeat=5):
    table = {keys[0]: cand[keys[0]] + (1,)}
    for key, s in zip(keys[1:], signs):
        table[key] = cand[key] + (s,)
    C.KLEIN = table
    if C.klein_identity_failures(four) == 0:
        print('OK', table)
