"""R1's own exact recomputations (Fractions, lib/GA.py). Run: python3 own.py from LAB with lib on the path."""
import sys
from fractions import Fraction as F
from itertools import combinations, product
sys.path.insert(0, "lib")
import GA

SQ = (1, -1, -1, -1, 1, -1, 1)          # e0 e1 e2 e3 nu e- e  (e adjoined, I7 = I6 e)
G = [GA.gen(i) for i in range(7)]
e0, e1, e2, e3, nu, em, ee = G
ONE = GA.sc(F(1))


def m(*xs):
    r = ONE
    for x in xs:
        r = GA.mul(r, x, SQ)
    return r


def add(*xs): return GA.add(*xs)
def sc(c, x): return GA.scal(F(c), x)
def ip(a, b): return GA.dot(a, b, SQ)
def Q(a): return ip(a, a)
def eq(a, b): return GA.eq(a, b)
def comm(a, b): return GA.sub(m(a, b), m(b, a))
def vec(*c): return add(*[sc(ci, G[i]) for i, ci in enumerate(c)]) if any(c) else {}


NINF = add(nu, em)
N0 = sc(F(1, 2), GA.sub(nu, em))
I4 = m(e0, e1, e2, e3)
E = m(nu, em)
I6 = m(I4, E)
I7 = m(I6, ee)
Z = m(e0, nu)
def X(x): return add(N0, x, sc(-Q(x) / 2, NINF))
def P(a): return sc(F(1, 2), m(a, NINF))
def T(x): return add(ONE, P(x))
def Ti(x): return GA.sub(ONE, P(x))
def RS(x, y): return add(X(x), sc(Q(y) / 2, NINF)), GA.sub(y, sc(ip(x, y), NINF))
def Zm(x, y):
    R, S = RS(x, y)
    return sc(1 / Q(y), m(S, R))
