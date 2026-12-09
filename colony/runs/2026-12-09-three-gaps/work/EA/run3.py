import sys
from fractions import Fraction as F
from eng import *
import model
from model import *
import GA
# check sum mu_j^2 = (N^2 - |Q|^2)/4
n1, n2, mus, muY = invariants()
I4m = [[F(int(i == j)) for j in range(4)] for i in range(4)]
def cross(M):
    r = {}
    for i in range(4):
        for j in range(4):
            if M[i][j]:
                r = qadd(r, qscal(M[i][j], qmul(qvar(i), qvar(4 + j))))
    return r
reQ, imQ = cross(I4m), cross(JR)
N = qscal(F(1, 2), qadd(n1, n2))
Q2 = qadd(qmul(reQ, reQ), qmul(imQ, imQ))
lhs = {}
for mu in mus: lhs = qadd(lhs, qmul(mu, mu))
rhs = qscal(F(1, 4), qadd(qmul(N, N), qscal(-1, Q2)))
print('sum mu^2 = (N^2-|Q|^2)/4:', qadd(lhs, qscal(-1, rhs)) == {})
g, gp, v2 = F(3, 5), F(4, 5), F(2)
w1, w2, k8, k10 = [F(x) for x in sys.argv[1:5]]
n2v = v2 * v2
zeta = -n2v / 4 - (4 / (gp * gp)) * (g * g * n2v / 16 + w1 / 2 + w2 * n2v / 2)
V = dterm(g, gp, zeta)
V = qadd(V, qscal(w1, N)); V = qadd(V, qscal(w2, qmul(N, N)))
V = qadd(V, qscal(k10, Q2)); V = qadd(V, qscal(k8, qadd(qmul(reQ, reQ), qscal(-1, qmul(imQ, imQ)))))
md = build(g, gp, 0, v2, V)
print('grad', md.grad)
Ns = n2v / 2
MW, MZ = g * g * Ns / 2, (g * g + gp * gp) * Ns / 2
Wp, Wpp = w1 + 2 * w2 * Ns, 2 * w2
cand = [F(0), MW, MZ, MZ + 2 * Ns * Wpp, MW + 2 * Wp, 2 * Wp + 4 * Ns * (k10 + k8), 2 * Wp + 4 * Ns * (k10 - k8)]
def mult(M, c):
    n = len(M)
    return n - GA.mat_rank([[M[i][j] - (c if i == j else 0) for j in range(n)] for i in range(n)])
print('candidates', cand, [mult(md.Ms2, c) for c in cand])
seigs = sorted(set(c for c in cand if mult(md.Ms2, c)))
lp = Loop(md, sorted(set([F(0), MW, MZ])), seigs)
tb, tg = lp.tadpole()
ok = True
for a in range(4):
    for b in range(a, 4):
        X, Y = lp.ext(a, 1), lp.ext(b, -1)
        tot = lp.boson_two_point(X, Y); tot.add(lp.ghost_two_point(X, Y))
        okB = not tot.B and not tot.C
        Xv = md.th(a, md.W[b])
        for i in range(8):
            tot.add(tb[i], Xv[i]); tot.add(tg[i], Xv[i])
        print(a, b, 'two-line and const zero before tadpole:', okB, 'total zero:', tot.is_zero())
        ok = ok and tot.is_zero()
print('ALL', ok)
for i in range(8):
    t = NF(); t.add(tb[i]); t.add(tg[i])
    if not t.is_zero(): t.show('T%d' % i)
