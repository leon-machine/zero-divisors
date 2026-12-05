"""synthesis.scalar-turns-of-the-switch-tower-are-constructible-and-pi-is-the-rotor-parameter: exact checks.

Switch plane j of the tower uses E(j,+) (square +1) and E(j,-) (square -1); v_j = (E(j,+) + E(j,-))/2,
w_j = (E(j,+) - E(j,-))/2 and P_j = E(j,+) E(j,-).  A switch supplies square roots: (c v + w)^2 = c.  Vectors of
later planes are dressed by the product of the earlier planes' pseudoscalars so that they commute with the
components built in those planes.
"""
from fractions import Fraction as F

import GA
from tp_premise import premise


def E(j, s):
    return GA.gen(2 * (j - 1) + (0 if s > 0 else 1))


def V(j):
    return GA.scal(F(1, 2), GA.add(E(j, 1), E(j, -1)))


def W(j):
    return GA.scal(F(1, 2), GA.sub(E(j, 1), E(j, -1)))


def sq_for(nplanes):
    return tuple([1, -1] * nplanes)


def P(j, SQ):
    return GA.mul(E(j, 1), E(j, -1), SQ)


def m(SQ, *xs):
    out = GA.sc(1)
    for x in xs:
        out = GA.mul(out, x, SQ)
    return out


def power(x, n, SQ):
    out = GA.sc(1)
    for _ in range(n):
        out = GA.mul(out, x, SQ)
    return out


def rotor_ok(n, a, b, B, u, SQ):
    R = GA.add(a, GA.mul(b, B, SQ))
    Rinv = GA.sub(a, GA.mul(b, B, SQ))
    ok = GA.eq(GA.mul(B, B, SQ), GA.sc(-1))
    ok = ok and GA.commutes(a, B, SQ) and GA.commutes(b, B, SQ) and GA.commutes(a, b, SQ)
    ok = ok and GA.eq(GA.add(GA.mul(a, a, SQ), GA.mul(b, b, SQ)), GA.sc(1))
    ok = ok and GA.eq(GA.mul(R, Rinv, SQ), GA.sc(1))
    ok = ok and GA.eq(power(R, n, SQ), GA.sc(-1))
    ok = ok and all(not GA.eq(power(R, k, SQ), GA.sc(1)) and not GA.eq(power(R, k, SQ), GA.sc(-1))
                    for k in range(1, n))
    ok = ok and GA.eq(GA.mul(u, u, SQ), GA.sc(1)) and GA.anticommutes(u, B, SQ)
    ok = ok and GA.commutes(u, a, SQ) and GA.commutes(u, b, SQ)
    y, back = u, []
    for _ in range(n):
        y = m(SQ, R, y, Rinv)
        back.append(GA.eq(y, u))
    return ok and back[-1] and not any(back[:-1])


def check_third_and_fifth_turn_rotors_with_scalar_components():
    """(i): the third turn, a = 1/2, b = sqrt(3)/2 with sqrt(3) = 3 v_1 + w_1, in Cl_Q(3,3); the fifth turn,
    a = (1 + sqrt 5)/4, b = sqrt(10 - 2 sqrt 5)/4 with nested square roots, in Cl_Q(4,4); B a bivector of dressed
    vectors of later planes."""
    premise("synthesis.size-of-an-element-of-the-switch-tower")
    premise("synthesis.unital-fields-of-the-switch-tower-have-two-power-degree")
    SQ = sq_for(3)
    s3 = GA.add(GA.scal(3, V(1)), W(1))
    D = P(1, SQ)
    u2, u3 = GA.mul(E(2, 1), D, SQ), GA.mul(E(3, 1), D, SQ)
    B = GA.mul(u2, u3, SQ)
    ok = GA.eq(GA.mul(s3, s3, SQ), GA.sc(3))
    ok = ok and rotor_ok(3, GA.sc(F(1, 2)), GA.scal(F(1, 2), s3), B, u2, SQ)
    SQ = sq_for(4)
    x1 = GA.add(GA.scal(5, V(1)), W(1))
    c2 = GA.add(GA.sc(10), GA.scal(-2, x1))
    Pb = P(1, SQ)
    x2 = GA.add(GA.mul(c2, GA.mul(V(2), Pb, SQ), SQ), GA.mul(W(2), Pb, SQ))
    ok = ok and GA.eq(GA.mul(x1, x1, SQ), GA.sc(5)) and GA.eq(GA.mul(x2, x2, SQ), c2)
    D = GA.mul(P(1, SQ), P(2, SQ), SQ)
    u3, u4 = GA.mul(E(3, 1), D, SQ), GA.mul(E(4, 1), D, SQ)
    B = GA.mul(u3, u4, SQ)
    ok = ok and rotor_ok(5, GA.scal(F(1, 4), GA.add(GA.sc(1), x1)), GA.scal(F(1, 4), x2), B, u3, SQ)
    GA.check("rotors of a third and a fifth of a turn with scalar components in Cl_Q(3,3) and Cl_Q(4,4)", ok)
    return ok


