"""Referee R1: W(E) is the graph {T(y) + y : y in V-} of a rational orthogonal map T : V- -> V+, so the
echelon basis T(f_k) + f_k is already theta-orthogonal with c_k = 2 (Gram-Schmidt is not needed); the two
blocks are det T = +1 and -1 (or the reverse). Uses the helpers of r1_e3.py."""
import io, contextlib, sys
from fractions import Fraction as F
from itertools import product
with contextlib.redirect_stdout(io.StringIO()):
    import r1_e3 as M
GA = M.GA
ok = True
dets = {}
for odd in (False, True):
    for r in [(3, -8, 1, 6), (1, 2, -2, 3), (0, 4, 0, -1), (5, 0, 0, 0), (1, 1, 1, 1), (2, 0, -7, 3)]:
        if odd:
            psi = M.m(GA.add(*[GA.scal(x, b) for x, b in zip(r, [M.m(M.c[0], M.c[1], M.c[2]), M.c[0], M.c[1], M.c[2]]) if x]), M.P0)
        else:
            psi = M.m(GA.add(*[GA.scal(x, b) for x, b in zip(r, [M.ONE, M.m(M.c[0], M.c[1]), M.m(M.c[0], M.c[2]), M.m(M.c[1], M.c[2])]) if x]), M.P0)
        Wb = M.W_of(psi)
        # express W as a graph over V-: solve for the vector with f-part f_k
        A = [[w[3 + k] for w in Wb] for k in range(3)]
        T = []
        for k in range(3):
            coef = M.nullspace([row + [-F(int(i == k))] for i, row in enumerate(A)], 4)
            coef = [x / coef[0][3] for x in coef[0][:3]]
            v = [sum(cf * w[j] for cf, w in zip(coef, Wb)) for j in range(6)]
            ok &= v[3:] == [F(int(i == k)) for i in range(3)]
            T.append(v[:3])     # T(f_k) as a row
        TT = [[sum(T[i][a] * T[j][a] for a in range(3)) for j in range(3)] for i in range(3)]
        ok &= TT == [[F(int(i == j)) for j in range(3)] for i in range(3)]
        d = (T[0][0] * (T[1][1] * T[2][2] - T[1][2] * T[2][1]) - T[0][1] * (T[1][0] * T[2][2] - T[1][2] * T[2][0])
             + T[0][2] * (T[1][0] * T[2][1] - T[1][1] * T[2][0]))
        dets.setdefault(odd, set()).add(d)
GA.check('W(E) is the graph of a rational orthogonal map V- -> V+ for 12 rays', ok)
GA.check('det T is constant on each block and opposite on the two: %s' % dets,
         len(dets[False]) == 1 and len(dets[True]) == 1 and dets[False] != dets[True])
