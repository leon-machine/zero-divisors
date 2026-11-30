import sys; sys.path.insert(0, 'colony/runs/2026-11-30-einstein-routes/work/PA')
import s2
from s2 import *
def consistent(target_scale=1, pot=s2.POT, comp_scale=1):
    rows = []
    for a_ in SP:
        for b_ in range(a_, 3):
            for c_ in SP:
                for d_ in range(c_, 3):
                    th, Pi = unit(a_, b_), unit(c_, d_)
                    X = [[2 * Pi[i][j] - (tr(Pi) if i == j else 0) for j in SP] for i in SP]
                    a = Ubil(th, X, r, [-(p[i] + r[i]) for i in SP], pot) - Ubil(th, X, r, [-(q[i] + r[i]) for i in SP], pot)
                    _, b, comp, target = pieces(th, Pi)
                    res = a + comp * comp_scale - target * target_scale
                    keys = set(res.d)
                    for t in b: keys |= set(t.d)
                    for key in keys:
                        rows.append([t.d.get(key, F(0)) for t in b] + [res.d.get(key, F(0))])
    M = [list(x) for x in rows]; piv = []; rr = 0
    for c in range(5):
        pr = next((i for i in range(rr, len(M)) if M[i][c] != 0), None)
        if pr is None: continue
        M[rr], M[pr] = M[pr], M[rr]
        M[rr] = [x / M[rr][c] for x in M[rr]]
        for i in range(len(M)):
            if i != rr and M[i][c] != 0:
                f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[rr])]
        piv.append(c); rr += 1
    return piv, [str(-M[i][4]) for i in range(min(4, rr))]
print('base', consistent())
for ts in (0, 2, F(1, 2), -1): print('target x', ts, consistent(target_scale=ts))
print('no compensator', consistent(comp_scale=0))
for i in range(10):
    pot = list(s2.POT); pot[i] = pot[i] + 1
    print('pot', i, consistent(pot=tuple(pot))[0])
