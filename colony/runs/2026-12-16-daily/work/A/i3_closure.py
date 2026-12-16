"""I3 scratch: the stored contact term on four modes; weight components; Lie closures by exact rank."""
import sys, os, importlib.util, time
LAB = "/home/claude/zero-divisors"
sys.path.insert(0, os.path.join(LAB, "lib"))
import tp_premise, GA
tp_premise.configure(os.path.join(LAB, "store"))
from fractions import Fraction as F
from itertools import combinations
QI = GA.QI
p = os.path.join(LAB, "store/claims/field-theory.contact-interactions-tower/check.py")
spec = importlib.util.spec_from_file_location("ct", p); ct = importlib.util.module_from_spec(spec); spec.loader.exec_module(ct)
t0 = time.time()
cf = ct.CONFIGS[0]
us = [ct._spinor(k) for k in cf]
H12 = ct._H(us)                       # in Cl(1,3) x four planes (generators 4..11), ground part in span{1, I4}
print("terms of H:", len(H12), "t", round(time.time() - t0, 2))
# convert to Cl(4,4) with QI coefficients: generators order e1 f1 e2 f2 e3 f3 e4 f4 = stored 4..11
S8 = tuple([1, -1] * 4)
H = {}
for b, c in H12.items():
    g = tuple(i for i in b if i < 4); tw = tuple(i - 4 for i in b if i >= 4)
    assert g in ((), (0, 1, 2, 3))
    # blade ordering: ground indices come first in the sorted blade, so b = g + tower: I4 * tower blade
    z = QI(c, 0) if g == () else QI(0, c)
    H[tw] = H.get(tw, QI(0)) + z
H = {b: c for b, c in H.items() if c != QI(0)}
print("tower blades:", len(H), "grades", sorted({len(b) for b in H}))
def mul(x, y): return GA.mul(x, y, S8)
def addq(*xs):
    out = {}
    for x in xs:
        for b, c in x.items():
            out[b] = out.get(b, QI(0)) + c
    return {b: c for b, c in out.items() if c != QI(0)}
