"""RW independent route for the stable relation R^6 + 2L = R^2 + 6L on L^5(4) (N = 3) and the N = 4 rows.

Own Clifford product on bitmask blades (not GA.py), exact Fractions. For each twist c: build an explicit basis
of S^+ = Cl^+ f and S^- = Cl^- f by row reduction, write the matrix of rho_c(X) = R X W_c on that basis, and
read the real Z/4-representation from the characteristic polynomial (x - 1)^a (x + 1)^b (x^2 + 1)^e, factored
exactly by sympy, not from traces. Also checks rho_c^4 = 1 as a matrix and the intertwining by one vector.
"""
from fractions import Fraction as Fr
import sympy as sp

def blade_mul(a, b):
    """Product of basis blades a, b (bitmasks) in Cl(n, 0), e_i^2 = +1: returns (sign, blade)."""
    s = 0
    x = a >> 1
    while x:
        s += bin(x & b).count('1')
        x >>= 1
    return (-1 if s & 1 else 1), a ^ b

def mul(X, Y):
    out = {}
    for a, ca in X.items():
        for b, cb in Y.items():
            sg, c = blade_mul(a, b)
            out[c] = out.get(c, 0) + sg * ca * cb
    return {k: v for k, v in out.items() if v != 0}

def add(*Xs):
    out = {}
    for X in Xs:
        for k, v in X.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v != 0}

def scal(c, X):
    return {k: c * v for k, v in X.items() if c * v != 0}

ONE = {0: Fr(1)}

def setup(N, c):
    B = [{(1 << (2 * j)) | (1 << (2 * j + 1)): Fr(1)} for j in range(N)]
    R = ONE
    for j in range(N):
        R = mul(R, add(ONE, scal(Fr(-1), B[j])))
    f = ONE
    for j in range(1, N):
        f = mul(f, scal(Fr(1, 2), add(ONE, mul(B[0], B[j]))))
    W = add(ONE, scal(Fr(-1), B[0])) if N % 2 else ONE
    for _ in range(c):
        W = mul(W, B[0])
    norm = Fr(1, 2 ** ((N + N % 2) // 2))
    return B, R, f, W, norm

def rowreduce_basis(vecs, dim):
    rows = []
    pivots = []
    for v in vecs:
        w = [v.get(i, Fr(0)) for i in range(dim)]
        for (p, r) in zip(pivots, rows):
            if w[p] != 0:
                fac = w[p] / r[p]
                w = [a - fac * b for a, b in zip(w, r)]
        nz = [i for i in range(dim) if w[i] != 0]
        if nz:
            rows.append(w)
            pivots.append(nz[0])
    return rows

def solve_coords(basis, target, dim):
    # least squares exact: solve basis^T x = target via sympy
    A = sp.Matrix([[sp.Rational(b[i].numerator, b[i].denominator) for b in basis] for i in range(dim)])
    t = sp.Matrix([sp.Rational(target.get(i, Fr(0)).numerator, target.get(i, Fr(0)).denominator) for i in range(dim)])
    sol, params = A.gauss_jordan_solve(t)
    assert len(params) == 0
    return sol

def rep(N, c, parity):
    B, R, f, W, norm = setup(N, c)
    dim = 1 << (2 * N)
    gens = [{b: Fr(1)} for b in range(dim) if bin(b).count('1') % 2 == parity]
    basis = rowreduce_basis([mul(X, f) for X in gens], dim)
    n = len(basis)
    cols = []
    for bv in basis:
        X = {i: bv[i] for i in range(dim) if bv[i] != 0}
        Y = scal(norm, mul(mul(R, X), W))
        cols.append(solve_coords(basis, Y, dim))
    Mx = sp.Matrix.hstack(*cols)
    return Mx, n

x = sp.symbols('x')
def decompose(Mx):
    assert Mx ** 4 == sp.eye(Mx.shape[0])
    P = sp.factor_list(Mx.charpoly(x).as_expr())
    a = b = e = 0
    for fac, m in P[1]:
        if fac == x - 1: a += m
        elif fac == x + 1: b += m
        elif fac == x ** 2 + 1: e += m
        else: raise ValueError(fac)
    return (a, b, e)

for N, cs in ((3, (0, 2)), (4, (0, 1))):
    for c in cs:
        Sp, n_p = rep(N, c, 0)
        Sm, n_m = rep(N, c, 1)
        print(f"N={N} c={c}: dim S+={n_p}, S-={n_m}; S+ = (1, eps, eta) x {decompose(Sp)}, S- = {decompose(Sm)}")

# intertwining J(v) rho(X) = rho(v X) for one vector at N = 3, c = 0
B, R, f, W, norm = setup(3, 0)
coeffs = [3, -1, 2, 5, -4, 1]
v = add(*[{1 << i: Fr(c)} for i, c in enumerate(coeffs)])
Jc = []
for r in range(3):
    a, b = coeffs[2 * r], coeffs[2 * r + 1]
    Jc += [-b, a]
Jv = add(*[{1 << i: Fr(c)} for i, c in enumerate(Jc)])
X = mul({0b000011: Fr(1)}, f)
lhs = mul(Jv, scal(norm, mul(mul(R, X), W)))
rhs = scal(norm, mul(mul(R, mul(v, X)), W))
print("intertwining J(v) rho(X) = rho(vX):", lhs == rhs)
