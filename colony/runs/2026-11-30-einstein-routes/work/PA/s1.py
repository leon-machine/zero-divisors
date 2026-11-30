import sys; sys.path.insert(0, 'colony/runs/2026-11-30-einstein-routes/work/PA')
from eng import *
N, M = sample_poly(1, 2), sample_poly(2, 2)
v = [N * M.diff(i) - M * N.diff(i) for i in SP]
def symfield(seed, deg=1):
    m = [[None]*3 for _ in SP]
    k = seed
    for i in SP:
        for j in SP:
            if j >= i:
                m[i][j] = sample_poly(k, deg); k += 1
            m[j][i] = m[i][j]
    return m
h = symfield(40)
def sc(f, T): return [[f * T[i][j] for j in SP] for i in SP]
def hv(h, v): return [sum((h[a][b] * v[b] for b in SP), ZERO) for a in SP]
z = (sample_poly(9, 3), sample_poly(10, 3))
# first order: comm(E(N), S(Mh)) - comm(E(M), S(Nh))  vs  c * P(h v)
lhs = tuple(x - y for x, y in zip(comm(scalar_E(N), scalar_S(sc(M, h)))(z), comm(scalar_E(M), scalar_S(sc(N, h)))(z)))
for c in (2, -2, 1, -1):
    print('scalar c', c, zeq(lhs, lin((c, scalar_P(hv(h, v))))(z)))
# trace-only response: h -> tau delta
tau = h[0][0] + h[1][1] + h[2][2]
tr = [[tau if i == j else ZERO for j in SP] for i in SP]
lhs_t = tuple(x - y for x, y in zip(comm(scalar_E(N), scalar_S(sc(M, tr)))(z), comm(scalar_E(M), scalar_S(sc(N, tr)))(z)))
for c in (2, -2, 1, -1, 3, -3, 6, -6):
    print('trace c', c, zeq(lhs_t, lin((c, scalar_P([tau * x for x in v])))(z)))
# Maxwell
pot = [sample_poly(30 + i, 4) for i in range(6)]
zm = tuple(curl(pot[:3])) + tuple(curl(pot[3:]))
zoff = tuple(sample_poly(20 + i, 3) for i in range(6))
for name, zz in (('on', zm), ('off', zoff)):
    l = tuple(x - y for x, y in zip(comm(maxwell_E(N), maxwell_S(sc(M, h)))(zz), comm(maxwell_E(M), maxwell_S(sc(N, h)))(zz)))
    for c in (2, -2):
        print('maxwell', name, c, zeq(l, lin((c, maxwell_P(hv(h, v))))(zz)))
    lt = tuple(x - y for x, y in zip(comm(maxwell_E(N), maxwell_S(sc(M, tr)))(zz), comm(maxwell_E(M), maxwell_S(sc(N, tr)))(zz)))
    print('maxwell trace zero?', name, all(x.is_zero() for x in lt), [zeq(lt, lin((c, maxwell_P([tau * x for x in v])))(zz)) for c in (2,-2,1,-1)])
