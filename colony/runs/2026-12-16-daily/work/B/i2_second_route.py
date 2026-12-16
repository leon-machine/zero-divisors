"""I2 scratch (B): F_2 and FV by a second route.  No design: invariant tensor averaging with the frame and
its reciprocal in Cl(1,3) (signature +,-,-,-), the Clifford product doing every contraction.  The one-loop
functions are read from the second-variation formula: for an external pair (chibar, chi) with kinetic symbol
K and a vertex Y[a] linear in the gauge fluctuation a,
   two-point:   - < Y[a] K^{-1} Y[a] >_a
   three-point: + < Y[a] K^{-1} Y[B] K^{-1} Y[a] >_a   +   Y^i K^{-1} Y^j (D W_B D)_{ij}
with <a a> = D - D W_B D, D = 1/Q on each polarisation, W_B the second variation of the cubic term.
kap = the unit of the derivative (d -> kap k), kap^2 = -1; it is carried as a power, never as a number.
Symbols:  Dirac K = kap p (massless part), vertex g u X_a;  ghost K = kap^2 Q(p), vertex kap g f (p'.u);
cubic term g f_abc (d_mu A^a_nu) A^b_mu A^c_nu, whose symmetrised symbol is  - kap g f_abc V(1,2,3).
"""
import sys
sys.path.insert(0, "/home/claude/zero-divisors/lib")
from fractions import Fraction as F
from itertools import product
import GA

SQ = GA.sig(1, 3)
E = [GA.gen(i) for i in range(4)]
ER = [GA.scal(F(SQ[i]), GA.gen(i)) for i in range(4)]     # reciprocal frame
ONE = GA.sc(1)
def P(*xs):
    out = ONE
    for x in xs: out = GA.mul(out, x, SQ)
    return out
def vec(c): 
    out = {}
    for i, x in enumerate(c):
        if x: out = GA.add(out, GA.scal(F(x), E[i]))
    return out
def dot(a, b): return GA.add(P(a, b), P(b, a)).get((), F(0)) / 2
def Qv(a): return dot(a, a)

# ---- invariant averages over directions: <l (x) l> = Q/4 sum e_m (x) e^m ; fourth moment by the three pairings
def avg2(N):
    """N(l1, l2) bilinear, multivector valued; returns the average of N(l,l)/Q(l)."""
    out = {}
    for m in range(4):
        out = GA.add(out, N(E[m], ER[m]))
    return GA.scal(F(1, 4), out)
def avg4(N):
    """N(l1,l2,l3,l4) quadrilinear; average of N(l,l,l,l)/Q(l)^2."""
    out = {}
    for m in range(4):
        for n in range(4):
            out = GA.add(out, N(E[m], ER[m], E[n], ER[n]), N(E[m], E[n], ER[m], ER[n]), N(E[m], E[n], ER[n], ER[m]))
    return GA.scal(F(1, 24), out)

def contract(X):
    out = {}
    for m in range(4): out = GA.add(out, P(ER[m], X, E[m]))
    return out

ok = True
def check(label, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + label); ok = ok and cond

# sample vectors
p = vec((2, 1, -1, 3)); B = vec((1, -2, 0, 1)); pp = vec((1, 0, 2, -1)); al = vec((0, 1, 1, 2)); mass = F(5, 3)

# ---------------- Dirac self-energy --------------------------------------------------------------
# integrand (routing parameter t): e^m ((1+t)p + l) e_m / (Q(l + (1+t)p) Q(l + t p)); gauge parameter xi:
# line (eta - (1-xi) l'l'/Q(l'))/Q(l'), l' = l + t p.   Order one in p, degree -4 in l:
def sigma_log(t, xi):
    t = F(t); xi = F(xi)
    # Feynman part
    part = GA.scal(1 + t, contract(p))                                  # numerator p-term over Q^2
    part = GA.add(part, avg2(lambda l1, l2: GA.scal(-2 * (1 + t) * dot(l2, p) - 2 * t * dot(l2, p), contract(l1))))
    # longitudinal part: -(1-xi) l' ((1+t)p + l) l' / (Q(l+(1+t)p) Q(l')^2), l' = l + t p ; order one in p:
    #  -(1-xi)[ t p l l + (1+t) l p l + t l l p ]/Q^3  + (1-xi) l l l (2(1+t) l.p + 4 t l.p)/Q^4
    lg = avg2(lambda l1, l2: GA.add(GA.scal(t, P(p, l1, l2)), GA.scal(1 + t, P(l1, p, l2)), GA.scal(t, P(l1, l2, p))))
    lg = GA.add(GA.scal(-1, lg), GA.scal((2 * (1 + t) + 4 * t), avg2(lambda l1, l2: GA.scal(dot(l2, p), l1))))
    # (l l l = Q l, so the fourth-moment term reduces to a second moment)
    return GA.add(part, GA.scal(1 - xi, lg))