def matmul(A, B):
    n = len(A)
    return [[sum(A[i][l] * B[l][j] for l in range(n)) for j in range(n)] for i in range(n)]


def check_a_seventh_turn_exists_without_scalar_components():
    """(ii): R = diag(C, -1, -1) in M_8(Q) = Cl_Q(3,3), C the companion matrix of Phi_14 = t^6 - t^5 + t^4 - t^3
    + t^2 - t + 1, has R^7 = -1 and R^m != +-1 for 0 < m < 7; its part a = (R + R^-1)/2 is not a scalar of a field:
    a has eigenvalue -1 on the last block and its minimal polynomial is not irreducible (a + 1 is a zero divisor)."""
    premise("synthesis.size-of-an-element-of-the-switch-tower")
    n = 8
    phi14 = [1, -1, 1, -1, 1, -1, 1]          # coefficients of t^0 .. t^6
    R = [[F(0)] * n for _ in range(n)]
    for i in range(5):
        R[i + 1][i] = F(1)
    for i in range(6):
        R[i][5] = F(-phi14[i])
    R[6][6] = F(-1)
    R[7][7] = F(-1)
    I = [[F(int(i == j)) for j in range(n)] for i in range(n)]
    negI = [[-x for x in row] for row in I]
    pw = [I]
    for _ in range(7):
        pw.append(matmul(pw[-1], R))
    ok = pw[7] == negI and all(pw[k] != I and pw[k] != negI for k in range(1, 7))
    Rinv = matmul(pw[6], negI)
    ok = ok and matmul(R, Rinv) == I
    a = [[(x + y) / 2 for x, y in zip(r1, r2)] for r1, r2 in zip(R, Rinv)]
    ap1 = [[x + y for x, y in zip(r1, r2)] for r1, r2 in zip(a, I)]
    ok = ok and 0 < GA.field_rank(ap1) < n
    GA.check("a seventh turn R^7 = -1 in M_8(Q) without scalar components", ok)
    return ok


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def totient(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def check_gauss_condition_on_the_turns_up_to_sixty_four():
    """(i): phi(2n) is a power of 2 exactly for n = 2^a times distinct Fermat primes, for 2 <= n <= 64."""
    premise("synthesis.unital-fields-of-the-switch-tower-have-two-power-degree")
    fermat = (3, 5, 17, 257, 65537)
    ok = True
    for n in range(2, 65):
        t = totient(2 * n)
        pow2 = t & (t - 1) == 0
        u = n
        while u % 2 == 0:
            u //= 2
        good = True
        for p in fermat:
            if u % p == 0:
                u //= p
                if u % p == 0:
                    good = False
        good = good and u == 1
        ok = ok and pow2 == good
    ok = ok and [n for n in range(2, 20) if (totient(2 * n) & (totient(2 * n) - 1)) == 0] == [2, 3, 4, 5, 6, 8, 10, 12, 15, 16, 17]
    GA.check("phi(2n) is a power of 2 exactly for the constructible n, 2 <= n <= 64", ok)
    return ok


if __name__ == "__main__":
    check_third_and_fifth_turn_rotors_with_scalar_components()
    check_a_seventh_turn_exists_without_scalar_components()
    check_gauss_condition_on_the_turns_up_to_sixty_four()
    print("FAILURES:", GA.FAILURES)
