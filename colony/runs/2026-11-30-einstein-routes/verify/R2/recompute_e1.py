"""R2: independent recomputation for the quadratic-invariants entity, by a component route.
Fresh data: algebraic curvature tensors built as Kulkarni-Nomizu products of fresh rational symmetric
matrices; Lambda = 11/5 and -7/2; momentum k = 2e0 + e1 + 3e2 - e3 and k = 2e0 + e1.
Tensor side (indices, metric eta = diag(1,-1,-1,-1)): Riem^2, Ric^2, R^2, Weyl by the textbook formula,
Gauss-Bonnet GB = Riem^2 - 4 Ric^2 + R^2.  GA side (own code, GA.py products only): the bivector map
F(e_c ^ e_d) = sum_{a<b} R^{ab}_{cd} e_a e_b, Y(F,G) = sum_{c<d} <F(e_c^e_d) G(e^c^e^d)>, and
M(u,v) = <(u ^ v ^ I ^ V) i6> built from I = ninf + (Lambda/6) n0, V = n0 - (3/Lambda) I, contracted on the
form indices with the permutation symbol.  Claims tested:
  Y = -(1/4) Riem^2;  Mw = Y + tr(Ric0^2) = -(1/4) GB;  Y(F_W,F_W) = Y(Weyl) - (1/2) Ric0^2 - (1/24)(S-4L)^2;
  symbols: Ric0^2 on TT h = Q^2 tr(h^2)/4; on h = id: Ric0^2 = 3Q^2/4, S^2 = 9 Q^2; GB symbol 0.
Exact arithmetic only."""
import sys
from fractions import Fraction as Fr
from itertools import permutations, combinations
sys.path.insert(0, "/home/claude/zero-divisors/lib")
import GA

ETA = [1, -1, -1, -1]
S6 = (1, -1, -1, -1, 1, -1)
E = [GA.gen(i) for i in range(6)]
def mul(x, y): return GA.mul(x, y, S6)
def sc(x): return x.get((), Fr(0))
def gr(x, k): return {b: c for b, c in x.items() if len(b) == k}
R4 = range(4)

def perm_sign(p):
    s = 1
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]: s = -s
    return s
EPS = {p: perm_sign(p) for p in permutations(range(4))}
def eps(*idx): return EPS.get(tuple(idx), 0)

def KN(A, B):
    """Kulkarni-Nomizu product, all indices down: (A o B)_{abcd}."""
    return {(a, b, c, d): A[a][c]*B[b][d] + A[b][d]*B[a][c] - A[a][d]*B[b][c] - A[b][c]*B[a][d]
            for a in R4 for b in R4 for c in R4 for d in R4}
def add(T, U, s=1): return {k: T[k] + s*U[k] for k in T}
def up_first_two(T):  # R^{ab}_{cd}
    return {(a, b, c, d): ETA[a]*ETA[b]*T[(a, b, c, d)] for (a, b, c, d) in T}
def ricci_down(T):     # Ric_{bd} = R^a_{bad}
    return [[sum(ETA[a]*T[(a, b, a, d)] for a in R4) for d in R4] for b in R4]
def scal(Ric): return sum(ETA[b]*Ric[b][b] for b in R4)
def riem_sq(T): return sum(ETA[a]*ETA[b]*ETA[c]*ETA[d]*T[k]**2 for k in T for (a, b, c, d) in [k])
def ric_sq(Ric): return sum(ETA[a]*ETA[b]*Ric[a][b]**2 for a in R4 for b in R4)
def ric0_sq(Ric):
    s = scal(Ric); return ric_sq(Ric) - s*s/4
g = [[Fr(ETA[a]) if a == b else Fr(0) for b in R4] for a in R4]
def weyl(T):
    Ric = ricci_down(T); s = scal(Ric)
    Sch = [[(Ric[a][b] - s*g[a][b]/6)/2 for b in R4] for a in R4]
    return add(T, KN(g, Sch), -1)

def biv_map(T):
    """F(e_c ^ e_d) for c < d, from R^{ab}_{cd}."""
    Tu = up_first_two(T); out = {}
    for c, d in combinations(R4, 2):
        x = {}
        for a, b in combinations(R4, 2):
            if Tu[(a, b, c, d)] != 0:
                x = GA.add(x, GA.scal(Tu[(a, b, c, d)], mul(E[a], E[b])))
        out[(c, d)] = x
    return out
