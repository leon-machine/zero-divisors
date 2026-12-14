import sys, time
from fractions import Fraction as F
from eng import *
from model import build

g, gp, v1, v2 = F(sys.argv[1]), F(sys.argv[2]), F(sys.argv[3]), F(sys.argv[4])
md = build(g, gp, v1, v2)
print('grad', md.grad)
print('M2', md.M2)
print('f123', md.f[0][1][2])
vv = v1 * v1 + v2 * v2
MW, MZ = g * g * vv / 4, (g * g + gp * gp) * vv / 4
# Hess annihilates W_a
print('Hess W = 0:', all(sum(md.hess[i][j] * md.W[a][j] for j in range(8)) == 0 for a in range(4) for i in range(8)))
import GA
def charpoly_roots(M, cands):
    out = {}
    n = len(M)
    for c in cands:
        A = [[M[i][j] - (c if i == j else 0) for j in range(n)] for i in range(n)]
        out[c] = n - GA.mat_rank(A)
    return out
print('gauge', charpoly_roots(md.M2, [0, MW, MZ]))
print('scalar', charpoly_roots(md.Ms2, [0, MW, MZ]))
t = time.time()
lp = Loop(md, [F(0), MW, MZ], [F(0), MW, MZ])
tb, tg = lp.tadpole()
print('tadpoles:')
for i in range(8):
    tot = NF(); tot.add(tb[i]); tot.add(tg[i])
    if not tot.is_zero(): tot.show('T%d' % i)
for a in range(4):
    for b in range(a, 4):
        X, Y = lp.ext(a, 1), lp.ext(b, -1)
        nb = lp.boson_two_point(X, Y)
        ngh = lp.ghost_two_point(X, Y)
        tot = NF(); tot.add(nb); tot.add(ngh)
        tau = lp.tau(a, b)
        print('pair', a, b, 'time', round(time.time() - t, 1))
        tot.show(' 1PI')
        print('  tau', [dict(x) for x in tau])