def cconj(A): return {b: c * (-1) ** (len(b) * (len(b) + 1) // 2) for b, c in A.items()}

out = []
def rep(label, ok):
    out.append(("ok  " if ok else "BAD ") + label)

# ---- (2) a rational tube point of my own ------------------------------------------
x = vec(1, 2, -1, F(1, 2)); y = vec(3, 1, 2, 0)      # Q(y) = 9 - 1 - 4 = 4
R, S = RS(x, y)
rep("Q(R)=Q(S)=Q(y)=4, R.S=0: %s %s %s %s" % (Q(R), Q(S), Q(y), ip(R, S)), (Q(R), Q(S), Q(y), ip(R, S)) == (4, 4, 4, 0))
z = Zm(x, y)
rep("Z_m^2 = -1", eq(m(z, z), GA.sc(F(-1))))
yinv = sc(1 / Q(y), y)
rep("Z_m = T_x (P_y + y^-1 n0) T_x^-1", eq(z, m(T(x), add(P(y), m(yinv, N0)), Ti(x))))
Xm = add(R, m(I7, S)); Xb = GA.sub(R, m(I7, S))
rep("Z_m X(m) = -I7 X(m)", eq(m(z, Xm), GA.neg(m(I7, Xm))))
rep("Z_m X(mbar) = +I7 X(mbar)", eq(m(z, Xb), m(I7, Xb)))
rep("{X(m),X(mbar)} = 4Q(y) = 16", eq(add(m(Xm, Xb), m(Xb, Xm)), GA.sc(F(16))))
# I7 acts on X(m) through a different element than I6 and I4: they are not equal on X(m)
rep("I6 X(m) != I7 X(m) and I4 X(m) != I7 X(m) (units distinct)",
    not eq(m(I6, Xm), m(I7, Xm)) and not eq(m(I4, Xm), m(I7, Xm)))
# adjoint A -> Z conj(A) Z^-1 on vectors
def dag(A): return m(z, cconj(A), GA.neg(z))
cnt_plus = sum(eq(dag(v), v) for v in (R, S))
cnt_minus = 0
for v in G[:6]:
    vp = GA.sub(v, add(sc(ip(v, R) / Q(R), R), sc(ip(v, S) / Q(S), S)))
    cnt_minus += eq(dag(vp), GA.neg(vp))
rep("adjoint +1 on P_m (2), -1 on complement (6 projections)", (cnt_plus, cnt_minus) == (2, 6))
# independent inverse route: from a non-orthogonal basis of P_m with square Gram determinant
a = add(R, sc(2, S)); b = GA.sub(sc(3, R), S)
gram = (Q(a), ip(a, b), Q(b))
det = gram[0] * gram[2] - gram[1] ** 2
rep("Gram of (R+2S, 3R-S) = %s, det %s = 28^2" % (gram, det), det == 784)
# complex null v = alpha a + b with alpha = (-a.b + I7 sqrt(det))/Q(a), orientation (S-ish first? test both)
for sgn in (1, -1):
    alpha_re, alpha_im = -gram[1] / gram[0], sgn * F(28) / gram[0]
    v = add(sc(alpha_re, a), sc(alpha_im, m(I7, a)), b)
    nullv = GA.is_zero(m(v, v))
    # normalise by <v, ninf> = c in span{1,I7}: c = cr + I7 ci
    vr = {k: c for k, c in v.items() if len(k) == 1}
    vi = GA.neg(m(I7, GA.sub(v, vr)))
    cr, ci = ip(vr, NINF), ip(vi, NINF)
    d = cr * cr + ci * ci
    # 1/c = (cr - I7 ci)/d
    w = sc(F(1) / d, add(sc(cr, v), sc(-ci, m(I7, v))))
    wr = {k: c for k, c in w.items() if len(k) == 1}
    wi = GA.neg(m(I7, GA.sub(w, wr)))
    xr = {k: c for k, c in wr.items() if k[0] < 4 and c != 0}
    yi = {k: c for k, c in wi.items() if k[0] < 4 and c != 0}
    same = eq(xr, x) and (eq(yi, y) or eq(yi, GA.neg(y)))
    rep("inverse route (sign %d): null %s, recovers x and y = %s" % (sgn, nullv, "+y" if eq(yi, y) else "-y"), nullv and same)

# centraliser of Z_m in the 15 bivectors: rank of ad
BIV = [m(G[i], G[j]) for i, j in combinations(range(6), 2)]
def coords(B): return [B.get((i, j), F(0)) for i, j in combinations(range(6), 2)]
rep("rank ad(Z_m) on bivectors = 8", GA.rank_of_vectors([coords(comm(z, B)) for B in BIV]) == 8)

# ---- (3) the boundary ------------------------------------------------------------
y0 = vec(F(5, 3), F(4, 3), 0, 0)                   # Q = 1
avec = GA.sub(y0, sc(ip(x, y0), NINF))
N = m(avec, X(x))
for t in (F(1, 5), F(7, 2)):
    rep("Z_{x+I7 t y0} = N/t + t P_y0 at t=%s" % t, eq(Zm(x, sc(t, y0)), add(sc(1 / t, N), sc(t, P(y0)))))
rep("N^2 = 0, N X(x) = X(x) N = 0", GA.is_zero(m(N, N)) and GA.is_zero(m(N, X(x))) and GA.is_zero(m(X(x), N)))
y0b = vec(F(5, 4), 0, F(3, 4), 0)
Nb = m(GA.sub(y0b, sc(ip(x, y0b), NINF)), X(x))
rep("limit bivector depends on direction (N(y0) != N(y0')), radical X(x) common", not eq(N, Nb) and GA.is_zero(m(Nb, X(x))))
# limit plane Gram
rep("limit plane span(X(x), a) Gram = [[0,0],[0,1]]", (Q(X(x)), ip(X(x), avec), Q(avec)) == (0, 0, 1))

# ---- (6) de Sitter at H = 3/2 ------------------------------------------------------
H = F(3, 2); Lam = 3 * H * H; rho = 2 / H
IL = add(NINF, sc(Lam / 6, N0))
u = vec(F(5, 3), F(4, 3), 0, 0); s = vec(F(4, 3), F(5, 3), 0, 0)
n, n2 = add(u, s), GA.sub(u, s)
def Gn(a): return sc(F(1, 2), m(a, IL))
K = sc(F(1, 2), m(s, u))
zu = Zm({}, sc(rho, u))
rep("Q(I_L) = H^2 = 9/4", Q(IL) == F(9, 4))
rep("H Z = u I_L = G_n + G_n'", eq(sc(H, zu), m(u, IL)) and eq(sc(H, zu), add(Gn(n), Gn(n2))))
rep("[K,G_n] = G_n, [K,G_n'] = -G_n', [G_n,G_n'] = -2H^2 K, G^2 = 0, [K,I_L] = 0",
    eq(comm(K, Gn(n)), Gn(n)) and eq(comm(K, Gn(n2)), GA.neg(Gn(n2))) and eq(comm(Gn(n), Gn(n2)), sc(-2 * H * H, K))
    and GA.is_zero(m(Gn(n), Gn(n))) and GA.is_zero(m(Gn(n2), Gn(n2))) and GA.is_zero(comm(K, IL)))
D = comm(K, zu)
rep("D = (G_n - G_n')/H, [K,D] = Z, [Z,D] = 4K",
    eq(sc(H, D), GA.sub(Gn(n), Gn(n2))) and eq(comm(K, D), zu) and eq(comm(zu, D), sc(4, K)))
# lowest-weight ladder with I7 as central unit
Lp, Lm = add(K, sc(F(1, 2), m(I7, D))), GA.sub(K, sc(F(1, 2), m(I7, D)))
rep("[Z,L+-] = +-2 I7 L+-, [L-,L+] = I7 Z",
    eq(comm(zu, Lp), sc(2, m(I7, Lp))) and eq(comm(zu, Lm), sc(-2, m(I7, Lm))) and eq(comm(Lm, Lp), m(I7, zu)))
for rr in (F(1), F(2)):
    rk = GA.rank_of_vectors([coords(b) for b in (Gn(n), Gn(n2), K, Zm({}, sc(rr, u)))])
    rep("rho=%s: Z_rho in span(G_n,G_n',K)? rank %d (4 = no)" % (rr, rk), rk == 4)
# entity 2 (iii) duplicate: Z_rho at rho=2/H equals (rho/2) e0 I_L with u = e0
rep("entity-2 (iii) form: Z_{I7 rho e0} = (rho/2) e0 I_L", eq(Zm({}, sc(rho, e0)), sc(rho / 2, m(e0, IL))))

# ---- (7) entity 2: nilpotent halves with my own u, w ----------------------------------
uu = add(sc(F(3, 5), e0), sc(F(4, 5), nu)); up = add(sc(F(-4, 5), e0), sc(F(3, 5), nu))
w = add(sc(F(2, 3), e1), sc(F(1, 3), e2), sc(F(2, 3), em))
Nn = sc(F(1, 2), m(uu, add(up, w))); Nn2 = sc(F(1, 2), m(uu, GA.sub(up, w)))
rep("u u' = Z, Q(w) = -1, N^2 = N'^2 = 0, N + N' = Z, 2N - Z = u w",
    eq(m(uu, up), Z) and Q(w) == -1 and GA.is_zero(m(Nn, Nn)) and GA.is_zero(m(Nn2, Nn2))
    and eq(add(Nn, Nn2), Z) and eq(GA.sub(sc(2, Nn), Z), m(uu, w)))
# alternative route to (ii): the so(1,2) relations at a general tube point give every boost directly
zg = Zm(x, y); a1 = sc(F(1, 2), S); a2 = sc(F(1, 2), R)     # orthonormal frame of P_m, a1 a2 = Z_m
rep("a1 a2 = Z_m", eq(m(a1, a2), zg))
wv = GA.sub(e2, add(sc(ip(e2, R) / Q(R), R), sc(ip(e2, S) / Q(S), S)))
c = -Q(wv)
Kg = sc(F(1, 2), m(wv, a1)); Dg = comm(Kg, zg)
rep("general m: Q(w)=-%s, [K,D] = c Z_m, [Z_m,D] = 4K" % c, eq(comm(Kg, Dg), sc(c, zg)) and eq(comm(zg, Dg), sc(4, Kg)))

# ---- (5) the signs -------------------------------------------------------------------
def refl(v):
    vinv = sc(1 / Q(v), v)
    return lambda A: GA.neg(m(v, A, vinv))
def sign_of(A, B):
    if eq(A, B): return 1
    if eq(A, GA.neg(B)): return -1
    return 0
pats = set()
rows = []
for i in range(6):
    r = refl(G[i])
    img = [r(G[j]) for j in range(6)]
    sZ = sign_of(m(img[0], img[4]), Z)
    sI4 = sign_of(m(img[0], img[1], img[2], img[3]), I4)
    sE = sign_of(m(img[4], img[5]), E)
    sI6 = sign_of(m(*img), I6)
    rows.append((i, sZ, sI4, sE, sI6))
for k in range(7):
    for sub_ in combinations(range(6), k):
        p = [1, 1, 1]
        for i in sub_:
            p = [p[0] * rows[i][1], p[1] * rows[i][2], p[2] * rows[i][3]]
        pats.add(tuple(p))
rep("single reflections (gen, Z, I4, E, I6): %s; patterns of (Z,I4,E) reached: %d" % (rows, len(pats)), len(pats) == 8)
rep("I6 sign = I4 sign * E sign for every reflection", all(r_[4] == r_[2] * r_[3] for r_ in rows))
rep("E = n0 ^ n_inf (fixed by the point embedding)", eq(E, sc(F(1, 2), GA.sub(m(N0, NINF), m(NINF, N0)))))

# the eight J_s, their pure spinors in Cl(2,4) (6 generators), and the energy sign with a Hilbert-unit sign eps
SQ6 = SQ[:6]
def m6(*xs):
    r = ONE
    for x_ in xs:
        r = GA.mul(r, x_, SQ6)
    return r
blades = [b for k in range(7) for b in combinations(range(6), k)]
I6b = m6(*G[:6])
table = []
for s0, s1, s2 in product((1, -1), repeat=3):
    J = {0: sc(s0, nu), 4: sc(-s0, e0), 1: sc(s1, e2), 2: sc(-s1, e1), 3: sc(s2, em), 5: sc(-s2, e3)}
    # linear map psi -> (v psi - (J v) psi I6) for v in frame; kernel = pure spinors
    rowsM = []
    for i in range(6):
        cols = []
        for b in blades:
            psi = {b: F(1)}
            img = GA.sub(m6(G[i], psi), m6(J[i], psi, I6b))
            cols.append([img.get(bb, F(0)) for bb in blades])
        for r_ in range(64):
            rowsM.append([cols[c_][r_] for c_ in range(64)])
    ker = GA.field_kernel(rowsM)
    psi = {blades[k]: v for k, v in enumerate(ker[0]) if v != 0}
    zpsi_ok = eq(m6(Z, psi), sc(-s0, m6(psi, I6b)))
    om = sign_of(m6(G[0], J[0], G[1], J[1], G[3], J[3]), I6b)
    operp = sign_of(m6(G[1], J[1], G[3], J[3]), m6(e1, e2, e3, em))
    # energy of the vacuum under the Hilbert unit read as eps * (right I6): E_Z psi = -(eps R_I6)(Z psi)
    signs = []
    for eps in (1, -1):
        en = sc(-eps, m6(m6(Z, psi), I6b))
        signs.append(sign_of(en, psi))
    table.append(((s0, s1, s2), len(ker), zpsi_ok, om, operp, signs))
rep("pure spinor space dim 8 for each J_s, Z psi = -s0 psi I6 on it",
    all(t_[1] == 8 and t_[2] for t_ in table))
rep("family om = -s0 s1 s2 and P-perp orientation = s1 s2",
    all(t_[3] == -t_[0][0] * t_[0][1] * t_[0][2] and t_[4] == t_[0][1] * t_[0][2] for t_ in table))
rep("(s0, s1s2) patterns, two flags each: %s" % sorted({(t_[0][0], t_[0][1] * t_[0][2]) for t_ in table}),
    len({(t_[0][0], t_[0][1] * t_[0][2]) for t_ in table}) == 4)
en_tab = {(t_[0][0], eps): t_[5][k] for t_ in table for k, eps in enumerate((1, -1))}
rep("vacuum energy sign depends on (s0, eps) as -s0*eps... table %s" % sorted(en_tab.items()),
    all(v == -k[0] * k[1] for k, v in en_tab.items()))

for line in out:
    print(line)
print("ALL OK" if all(l.startswith("ok") for l in out) else "SOME BAD")