def Y(F, G):
    return sum(ETA[c]*ETA[d]*sc(mul(F[(c, d)], G[(c, d)])) for (c, d) in F)
def make_M(lam):
    n0 = GA.scal(Fr(1, 2), GA.add(E[4], E[5])); ni = GA.sub(E[4], E[5])
    I = GA.add(ni, GA.scal(lam/6, n0)); V = GA.sub(n0, GA.scal(Fr(3)/lam, I))
    i6 = E[0]
    for j in range(1, 6): i6 = mul(i6, E[j])
    def M(u, v):
        w = gr(mul(gr(mul(gr(mul(u, v), 4), I), 5), V), 6)
        return sc(mul(w, i6))
    return M
def Mw(F, G, M):
    tot = Fr(0)
    for (c, d) in F:
        for (e, f) in G:
            s = eps(c, d, e, f)
            if s: tot += s*M(F[(c, d)], G[(e, f)])
    return tot

ok = True
def chk(label, cond):
    global ok
    ok = ok and cond
    print(("ok   " if cond else "FAIL ") + label)

# fresh data
A1 = [[Fr(2), Fr(1), Fr(0), Fr(-1)], [Fr(1), Fr(3), Fr(2), Fr(0)], [Fr(0), Fr(2), Fr(-1), Fr(1, 2)], [Fr(-1), Fr(0), Fr(1, 2), Fr(5)]]
A2 = [[Fr(1), Fr(0), Fr(3), Fr(1)], [Fr(0), Fr(-2), Fr(1), Fr(4)], [Fr(3), Fr(1), Fr(1, 3), Fr(0)], [Fr(1), Fr(4), Fr(0), Fr(2)]]
A3 = [[Fr(0), Fr(1), Fr(1), Fr(2)], [Fr(1), Fr(1), Fr(0), Fr(-3)], [Fr(1), Fr(0), Fr(2), Fr(1)], [Fr(2), Fr(-3), Fr(1), Fr(-1)]]
samples = [add(add(KN(A1, A2), KN(A3, A3), Fr(2, 3)), KN(A1, A1), -1), add(KN(A2, A3), KN(A1, A3), 3)]
for lam in (Fr(11, 5), Fr(-7, 2)):
    M = make_M(lam); c = lam/3
    idT = {(a, b, cc, d): ETA[a]*ETA[b]*0 for a in R4 for b in R4 for cc in R4 for d in R4}
    # identity map of bivectors: R_{abcd} = g_ac g_bd - g_ad g_bc
    idT = KN(g, g)
    idT = {k: v/2 for k, v in idT.items()}
    chk(f"Lambda={lam}: identity curvature has Ric = 3 g, S = 12", ricci_down(idT) == [[3*x for x in r] for r in g] and scal(ricci_down(idT)) == 12)
    for T in samples:
        F = biv_map(T); Ric = ricci_down(T); s = scal(Ric)
        y = Y(F, F); m = Mw(F, F, M)
        GB = riem_sq(T) - 4*ric_sq(Ric) + s*s
        chk(f"Lambda={lam}: Y = -(1/4) Riem^2", y == -riem_sq(T)/4)
        chk(f"Lambda={lam}: Mw = Y + tr(Ric0^2) = -(1/4) GB", m == y + ric0_sq(Ric) and m == -GB/4)
        Wt = weyl(T)
        chk(f"Lambda={lam}: Weyl part has zero Ricci", all(x == 0 for r in ricci_down(Wt) for x in r))
        FW = biv_map(add(T, idT, -c))
        yW = Y(biv_map(Wt), biv_map(Wt))
        chk(f"Lambda={lam}: Y(F_W,F_W) = Y(W,W) - Ric0^2/2 - (S-4L)^2/24",
            Y(FW, FW) == yW - ric0_sq(Ric)/2 - (s - 4*lam)**2/24)
        chk(f"Lambda={lam}: Mw(F_W,F_W) = Y(W,W) + Ric0^2/2 - (S-4L)^2/24",
            Mw(FW, FW, M) == yW + ric0_sq(Ric)/2 - (s - 4*lam)**2/24)
        chk(f"Lambda={lam}: Y(F_W,F_W) = Y(R,R) + (L/3) S - (2/3) L^2", Y(FW, FW) == y + lam*s/3 - Fr(2, 3)*lam**2)

