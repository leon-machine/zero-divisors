"""synthesis.completing-the-switch-tower-adds-every-number-field-and-no-central-scalar: exact checks of the
finite-level facts behind clause (ii).  C_n is the companion matrix of t^n - 2 (ones on the subdiagonal, 2 in
position (1, n)); the tower's embedding in the model of the imported Fact is a -> diag(a, a)."""
from fractions import Fraction as F

import GA
from tp_premise import premise


def companion(n):
    M = [[F(0)] * n for _ in range(n)]
    for i in range(n - 1):
        M[i + 1][i] = F(1)
    M[0][n - 1] = F(2)
    return M


def blockdiag(A, B):
    n, m = len(A), len(B)
    out = [[F(0)] * (n + m) for _ in range(n + m)]
    for i in range(n):
        for j in range(n):
            out[i][j] = A[i][j]
    for i in range(m):
        for j in range(m):
            out[n + i][n + j] = B[i][j]
    return out


def matmul(A, B):
    n = len(A)
    return [[sum(A[i][l] * B[l][j] for l in range(n)) for j in range(n)] for i in range(n)]


def poly_mod(f, g):
    """Remainder of f by g in Q[t]; polynomials are coefficient lists, constant term first, no trailing zeros."""
    r = list(f)
    while len(r) >= len(g) and any(r):
        c = r[-1] / g[-1]
        k = len(r) - len(g)
        for i, gi in enumerate(g):
            r[k + i] -= c * gi
        while r and r[-1] == 0:
            r.pop()
    return r


def resultant(f, g):
    """Res(f, g) in Q by the Euclidean algorithm: Res(f, g) = (-1)^(deg f deg g) lc(g)^(deg f - deg r) Res(g, r)
    with r = f mod g, and Res(f, c) = c^(deg f) for a constant c.  Independent of any matrix."""
    f = [F(c) for c in f]
    g = [F(c) for c in g]
    if len(g) == 1:
        return g[0] ** (len(f) - 1)
    r = poly_mod(f, g)
    if not r:
        return F(0)
    m, n = len(f) - 1, len(g) - 1
    return (-1) ** (m * n) * g[-1] ** (m - (len(r) - 1)) * resultant(g, r)


def det(M):
    """Determinant over Q by Gaussian elimination."""
    A = [list(row) for row in M]
    n, d = len(A), F(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return F(0)
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            d = -d
        d *= A[c][c]
        for r in range(c + 1, n):
            q = A[r][c] / A[c][c]
            A[r] = [x - q * y for x, y in zip(A[r], A[c])]
    return d


def check_companion_matrices_of_t_n_minus_two_converge_in_size():
    """(ii): C_2n - diag(C_n, C_n) is nonzero exactly in columns n and 2n, with entries -2 at (1, n), 1 at (n + 1, n),
    2 at (1, 2n) and -2 at (n + 1, 2n) (1-based), so its rank is exactly 2 and the size of the difference is
    2/(2n) = 1/n, for n = 2, 4, ..., 64; and C_n^n = 2 (minimal polynomial t^n - 2)."""
    premise("synthesis.size-of-an-element-of-the-switch-tower")
    premise("synthesis.imported-rank-completion-of-the-doubled-matrix-algebra")
    ok = True
    for j in range(1, 7):
        n = 2 ** j
        D = [[a - b for a, b in zip(r1, r2)] for r1, r2 in zip(companion(2 * n), blockdiag(companion(n), companion(n)))]
        nz = sorted((i, k, D[i][k]) for i in range(2 * n) for k in range(2 * n) if D[i][k] != 0)
        ok = ok and nz == [(0, n - 1, F(-2)), (0, 2 * n - 1, F(2)), (n, n - 1, F(1)), (n, 2 * n - 1, F(-2))]
        ok = ok and GA.field_rank(D) == 2 and F(GA.field_rank(D), 2 * n) == F(1, n)
        C = companion(n)
        P = C
        for _ in range(n - 1):
            P = matmul(P, C)
        ok = ok and P == [[F(2) * int(i == k) for k in range(n)] for i in range(n)]
    GA.check("C_2n - diag(C_n, C_n) has rank 2, size 1/n, for n = 2, 4, ..., 64; C_n^n = 2", ok)
    return ok


def check_polynomials_in_the_companion_matrix_are_invertible():
    """(ii): for p = t^j - 2 and p = t^j - t - 1, 1 <= j < 8, det p(C_8) equals the resultant Res(t^8 - 2, p),
    computed independently by the Euclidean algorithm in Q[t], and is nonzero; for p = t^j - 2 it also equals a closed
    form from the roots of unity, so p(C_8) is invertible; for
    p = t^8 - 2 both vanish (the minimal polynomial)."""
    premise("synthesis.unital-fields-of-the-switch-tower-have-two-power-degree")
    n = 8
    C = companion(n)
    I = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    pw = [I]
    for _ in range(n):
        pw.append(matmul(pw[-1], C))
    f = [-2] + [0] * (n - 1) + [1]
    ok = True
    polys = [[-2] + [0] * (j - 1) + [1] for j in range(1, n)] + [[-1, -1] + [0] * (j - 2) + [1] for j in range(2, n)]
    ok = ok and len(polys) == 13
    for poly in polys:
        Pm = [[sum(F(c) * pw[e][i][k] for e, c in enumerate(poly)) for k in range(n)] for i in range(n)]
        dv = det(Pm)
        ok = ok and dv == resultant(f, poly) and dv != 0 and GA.field_rank(Pm) == n
    for j in range(1, n):
        # closed form: with g = gcd(j, 8) and d = 8/g, the powers alpha^j of the roots of t^8 - 2 are the roots of
        # t^d - 2^(j/g), each g times, so det(C_8^j - 2) = ((-1)^d (2^d - 2^(j/g)))^g
        g = next(k for k in (8, 4, 2, 1) if j % k == 0)
        d = 8 // g
        Pm = [[pw[j][i][k] - 2 * I[i][k] for k in range(n)] for i in range(n)]
        ok = ok and det(Pm) == ((-1) ** d * (2 ** d - 2 ** (j // g))) ** g
    ok = ok and det([[C[i][k] - 2 * I[i][k] for k in range(n)] for i in range(n)]) == 254
    Pm = [[sum(F(c) * pw[e][i][k] for e, c in enumerate(f)) for k in range(n)] for i in range(n)]
    ok = ok and det(Pm) == 0 == resultant(f, f) and GA.field_rank(Pm) == 0
    GA.check("det p(C_8) = Res(t^8 - 2, p) != 0 for the thirteen p, and the closed form for t^j - 2; p = t^8 - 2 gives 0", ok)
    return ok


if __name__ == "__main__":
    check_companion_matrices_of_t_n_minus_two_converge_in_size()
    check_polynomials_in_the_companion_matrix_are_invertible()
    print("FAILURES:", GA.FAILURES)
