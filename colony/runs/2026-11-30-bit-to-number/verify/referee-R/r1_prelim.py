from fractions import Fraction as F
from itertools import product
from ra_algebra import det
from ra_algebra import Cl
def dy(q): d = F(q).denominator; return d & (d-1) == 0
for l in (1, 2, 3):
    A = Cl(l); A.setup_modes(); N = 2**l
    blades = list(range(2**(2*l)))
    ok = True; rows = []
    for b in blades:
        M = A.mat({b: F(1)})
        ok &= all(c.denominator == 1 for r in M for c in r)
        Md = A.mat(A.dag({b: F(1)}))
        ok &= Md == [list(r) for r in zip(*M)]
        rows.append([c for r in M for c in r])
    dens = set()
    for i in range(N):
        for j in range(N):
            u = A.prod(A.s[i], A.sd[j]); dens |= {c.denominator for c in u.values()}
    dd = det(rows)
    print("modes", l, "blade matrices integer & dagger->transpose:", ok, "matrix-unit denominators", sorted(dens), "|det| =", abs(dd))
