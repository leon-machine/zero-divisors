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


def check_companion_matrices_of_t_n_minus_two_converge_in_size():
    """(ii): rank(C_2n - diag(C_n, C_n)) <= 2, so the size of the difference is at most 1/n, for n = 2..64; and
    the rank is exactly 2 (the bound is attained, so the sequence is not eventually constant)."""
    premise("synthesis.size-of-an-element-of-the-switch-tower")
    premise("synthesis.imported-rank-completion-of-the-doubled-matrix-algebra")
    ok = True
    for j in range(1, 7):
        n = 2 ** j
        D = [[a - b for a, b in zip(r1, r2)] for r1, r2 in zip(companion(2 * n), blockdiag(companion(n), companion(n)))]
        ok = ok and GA.field_rank(D) == 2
    GA.check("rank(C_2n - diag(C_n, C_n)) = 2 for n = 2, 4, ..., 64: size of the difference 1/n", ok)
    return ok


def check_polynomials_in_the_companion_matrix_are_invertible():
    """(ii): p(C_8) is invertible for p = t^j - 2 and p = t^j - t - 1, 1 <= j < 8 (the minimal polynomial of C_8 is
    t^8 - 2), and C_8^8 = 2."""
    premise("synthesis.unital-fields-of-the-switch-tower-have-two-power-degree")
    n = 8
    C = companion(n)
    I = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    pw = [I]
    for _ in range(n):
        pw.append(matmul(pw[-1], C))
    ok = pw[8] == [[F(2) * x for x in row] for row in I]
    for j in range(1, n):
        for poly in ([(-2, 0), (1, j)], [(-1, 0), (-1, 1), (1, j)]):
            if j == 1 and len(poly) == 3:
                continue
            Pm = [[sum(c * pw[e][i][jj] for c, e in poly) for jj in range(n)] for i in range(n)]
            ok = ok and GA.field_rank(Pm) == n
    GA.check("p(C_8) invertible for p = t^j - 2 and t^j - t - 1 (1 <= j < 8), C_8^8 = 2", ok)
    return ok


if __name__ == "__main__":
    check_companion_matrices_of_t_n_minus_two_converge_in_size()
    check_polynomials_in_the_companion_matrix_are_invertible()
    print("FAILURES:", GA.FAILURES)
