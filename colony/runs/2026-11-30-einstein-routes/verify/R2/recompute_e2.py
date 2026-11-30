"""R2: independent recomputation for the low-energy entity. Exact arithmetic (Fractions, sympy rationals).
(a) exchange of a G_p + b S_p: solve the 10x10 linear system in index form (own linearised Einstein tensor,
    own gauge condition) for fresh sources and momenta, and compare with the stated closed form;
(b) weights 888, 1016, 40(1-6xi)^2 from the textbook anomaly coefficients (c, a) per field, a different
    route from the stored a_4 triple (literature from memory: c = 1/120, 1/40, 1/10; a = 1/360, 11/720, 31/180
    for a conformal real scalar, a Weyl field, a vector; scalar R^2 remainder 5(1-6xi)^2/360);
(c) alpha_V = 64 pi (4/3 s_W + s_R) and the Fourier transform of ln k^2 from the stated Gamma-function formula;
(d) a tachyonic root: the static exchange has a pole on the real k axis, and cos(m r)/(4 pi r) is a Green's
    function of -(Laplacian) - m^2, so the far coupling is not the stored one;
(e) the sign relating model C's mu to the anomaly's b."""
from fractions import Fraction as Fr
import sympy as sp

ETA = [1, -1, -1, -1]
R4 = range(4)
def lower(v): return [ETA[i]*v[i] for i in R4]
def Qv(p): return sum(ETA[i]*p[i]*p[i] for i in R4)
ok = True
def chk(label, cond):
    global ok
    ok = ok and bool(cond)
    print(("ok   " if cond else "FAIL ") + label)

# (a) index form, all indices down: G_{mn} = 1/2 (p^2 h_mn + p_m p_n h - p_m (p.h)_n - p_n (p.h)_m) - 1/2 eta_mn (p^2 h - p.h.p)
def G(h, p):
    pl = lower(p); q = Qv(p)
    tr = sum(ETA[i]*h[i][i] for i in R4)
    ph = [sum(p[i]*h[i][n] for i in R4) for n in R4]        # (p.h)_n = p^i h_in
    php = sum(p[i]*ph[i] for i in R4)
    return [[Fr(1, 2)*(q*h[m][n] + pl[m]*pl[n]*tr - pl[m]*ph[n] - pl[n]*ph[m]) - Fr(1, 2)*(ETA[m] if m == n else 0)*(q*tr - php)
             for n in R4] for m in R4]
def Rs(h, p):
    tr = sum(ETA[i]*h[i][i] for i in R4); ph = [sum(p[i]*h[i][n] for i in R4) for n in R4]
    return Qv(p)*tr - sum(p[i]*ph[i] for i in R4)
def Sop(h, p):
    pl = lower(p); r = Rs(h, p); q = Qv(p)
    return [[r*(q*(ETA[m] if m == n else 0) - pl[m]*pl[n]) for n in R4] for m in R4]
def pair(A, B): return sum(ETA[m]*ETA[n]*A[m][n]*B[m][n] for m in R4 for n in R4)
def trace(A): return sum(ETA[i]*A[i][i] for i in R4)
pairs = [(m, n) for m in R4 for n in R4 if m <= n]
def solve_member(T, p, a, b):
    """solve a G + b S = T (units 8 pi G = 1) with the gauge condition p^m h_mn = 0 (unique on V_p)."""
    syms = sp.symbols("x0:10")
    h = [[None]*4 for _ in R4]
    for s, (m, n) in zip(syms, pairs):
        h[m][n] = s; h[n][m] = s
    Gm, Sm = G(h, p), Sop(h, p)
    eqs = [sp.nsimplify(a)*Gm[m][n] + sp.nsimplify(b)*Sm[m][n] - sp.nsimplify(T[m][n]) for (m, n) in pairs]
    eqs += [sum(p[i]*h[i][n] for i in R4) for n in R4]
    sol = sp.solve(eqs, syms, dict=True)
    assert len(sol) == 1
    return [[sp.Rational(sol[0][h[m][n]]) if h[m][n] in sol[0] else 0 for n in R4] for m in R4]