vals = {(t, xi): sigma_log(t, xi) for t in (0, 1, F(-1, 2), F(2, 3)) for xi in (1, 0, 3)}
check("self-energy average at xi = 1 is -p for four routings", all(GA.eq(vals[(t, 1)], GA.neg(p)) for t in (0, 1, F(-1, 2), F(2, 3))))
check("self-energy average is -xi p (zero in the Landau gauge) for every routing", all(GA.eq(v, GA.scal(-xi, p)) for (t, xi), v in vals.items()))
# mass term: e^m m e_m - (1-xi) l m l / Q
def mass_log(xi):
    return GA.add(contract(GA.sc(mass)), GA.scal(-(1 - F(xi)), avg2(lambda l1, l2: P(l1, GA.sc(mass), l2))))
check("mass term average is (3 + xi) m: 4 m at xi = 1 (stored kernels: -2 xi w and (3 + xi))",
      all(GA.eq(mass_log(xi), GA.sc((3 + F(xi)) * mass)) for xi in (1, 0, 3)))

# ---------------- Dirac vertex, zero external momenta in the loop ------------------------------------
va = avg2(lambda l1, l2: contract(P(l1, B, l2)))                       # e^m l B l e_m / Q^3
check("vertex graph with two Dirac lines: average is +B", GA.eq(va, B))
def Vsym(u1, k1, u2, k2, u3, k3):
    return (dot(u1, u2) * dot(GA.sub(k1, k2), u3) + dot(u2, u3) * dot(GA.sub(k2, k3), u1)
            + dot(u3, u1) * dot(GA.sub(k3, k1), u2))
ZERO = {}
def vb_num(l1, l2):
    # sum_{m,n} e^m l1 e^n V((e_m, l2), (e_n, -l2), (B, 0))
    out = {}
    for m in range(4):
        for n in range(4):
            c = Vsym(E[m], l2, E[n], GA.neg(l2), B, ZERO)
            if c: out = GA.add(out, GA.scal(c, P(ER[m], l1, ER[n])))
    return out
vb = avg2(vb_num)
check("vertex graph with the three-quantum vertex: average is -3 B", GA.eq(vb, GA.scal(-3, B)))

# ---------------- ghost functions (calibration against the stored values) ----------------------------
gh2 = avg2(lambda l1, l2: GA.sc(dot(pp, l1) * 2 * dot(l2, pp)))       # (p.l)(2 l.p)/Q^3
check("ghost two-point: average of the second-order coefficient is Q(p)/2", gh2.get((), 0) == Qv(pp) / 2)
ga_ = avg2(lambda l1, l2: GA.sc(dot(pp, l1) * dot(l2, al)))
def gb_num(l1, l2):
    s = F(0)
    for m in range(4):
        for n in range(4):
            s += dot(pp, ER[m]) * dot(l1, ER[n]) * Vsym(E[m], l2, E[n], GA.neg(l2), al, ZERO)
    return GA.sc(s)
# (p'.l)(l.al) - Q p'.al : the second term is not bilinear in l; do it by hand: V contracted = 2 (p'.l)(l.al) - (p'.l)(l.al) - (p'.al) Q
gb_l = avg2(lambda l1, l2: GA.sc(dot(pp, l1) * dot(l2, al)))
gb = gb_l.get((), F(0)) - dot(pp, al)
check("ghost vertex, three ghost vertices: average p'.al / 4", ga_.get((), 0) == dot(pp, al) / 4)
check("ghost vertex, cubic vertex: average -3/4 p'.al", gb == F(-3, 4) * dot(pp, al))
# cross-check of the hand reduction: e_m, e_n sum with l1 = l2 basis pairs
def gb_full():
    s = F(0)
    for a in range(4):
        la, lb = E[a], ER[a]
        for m in range(4):
            for n in range(4):
                # p'^m l^n V((e_m, l),(e_n,-l),(al,0)) with the two l of p'.l / l.e_n and the l inside V averaged pairwise
                s += dot(pp, ER[m]) * dot(la, ER[n]) * Vsym(E[m], lb, E[n], GA.neg(lb), al, ZERO)
    return s / 4
check("ghost vertex, cubic vertex, direct frame sum: -3/4 p'.al", gb_full() == F(-3, 4) * dot(pp, al))

