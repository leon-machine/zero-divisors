"""Fix the trivial freedoms at the ADM values and solve for what is left."""
from fractions import Fraction as F
from solve1 import system, NAMES, IDX
from closure import nullspace

rows = system()
fix = {"alpha": -1, "beta": 1, "b": 0, "cb": 0, "cc": 0, "c1": F(-1, 2), "c2": 0, "c3": 0, "d1": 0, "d2": 0,
       "v1": -1, "v2": 2, "v3": 0, "v4": 0, "v5": 0, "v6": 0, "y1": 0, "y2": 0, "y3": 2, "y4": 0, "y5": 0,
       "y6": 0, "z1": 0}
# add a homogenising column: unknown index n = 1
n = len(NAMES)
rows2 = [dict(r) for r in rows]
for k, v in fix.items():
    rows2.append({IDX[k]: F(1), n: -F(v)})
basis, piv = nullspace(rows2, n + 1)
print("null dim with homogenising column:", len(basis))
for v in basis:
    print("--", "hom =", v[n])
    for nm, c in zip(NAMES, v):
        if c != 0:
            print("   %-28s %s" % (nm, c))