def conserved(Tup, p):
    """project a symmetric matrix (lower indices) onto T(p) = 0: Pi T Pi with Pi_m^n = delta - p_m p^n / Q."""
    pl = lower(p); q = Qv(p)
    Pi = [[(1 if m == n else 0) - Fr(pl[m]*p[n], q) for n in R4] for m in R4]   # Pi_m^n
    return [[sum(Pi[m][i]*Tup[i][j]*Pi[n][j] for i in R4 for j in R4) for n in R4] for m in R4]
cases = [((0, 2, 1, 3), Fr(2, 9), Fr(5, 7)), ((3, 1, 1, 0), Fr(-1, 4), Fr(1, 6)), ((0, 1, 0, 0), Fr(1, 3), Fr(1, 12))]
T1raw = [[Fr(x) for x in r] for r in [[3, 1, 0, 2], [1, 2, 1, 0], [0, 1, -1, 1], [2, 0, 1, 4]]]
T2raw = [[Fr(x) for x in r] for r in [[1, 0, 2, 1], [0, 5, 1, 1], [2, 1, 0, 3], [1, 1, 3, 2]]]
for p, nu, b in cases:
    q = Qv(p); a = 1 + nu*q; c = a - 3*q*b
    T1, T2 = conserved(T1raw, p), conserved(T2raw, p)
    h = solve_member(T2, p, a, b)
    ex = sp.Rational(1, 2)*pair(T1, h)
    tf = pair(T1, T2) - Fr(1, 3)*trace(T1)*trace(T2); tt = trace(T1)*trace(T2)
    closed = (tf/a - tt/(6*c))/q
    chk(f"(a) p={p} nu={nu} b={b}: solved exchange equals (tf/a - trtr/(6c))/Q", sp.simplify(ex - sp.nsimplify(closed)) == 0)
# static two bodies under model C (a = 1, b = mu): factor 1 - x/(3(1-x)), fresh mu = 2/5, k = (0,1,1,1)
mu = Fr(2, 5); p = (0, 1, 1, 1); q = Qv(p); x = 3*mu*q
T0 = conserved([[Fr(1) if (m, n) == (0, 0) else Fr(0) for n in R4] for m in R4], p)
h = solve_member(T0, p, 1, mu)
fac = sp.Rational(1, 2)*pair(T0, h)/(sp.nsimplify(pair(T0, T0) - Fr(1, 2)*trace(T0)**2)/q)
chk(f"(a) model C static factor at mu=2/5, Q=-3: {fac} = 1 - x/(3(1-x)) = {1 - x/(3*(1-x))}", fac == sp.nsimplify(1 - x/(3*(1-x))))

# (b) weights from (c, a) anomaly coefficients, units 1/360
c_ = {"s": Fr(1, 120), "w": Fr(1, 40), "v": Fr(1, 10)}; a_ = {"s": Fr(1, 360), "w": Fr(11, 720), "v": Fr(31, 180)}
n = {"s": 8, "w": 48, "v": 12}
W2 = sum(360*n[f]*c_[f] for f in n); Eu = sum(360*n[f]*a_[f] for f in n)
xi = sp.symbols("xi")
R2w = sp.expand(8*5*(1 - 6*xi)**2)
chk(f"(b) Weyl weight {W2}, Euler weight {Eu}, R^2 weight {R2w}", W2 == 888 and Eu == 1016 and R2w == sp.expand(40*(1-6*xi)**2))
sW = sp.Rational(888, 2*360*16); sR = sp.Rational(40, 2*360*16)*(1 - 6*xi)**2      # times 1/pi^2
chk(f"(b) slopes s_W pi^2 = {sW}, s_R pi^2 = {sp.factor(sR)}", sW == sp.Rational(37, 480) and sp.simplify(sR - (1-6*xi)**2/288) == 0)
# (c) alpha_V pi = 64 (4/3 s_W pi^2 + s_R pi^2)
aV = sp.expand(64*(sp.Rational(4, 3)*sW + sR))
chk(f"(c) alpha_V * pi = {aV}", sp.simplify(aV - (sp.Rational(296, 45) + sp.Rational(2, 9)*(1-6*xi)**2)) == 0)
chk("(c) per field over 45: conformal scalar 1, Weyl 3, vector 12 (Duff-Liu 12 N1 + 3 N1/2 + N0); minimal scalar 1/20",
    [64*sp.Rational(4, 3)*sp.Rational(w, 11520)*45 for w in (3, 9, 36)] == [1, 3, 12]
    and 64*(sp.Rational(4, 3)*sp.Rational(3, 11520) + sp.Rational(5, 11520)) == sp.Rational(1, 20))