# ---------------- colour factors on explicit modules ------------------------------------------------
def colour(n):
    """so(n): basis T_ij = e_i e_j / 2 in Cl(n,0); f from commutators; the module of vectors under the
    commutator (generators X_a = ad restricted to vectors).  Returns (C, C_F) and checks the two identities."""
    sq = GA.sig(n, 0)
    gens = []
    for i in range(n):
        for j in range(i + 1, n):
            gens.append(GA.scal(F(1, 2), GA.mul(GA.gen(i), GA.gen(j), sq)))
    def comm(x, y): return GA.sub(GA.mul(x, y, sq), GA.mul(y, x, sq))
    keys = [tuple(sorted(g.keys()))[0] for g in gens]
    def coords(x):  # in the basis gens (blades e_i e_j, coefficient 1/2)
        return [x.get(k, F(0)) * 2 for k in keys]
    d = len(gens)
    f = [[coords(comm(gens[a], gens[b])) for b in range(d)] for a in range(d)]   # f[a][b][c]
    # matrices of X_a on vectors: X_a v = [T_a, v]
    def mat(a):
        M = [[F(0)] * n for _ in range(n)]
        for j in range(n):
            w = comm(gens[a], GA.gen(j))
            for i in range(n): M[i][j] = w.get((i,), F(0))
        return M
    X = [mat(a) for a in range(d)]
    mm = GA.mat_mul
    def madd(A, Bm, c=1): return [[A[i][j] + c * Bm[i][j] for j in range(n)] for i in range(n)]
    # representation property
    rep = all(GA.mat_eq(madd(mm(X[a], X[b]), mm(X[b], X[a]), -1),
                        [[sum(f[a][b][c] * X[c][i][j] for c in range(d)) for j in range(n)] for i in range(n)])
              for a in range(d) for b in range(d))
    C = sum(f[0][a][c] * f[0][a][c] for a in range(d) for c in range(d))       # sum_{ac} f_{0ac} f_{0ac}
    S = [[F(0)] * n for _ in range(n)]
    for a in range(d): S = madd(S, mm(X[a], X[a]))
    CF = -S[0][0]
    casimir = all(S[i][j] == (-CF if i == j else 0) for i in range(n) for j in range(n))
    # X_a X_b X_a = -(C_F - C/2) X_b ;  f_abc X_a X_b = (C/2) X_c
    id1 = True; id2 = True
    for b in range(d):
        Sb = [[F(0)] * n for _ in range(n)]
        for a in range(d): Sb = madd(Sb, mm(mm(X[a], X[b]), X[a]))
        id1 = id1 and GA.mat_eq(Sb, [[-(CF - C / 2) * X[b][i][j] for j in range(n)] for i in range(n)])
        Sc = [[F(0)] * n for _ in range(n)]
        for a in range(d):
            for a2 in range(d):
                if f[a][a2][b]: Sc = madd(Sc, mm(X[a], X[a2]), f[a][a2][b])
        id2 = id2 and GA.mat_eq(Sc, [[C / 2 * X[b][i][j] for j in range(n)] for i in range(n)])
    return C, CF, rep and casimir, id1, id2
for n in (3, 4, 5):
    C, CF, rep, id1, id2 = colour(n)
    print("  so(%d) on vectors: C = %s, C_F = %s" % (n, C, CF))
    check("so(%d): module, Casimir, X_a X_b X_a = -(C_F - C/2) X_b, f_abc X_a X_b = C/2 X_c" % n, rep and id1 and id2)

# ---------------- assembly (signs: kap^2 = -1; relative to the tree function) -------------------------
# two-point: Gamma_1 = - g^2 X_a X_a e^m (kap(p+l))^{-1} e_m / Q = + g^2 C_F kap^{-1} (avg = -p) lam
#            relative to kap p:  - C_F kap^{-2} = + C_F
def assemble(C, CF):
    F2 = -CF * F(-1)            # (-C_F) * kap^{-2}, kap^{-2} = -1
    FV_a = (CF - C / 2)         # + g^3 (X_a X_b X_a) kap^{-2} (avg = +B) = (C_F - C/2)
    FV_b = -(C / 2) * F(-3)     # - g^3 (f_abc X_a X_b) kap kap^{-1} (avg = -3B) = +3/2 C
    return F2, FV_a, FV_b
for (C, CF) in [(F(1), F(1)), (F(2), F(3, 4)), (F(3), F(4, 3)), (F(0), F(1))]:
    F2, FVa, FVb = assemble(C, CF)
    check("C = %s, C_F = %s: F_2 = %s, FV = %s + %s, FV - F_2 = C" % (C, CF, F2, FVa, FVb), FVa + FVb - F2 == C and F2 == CF)
Gh2 = -F(1, 2); GhV = F(1, 8) + F(3, 8)
print("  ghost calibration: Gh_2 = -(-C)(1/2)/(-1) = -1/2 C ; GhV = -(-1/2)(1/4)(-1)... see findings; stored -1/2, 1/8 + 3/8")
print("ALL PASS" if ok else "SOME FAILED")
