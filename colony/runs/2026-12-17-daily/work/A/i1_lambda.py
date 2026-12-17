import sys
from fractions import Fraction as F
sys.path.insert(0, 'colony/runs/2026-12-17-daily/work/A'); sys.path.insert(0, 'lib')
from i1_einstein_cross import *
from i1_gauge import setup
for omega, q1, q2 in ((1, 2, 1), (3, 1, -2)):
    for sh in (F(0), F(1), F(2), F(-1), F(1, 3)):
        k, l, q, k1, p, ins, outs, kl = setup(omega, q1, q2, lam_shift=sh)
        hs = outer_map(k, k)
        MD = [[pairm(eo, theta_map(p, curv(k1, hs), curv(l, ei))) for ei in ins] for eo in outs]
        Th = theta_map(p, curv(k1, hs), curv(l, ins[0]))
        cons = [sum(Th[kk][a] * p[a] for a in range(D)) for kk in range(D)]
        C = G2_cross(mscal(-H, hs), k1, mscal(-H, ins[0]), l)
        Cp = [sum(C[kk][a] * p[a] for a in range(D)) for kk in range(D)]
        ME = [[pairm(eo, G2_cross(mscal(-H, hs), k1, mscal(-H, ei), l)) for ei in ins] for eo in outs]
        print(omega, q1, q2, "shift", sh, "Q(p)", vdot(p, p), "M_D/(kl)^2", [[str(x / kl**2) for x in r] for r in MD],
              "Theta(p)", [str(x) for x in cons], "M_E/(kl)^2", [[str(x / kl**2) for x in r] for r in ME], "C_E(p)", [str(x) for x in Cp])