eps, r = sp.symbols("epsilon r", positive=True)
ftform = 2**(3 + 2*eps)*sp.pi**sp.Rational(3, 2)*sp.gamma(sp.Rational(3, 2) + eps)/((2*sp.pi)**3*sp.gamma(-eps))
lin = sp.simplify(sp.limit(ftform/eps, eps, 0))
chk(f"(c) first-order coefficient of the transform of |k|^(2 eps): {lin} r^-3, so FT(ln k^2) = -1/(2 pi r^3)", sp.simplify(lin + 1/(2*sp.pi)) == 0)
# the Newton normalisation: FT of 4 pi / k^2 is 1/r (radial transform)
kk = sp.symbols("k", positive=True)
newton = sp.integrate(sp.sin(kk*r)/kk, (kk, 0, sp.oo))*4*sp.pi/(2*sp.pi**2*r)
chk(f"(c) FT of 4 pi/k^2 = {sp.simplify(newton)}", sp.simplify(newton - 1/r) == 0)

# (d) tachyonic helicity-two root: a = 1 + nu Q, nu > 0; static Q = -k^2: a = 1 - nu k^2 = 0 at k^2 = 1/nu (real k)
nu_ = sp.Rational(1, 5); k2 = sp.symbols("k2")
chk("(d) a(-k^2) vanishes at real k^2 = 1/nu", sp.solve(1 - nu_*k2, k2) == [1/nu_])
m = sp.symbols("m", positive=True)
f = sp.cos(m*r)/(4*sp.pi*r)
lap = sp.diff(r*f, r, 2)/r
chk("(d) (Laplacian + m^2) cos(m r)/(4 pi r) = 0 for r > 0 and it tends to 1/(4 pi r) at r -> 0 (Green's function of -(Lap) - m^2)",
    sp.simplify(lap + m**2*f) == 0 and sp.limit(f*4*sp.pi*r, r, 0) == 1)
# so the difference term -8 pi G nu tf/(1 + nu Q) contributes 2 G tf cos(r/sqrt(nu))/r (principal value), undamped:
diffterm = -8*sp.pi*nu_/(1 - nu_*k2)       # times G tf; = 8 pi /(k2 - 1/nu)
chk("(d) the difference term is 8 pi/(k^2 - m^2), m^2 = 1/nu: transform 2 cos(m r)/r, same 1/r fall-off as Newton",
    sp.simplify(diffterm - 8*sp.pi/(k2 - 1/nu_)) == 0)

# (e) mu versus b. A position-space operator E + X (Box id - dd) R acting on h f(p.x): E -> G_p f'', (Box id - dd) R -> S_p f''''.
# On a wave f = cos: f'' = -f, f'''' = +f, so E + X(...) -> -(G_p - X S_p) f and the wave equation E + ... = -8 pi G T reads
# (G_p - X S_p)[h] = 8 pi G T: model C's mu is -X.  The anomaly's b-part, T_b = (b/3)(Box id - dd) R (trace b Box R; on the RW
# field linear order rho_b = 0, P_b = -(b/3) R'' as in the stored clause (iii)), moved to the left of G = -8 pi G T gives X = 8 pi G b/3.
s_ = sp.symbols("s"); fcos = sp.cos(s_)
chk("(e) f = cos: f'' = -f and f'''' = +f", sp.diff(fcos, s_, 2) == -fcos and sp.diff(fcos, s_, 4) == fcos)
Gn, b_ = sp.symbols("G b")
X = 8*sp.pi*Gn*b_/3
print("     -> mu = -X =", -X, "(the entity states mu = 8 pi G b/3)")
print("ALL OK" if ok else "SOME FAILED")
