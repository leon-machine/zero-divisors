"""R1 recomputation A: the second-order part of sqrt(det g) R(g) for g = delta + eps h on R^3, computed from the
Christoffel symbols, against the stored forced potential U of the closure theorem (equality modulo divergence,
by the Euler operator). Also the momentum term V from -2 g_ac D_b pi^{bc}. Exact rational arithmetic (sympy)."""
import sympy as sp
from jet import J, D, euler, sym_field, comp_names, part_of_degree

eps = sp.Symbol("eps")
h = sym_field("h")
names_h = comp_names("h")
R3 = range(3)


def tr2(e):
    """truncate a polynomial in eps at eps^2."""
    e = sp.expand(e)
    return sum(e.coeff(eps, k) * eps ** k for k in range(3))


g = [[(1 if a == b else 0) + eps * h[a][b] for b in R3] for a in R3]
hh = [[sum(h[a][c] * h[c][b] for c in R3) for b in R3] for a in R3]
gi = [[tr2((1 if a == b else 0) - eps * h[a][b] + eps ** 2 * hh[a][b]) for b in R3] for a in R3]
tau = h[0][0] + h[1][1] + h[2][2]
hdoth = sum(h[a][b] * h[a][b] for a in R3 for b in R3)
sqrtg = 1 + eps * tau / 2 + eps ** 2 * (tau ** 2 / 8 - hdoth / 4)
# check sqrt(det g)^2 = det g through eps^2
detg = sp.Matrix(g).det()
assert tr2(sp.expand(sqrtg ** 2 - detg)) == 0
dg = [[[D(c, g[a][b]) for c in R3] for b in R3] for a in R3]   # dg[a][b][c] = d_c g_ab
Gam = [[[tr2(sum(gi[c][dd] * (dg[dd][b][a] + dg[dd][a][b] - dg[a][b][dd]) for dd in R3) / 2)
         for b in R3] for a in R3] for c in R3]                 # Gam[c][a][b] = Gamma^c_ab
Ric = [[tr2(sum(D(c, Gam[c][a][b]) for c in R3) - sum(D(b, Gam[c][a][c]) for c in R3)
            + sum(Gam[c][c][dd] * Gam[dd][a][b] - Gam[c][b][dd] * Gam[dd][a][c] for c in R3 for dd in R3))
        for b in R3] for a in R3]
Rs = tr2(sum(gi[a][b] * Ric[a][b] for a in R3 for b in R3))
dens = tr2(sp.expand(sqrtg * Rs))
lin = dens.coeff(eps, 1)
quad = dens.coeff(eps, 2)


def dd(i, j, e):
    return D(i, D(j, e))


Rlin = sum(dd(i, j, h[i][j]) for i in R3 for j in R3) - sum(dd(k, k, tau) for k in R3)
print("linear part = d_i d_j h_ij - Lap tau:", sp.expand(lin - Rlin) == 0)

c = [sp.Rational(3, 4), sp.Rational(-1, 2), -1, 1, sp.Rational(-1, 4), 1, -2, 1, sp.Rational(1, 2), sp.Rational(-1, 2)]
U = (c[0] * sum(D(k, h[i][j]) * D(k, h[i][j]) for i in R3 for j in R3 for k in R3)
     + c[1] * sum(D(k, h[i][j]) * D(i, h[k][j]) for i in R3 for j in R3 for k in R3)
     + c[2] * sum(D(i, h[i][j]) * D(k, h[k][j]) for i in R3 for j in R3 for k in R3)
     + c[3] * sum(D(i, h[i][j]) * D(j, tau) for i in R3 for j in R3)
     + c[4] * sum(D(k, tau) * D(k, tau) for k in R3)
     + c[5] * sum(h[i][j] * dd(k, k, h[i][j]) for i in R3 for j in R3 for k in R3)
     + c[6] * sum(h[i][j] * dd(i, k, h[k][j]) for i in R3 for j in R3 for k in R3)
     + c[7] * sum(h[i][j] * dd(i, j, tau) for i in R3 for j in R3)
     + c[8] * sum(tau * dd(i, j, h[i][j]) for i in R3 for j in R3)
     + c[9] * sum(tau * dd(k, k, tau) for k in R3))
U = sp.expand(U)
diff = sp.expand(U - quad)
print("stored U - (sqrt g R)^(2) is a divergence:", all(euler(n, diff) == 0 for n in names_h))
diffm = sp.expand(U + quad)
print("stored U + (sqrt g R)^(2) is a divergence (wrong sign test):", all(euler(n, diffm) == 0 for n in names_h))
# one coefficient changed: no longer equal
U2 = sp.expand(U + sum(h[i][j] * dd(k, k, h[i][j]) for i in R3 for j in R3 for k in R3))
print("with h.Lap h coefficient raised by one, still a divergence:", all(euler(n, sp.expand(U2 - quad)) == 0 for n in names_h))
FP = (-sp.Rational(1, 4) * sum(D(k, h[i][j]) ** 2 for i in R3 for j in R3 for k in R3)
      + sp.Rational(1, 2) * sum(sum(D(i, h[i][j]) for i in R3) ** 2 for j in R3)
      - sp.Rational(1, 2) * sum(D(i, h[i][j]) * D(j, tau) for i in R3 for j in R3)
      + sp.Rational(1, 4) * sum(D(k, tau) ** 2 for k in R3))
print("Fierz-Pauli form used in r1_mismatch equals (sqrt g R)^(2) mod divergence:",
      all(euler(n, sp.expand(FP - quad)) == 0 for n in names_h))
print("stored U equals (sqrt g R)^(2) pointwise:", sp.expand(U - quad) == 0)
open("quad_sqrtgR.txt", "w").write(sp.srepr(quad))
