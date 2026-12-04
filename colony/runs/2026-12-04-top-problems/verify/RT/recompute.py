"""Referee RT: independent recomputation, exact rationals, plain matrices (no GA.py), own route:
the cometric is computed as hbar^{-1}-free matrix algebra  G = A^T eta^{-1} ... on coordinate covectors,
i.e. G(alpha, beta) = eta(hT alpha, hT beta) with hT the transpose matrix acting on covector components."""
from fractions import Fraction as F
from itertools import product

def mm(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def tr(A): return [list(r) for r in zip(*A)]
def det(M):
    M = [r[:] for r in M]; n = len(M); d = F(1)
    for i in range(n):
        p = next((j for j in range(i, n) if M[j][i] != 0), None)
        if p is None: return F(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for j in range(i+1, n):
            c = M[j][i]/M[i][i]
            M[j] = [a - c*b for a, b in zip(M[j], M[i])]
    return d
def signature(M):
    """Lagrange/congruence diagonalisation over Q; returns (pos, neg, zero)."""
    M = [[F(x) for x in r] for r in M]; n = len(M); pos = neg = zero = 0
    idx = list(range(n))
    while idx:
        i = next((a for a in idx if M[a][a] != 0), None)
        if i is None:
            pr = next(((a, b) for a in idx for b in idx if a < b and M[a][b] != 0), None)
            if pr is None: zero += len(idx); break
            a, b = pr                      # e_a -> e_a + e_b
            for c in range(n): M[a][c] += M[b][c]
            for c in range(n): M[c][a] += M[c][b]
            i = a
        d = M[i][i]; pos += d > 0; neg += d < 0
        for a in idx:
            if a == i: continue
            c = M[a][i]/d
            for k in range(n): M[a][k] -= c*M[i][k]
            for k in range(n): M[k][a] -= c*M[k][i]
        idx.remove(i)
    return (pos, neg, zero)
ETA = [[F(1),0,0,0],[0,F(-1),0,0],[0,0,F(-1),0],[0,0,0,F(-1)]]
def cometric(hmat):
    """hmat: matrix of hbar on background vectors (columns = images) in the frame (e_t, e_r, e_2, e_3).
    A covector alpha (row of components on that frame's dual) maps to the vector eta^{-1} alpha; the
    cometric is G = eta^{-1}-components of hbar^T applied: G^{ab} = sum eta^{cd} hbarinv... we use the
    defining formula G(a,b) = hT(a).hT(b) with a,b background vectors: Gvec = hT^T-matrix form."""
    hT = mm(mm(ETA, tr(hmat)), ETA)          # eta-adjoint (eta^{-1} = eta numerically)
    return lambda a, b: sum(x*y*ETA[i][i] for i, (x, y) in enumerate(zip([sum(hT[i][j]*a[j] for j in range(4)) for i in range(4)],
                                                                         [sum(hT[i][j]*b[j] for j in range(4)) for i in range(4)])))
DT, DR, M1, M2 = [F(1),0,0,0], [0,F(-1),0,0], [0,0,F(-1),0], [0,0,0,F(-1)]   # reciprocal frame
def gram(G, fr): return [[G(a, b) for b in fr] for a in fr]
def sc(c, v): return [c*x for x in v]
def add(*vs): return [sum(xs) for xs in zip(*vs)]
ok_all = True
def report(label, ok):
    global ok_all; ok_all &= bool(ok); print(("ok   " if ok else "FAIL ") + label)

# ---- (A) Painleve-Gullstrand class: hbar(a) = a - beta (a.e_t) e_r  => matrix with entry [r][t] = -beta
ok = True
for s, beta in product([F(1,7), F(2,5), F(3,4), F(7,3)], [F(0), F(1,3), F(1), F(-4,3), F(9,2)]):
    r, n = s*s, s*beta
    h = [[F(1),0,0,0],[-beta,F(1),0,0],[0,0,F(1),0],[0,0,0,F(1)]]
    G = cometric(h)
    Gw = gram(G, [sc(s, DR), DT, M1, M2])
    ok &= Gw == [[n*n - r, -n, 0, 0], [-n, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]
    ok &= det(Gw) == -r and signature(Gw) == (1, 3, 0)
    kr = add(sc(s, DR), sc(n, DT)); ok &= G(kr, kr) == -r
report("(A) PG class, own matrices, 20 samples incl. negative beta: Gram, det G = -r, signature (1,3), G(k_r,k_r) = -r", ok)
# far side and wall of the model, and a sqrt-smooth counterexample to the determinant criterion
ok = True
for n, r in product([F(0), F(2,3), F(-5,4)], [F(-3), F(-1,8)]):
    ok &= signature([[n*n - r, -n, 0, 0], [-n, 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]) == (2, 2, 0)
ok &= signature([[F(4,9), F(-2,3), 0, 0], [F(-2,3), 1, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]) == (1, 2, 1)
report("(A) model at r < 0 has signature (2,2); at r = 0 (1,2,1)", ok)
ok = all(det([[F(0), u], [u, F(0)]]) == -(u*u) for u in [F(1,3), F(2), F(5,7)]) and signature([[0, 0], [0, 0]]) == (0, 0, 2)
report("(A') [[0,u],[u,0]] with s = u^2: det = -s (simple zero in s), corank TWO at s = 0: criterion fails for entries smooth only in sqrt(s)", ok)
# ---- completion determinant by full 6x6 determinant, own elimination
ok = True
for m, mu, nu in [(F(2), F(1,2), F(-1)), (F(3,2), F(-1,4), F(2)), (F(5,3), F(1,7), F(-3)), (F(1), F(2), F(3))]:
    for r in [F(-7), F(-1,3), F(0), F(1,5), F(1), m*m, F(9)]:
        h = [[m*m - r, -m, 0, 0, 0, 0], [-m, 1, 0, 0, nu/m, mu/m], [0, 0, -1, 0, 0, 0], [0, 0, 0, -1, 0, 0],
             [0, nu/m, 0, 0, 0, -1], [0, mu/m, 0, 0, -1, 0]]
        h = [[F(x) for x in row] for row in h]
        ok &= det(h) == r + 2*mu*nu*(r - m*m)/(m*m)
        if mu*nu < 0 and 0 <= r <= m*m: ok &= signature(h) == (2, 4, 0)
report("(A) clause (4): det h = r + 2 mu nu (r - m^2)/m^2 at 28 points (mu nu of both signs), (2,4) on 0 <= r <= m^2 for mu nu < 0", ok)
# beyond the stated range: for mu nu < 0 the signature (2,4) persists for r > m^2 (det h > 0 there)
ok = all(signature([[F(x) for x in row] for row in
        [[4 - r, -2, 0, 0, 0, 0], [-2, 1, 0, 0, F(-1,2), F(1,4)], [0, 0, -1, 0, 0, 0], [0, 0, 0, -1, 0, 0],
         [0, F(-1,2), 0, 0, 0, -1], [0, F(1,4), 0, 0, -1, 0]]]) == (2, 4, 0) for r in [F(5), F(50), F(5000)])
report("(A) remark: (2,4) also holds for r > m^2 at the sample m = 2, mu = 1/2, nu = -1 (the statement's range is not sharp)", ok)

# ---- (B) static charged family: hbar(a) = a + H (a.k) k, k = e_t - e_r
def kerr_schild_h(H):
    k = [F(1), F(-1), 0, 0]; kl = [F(1), F(1), 0, 0]        # k_lower = eta k : a.k = sum a_i kl_i
    return [[(1 if i == j else 0) + H*k[i]*kl[j] for j in range(4)] for i in range(4)]
def N(M, q, L, r): return q - 2*M*r + r*r - L*r**4/3
ok = True; ok_cf = True; cases = 0
for (M, q, L) in [(F(1), F(1,4), F(0)), (F(-2), F(3), F(1,2)), (F(7,5), F(0), F(-2)), (F(-1,3), F(0), F(0)), (F(0), F(0), F(5)), (F(0), F(2), F(-1))]:
    n = 0 if q != 0 else (1 if M != 0 else 2)
    for s in [F(1,9), F(1,4), F(2,7), F(4,3)]:
        r = s*s; Nr = N(M, q, L, r)
        if Nr == 0: continue
        cases += 1
        twoH = (2*M*r - q + L*r**4/3)/(r*r); f = 1 - twoH
        G = cometric(kerr_schild_h(twoH/2))
        dtS = add(DT, sc(-twoH/f, DR))
        two_ar = 2 - n                                        # a_r = 1 - n/2, as a power of s
        Gw = gram(G, [sc(s**two_ar, DR), dtS, M1, M2])
        Nn = Nr / r**n
        ok &= Gw == [[-Nn, 0, 0, 0], [0, r**(2 - n)/Nn, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]] and det(Gw) == -r**(2 - n)
        ok &= det(gram(G, [DT, DR, M1, M2])) == -1
        if n == 0 and Nr > 0:
            # referee's counter-frame to the reading "no collar coordinate repairs the unweighted profile":
            # x := r^2/N = G(dt_S, dt_S); frame (sigma, dt_S, mu_1, mu_2) with dt_S and mu_i UNWEIGHTED and
            # sigma = r dr / sqrt N the unit radial covector.  sqrt N irrational in general: verify through
            # G(r dr, r dr) = -N, i.e. G(sigma, sigma) = -1, and the rest of the Gram exactly.
            x = r*r/Nr
            Gc = gram(G, [sc(r, DR), dtS, M1, M2])
            ok_cf &= Gc == [[-Nr, 0, 0, 0], [0, x, 0, 0], [0, 0, -1, 0], [0, 0, 0, -1]]
            # => on (r dr/sqrt N, dt_S, mu_1, mu_2): diag(-1, x, -1, -1), determinant -x, for every M
report(f"(B) orders: Gram diag(-N_n, r^(2-n)/N_n, -1, -1), det -r^(2-n), n = 0, 1, 2; unweighted det -1 ({cases} cases, own matrices)", ok)
report("(B') counter-frame at a charged centre, M q != 0 included: with x = r^2/N the Gram on (r dr/sqrt N, dt_S, mu_1, mu_2) is diag(-1, x, -1, -1)", ok_cf)
# x = r^2/N is an increasing coordinate near r = 0+ and r is NOT a pure power of x when M != 0:
M, q, L = F(1), F(1,4), F(0)
xs = [(r, r*r/N(M, q, L, r)) for r in [F(1,1000), F(1,500), F(1,250), F(1,125)]]
ok = all(a[1] < b[1] for a, b in zip(xs, xs[1:])) and len({r*r/x for r, x in xs}) == 4
report("(B') x = r^2/N increasing near 0 and r^2/x = N non-constant (M = 1, q = 1/4): the angular weight r(x) is not x^c", ok)

# ---- (C) Kerr null block
ok = True
for sigma, u in product([F(3), F(-2), F(1,7), F(0)], [F(1,5), F(2,3), F(3,2)]):
    B = [[sigma, u], [u, F(0)]]
    ok &= det(B) == -(u*u)
    if sigma != 0:
        T = [[F(1), F(0)], [-u/sigma, F(1)]]
        D = mm(mm(T, B), tr(T)); ok &= D == [[sigma, 0], [0, -(u*u)/sigma]]
ok &= signature([[0, 0], [0, 0]]) == (0, 0, 2) and signature([[F(3), 0], [0, 0]]) == (1, 0, 1)
report("(C) Kerr block [[sigma,u],[u,0]]: det -rho, diag(sigma, -rho/sigma) off the faces, corank 2 at sigma = 0 = rho; at M = 0 EVERY point of rho = 0 has corank two", ok)
# zero rotation transition
ok = True
for m, s in product([F(1), F(7,3)], [F(1,6), F(2), F(0)]):
    T = [[-(s + 2*m)/(2*(s + m)), s/2], [1/(s + m), F(1)]]
    ok &= T[0][0]*T[1][1] - T[0][1]*T[1][0] == -1
    if s:
        r = s*s; beta = m/s
        # s k* = s (dt - dr)/2 ; rho_W = s dr ; dt_PG = dt + beta/(1+beta) dr  (components on (dt, dr))
        lhs1 = (s/2, -s/2); rhs1 = (T[0][1], T[0][0]*s + T[0][1]*beta/(1 + beta))
        lhs2 = (F(1), F(1)); rhs2 = (T[1][1], T[1][0]*s + T[1][1]*beta/(1 + beta))
        ok &= lhs1 == rhs1 and lhs2 == rhs2
report("(C) zero rotation: transition to (rho_W, dt_PG), determinant -1 including s = 0", ok)
print("ALL OK" if ok_all else "SOME FAILED")
