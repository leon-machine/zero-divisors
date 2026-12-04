import sys
sys.path.insert(0, '/home/claude/phys-graph/lib')
sys.path.insert(0, '/home/claude/phys-graph/colony/runs/2026-12-04-known-solutions/work/CA')
from jets import *  # noqa


def quad(base_val, lin, quadc, pt):
    """jet in (u, v) of value base_val + lin . d + 1/2 d^T quadc d, d = (u - u0, v - v0)."""
    u = J.coord(0, pt[0]) - pt[0]
    v = J.coord(1, pt[1]) - pt[1]
    return (J.const(base_val) + u * lin[0] + v * lin[1]
            + u * u * (F(quadc[0]) * F(1, 2)) + u * v * quadc[1] + v * v * (F(quadc[2]) * F(1, 2)))


def spherical(pt, Ups, Rr):
    x = J.coord(2, pt[2])
    y = J.coord(3, pt[3])
    s = 1 + x * x + y * y
    q = J.const(4).over(s * s)
    up = quad(Ups[0], Ups[1], Ups[2], pt)
    rr = quad(Rr[0], Rr[1], Rr[2], pt)
    z = J()
    half = up * F(1, 2)
    g = [[z, half, z, z], [half, z, z, z], [z, z, -(rr * rr * q), z], [z, z, z, -(rr * rr * q)]]
    return g, up, rr, s


def store_schouten(g):
    g0inv, G0, Ric = curvature(g)
    Rs = [[-Ric[i][j] for j in range(NV)] for i in range(NV)]
    g0 = [[g[i][j].c0() for j in range(NV)] for i in range(NV)]
    R = sum(g0inv[i][j] * Rs[i][j] for i in range(NV) for j in range(NV))
    P = [[(Rs[i][j] - R * g0[i][j] * F(1, 6)) * F(1, 2) for j in range(NV)] for i in range(NV)]
    return P, R, Rs, g0, G0


pt = (F(1, 3), F(2, 5), F(1, 4), F(-1, 2))
Ups = (F(3, 2), (F(1, 3), F(-2, 7)), (F(1, 5), F(3, 4), F(-5, 3)))
Rr = (F(7, 4), (F(-1, 2), F(-1, 6)), (F(2, 3), F(1, 7), F(9, 5)))
g, up, rr, s = spherical(pt, Ups, Rr)
P, R, Rs, g0, G0 = store_schouten(g)
c = F(5, 3)
U0 = up.c0()
k = [F(0), c / U0, F(0), F(0)]
l = [F(2) / c, F(0), F(0), F(0)]
print('k.l', sum(g0[a][b] * k[a] * l[b] for a in range(4) for b in range(4)))
S = sum(P[a][b] * k[a] * k[b] for a in range(4) for b in range(4))
# r' = (c/U) r_v ; r'' = (c/U) d_v ( (c/U) r_v )
rp = (rr.d(1).over(up)) * c
rpp = (rp.d(1) * c * (F(1) / U0)).c0() if False else (rp.over(up) * c).d(1).c0()
# careful: r'' = (c/U) d_v[(c/U) r_v] = (c/U0) * d_v(rp) at point
rpp = c / U0 * rp.d(1).c0()
print('S r', S * rr.c0(), 'r\'\'', rpp)