# symbols on the linearised curvature R_k[h](B) = (1/2) k ^ h(k . B), built in components:
# R^{ab}_{cd} from (1/2) k ^ (k_c h(e_d) - k_d h(e_c)), h(e_d) = sum_n H[d][n] e_n, k_c = k . e_c
def lin_curv(H, k):
    kl = [ETA[i]*k[i] for i in R4]  # k . e_c
    # vector v_cd = k_c h(e_d) - k_d h(e_c) (components on e_n); bivector (1/2) k ^ v: coefficient of e_a^e_b (a<b) = (k^a v^b - k^b v^a)/2
    Tu = {}
    for cc in R4:
        for d in R4:
            v = [kl[cc]*H[d][n] - kl[d]*H[cc][n] for n in R4]
            for a in R4:
                for b in R4:
                    Tu[(a, b, cc, d)] = Fr(k[a]*v[b] - k[b]*v[a], 2)
    return {(a, b, cc, d): ETA[a]*ETA[b]*Tu[(a, b, cc, d)] for (a, b, cc, d) in Tu}  # lower a, b
def bianchi(T):
    return all(T[(a, b, c, d)] + T[(a, c, d, b)] + T[(a, d, b, c)] == 0 for a in R4 for b in R4 for c in R4 for d in R4)
def Qv(k): return sum(ETA[i]*k[i]*k[i] for i in R4)
def sym_from_vectors(u, v):  # h(a) = (a.u) v + (a.v) u  ->  H[m][n] = u_m v^n + v_m u^n  with u_m = eta_m u^m
    return [[Fr(ETA[m]*u[m]*v[n] + ETA[m]*v[m]*u[n]) for n in R4] for m in R4]
def trh2(H): return sum(H[m][n]*H[n][m] for m in R4 for n in R4)
k = (2, 1, 0, 0); m1 = (0, 0, 1, 0); m2 = (1, 2, 0, 0)  # k.m1 = 0, k.m2 = 2 - 2 = 0
Htt = sym_from_vectors(m1, m2)
T = lin_curv(Htt, k); Ric = ricci_down(T)
chk("linearised curvature obeys the cyclic identity (TT case)", bianchi(T))
chk("TT: scalar 0, tr h^2 = 6, Ric0^2 = Q^2 tr(h^2)/4 = 27/2", scal(Ric) == 0 and trh2(Htt) == 6 and ric0_sq(Ric) == Fr(27, 2) and Fr(Qv(k))**2*6/4 == Fr(27, 2))
chk("TT: Gauss-Bonnet symbol 0", riem_sq(T) - 4*ric_sq(Ric) + scal(Ric)**2 == 0)
k2 = (2, 1, 3, -1)  # Q = 4 - 1 - 9 - 1 = -7
Hid = [[Fr(1) if m == n else Fr(0) for n in R4] for m in R4]
T = lin_curv(Hid, k2); Ric = ricci_down(T); q = Qv(k2)
chk("id: S = 3Q, S^2 = 9Q^2, Ric0^2 = 3Q^2/4, GB symbol 0",
    bianchi(T) and scal(Ric) == 3*q and scal(Ric)**2 == 9*q*q and ric0_sq(Ric) == Fr(3*q*q, 4)
    and riem_sq(T) - 4*ric_sq(Ric) + scal(Ric)**2 == 0)
# generic h: GB symbol vanishes and Y symbol = - Ric0 symbol
Hg = [[Fr(1), Fr(2), Fr(0), Fr(-1)], [Fr(2), Fr(-3), Fr(1), Fr(1)], [Fr(0), Fr(1), Fr(4), Fr(2)], [Fr(-1), Fr(1), Fr(2), Fr(1, 2)]]
T = lin_curv(Hg, k2); Ric = ricci_down(T)
chk("generic h: GB symbol 0 and Y symbol = -Ric0 symbol", riem_sq(T) - 4*ric_sq(Ric) + scal(Ric)**2 == 0
    and Y(biv_map(T), biv_map(T)) == -ric0_sq(Ric))
print("ALL OK" if ok else "SOME FAILED")
