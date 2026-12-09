"""RU: independent recomputation of clauses (i)-(iii) of the two-units entity (exact, GA.py, own code)."""
import sys
from fractions import Fraction as F
sys.path.insert(0, 'lib')
import GA
from GA import mul, add, sub, neg, scal, sc, gen, reverse

class _M:
    def __init__(s, rows): s.r = [list(map(F, row)) for row in rows]
    @property
    def n(s): return len(s.r)
    @property
    def c(s): return len(s.r[0]) if s.r else 0
    def __mul__(s, o):
        if isinstance(o, _M):
            return _M([[sum(s.r[i][k]*o.r[k][j] for k in range(o.n)) for j in range(o.c)] for i in range(s.n)])
        return _M([[x*o for x in row] for row in s.r])
    __rmul__ = lambda s, o: s * o
    def __truediv__(s, o): return _M([[x/o for x in row] for row in s.r])
    def __add__(s, o): return _M([[a+b for a, b in zip(r1, r2)] for r1, r2 in zip(s.r, o.r)])
    def __sub__(s, o): return _M([[a-b for a, b in zip(r1, r2)] for r1, r2 in zip(s.r, o.r)])
    def __neg__(s): return _M([[-a for a in row] for row in s.r])
    def __eq__(s, o): return s.r == o.r
    def __getitem__(s, ij):
        if isinstance(ij, tuple): return s.r[ij[0]][ij[1]]
        return s.r[ij][0]
    @property
    def T(s): return _M([list(x) for x in zip(*s.r)])
    def cols(s): return [_M([[s.r[i][j]] for i in range(s.n)]) for j in range(s.c)]
    def rank(s): return GA.mat_rank(s.r) if s.r and s.c else 0
    def columnspace(s):
        out = []; 
        for v in s.cols():
            if _M.hstack(*(out+[v])).rank() > len(out): out.append(v)
        return out
    def nullspace(s):
        A = [row[:] for row in s.r]; n = s.c; piv = []; r = 0
        for col in range(n):
            pr = next((i for i in range(r, len(A)) if A[i][col] != 0), None)
            if pr is None: continue
            A[r], A[pr] = A[pr], A[r]; pv = A[r][col]; A[r] = [x/pv for x in A[r]]
            for i in range(len(A)):
                if i != r and A[i][col] != 0:
                    f = A[i][col]; A[i] = [a - f*b for a, b in zip(A[i], A[r])]
            piv.append(col); r += 1
        out = []
        for fcol in [j for j in range(n) if j not in piv]:
            v = [F(0)]*n; v[fcol] = F(1)
            for i, pc in enumerate(piv): v[pc] = -A[i][fcol]
            out.append(_M([[x] for x in v]))
        return out
    @staticmethod
    def hstack(*ms):
        ms = [m for m in ms]
        return _M([sum((m.r[i] for m in ms), []) for i in range(ms[0].n)])
class sympy:
    Matrix = None
    @staticmethod
    def eye(n): return _M([[F(1) if i == j else F(0) for j in range(n)] for i in range(n)])
    @staticmethod
    def diag(*d): return _M([[d[i] if i == j else F(0) for j in range(len(d))] for i in range(len(d))])
def _Matrix(n, m, f): return _M([[f(i, j) for j in range(m)] for i in range(n)])
_Matrix.hstack = _M.hstack
sympy.Matrix = _Matrix

S = GA.sig(1, 3)
g = [gen(i) for i in range(4)]
BL = GA.all_blades(4)
EVB = [b for b in BL if len(b) % 2 == 0]
ODB = [b for b in BL if len(b) % 2 == 1]
def P(*xs):
    r = sc(1)
    for x in xs:
        r = mul(r, x, S)
    return r
I4 = P(*g); s3 = P(g[3], g[0]); Is3 = P(I4, s3)
ok = lambda lab, c: GA.check(lab, c)
ok("I sigma_3 = gamma_2 gamma_1", GA.eq(Is3, P(g[2], g[1])))
def matof(f, dom, cod):
    cols = [GA.basis_vector_of(f({b: F(1)}), cod) for b in dom]
    return sympy.Matrix(len(cod), len(dom), lambda r, c: cols[c][r])
