"""Containment: the curvature of every Ricci-flat polynomial potential solves grad W(B) = 0 and lies in the 10-dim space;
plus n = 4, 5 counts and the photon control."""
import time
from s2_poly import *

def sol_basis(n):
    mons = monos(n)
    cols = [(a, e) for a in range(NW) for e in mons]
    col = {x: i for i, x in enumerate(cols)}
    rows = {}
    for a in range(NW):
        for e in mons:
            for mu in range(4):
                d = dmono(e, mu)
                if d is None:
                    continue
                cf, f = d
                for j in range(6):
                    for bl, v in GW[a][j][mu].items():
                        r = rows.setdefault((j, bl, f), [F(0)] * len(cols))
                        r[col[(a, e)]] += cf * v
    ker = kernel(list(rows.values()), len(cols))
    # express as curvature component vectors indexed (i, j, f)
    out = []
    for v in ker:
        d = {}
        for (a, e), c in zip(cols, v):
            if c == 0:
                continue
            for i in range(6):
                for j in range(6):
                    if W[a][i][j] != 0:
                        d[(i, j, e)] = d.get((i, j, e), 0) + c * W[a][i][j]
        out.append({k: x for k, x in d.items() if x != 0})
    return out

for n in range(0, 3):
    col, rrows, ricrows = curvature_rows(n)
    ncol = len(col)
    ric = [[r.get(c, F(0)) for c in range(ncol)] for r in ricrows.values()]
    kerh = kernel(ric, ncol)
    keys = sorted(rrows)
    curv = []
    for v in kerh:
        d = {}
        for key in keys:
            x = sum(cf * v[c] for c, cf in rrows[key].items())
            if x != 0:
                d[key] = x
        if d:
            curv.append(d)
    sb = sol_basis(n)
    allkeys = sorted(set(k for d in curv + sb for k in d))
    el = Elim()
    idx = {k: i for i, k in enumerate(allkeys)}
    for d in sb:
        el.add({idx[k]: v for k, v in d.items()})
    r_sol = el.rank
    grew = sum(1 for d in curv if el.add({idx[k]: v for k, v in d.items()}))
    el2 = Elim()
    for d in curv:
        el2.add({idx[k]: v for k, v in d.items()})
    print("n", n, "dim Sol", r_sol, "dim Curv", el2.rank, "Curv inside Sol:", grew == 0, "dim ker Ric", len(kerh))

for n in (4, 5):
    t = time.time()
    print("n", n, sol_dim(n)[0], 2 * (n + 1) * (n + 5), curv_dim(n)[0], "%.1fs" % (time.time() - t))

# photon control: bivector fields with grad F = 0, degree n: 2 (n+1)(n+3)
def photon_dim(n):
    mons = monos(n)
    col = {(a, e): i for i, (a, e) in enumerate((a, e) for a in range(6) for e in mons)}
    rows = {}
    for a in range(6):
        for e in mons:
            for mu in range(4):
                d = dmono(e, mu)
                if d is None:
                    continue
                cf, f = d
                for bl, v in m(REC[mu], BIV[a]).items():
                    r = rows.setdefault((bl, f), {})
                    r[col[(a, e)]] = r.get(col[(a, e)], 0) + cf * v
    el = Elim()
    for r in rows.values():
        el.add(r)
    return len(col) - el.rank
print("photon control:", [photon_dim(n) for n in range(4)], [2 * (n + 1) * (n + 3) for n in range(4)])
