import sys, time
sys.path.insert(0, "/home/claude/zero-divisors/lib")
from fractions import Fraction as F
from itertools import product, combinations
import GA
# Cl_Q(5,7): e_j idx 0..3 (+1), f_j idx 4..7 (-1), g0 idx 8 (+1), g1..g3 idx 9..11 (-1)
SQ = tuple([1]*4 + [-1]*4 + [1] + [-1]*3); ONE = GA.sc(1)
def P(*xs):
    out = ONE
    for x in xs: out = GA.mul(out, x, SQ)
    return out
def dag(x):
    out = {}
    for b, c in x.items():
        g = len(b); s = F(-1) ** (g * (g - 1) // 2)
        for k in b: s *= SQ[k]
        out[b] = s * c
    return out
e = [GA.gen(i) for i in range(4)]; f = [GA.gen(4 + i) for i in range(4)]
I4 = P(*[GA.gen(8 + i) for i in range(4)])
v = [GA.scal(F(1, 2), GA.add(e[i], f[i])) for i in range(4)]; w = [dag(x) for x in v]
on = [P(v[i], w[i]) for i in range(4)]; off = [P(w[i], v[i]) for i in range(4)]
P0 = P(*off)                      # all rungs empty (tower labelling: v creates)
Bm = P(*f)
def tau(c, x): return P(GA.add(ONE, GA.scal(c, Bm)), x).get((), F(0))
def sI(I): return P(*[v[i] for i in I], P0)
t0 = time.time()
# ---- 1. stored record coupling, flag F_{alpha,beta}
def U_rec(c, s):
    Pi = GA.add(P(on[2], off[3]), P(off[2], on[3]))
    R = GA.add(GA.sub(ONE, Pi), GA.scal(c, Pi), GA.scal(s, GA.sub(P(v[2], w[3]), P(v[3], w[2]))))
    return GA.add(off[0], P(on[0], R))
def atom_vec(al, be):   # (al v0 + be v1) v2 P0
    return P(GA.add(GA.scal(al, v[0]), GA.scal(be, v[1])), v[2], P0)
for (al, be) in [(F(3,5), F(4,5)), (F(-4,5), F(3,5)), (F(5,13), F(12,13))]:
    for (c, s) in [(F(0), F(1)), (F(3,5), F(4,5))]:
        psi = atom_vec(al, be); E = P(psi, dag(psi))
        U = U_rec(c, s); X = P(U, E, dag(U))
        k = (16 * tau(F(1), X) - 1)
        print("alpha,beta", al, be, "c,s", c, s, " <E>0 =", E.get((), 0), " kappa =", k, " 2ab s =", 2*al*be*s,
              " tau_c(E) c-free:", tau(F(2), E) == F(1, 16))
# skew flag atom: (v0 + v1) v2 P0 /norm: E = psi psi^dag / 2
psi = P(GA.add(v[0], v[1]), v[2], P0); E = GA.scal(F(1,2), P(psi, dag(psi)))
psi2 = P(GA.sub(v[0], v[1]), v[2], P0); E2 = GA.scal(F(1,2), P(psi2, dag(psi2)))
U = U_rec(F(0), F(1))
print("skew flag: E idempotent", GA.eq(P(E, E), E), " tau_2(E) =", tau(F(2), E), " tau_2(U E U^dag) =", tau(F(2), P(U, E, dag(U))), tau(F(2), P(U, E2, dag(U))))
# is U E U^dag = (1/2) y y^dag with y = s_{0,3} +- s_{1,2}?
y = GA.add(sI([0, 3]), sI([1, 2])); ym = GA.sub(sI([0, 3]), sI([1, 2]))
print("  U E U^dag is the projector of s_03 + s_12 or s_03 - s_12:", GA.eq(P(U, E, dag(U)), GA.scal(F(1,2), P(y, dag(y)))), GA.eq(P(U, E, dag(U)), GA.scal(F(1,2), P(ym, dag(ym)))))
# generator: U_{c,s} = 1 + (c-1) on0 Pi + s T, T = on0 (v2 w3 - v3 w2); T^3 = -T
T = P(on[0], GA.sub(P(v[2], w[3]), P(v[3], w[2])))
print("  T^dag = -T:", GA.eq(dag(T), GA.neg(T)), " T^3 = -T:", GA.eq(P(T, T, T), GA.neg(T)),
      " U = 1 + (1-c) T^2 + s T:", GA.eq(U_rec(F(3,5), F(4,5)), GA.add(ONE, GA.scal(F(2,5), P(T, T)), GA.scal(F(4,5), T))))
print("time", time.time() - t0)
# ---- 2. Lie closure over Q: bivectors e_i e_j, f_i f_j and T
def comm(x, y): return GA.sub(P(x, y), P(y, x))
gens = [P(e[i], e[j]) for i, j in combinations(range(4), 2)] + [P(f[i], f[j]) for i, j in combinations(range(4), 2)]
def closure(gens, cap=130):
    basis = []; keys = {}
    rows = []
    def add_vec(x):
        # incremental Gaussian elimination on dict vectors
        x = dict(x)
        for piv, r in rows:
            if piv in x:
                cc = x[piv] / r[piv]
                for k2, v2 in r.items():
                    nv = x.get(k2, F(0)) - cc * v2
                    if nv: x[k2] = nv
                    else: x.pop(k2, None)
        if x:
            piv = min(x.keys())
            rows.append((piv, x)); return True
        return False
    elems = []
    for g in gens:
        if add_vec(g): elems.append(g)
    i = 0
    while i < len(elems) and len(elems) < cap:
        for j in range(i):
            c_ = comm(elems[i], elems[j])
            if c_ and add_vec(c_): elems.append(c_)
        i += 1
    return len(elems)
print("closure of the split-respecting bivectors:", closure(gens))
print("closure with T (stored record coupling generator):", closure(gens + [T]), "of 56 antisymmetric even elements")
print("time", time.time() - t0)
