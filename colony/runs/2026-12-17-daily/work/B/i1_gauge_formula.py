"""I1, attacker B: the exact change of the on-shell cross term under a displacement of the crossing wave.
Claim: change = +(1/2) Q(q) [ (xi.k1) eps'(k,k) + 2 (xi.k) eps'(l,k) ]  up to the sign fixed below; it is the
pairing of the outgoing direction with the displaced first-order equation of the plane-fronted component."""
import sys
from fractions import Fraction as F
sys.path.insert(0, 'colony/runs/2026-12-17-daily/work/B')
from i1_einstein_cross import K, M1, M2, R4, ETA, dot, vadd, outer, tadd, npol, disp, kinematics, frames, matrix

n = [F(1), F(0), F(0), F(-1)]
ok = True
for l, q, xi in (((F(5, 2), 2, 0, F(-3, 2)), (0, 1, 3, 0), (2, -1, 3, 5)),
                 ((F(13, 2), 2, 6, F(-3, 2)), (0, -2, 5, 0), (1, 1, 0, -2)),
                 ((F(25, 6), 0, 4, F(-7, 6)), (0, 7, F(1, 3), 0), (0, 3, -1, 4)),
                 ((1, 0, 0, -1), (0, 2, 1, 0), (5, 2, -3, 1))):
    l = [F(x) for x in l]; q = [F(x) for x in q]; xi = [F(x) for x in xi]
    kl, lam, k1, p = kinematics(l, q)
    ml, mp = frames(l, p)
    # a generic outgoing frame: rotate the k-adapted frame by a rational angle and add multiples of p and adapt to n
    for name, mo in (("k-adapted", mp),
                     ("n-adapted", [vadd(m, n, -dot(m, p) / dot(n, p)) for m in (M1, M2)] if dot(n, p) != 0 else mp)):
        A, *_ = matrix(l, q, out_frame=mo)
        B, *_ = matrix(l, q, out_frame=mo, ins=[tadd(e, disp(l, xi)) for e in npol(*ml)])
        outs = npol(*mo)   # lower-index eps'
        def val(e, a, b):
            return sum(e[i][j] * a[i] * b[j] for i in R4 for j in R4)
        pred = [F(1, 2) * dot(q, q) * (dot(xi, k1) * val(e, K, K) + 2 * dot(xi, K) * val(e, l, K)) for e in outs]
        chg = [B[i][0] - A[i][0] for i in (0, 1)], [B[i][1] - A[i][1] for i in (0, 1)]
        good = all(chg[j][i] == pred[i] for i in (0, 1) for j in (0, 1))
        ok = ok and good
        print(name, "change per outgoing direction:", [str(x) for x in chg[0]], " predicted:", [str(x) for x in pred], good)
print("ALL", ok)
