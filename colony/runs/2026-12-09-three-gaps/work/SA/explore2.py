from explore1 import *
def modes(m):
    sq = tuple(s for _ in range(m) for s in (1, -1))
    e = [GA.gen(2 * k) for k in range(m)]; f = [GA.gen(2 * k + 1) for k in range(m)]
    v = [GA.scal(F(1, 2), GA.add(e[k], f[k])) for k in range(m)]
    w = [GA.scal(F(1, 2), GA.sub(e[k], f[k])) for k in range(m)]
    p = [prod(sq, f[k], e[k]) for k in range(m)]
    n = [prod(sq, w[k], v[k]) for k in range(m)]
    P0 = ONE
    for k in range(m): P0 = prod(sq, P0, GA.scal(F(1, 2), GA.add(ONE, p[k])))
    return sq, e, f, v, w, p, n, P0
def atom_of(sq, P, y):
    lam = tau(prod(sq, P, dag(y, sq), y)) / tau(P)
    return GA.scal(1 / lam, prod(sq, y, P, dag(y, sq)))
def lc(*terms):
    r = {}
    for c, x in terms: r = GA.add(r, GA.scal(F(c), x))
    return r
def cond(sq, rho, R):
    M = prod(sq, R, rho, R); return GA.scal(1 / tau(M), M)
def sharp_atom(sq, rho):
    """rho (unit trace) is a multiple of an atom?"""
    P = GA.scal(1 / tau(prod(sq, rho, rho)) * tau(rho), rho)  # if rho = P/tau... 
    # rho = A * tau-normalised: rho = A/tau(A) => rho^2 = rho/tau(A)
    r2 = prod(sq, rho, rho)
    if r2 == {}: return False
    c = None
    for b in rho:
        c = r2.get(b, F(0)) / rho[b]; break
    if GA.sub(r2, GA.scal(c, rho)) != {}: return False
    A = GA.scal(1 / c, rho)
    return is_proj(sq, A) and corner(sq, A)[1] == 1
# --- one mode: vacuum v P0 = 0 ?
sq, e, f, v, w, p, n, P0 = modes(2)
print('vP0', prod(sq, v[0], P0) == {}, 'n proj', is_proj(sq, n[0]), 'n P0', prod(sq, n[0], P0) == {})
# (d) product state on two modes, record R = n_0 (not an atom)
def thermal(k, t): return lc((t, n[k]), (1 - t, GA.sub(ONE, n[k])))
for t1, t2 in [(F(1, 3), F(1, 4)), (F(1, 3), F(0)), (F(1, 2), F(1, 2))]:
    rho = prod(sq, thermal(0, t1), thermal(1, t2)); rho = GA.scal(1 / tau(rho), rho)
    c = cond(sq, rho, n[0])
    print('thermal', t1, t2, 'cond on n0 sharp on atom:', sharp_atom(sq, c), 'corner of n0', corner(sq, n[0]))
# (c) sharp state conditioned on record
psi = lc((3, w[0]), (4, w[1]), (2, ONE), (1, prod(sq, w[0], w[1])))
A = atom_of(sq, P0, psi); rhoA = GA.scal(1 / tau(A), A)
for R in (n[0], GA.sub(ONE, n[0]), n[1], GA.scal(F(1, 2), GA.add(ONE, e[0]))):
    wt = tau(prod(sq, rhoA, R))
    c = cond(sq, rhoA, R)
    print('sharp cond: weight', wt, 'sharp', sharp_atom(sq, c))
# purification: y = 1 + q w0 w1 on vacuum; restriction to mode 0
for q in (F(1, 2), F(2, 3), F(3)):
    y = lc((1, ONE), (q, prod(sq, w[0], w[1])))
    A = atom_of(sq, P0, y)
    print('q', q, 'omega(n0)', tau(prod(sq, A, n[0])) / tau(A), 'q^2/(1+q^2)', q * q / (1 + q * q),
          'omega(e0)', tau(prod(sq, A, e[0])), 'omega(n1)', tau(prod(sq, A, n[1])) / tau(A))
