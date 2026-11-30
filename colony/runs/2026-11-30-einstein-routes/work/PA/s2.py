"""Field part of the mismatch on pi[theta] at the first order where it is not a number.
theta ~ Theta e^{r.x}, N ~ e^{p.x}, M ~ e^{q.x}, pi ~ Pi e^{k.x}, k = -(p+q+r). Polynomials in (p,q,r)."""
import sys; sys.path.insert(0, 'colony/runs/2026-11-30-einstein-routes/work/PA')
import eng
eng.NVAR = 9
from eng import Poly, F, SP
ZERO = Poly(); ONE = Poly.const(1)
p = [Poly.var(i) for i in SP]; q = [Poly.var(3 + i) for i in SP]; r = [Poly.var(6 + i) for i in SP]
k = [-(p[i] + q[i] + r[i]) for i in SP]
def dot(a, b): return sum((a[i] * b[i] for i in SP), ZERO)
def tr(A): return A[0][0] + A[1][1] + A[2][2]
def ip(A, B): return sum((A[i][j] * B[i][j] for i in SP for j in SP), ZERO * 0 if False else 0)
def unit(a, b):
    return [[(F(1, 2) if (i, j) in ((a, b), (b, a)) else F(0)) + (F(1, 2) if (i, j) == (a, b) == (b, a) else F(0)) for j in SP] for i in SP]
def Av(A, v): return [sum((v[j] * A[i][j] for j in SP), ZERO) for i in SP]
def vAv(u, A, v): return dot(u, Av(A, v))
POT = (F(3, 4), F(-1, 2), F(-1), F(1), F(-1, 4), F(1), F(-2), F(1), F(1, 2), F(-1, 2))
def Ubil(th, X, dt, dx, c=POT):
    """second variation of int N U(h) in the directions theta (derivative vector dt) and chi = X (dx)."""
    tt, tx = tr(th), tr(X)
    out = ZERO
    out = out + dot(dt, dx) * (2 * c[0] * ip(th, X))
    out = out + (dot(Av(th, dx), Av(X, dt)) * 2) * c[1]          # d_k h_ij d_i h_kj: dt_k th_ij dx_i X_kj + sym
    out = out + (dot(Av(th, dt), Av(X, dx)) * 2) * c[2]
    out = out + (vAv(dt, th, dx) * tx + vAv(dx, X, dt) * tt) * c[3]
    out = out + dot(dt, dx) * (2 * c[4] * tt * tx)
    out = out + (dot(dx, dx) + dot(dt, dt)) * (c[5] * ip(th, X))
    out = out + (dot(Av(th, dx), Av(X, dx)) + dot(Av(X, dt), Av(th, dt))) * c[6]
    out = out + (vAv(dx, th, dx) * tx + vAv(dt, X, dt) * tt) * c[7]
    out = out + (vAv(dx, X, dx) * tt + vAv(dt, th, dt) * tx) * c[8]
    out = out + (dot(dx, dx) + dot(dt, dt)) * (c[9] * tt * tx)
    return out
def mm(A, B): return [[sum(A[i][l] * B[l][j] for l in SP) for j in SP] for i in SP]
def Yterms(th, Pi, m):
    """the four terms of N dY_h/dpi_ab (m_a m_b - delta_ab m^2), m the momentum of the other lapse."""
    m2 = dot(m, m)
    def Zc(A): return vAv(m, A, m) - m2 * tr(A)       # <A, Z>
    trZ = m2 - 3 * m2
    return [Zc(mm(th, Pi)) + Zc(mm(Pi, th)), Zc(Pi) * (2 * tr(th)), Zc(th) * tr(Pi) + trZ * ip(th, Pi), trZ * (2 * tr(th) * tr(Pi))]
def pieces(th, Pi):
    X = [[2 * Pi[i][j] - (tr(Pi) if i == j else 0) for j in SP] for i in SP]
    a = Ubil(th, X, r, [-(p[i] + r[i]) for i in SP]) - Ubil(th, X, r, [-(q[i] + r[i]) for i in SP])
    b = [x - y for x, y in zip(Yterms(th, Pi, q), Yterms(th, Pi, p))]
    z = [q[i] - p[i] for i in SP]
    comp = -(2 * dot(Av(th, z), Av(Pi, k)) + 2 * dot(Av(Pi, r), Av(th, z)) - dot(z, r) * ip(th, Pi))
    target = -2 * dot(Av(th, z), Av(Pi, k))
    return a, b, comp, target
def solve():
    rows = []
    for a_ in SP:
        for b_ in SP:
            if b_ < a_: continue
            for c_ in SP:
                for d_ in SP:
                    if d_ < c_: continue
                    a, b, comp, target = pieces(unit(a_, b_), unit(c_, d_))
                    res = a + comp - target
                    keys = set(res.d)
                    for t in b: keys |= set(t.d)
                    for key in keys:
                        rows.append([t.d.get(key, F(0)) for t in b] + [res.d.get(key, F(0))])
    return rows
if __name__ == '__main__':
    rows = solve()
    # solve sum_i y_i b_i + res = 0
    import itertools
    def rref(M):
        M = [list(x) for x in M]; piv = []; rr = 0
        for c in range(len(M[0])):
            pr = next((i for i in range(rr, len(M)) if M[i][c] != 0), None)
            if pr is None: continue
            M[rr], M[pr] = M[pr], M[rr]
            M[rr] = [x / M[rr][c] for x in M[rr]]
            for i in range(len(M)):
                if i != rr and M[i][c] != 0:
                    f = M[i][c]; M[i] = [x - f * y for x, y in zip(M[i], M[rr])]
            piv.append(c); rr += 1
        return M[:rr], piv
    R, piv = rref(rows)
    print(len(rows), 'equations; pivots', piv)
    for row in R: print([str(x) for x in row])
