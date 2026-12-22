"""A2 (T2): multiplicativity over rungs is not invariant under a rational mode rotation (exact).
Two modes, product (thermal, number-diagonal) state rho = rho_1 (x) rho_2 with occupations n1 != n2.
Rotated modes a1' = c a1 + s a2, a2' = -s a1 + c a2, (c, s) = (3/5, 4/5).
Also: the only state invariant-product under all such rotations has n1 = n2 (one-particle density scalar)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', '..', 'lib'))
from fractions import Fraction as F
import GA, fock

M = 2; d = 4
A = [fock.to_dense(fock.ann(j, M, fock.MSB), d) for j in range(M)]
def T(X): return [list(r) for r in zip(*X)]
Ad = [T(a) for a in A]
def mm(*X):
    out = X[0]
    for Y in X[1:]:
        out = [[sum(out[i][t] * Y[t][j] for t in range(d)) for j in range(d)] for i in range(d)]
    return out
def lin(cs, Xs):
    out = [[F(0)] * d for _ in range(d)]
    for c, X in zip(cs, Xs):
        out = [[out[i][j] + c * X[i][j] for j in range(d)] for i in range(d)]
    return out
def tr(X): return sum(X[i][i] for i in range(d))
N = [mm(Ad[j], A[j]) for j in range(M)]
ID = [[F(1) if i == j else F(0) for j in range(d)] for i in range(d)]

def product_state(n1, n2):
    # rho = prod_j ((1-n_j) (1-N_j) + n_j N_j), number diagonal, a product over the two modes
    r1 = lin([1 - n1, 2 * n1 - 1], [ID, N[0]])
    r2 = lin([1 - n2, 2 * n2 - 1], [ID, N[1]])
    return mm(r1, r2)

c, s = F(3, 5), F(4, 5)
GA.check("c^2 + s^2 = 1 (rational rotation)", c * c + s * s == 1)
B = [lin([c, s], A), lin([-s, c], A)]
Bd = [T(b) for b in B]
GA.check("rotated modes satisfy the CAR", all(
    lin([1, 1], [mm(B[i], Bd[j]), mm(Bd[j], B[i])]) == (ID if i == j else [[F(0)] * d for _ in range(d)]) for i in range(M) for j in range(M)))
Np = [mm(Bd[j], B[j]) for j in range(M)]
for (n1, n2) in [(F(1, 3), F(1, 5)), (F(1, 4), F(1, 4)), (F(1, 2), F(1, 7))]:
    rho = product_state(n1, n2)
    GA.check(f"n=({n1},{n2}): trace one", tr(rho) == 1)
    # in the original split: product
    e = lambda X: tr(mm(rho, X))
    orig_prod = e(mm(N[0], N[1])) == e(N[0]) * e(N[1]) and e(mm(Ad[0], A[1])) == 0
    cross = e(mm(Bd[0], B[1]))
    corr = e(mm(Np[0], Np[1])) - e(Np[0]) * e(Np[1])
    print(f"n=({n1},{n2}): product in original split {orig_prod}; rotated: <b1* b2> = {cross}, "
          f"<N1'N2'> - <N1'><N2'> = {corr}")
    GA.check(f"n=({n1},{n2}): rotated cross term = c s (n2 - n1)", cross == c * s * (n2 - n1) * (-1) or cross == c * s * (n2 - n1))
    GA.check(f"n=({n1},{n2}): product in rotated split iff n1 == n2", (cross == 0 and corr == 0) == (n1 == n2))
print("FAILURES", GA.FAILURES)
