from fractions import Fraction as F
from itertools import product
from collections import Counter
import pickle, numpy as np
from ra_algebra import Cl
A = Cl(2); A.setup_modes()
e1, f1, e2, f2 = A.e(0), A.f(0), A.e(1), A.f(1)
p1, p2 = A.prod(f1, e1), A.prod(f2, e2)
A1, A2, B1, B2 = e1, p1, A.prod(e2, p1), p2
C = A.add((1, A.prod(A1, B1)), (1, A.prod(A1, B2)), (1, A.prod(A2, B1)), (-1, A.prod(A2, B2)))
K = A.prod(e1, f2); Cp = A.prod(C, B1, B2)
one = {0: F(1)}
print("C^2 == 4+4K:", A.prod(C, C) == A.add((4, one), (4, K)), " KC==C:", A.prod(K, C) == C, " C+:", A.dag(C) == C, " K+:", A.dag(K) == K)
print("C = e2 f1 + e1 p2 + e2 - p1 p2:", C == A.add((1, A.prod(e2, f1)), (1, A.prod(e1, p2)), (1, e2), (-1, A.prod(p1, p2))))
mC, mK, mCp = A.mat(C), A.mat(K), A.mat(Cp)
print("m(C) =", [[int(c) for c in r] for r in mC])
rays = [r for r in product((-1, 0, 1), repeat=4) if any(r) and next(c for c in r if c) > 0 and sum(c*c for c in r) in (1, 2, 4)]
assert len(rays) == 24
def q(M, r): return F(sum(r[i]*M[i][j]*r[j] for i in range(4) for j in range(4)), sum(c*c for c in r))
vals = Counter(q(mC, r) for r in rays); print("values of C on 24 atoms:", sorted(vals.items()))
sec = [(r, q(mC, r), q(mCp, r)) for r in rays if q(mK, r) == 1]; print("sector atoms (K-value 1):", sec)
# cross-check one value in the algebra: 4<Pi C>_0
r = rays[5]; y = A.add(*[(r[i], A.s[i]) for i in range(4)]); Pi = A.add((F(1, sum(c*c for c in r)), A.prod(y, A.dag(y))))
print("algebra check:", 4*A.sc(A.prod(Pi, C)) == q(mC, r), "Pi^2==Pi:", A.prod(Pi, Pi) == Pi)
# brute force over all dyadic configurations, all 24 atoms
units, G, obs = pickle.load(open("group.pkl", "rb"))
O = np.array([[[float(c) for c in row] for row in g] for g in obs])     # exact: entries in {0,+-1/2,+-1}
n = len(O)
comm = np.array([[np.array_equal(O[i]@O[j], O[j]@O[i]) for j in range(n)] for i in range(n)])
# the stored settings are among the observables
for X in (A1, A2, B1, B2):
    MX = np.array([[float(c) for c in row] for row in A.mat(X)])
    assert any(np.array_equal(MX, O[i]) for i in range(n))
configs = 0; best = -9; worst = 9; per = {}
for r in rays:
    rv = np.array(r, float); nr = rv @ rv
    img = O @ rv                         # n x 4
    Gm = (img @ img.T) * 4               # 4*(A r).(B r): integer-valued
    assert np.allclose(Gm, np.round(Gm)); Gm = np.round(Gm).astype(np.int64)
    mx = -10**9; mn = 10**9
    for i in range(n):
        for j in range(n):
            S = np.nonzero(comm[i] & comm[j])[0]
            if r == rays[0]: configs += len(S)**2
            u = Gm[i, S] + Gm[j, S]; v = Gm[i, S] - Gm[j, S]
            tot = u[:, None] + v[None, :]          # every (B1', B2') pair explicitly
            mx = max(mx, tot.max()); mn = min(mn, tot.min())
    per[r] = (F(int(mx), int(4*nr)), F(int(mn), int(4*nr)))
    best = max(best, per[r][0]); worst = min(worst, per[r][1])
print("configurations (A1',A2',B1',B2') with cross-commutation:", configs)
print("max CHSH over all atoms and configs:", best, " min:", worst)
print("atoms attaining 2:", sum(1 for r in rays if per[r][0] == 2), "of 24")