def sc(c, x): return {b: c * v for b, v in x.items() if c * v != QI(0)}
def comm(x, y): return addq(mul(x, y), sc(QI(-1), mul(y, x)))
def dag(x):
    """adjoint: inverse on blades, conjugation of the unit."""
    out = {}
    for b, c in x.items():
        g = len(b); sign = (-1) ** (g * (g - 1) // 2)
        for i in b:
            if S8[i] == -1: sign = -sign
        out[b] = c.conj() * sign
    return out
ONEQ = {(): QI(1)}
e = [{(2 * j,): QI(1)} for j in range(4)]; f = [{(2 * j + 1,): QI(1)} for j in range(4)]
v = [sc(QI(F(1, 2)), addq(e[j], f[j])) for j in range(4)]
w = [sc(QI(F(1, 2)), addq(e[j], sc(QI(-1), f[j]))) for j in range(4)]
n = [mul(v[j], w[j]) for j in range(4)]
I4 = QI(0, 1)
print("H self-adjoint:", addq(dag(H), sc(QI(-1), H)) == {})
QA = addq(n[0], n[2]); QB = addq(n[1], n[3])
print("commutes with QA, QB:", comm(H, QA) == {}, comm(H, QB) == {})
# weight component alpha = (-1,-1,+1,+1): X = v2 v3 w1 w0 type
def ad(j, x): return comm(n[j], x)
def proj(x, alpha):
    for j, a in enumerate(alpha):
        a1 = ad(j, x); a2 = ad(j, a1)
        if a == 1: x = sc(QI(F(1, 2)), addq(a2, a1))
        elif a == -1: x = sc(QI(F(1, 2)), addq(a2, sc(QI(-1), a1)))
        else: x = addq(x, sc(QI(-1), a2))
    return x
X = mul(mul(v[2], v[3]), mul(w[1], w[0]))
Ha = proj(H, (-1, -1, 1, 1))
# coefficient
b0 = next(iter(X)); mcoef = Ha.get(b0, QI(0)) / X[b0]
print("H_alpha = m X:", addq(Ha, sc(QI(-1) * mcoef, X)) == {}, " m =", mcoef)
ga = ct._mdot(ct._cur(us[2], us[0]), ct._cur(us[3], us[1]))
print("stored amplitude J_A(3,1).J_B(4,2) =", ga)
for alpha in [(-1, 1, 1, -1), (1, 1, -1, -1), (1, -1, -1, 1), (0, 0, 0, 0), (1, 0, -1, 0), (0, 1, 0, -1)]:
    comp = proj(H, alpha)
    print(alpha, "terms", len(comp))
print("t", round(time.time() - t0, 2))

# ---- T' by nested commutators of I4 n_j and I4 H
def D(j, x): return comm(sc(I4, n[j]), x)
Y = sc(I4, H)
for j in range(4):
    Y = D(j, D(j, Y))                       # I4 times the sum of the components with every |alpha_j| = 1
Y2 = sc(QI(F(1, 2)), addq(Y, sc(QI(-1), D(0, D(1, Y)))))      # I4 (m X + mbar X^dagger)
Xd = dag(X)
print("Y2 = I4 (m X + mbar X^dag):", addq(Y2, sc(QI(-1) * I4, addq(sc(mcoef, X), sc(mcoef.conj(), Xd)))) == {})
Y3 = D(0, Y2)                               # m X - mbar X^dag
print("Y3 = m X - mbar X^dag:", addq(Y3, sc(QI(-1), addq(sc(mcoef, X), sc(QI(-1) * mcoef.conj(), Xd)))) == {})
a, b = mcoef.re, mcoef.im
T = sc(QI(1 / (a * a + b * b)), addq(sc(QI(a), Y3), sc(QI(-b), Y2)))
print("T' = X - X^dag:", addq(T, sc(QI(-1), addq(X, sc(QI(-1), Xd)))) == {}, " rational:", all(c.im == 0 for c in T.values()), "terms", len(T))
T2 = mul(T, T); T3 = mul(T2, T)
print("T^3 = -T:", addq(T3, T) == {}, " T^dag = -T:", addq(dag(T), T) == {})
E0 = mul(mul(n[0], n[1]), mul(addq(ONEQ, sc(QI(-1), n[2])), addq(ONEQ, sc(QI(-1), n[3]))))
Bm = mul(mul(f[0], f[1]), mul(f[2], f[3]))
def tau(c, x):
    y = mul(addq(ONEQ, sc(QI(c), Bm)), x)
    return y.get((), QI(0))
print("tau_c(E0) at c = 0, 2:", tau(F(0), E0), tau(F(2), E0))
for (C, S) in ((F(3, 5), F(4, 5)), (F(3, 5), F(-4, 5)), (F(20, 29), F(21, 29))):
    u = addq(ONEQ, sc(QI(1 - C), T2), sc(QI(S), T))
    print("unitary:", addq(mul(u, dag(u)), sc(QI(-1), ONEQ)) == {}, end=" ")
    Eu = mul(mul(u, E0), dag(u))
    vals = [tau(F(c), Eu) for c in (0, 1, 2, -2)]
    print("C,S =", C, S, " tau_c(u E0 u^dag) for c = 0, 1, 2, -2:", vals, " 16*slope:", (vals[1].re - vals[0].re) * 16)
print("t", round(time.time() - t0, 2))

# ---- module representation: basis s_I = v_I P0, I subset of modes; matrices with QI entries
P0 = ONEQ
for j in range(4):
    P0 = mul(P0, mul(w[j], v[j]))
subsets = [c for r in range(5) for c in combinations(range(4), r)]
basis = []
for I in subsets:
    x = P0
    for j in reversed(I):
        x = mul(v[j], x)
    basis.append(x)
keys = [next(iter(sorted(x))) for x in basis]
def coords(x):
    """coordinates of x in span(basis) (left ideal), solving by a triangular choice of blades."""
    # generic small linear solve over QI: use blades of each basis element
    blades = sorted({b for y in basis for b in y})
    M = [[y.get(b, QI(0)) for y in basis] for b in blades]
    rhs = [x.get(b, QI(0)) for b in blades]
    return GA.field_solve(M, rhs)
# faster: find for each basis vector a blade that only it contains
uniq = []
for i, y in enumerate(basis):
    cand = [b for b in y if all(b not in z for k, z in enumerate(basis) if k != i)]
    uniq.append(cand[0] if cand else None)
print("unique blades found:", all(u is not None for u in uniq))
def rep(x):
    cols = []
    for y in basis:
        z = mul(x, y)
        cols.append([z.get(uniq[i], QI(0)) / basis[i][uniq[i]] for i in range(16)])
    return [[cols[j][i] for j in range(16)] for i in range(16)]
def mm(A, B):
    n_ = len(A)
    return [[sum((A[i][k] * B[k][j] for k in range(n_) if A[i][k] != QI(0) and B[k][j] != QI(0)), QI(0)) for j in range(n_)] for i in range(n_)]
def mcomm(A, B):
    AB, BA = mm(A, B), mm(B, A)
    return [[AB[i][j] - BA[i][j] for j in range(16)] for i in range(16)]
def flatm(A):
    out = []
    for r in A:
        for z in r:
            out.append(z.re); out.append(z.im)
    return out
class Span:
    def __init__(self): self.rows = []; self.piv = []
    def reduce(self, vct):
        vct = list(vct)
        for r, pc in zip(self.rows, self.piv):
            if vct[pc] != 0:
                fct = vct[pc]
                vct = [x - fct * y for x, y in zip(vct, r)]
        return vct
    def add(self, vct):
        vct = self.reduce(vct)
        pc = next((i for i, x in enumerate(vct) if x != 0), None)
        if pc is None: return False
        vct = [x / vct[pc] for x in vct]
        self.rows.append(vct); self.piv.append(pc); return True
def closure(gens, cap=200):
    sp = Span(); elems = []
    for g_ in gens:
        if sp.add(flatm(g_)): elems.append(g_)
    i = 0
    while i < len(elems) and len(elems) < cap:
        for g_ in gens:
            c = mcomm(g_, elems[i])
            if sp.add(flatm(c)): elems.append(c)
        i += 1
    return len(elems)
RH = rep(sc(I4, H)); Rn = [rep(sc(I4, n[j])) for j in range(4)]
t1 = time.time()
print("dim closure G1 (I4 n_j, I4 H):", closure(Rn + [RH]), "t", round(time.time() - t1, 1))
ee = [rep(mul(e[i], e[j])) for i in range(4) for j in range(i + 1, 4)]
ff = [rep(mul(f[i], f[j])) for i in range(4) for j in range(i + 1, 4)]
t1 = time.time()
print("dim closure of split bilinears alone:", closure(ee + ff), "t", round(time.time() - t1, 1))
t1 = time.time()
d2 = closure(ee + ff + [RH])
print("dim closure G2 (e e, f f, I4 H):", d2, "t", round(time.time() - t1, 1))

# ---- certificate for G2: tree of commutators
def closure_tree(gens, cap=200):
    sp = Span(); elems = []; tree = []
    for gi, g_ in enumerate(gens):
        if sp.add(flatm(g_)): elems.append(g_); tree.append((gi, None))
    i = 0
    while i < len(elems) and len(elems) < cap:
        for gi, g_ in enumerate(gens):
            c = mcomm(g_, elems[i])
            if sp.add(flatm(c)): elems.append(c); tree.append((gi, i))
        i += 1
    return elems, tree
t1 = time.time()
gens2 = ee + ff + [RH]
elems, tree = closure_tree(gens2)
print(len(elems), "t", round(time.time() - t1, 1))
import json
json.dump(tree, open("i3_tree.json", "w"))
# verify the certificate: rebuild and one rank
t1 = time.time()
re_el = []
for (gi, par) in tree:
    re_el.append(gens2[gi] if par is None else mcomm(gens2[gi], re_el[par]))
print("rebuild t", round(time.time() - t1, 1))
par_of = [len(I) % 2 for I in subsets]
idx = [(i, j) for i in range(16) for j in range(16) if par_of[i] == par_of[j]]
print("block diagonal:", all(A[i][j] == QI(0) for A in re_el for i in range(16) for j in range(16) if par_of[i] != par_of[j]))
vecs = [[x for (i, j) in idx for x in (A[i][j].re, A[i][j].im)] for A in re_el]
t1 = time.time()
print("rank", GA.rank_of_vectors(vecs), "of", len(vecs), "vectors of length", len(vecs[0]), "t", round(time.time() - t1, 1))
# traces per block
ev = [i for i in range(16) if par_of[i] == 0]; od = [i for i in range(16) if par_of[i] == 1]
print("block traces of I4 H:", sum((RH[i][i] for i in ev), QI(0)), sum((RH[i][i] for i in od), QI(0)))
print("depth histogram:", {d: sum(1 for t in tree if t[1] is None) for d in [0]})
