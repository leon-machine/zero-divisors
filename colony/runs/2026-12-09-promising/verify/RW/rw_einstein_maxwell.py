"""RW independent route: metric-component Einstein-Maxwell computation (sympy, exact).

(1) RN-type static field f = N/r^2, N = q - 2Mr + r^2 - L r^4/3 with radial field F_tr = e/r^2 (HL units):
    G_mn + L g_mn = 8 pi T_mn exactly when q = 4 pi e^2.
(2) power-law fields g = diag(eps0 s^{2p0}, -1, -s^{2p2}, -s^{2p3}) in coordinates (t, s, y, z) with the normal
    ds spacelike; aligned electric field F_ts = E(s). Solve for all (p0, p2, p3, kappa = 8 pi rho s^2).
(3) timelike normal: g = diag(1, -tau^{2p1}, -tau^{2p2}, -tau^{2p3}), F_{tau x1} = E.
(4) tangential alignment at spacelike normal: F_ty = E.
Signature (+,-,-,-); T_mn = -F_ma F_n^a + (1/4) g_mn F_ab F^ab; rho = T_mn u^m u^n for the unit timelike u.
"""
import sympy as sp

def ricci(g, X):
    n = len(X)
    gi = g.inv()
    Gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                 for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(n)
    for b in range(n):
        for c in range(n):
            Ric[b, c] = sp.simplify(sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
                                       + sum(Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a]
                                             for d in range(n)) for a in range(n)))
    R = sp.simplify(sum(gi[a, b] * Ric[a, b] for a in range(n) for b in range(n)))
    return Ric, R, gi

def stress(g, gi, Fl):
    n = g.shape[0]
    Fup = gi * Fl * gi
    F2 = sum(Fl[a, b] * Fup[a, b] for a in range(n) for b in range(n))
    Fmix = Fl * gi  # F_m^a = F_mb g^{ba}
    T = sp.zeros(n)
    for m in range(n):
        for k in range(n):
            T[m, k] = -sum(Fl[m, a] * Fmix[k, a] for a in range(n)) + g[m, k] * F2 / 4
    return sp.simplify(T)

def einstein(g, X):
    Ric, R, gi = ricci(g, X)
    return sp.simplify(Ric - g * R / 2), gi

t, r, th, ph, s, y, z = sp.symbols('t r theta phi s y z', positive=True)
M, L, e = sp.symbols('M Lambda e', real=True)
q = sp.symbols('q', positive=True)

# (1) RN
N = q - 2 * M * r + r ** 2 - L * r ** 4 / 3
f = N / r ** 2
g = sp.diag(f, -1 / f, -r ** 2, -r ** 2 * sp.sin(th) ** 2)
G, gi = einstein(g, [t, r, th, ph])
Fl = sp.zeros(4); Fl[0, 1] = e / r ** 2; Fl[1, 0] = -e / r ** 2
T = stress(g, gi, Fl)
res = sp.simplify(G - L * g - 8 * sp.pi * T)  # (+,-,-,-): G - L g = 8 pi T
print("(1) residual G - L g - 8 pi T:", [sp.factor(res[i, i]) for i in range(4)])
print("    zero iff q = 4 pi e^2:", all(sp.simplify(res[i, i].subs(q, 4 * sp.pi * e ** 2)) == 0 for i in range(4)))
print("    energy density T_00/g_00 =", sp.simplify(T[0, 0] / g[0, 0]))

# (2)-(4) power laws
p0, p1, p2, p3, kap = sp.symbols('p0 p1 p2 p3 kappa', real=True)
E = sp.Function('E')(s)

def solve_case(g, X, Fl, u_index, normal_var, label):
    G, gi = einstein(g, X)
    T = stress(g, gi, Fl)
    rho = sp.simplify(T[u_index, u_index] / g[u_index, u_index])
    # impose E^2 = kappa / (8 pi * normal^2 * (rho/E^2 coefficient))
    eqs = []
    for i in range(4):
        ex = sp.simplify((G[i, i] - 8 * sp.pi * T[i, i]) / g[i, i] * normal_var ** 2)
        eqs.append(ex)
    # rho = c * E^2 * (metric factors); set 8 pi rho normal^2 = kappa
    Esq = sp.solve(sp.Eq(8 * sp.pi * rho * normal_var ** 2, kap), E ** 2)
    if not Esq:
        Esym = sp.symbols('Es')
        rr = rho.subs(E, Esym)
        Esq = [sp.solve(sp.Eq(8 * sp.pi * rr * normal_var ** 2, kap), Esym ** 2)[0]]
    eqs2 = [sp.simplify(ex.subs(E ** 2, Esq[0])) for ex in eqs]
    sol = sp.solve(eqs2, [p0 if 'p0' in str(eqs2) else p1, p2, p3, kap], dict=True)
    print(label, "rho =", rho)
    print("   equations:", [sp.factor(x) for x in eqs2])
    print("   solutions:", sol)

# spacelike normal s, field along the normal (F_ts)
g2 = sp.diag(s ** (2 * p0), -1, -s ** (2 * p2), -s ** (2 * p3))
Fl2 = sp.zeros(4); Fl2[0, 1] = E; Fl2[1, 0] = -E
solve_case(g2, [t, s, y, z], Fl2, 0, s, "(2) spacelike normal, F along normal:")
# tangential alignment F_ty
Fl4 = sp.zeros(4); Fl4[0, 2] = E; Fl4[2, 0] = -E
solve_case(g2, [t, s, y, z], Fl4, 0, s, "(4) spacelike normal, F along gamma_2 gamma_0:")
# timelike normal tau (use s as tau), F_{tau x1}
g3 = sp.diag(1, -s ** (2 * p1), -s ** (2 * p2), -s ** (2 * p3))
Fl3 = sp.zeros(4); Fl3[0, 1] = E; Fl3[1, 0] = -E
solve_case(g3, [s, t, y, z], Fl3, 0, s, "(3) timelike normal (Kasner), F along axis 1:")
