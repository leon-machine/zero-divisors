"""Positive control for the KB4 test: P of pure-trace type (x wedge-product with the identity) must give a
Theta in the span of the ansatz."""
from s4_cubic import *

def theta_trace_type(X, p):
    pv = vec(p)
    def P(B):
        # P(a^b) = x(a)^b + a^x(b), extended linearly: on a bivector B = sum over frame pairs
        out = {}
        for i in range(4):
            for j in range(i + 1, 4):
                # coefficient of e_i^e_j in B: B . (e^j ^ e^i)
                cf = bsc(B, wedge(REC[j], REC[i]))
                if cf:
                    out = add(out, scal(cf, add(wedge(apply(X, E[i]), E[j]), wedge(E[i], apply(X, E[j])))))
        return out
    M = [[F(0)] * 4 for _ in range(4)]
    for m in range(4):
        for n in range(4):
            M[m][n] = bsc(wedge(pv, REC[m]), P(wedge(pv, REC[n])))
    return M

rowsA, rhs = [], []
for (k1, e1, k2, e2) in samples[:12]:
    p = [k1[i] + k2[i] for i in range(4)]
    st = structures(k1, e1, k2, e2)
    X = madd(st[11], st[10], 2)     # s^2 M + 2 s C1 eps2 : a local quadratic field
    Th = theta_trace_type(X, p)
    assert all(Th[m][n] == Th[n][m] for m in range(4) for n in range(4)) and mapvec(Th, p) == [0, 0, 0, 0]
    Est = [flat(einstein(q, p)) for q in st]
    for r in range(16):
        rowsA.append([Est[i][r] for i in range(21)])
        rhs.append(Th[r // 4][r % 4])
rA = rank(rowsA); rAb = rank([rowsA[i] + [rhs[i]] for i in range(len(rhs))])
print("control: rank", rA, "augmented", rAb, "consistent:", rA == rAb, " nonzero:", any(rhs))
