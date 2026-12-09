# Independent exact recomputation of WA's key numbers (own route: Gram matrices and the power-law relations).
import sys
sys.path.insert(0, 'lib')
import GA
from fractions import Fraction as F
ok = True
# (a) completion Gram and determinant ell^2 + 2 eps mu nu beta^2, signatures
def gram(eps, s, mu, nu, beta):
    G = [[F(0)]*6 for _ in range(6)]
    G[0][0] = F(-eps); G[1][1] = eps*s; G[2][2] = G[3][3] = F(-1)
    G[4][5] = G[5][4] = F(-1)
    G[1][4] = G[4][1] = nu*beta; G[1][5] = G[5][1] = mu*beta
    return G
def det(M):
    n = len(M); A = [r[:] for r in M]; d = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if A[r][i] != 0), None)
        if p is None: return F(0)
        if p != i: A[i], A[p] = A[p], A[i]; d = -d
        d *= A[i][i]
        for r in range(i+1, n):
            f = A[r][i]/A[i][i]
            for c in range(i, n): A[r][c] -= f*A[i][c]
    return d
for eps in (1, -1):
    for (mu, nu) in ((F(1,3), F(2)), (F(-1,3), F(2))):
        for s in (F(0), F(1,7), F(2), F(-1,5), F(-3)):
            for beta in (F(1), F(1,2), F(0)):
                G = gram(eps, s, mu, nu, beta)
                ok &= det(G) == s + 2*eps*mu*nu*beta*beta
        sg = GA.congruence_signature(gram(eps, F(0), mu, nu, F(1)))
        good = eps*mu*nu > 0
        ok &= (sg == (2, 4, 0)) == good
        print(eps, mu*nu > 0, sg)
# (b) power-law relations with a spacelike normal: eigenvalues n: S2 - S1, i: p_i (S1 - 1); Maxwell normal-aligned:
# lam_t = lam_n = -lam_x = -lam_y. Enumerate rational candidates on a grid to confirm uniqueness there.
sols = []
grid = [F(a, 12) for a in range(-24, 25)]
for a in grid:
    for b in grid:
        for c in grid:
            S1 = a + b + c; S2 = a*a + b*b + c*c
            ln = S2 - S1; lt = a*(S1 - 1); lx = b*(S1 - 1); ly = c*(S1 - 1)
            if lt == ln and lx == -ln and ly == -ln and ln != 0:
                sols.append((a, b, c, ln))
print(sols)
ok &= sols == [(F(-1,2), F(1,2), F(1,2), F(1,4))]
# tangential alignment (field along x): lam_t = lam_x = -lam_n = -lam_y
sols2 = []
for a in grid:
    for b in grid:
        for c in grid:
            S1 = a + b + c; S2 = a*a + b*b + c*c
            ln = S2 - S1; lt = a*(S1 - 1); lx = b*(S1 - 1); ly = c*(S1 - 1)
            if lt == lx and lt == -ln and ly == ln and ln != 0:
                sols2.append((a, b, c, ln, lt))
print(sols2)
# (c) exponents from the Reissner-Nordstrom profile: s = r^2/(2 sqrt q) to leading order, g_tt ~ q/r^2 ~ s^-1, r ~ s^(1/2)
print("ok", ok)
