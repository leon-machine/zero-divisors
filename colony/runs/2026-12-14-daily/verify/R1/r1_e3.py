"""Referee R1, entity 3: one even ray, one odd ray and one orthogonal frame of my own, not in the check,
in Cl_Q(3,3) with exact arithmetic (GA.py, Fractions). Rays with coordinates outside {-1, 0, 1}."""
import sys
from fractions import Fraction as F
sys.path.insert(0, '/home/claude/zero-divisors/lib')
import GA

SQ = (1, 1, 1, -1, -1, -1)      # e1 e2 e3 f1 f2 f3
def m(*xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out
ONE = GA.sc(1)
e = [GA.gen(i) for i in range(3)]
f = [GA.gen(i + 3) for i in range(3)]
c = [GA.scal(F(1, 2), GA.add(e[j], f[j])) for j in range(3)]
a = [GA.scal(F(1, 2), GA.sub(e[j], f[j])) for j in range(3)]
P0 = m(a[0], c[0], a[1], c[1], a[2], c[2])
def dag(x):
    out = {}
    for b, v in x.items():
        g = len(b); nf = sum(1 for i in b if i >= 3)
        out[b] = v * (-1) ** (g * (g - 1) // 2) * (-1) ** nf
    return out
GAM = m(e[0], f[0], e[1], f[1], e[2], f[2])
BL = GA.all_blades(6)
def vec(x):
    return [x.get(b, F(0)) for b in BL]
def nullspace(A, ncol):
    rows = [list(r) for r in A]; piv = []; r = 0
    for col in range(ncol):
        p = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]; pv = rows[r][col]; rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                fct = rows[i][col]; rows[i] = [x - fct * y for x, y in zip(rows[i], rows[r])]
        piv.append(col); r += 1
    free = [j for j in range(ncol) if j not in piv]
    basis = []
    for fr in free:
        v = [F(0)] * ncol; v[fr] = F(1)
        for i, pc in enumerate(piv):
            v[pc] = -rows[i][fr]
        basis.append(v)
    return basis
GENS = e + f
def V(coef):
    return GA.add(*[GA.scal(x, g) for x, g in zip(coef, GENS) if x != 0]) if any(coef) else {}
def W_of(psi):
    cols = [vec(m(g, psi)) for g in GENS]
    A = [[cols[j][k] for j in range(6)] for k in range(len(BL))]
    return nullspace(A, 6)
def theta_ip(u, w):
    return sum(x * y for x, y in zip(u, w))     # v . theta(w) in this frame: sum of products of coefficients
def qdot(u, w):
    return sum(x * y * s for x, y, s in zip(u, w, SQ))
def ray(psi):
    N = m(dag(psi), psi)
    n = N.get((), F(0)) / P0.get((), F(0))
    assert GA.eq(N, GA.scal(n, P0)) and n > 0
    return GA.scal(F(1) / n, m(psi, dag(psi)))
def flag_from(Wb):
    ws = []
    for v in Wb:
        for u in ws:
            v = [x - theta_ip(v, u) / theta_ip(u, u) * y for x, y in zip(v, u)]
        ws.append(v)
    return ws
def number(w):
    cc = theta_ip(w, w); W = V(w)
    return GA.scal(F(1) / (2 * cc), m(dag(W), W)), W, cc

ok = True
def rep(label, cond):
    global ok
    ok &= bool(cond); GA.check(label, bool(cond))

def test_ray(psi, name):
    E = ray(psi)
    Wb = W_of(psi)
    rep(f'{name}: W(E) has dimension 3 and is null', len(Wb) == 3 and all(qdot(u, w) == 0 for u in Wb for w in Wb))
    ws = flag_from(Wb)
    rep(f'{name}: theta-orthogonal rational basis of W(E) (no square roots)', all(theta_ip(ws[i], ws[j]) == 0 for i in range(3) for j in range(3) if i != j))
    vac = ONE; good = True
    for w in ws:
        n, W, cc = number(w)
        good &= GA.eq(GA.add(m(W, dag(W)), m(dag(W), W)), GA.sc(2 * cc))
        good &= GA.eq(dag(W), V([x if i < 3 else -x for i, x in enumerate(w)]))
        good &= GA.eq(m(n, n), n)
        vac = m(vac, GA.sub(ONE, n))
    rep(f'{name}: modes adapted to the split; the flag vacuum equals the ray E', good and GA.eq(vac, E))
    return E, ws

# an even spinor with large coordinates and a vacuum part
psi_e = m(GA.add(GA.sc(3), GA.scal(-8, m(c[0], c[1])), GA.scal(1, m(c[0], c[2])), GA.scal(6, m(c[1], c[2]))), P0)
E0, ws0 = test_ray(psi_e, 'even ray (3,-8,1,6)')
# an even spinor without a vacuum part
psi_e2 = m(GA.add(GA.scal(4, m(c[0], c[1])), GA.scal(-1, m(c[1], c[2]))), P0)
test_ray(psi_e2, 'even ray (0,4,0,-1)')
# an odd spinor
psi_o = m(GA.add(c[0], GA.scal(2, c[1]), GA.scal(-2, c[2]), GA.scal(3, m(c[0], c[1], c[2]))), P0)
Eo, _ = test_ray(psi_o, 'odd ray (1,2,-2,3)')
rep('the rays lie in the two blocks', GA.eq(m(GAM, E0), E0) and GA.eq(m(GAM, Eo), GA.neg(Eo)))

# an orthogonal frame of the even block of my own: complete psi_e by Gram-Schmidt in the coordinates
basis_even = [P0, m(c[0], c[1], P0), m(c[0], c[2], P0), m(c[1], c[2], P0)]
def ipc(x, y):
    N = m(dag(x), y)
    return N.get((), F(0)) / P0.get((), F(0))
frame = [psi_e]
for start in ([1, 1, 0, 0], [0, 1, 2, -1], [3, 0, -1, 1]):
    x = GA.add(*[GA.scal(s, b) for s, b in zip(start, basis_even) if s])
    for y in frame:
        x = GA.sub(x, GA.scal(ipc(y, x) / ipc(y, y), y))
    frame.append(x)
rep('frame: four pairwise orthogonal even spinors', all(ipc(frame[i], frame[j]) == 0 for i in range(4) for j in range(4) if i != j))
Es = [ray(x) for x in frame]
W0 = W_of(frame[0])
lines = []
for k in (1, 2, 3):
    Wk = W_of(frame[k])
    # intersection of the spans of W0 and Wk
    A = [[W0[i][r] for i in range(3)] + [-Wk[i][r] for i in range(3)] for r in range(6)]
    ns = nullspace(A, 6)
    rep(f'frame: W(E0) and W(E{k}) meet in a line', len(ns) == 1)
    lines.append([sum(ns[0][i] * W0[i][r] for i in range(3)) for r in range(6)])
rep('frame: the three lines are theta-orthogonal', all(theta_ip(lines[i], lines[j]) == 0 for i in range(3) for j in range(3) if i != j))
ns_ = [number(w)[0] for w in lines]
vac = m(*[GA.sub(ONE, n) for n in ns_])
good = GA.eq(vac, Es[0])
for k in range(3):
    i, j = [x for x in range(3) if x != k]
    good &= GA.eq(m(ns_[i], ns_[j], GA.sub(ONE, ns_[k])), Es[k + 1])
rep('frame: E0 is the vacuum and E_k = n_i n_j (1 - n_k) of the flag', good)
print('ALL OK' if ok else 'SOMETHING FAILED')