Gam = lambda x: P(I4, x, Is3)
LI4 = lambda x: P(I4, x); RIs3 = lambda x: P(x, Is3)
G = matof(Gam, EVB, EVB); L = matof(LI4, EVB, EVB); R = matof(RIs3, EVB, EVB)
Id8 = sympy.eye(8)
# Euclidean form <X^dag Y>_0, X^dag = g0 ~X g0: Gram matrix
dag = lambda x: P(g[0], reverse(x), g[0])
Gram = sympy.Matrix(8, 8, lambda i, j: P(dag({EVB[i]: F(1)}), {EVB[j]: F(1)}).get((), F(0)))
ok("Gram positive diagonal", Gram == sympy.diag(*[Gram[i, i] for i in range(8)]) and all(Gram[i, i] > 0 for i in range(8)))
ok("Gamma^2 = 1", G * G == Id8)
ok("Gamma symmetric for the form", Gram * G == (Gram * G).T)
ok("L_I4 = -Gamma R_Is3", L == -G * R)
ok("Gamma commutes with R_Is3", G * R == R * G)
ok("Gamma commutes with every even left mult", all(G * matof(lambda x, b=b: P({b: F(1)}, x), EVB, EVB) == matof(lambda x, b=b: P({b: F(1)}, x), EVB, EVB) * G for b in EVB))
# several null directions a with a.g0 != 0, not only g0+g3
for a in [add(g[0], g[3]), add(g[0], neg(g[1])), add(scal(5, g[0]), scal(3, g[1]), scal(4, g[2])), add(scal(3, g[0]), scal(-2, g[1]), scal(2, g[2]), scal(1, g[3]))]:
    Qa = P(a, a).get((), F(0)); assert Qa == 0 and P(a, a) == {}
    adg = P(a, g[0]); ad0 = adg.get((), F(0))
    Lam = scal(F(1, 2) / ad0, adg)
    ok("Lambda idempotent", GA.eq(P(Lam, Lam), Lam))
    Lm = matof(lambda x: P(Lam, x), EVB, EVB)
    V = Lm.columnspace(); dV = len(V)
    Vm = sympy.Matrix.hstack(*V)
    # halves
    Vp = (Vm.hstack(*[(G + Id8) * v for v in V])).columnspace()
    Vmi = (Vm.hstack(*[(G - Id8) * v for v in V])).columnspace()
    dp = len(Vp); dmi = len(Vmi)
    onm = all(L * v == R * v for v in Vmi); onp = all(L * v == -R * v for v in Vp)
    # invariance of halves under both units
    inv = all(sympy.Matrix.hstack(*Vp, L * v).rank() == dp and sympy.Matrix.hstack(*Vp, R * v).rank() == dp for v in Vp)
    ok("null dir: dim V=4, halves 2+2, L=R on V-, L=-R on V+, halves invariant: %s %s %s" % (dV, dp, dmi),
       dV == 4 and dp == 2 and dmi == 2 and onm and onp and inv)
    # orthogonality of halves
    ok("halves orthogonal", all((u.T * Gram * v)[0] == 0 for u in Vp for v in Vmi))
# (ii) plane waves p psi0 = m psi0 g0
def solspace(p, m):
    A = matof(lambda x: sub(P(p, x), scal(m, P(x, g[0]))), EVB, ODB)
    return A.nullspace()
for p, m in [(add(scal(5, g[0]), scal(3, g[1]), scal(0, g[2])), 4), (add(scal(7, g[0]), scal(2, g[1]), scal(4, g[2]), scal(5, g[3])), 2), (add(g[0], g[3]), 0)]:
    assert P(p, p).get((), F(0)) == m * m
    Sp = solspace(p, m); Sn = solspace(p, -m)
    Spm = sympy.Matrix.hstack(*Sp); Snm = sympy.Matrix.hstack(*Sn)
    inter = len(Sp) + len(Sn) - sympy.Matrix.hstack(Spm, Snm).rank()
    in_space = lambda M, v: sympy.Matrix.hstack(M, v).rank() == M.rank()
    Lmaps = all(in_space(Snm, L * v) for v in Sp); Gmaps = all(in_space(Snm, G * v) for v in Sp)
    Rpres = all(in_space(Spm, R * v) for v in Sp)
    projpres = all(in_space(Spm, (Id8 + G) * v / 2) for v in Sp)
    ok("plane wave m=%s: dim=%d, inter=%d, L,Gamma -> mass -m: %s %s, R preserves: %s, (1+G)/2 preserves: %s" % (m, len(Sp), inter, Lmaps, Gmaps, Rpres, projpres),
       len(Sp) == 4 and Lmaps and Gmaps and Rpres and (inter == 0) == (m != 0) and projpres == (m == 0))
# (iii) w = (1 - g0)(1 + s3)/2
q = scal(F(1, 2), add(sc(1), s3)); w = P(sub(sc(1), g[0]), q)
Wm = matof(lambda x: P(x, w), EVB, BL)
ok("psi -> psi w injective, rank 8", Wm.rank() == 8)
Ideal = matof(lambda x: P(x, q), BL, BL)
ok("left ideal Cl q has dim 8 and contains image", Ideal.rank() == 8 and sympy.Matrix.hstack(Ideal, Wm).rank() == 8)
ok("Is3 w = w I4", GA.eq(P(Is3, w), P(w, I4)))
ok("g0 w = -w", GA.eq(P(g[0], w), neg(w)))
# on odd elements too: X -> Xw injective (needed for the equivalence)
ok("X -> Xw injective on odd X", matof(lambda x: P(x, w), ODB, BL).rank() == 8)
ok("I4 (psi w) = -((Gamma psi) w) I4 for all even basis psi", all(GA.eq(P(I4, {b: F(1)}, w), neg(P(Gam({b: F(1)}), w, I4))) for b in EVB))
ok("L_I4 != R_I4 on the ideal", any(not GA.eq(P(I4, {b: F(1)}, w), P({b: F(1)}, w, I4)) for b in EVB))
# mass sign check: plane wave chi = psi0 w e^{...}: (R_I4 D + m) chi = 0 <=> D chi I4 = -m chi
p = add(scal(5, g[0]), scal(3, g[1])); m = 4
for v in solspace(p, m):
    psi0 = {EVB[i]: F(v[i]) for i in range(8) if v[i] != 0}
    # D on e^{-Is3 p.x}: D(psi0 e) = -p psi0 Is3 e ; chi = psi e w = psi0 w e' with e' = e^{-I4 p.x} on right
    lhs = P(neg(P(p, psi0, Is3)), w, I4)  # (D chi) I4 at x=0 using Is3 w = w I4
    ok("bispinor plane wave: (R_I4 D + m) chi = 0", GA.eq(add(lhs, scal(m, P(psi0, w))), {}))
print("FAILURES:", GA.FAILURES)
