import sys
sys.path.insert(0, '/home/claude/zero-divisors/lib')
from fractions import Fraction as F
from itertools import combinations
import GA
from GA import add, sub, mul, scal, gen, reverse
exec(open('i3_explore.py').read().split("print('I6^2'")[0])
I6 = m(e0, e1, e2, e3, nu, em)
a = m(e0, nu, e1, e2); b = m(e0, nu, e3, em)
P = scal(F(1, 4), m(add(GA.sc(1), a), add(GA.sc(1), b)))
blades = GA.all_blades(6)
names = [(), (0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (2, 4), (2, 5)]
basis = [m({bl: F(1)}, P) for bl in names]
SD = [1, 1, -1, -1, -1, -1, 1, 1]
def coords(x):
    # S-orthonormal basis: c_i = S(f_i, x) * SD_i
    out = []
    for i, f in enumerate(basis):
        z = m(reverse(f), x)
        out.append(4 * z.get((), F(0)) * SD[i])
    rec = {}
    for c, f in zip(out, basis):
        rec = add(rec, scal(c, f))
    assert GA.eq(rec, x)
    return out
def lmat(X):
    cols = [coords(m(X, bb)) for bb in basis]
    return [[cols[j][i] for j in range(8)] for i in range(8)]
Z = m(e0, nu)
LZ, LI = lmat(Z), lmat(I6)
for r in LZ: print([int(x) for x in r])
print()
for r in LI: print([int(x) for x in r])
# Clifford lift in Cl(4,4): zhat(f_i) -> generator; positives first
S8 = GA.sig(4, 4)
order = [0, 1, 6, 7, 2, 3, 4, 5]      # f index -> position
zh = [None] * 8
for pos, fi in enumerate(order):
    zh[fi] = gen(pos)
def m8(*xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S8)
    return out
print('squares', [m8(zh[i], zh[i]).get((), 0) == SD[i] for i in range(8)])
def zhat(c):
    out = {}
    for ci, z in zip(c, zh):
        out = add(out, scal(ci, z))
    return out
def Q0(L):   # (1/4) sum_i zhat(X f_i) zhat(f^i),  f^i = SD_i f_i
    out = {}
    for i in range(8):
        col = [L[k][i] for k in range(8)]
        out = add(out, scal(F(SD[i], 4), m8(zhat(col), zh[i])))
    return out
biv = [m(gen(i), gen(j)) for i, j in combinations(range(6), 2)]
ok = True
for B in biv + [I6]:
    L = lmat(B); q = Q0(L)
    for j in range(8):
        lhs = sub(m8(q, zh[j]), m8(zh[j], q))
        rhs = zhat([L[k][j] for k in range(8)])
        ok = ok and GA.eq(lhs, rhs)
print('covariance of Q0', ok)
X = m(e0, e1)
LX = lmat(X); qX = Q0(LX)
print('boost square', m(X, X))
# +1 eigenspace of X on CS
import itertools
proj = [[(F(1) if i == j else 0) / 2 + LX[i][j] / 2 for j in range(8)] for i in range(8)]
cols = [[proj[i][j] for i in range(8)] for j in range(8)]
wplus = []
for c in cols:
    if GA.rank_of_vectors(wplus + [c]) == len(wplus) + 1:
        wplus.append(c)
print('W+ dim', len(wplus), wplus)
om = GA.sc(1)
for w in wplus:
    om = m8(om, zhat(w))
print('omega nonzero', om != {}, 'Q omega = 2 omega', GA.eq(m8(qX, om), scal(2, om)), 'omega Q = -2 omega', GA.eq(m8(om, qX), scal(-2, om)))
qZ = Q0([[x / 2 for x in r] for r in LZ])
t = qZ
t2 = m8(t, t); t3 = m8(t2, t); t5 = m8(t3, t2)
# t (t^2+1/4)(t^2+1) = t^5 + 5/4 t^3 + 1/4 t
print('min poly Z/2:', GA.eq(add(t5, scal(F(5, 4), t3), scal(F(1, 4), t)), {}))
f1 = add(t3, scal(F(1, 4), t)); f2 = add(t3, t); f3 = add(m8(t2, t2), scal(F(5, 4), t2), GA.sc(F(1, 4)))
print('proper factors nonzero', f1 != {}, f2 != {}, f3 != {})
# multiplicities via traces: projector onto kernel p0 = (t^2+1/4)(t^2+1)/(1/4)
p0 = scal(4, f3)
print('p0 idempotent', GA.eq(m8(p0, p0), p0), 'rank', 16 * p0.get((), 0))
# projector onto t^2 = -1: p1 = t^2 (t^2+1/4) / ((-1)(-3/4)) ; t^2=-1/4: t^2(t^2+1)/((-1/4)(3/4))
t4 = m8(t2, t2)
p1 = scal(F(4, 3), add(t4, scal(F(1, 4), t2)))
ph = scal(F(-16, 3), add(t4, t2))
print('p1 idem', GA.eq(m8(p1, p1), p1), 16 * p1.get((), 0), 'ph idem', GA.eq(m8(ph, ph), ph), 16 * ph.get((), 0))
# boost spectrum: min poly of qX: eigenvalues -2..2 ?
x2 = m8(qX, qX)
# t (t^2-1)(t^2-4) = t^5 -5 t^3 + 4 t
x3 = m8(x2, qX); x5 = m8(x3, x2)
print('boost min poly t(t^2-1)(t^2-4):', GA.eq(add(x5, scal(-5, x3), scal(4, qX)), {}))
