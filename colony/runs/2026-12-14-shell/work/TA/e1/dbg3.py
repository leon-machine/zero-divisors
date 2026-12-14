import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import tp_premise; tp_premise.configure('/home/claude/zero-divisors/store')
from check import *
CS = conformal_spinors(); L0 = ker6(CS, [N0])
for co in [(1, 0, 0, 0), (0, 1, 0, 0), (1, 1, 0, 0), (1, 2, 0, -1), (1, 0, 0, 1), (1, -1, 0, 0), (2, 1, 1, 0), (1, 3, -2, 1),(1,0,1,0),(0,1,0,1)]:
    u = add(*[scal(x, b) for x, b in zip(co, L0) if x != 0])
    cols = [comp6(m6(E6[i], u)) for i in range(6)]
    rows = [r for r in ([cols[j][i] for j in range(6)] for i in range(len(BL6))) if any(r)]
    ker = [list(v) for v in GA.field_kernel(rows)]
    sp4 = [v[:4] for v in ker if any(v[:4])]
    print(co, tuple(str(x / sp4[0][0]) for x in sp4[0]))
