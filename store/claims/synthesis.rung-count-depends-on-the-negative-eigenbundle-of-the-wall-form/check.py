"""synthesis.rung-count-depends-on-the-negative-eigenbundle-of-the-wall-form: exact checks.

Two cometrics on M = L(4,1) x S^2 x R with the same wall t = 0, the same radical line and the same
signatures (4,2) | (3,3). L(4,1) is the unit rotors of Cl(3,0) modulo left multiplication by B = e2 e3
(GA, rational rotors); S^2 is the unit sphere of R^3 (rational points). T*M has the global coframe
(sigma1, sigma2, sigma3, xi1, xi2, xi3). Checks:
  (1) the position vector on the least module S = Cl(3,0)(1 + e3)/2 is a symmetric involution of signature (2,2);
  (2) the two walls: single valued under the quarter turn, determinant t, signatures, the same radical;
  (3) wall A (negative eigenbundle of the induced form trivial): the two-rung wall form restricts to the
      cometric, has the signature of the standard form and a global negative 4-frame;
  (4) wall B (negative eigenbundle = positive eigenbundle of the position vector): the three-rung wall form,
      with negative bundle that eigenbundle plus a globally framed bundle of rank three;
  (5) the clutching function of that eigenbundle is one full turn (winding number one);
  (6) the cellular cochains of L(4,1) x S^2 in degrees 3, 4, 5: the fourth cohomology is cyclic of order four,
      and the product of twice its generator's factor with the class of the sphere is not zero;
  (7) the ranges d <= m - r - 1 used for the two homotopies, and the rank counts.
"""
from fractions import Fraction as F

import GA
from GA import add, congruence_signature, gen, mul, reverse, sc, scal
from tp_premise import premise

E3 = (1, 1, 1)
B = {(1, 2): F(1)}                                   # e2 e3, the half-turn rotor of square -1


def det(M):
    M = [list(map(F, r)) for r in M]
    n = len(M)
    d = F(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if M[r][i] != 0), None)
        if piv is None:
            return F(0)
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            M[r] = [M[r][j] - f * M[i][j] for j in range(n)]
    return d


def rotor(w, x, y, z):
    """w + x e2e3 + y e3e1 + z e1e2 in Cl(3,0); generators 0, 1, 2 are e1, e2, e3."""
    return add(sc(w), scal(x, {(1, 2): F(1)}), scal(-y, {(0, 2): F(1)}), scal(z, {(0, 1): F(1)}))


def adjoint(R):
    """O(R)_{ab} = <e_a R e_b R~>_0 / (R R~): rows 2, 3 change sign under R -> B R, row 1 does not."""
    r = mul(R, reverse(R), E3).get((), F(0))
    O = [[F(0)] * 3 for _ in range(3)]
    for b in range(3):
        v = mul(mul(R, gen(b), E3), reverse(R), E3)
        for a in range(3):
            O[a][b] = v.get((a,), F(0)) / r
    return O


def sphere(u, v):
    d = 1 + u * u + v * v
    return (2 * u / d, 2 * v / d, (1 - u * u - v * v) / d)


ROTORS = [(1, 0, 0, 0), (1, 2, 0, 1), (2, -1, 1, 3), (0, 1, 1, 1), (3, 1, -2, 0), (1, 1, 2, -3), (0, 0, 1, 2)]
POINTS = [sphere(F(0), F(0)), sphere(F(1), F(0)), sphere(F(1, 2), F(-2)), sphere(F(3), F(1, 3)),
          (F(0), F(0), F(-1)), sphere(F(-2, 5), F(7, 3))]

P_IDEM = add(sc(F(1, 2)), scal(F(1, 2), gen(2)))     # p = (1 + e3)/2
S_BASIS = [P_IDEM, mul(gen(0), P_IDEM, E3), mul(gen(1), P_IDEM, E3),
           mul(mul(gen(0), gen(1), E3), P_IDEM, E3)]  # p, e1 p, e2 p, e1e2 p


def sprod(a, b):
    return mul(reverse(a), b, E3).get((), F(0))


def vec(z):
    return add(scal(z[0], gen(0)), scal(z[1], gen(1)), scal(z[2], gen(2)))


def zmat(z):
    """2 <b_i~ z b_j>_0: left multiplication by the unit vector z on S in the basis made orthonormal."""
    return [[2 * sprod(a, mul(vec(z), b, E3)) for b in S_BASIS] for a in S_BASIS]


def bil(M, u, v):
    return sum(u[i] * M[i][j] * v[j] for i in range(len(u)) for j in range(len(v)))


def unit(i, n):
    return [F(1) if j == i else F(0) for j in range(n)]


def wall_a(O, t):
    """Wall A in the coframe (sigma, xi): 1 - (1 - t) l l^T on sigma, l = row 2 of O; diag(-1, -1, 1) on xi."""
    l = O[1]
    G = [[F(0)] * 6 for _ in range(6)]
    for c in range(3):
        for d in range(3):
            G[c][d] = (1 if c == d else 0) - (1 - t) * l[c] * l[d]
    G[3][3] = G[4][4] = F(-1)
    G[5][5] = F(1)
    return G


def frame_b(O):
    """Rows: O1.sigma, xi1, xi2, xi3 (the block carrying the module), O3.sigma, O2.sigma."""
    return [list(O[0]) + [F(0)] * 3, unit(3, 6), unit(4, 6), unit(5, 6),
            list(O[2]) + [F(0)] * 3, list(O[1]) + [F(0)] * 3]


def wall_b(O, z, t):
    """Wall B: minus the position vector on the module block, +1 on O3.sigma, t on O2.sigma."""
    fr, Z = frame_b(O), zmat(z)
    blk = [[F(0)] * 6 for _ in range(6)]
    for i in range(4):
        for j in range(4):
            blk[i][j] = -Z[i][j]
    blk[4][4] = F(1)
    blk[5][5] = t
    return [[sum(fr[a][i] * blk[a][b] * fr[b][j] for a in range(6) for b in range(6)) for j in range(6)]
            for i in range(6)]


def check_position_vector_on_the_least_module():
    premise("synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two")
    ok = [[sprod(a, b) for b in S_BASIS] for a in S_BASIS] == \
        [[F(1, 2) if i == j else F(0) for j in range(4)] for i in range(4)]
    ident = [[F(1) if i == j else F(0) for j in range(4)] for i in range(4)]
    for z in POINTS:
        ok = ok and z[0] ** 2 + z[1] ** 2 + z[2] ** 2 == 1
        Z = zmat(z)
        ok = ok and all(Z[i][j] == Z[j][i] for i in range(4) for j in range(4))
        ok = ok and [[sum(Z[i][k] * Z[k][j] for k in range(4)) for j in range(4)] for i in range(4)] == ident
        ok = ok and congruence_signature(Z) == (2, 2, 0) and det(Z) == 1
    GA.check("position vector on S: symmetric, square one, signature (2,2), determinant 1", ok)
    return ok


def check_two_walls_share_wall_radical_determinant_and_signatures():
    premise("synthesis.lens-space-wall-rung-count-sees-the-integral-twist")
    premise("synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two")
    premise("sheaf.degeneration-sheaf")
    premise("sheaf.imported-real-line-bundles")       # rows 2, 3 of O are sections of the flat line
    ok = mul(B, B, E3) == {(): F(-1)}
    count = 0
    for s in ROTORS:
        R = rotor(*s)
        O, OB = adjoint(R), adjoint(mul(B, R, E3))
        ok = ok and all(OB[a][b] == [1, -1, -1][a] * O[a][b] for a in range(3) for b in range(3))
        theta = list(O[1]) + [F(0)] * 3
        for z in POINTS:
            for t in [F(1), F(1, 3), F(0), F(-1, 2)]:
                Ga, Gb = wall_a(O, t), wall_b(O, z, t)
                ok = ok and wall_a(OB, t) == Ga and wall_b(OB, z, t) == Gb
                ok = ok and det(Ga) == t and det(Gb) == t
                sig = (4, 2, 0) if t > 0 else ((3, 2, 1) if t == 0 else (3, 3, 0))
                ok = ok and congruence_signature(Ga) == sig and congruence_signature(Gb) == sig
                if t == 0:
                    ok = ok and all(sum(Ga[i][j] * theta[j] for j in range(6)) == 0 for i in range(6))
                    ok = ok and all(sum(Gb[i][j] * theta[j] for j in range(6)) == 0 for i in range(6))
                count += 1
    ok = ok and count == 7 * 6 * 4
    GA.check("walls A and B: single valued, det = t, signatures (4,2) | (3,2,1) | (3,3), radical O2.sigma", ok)
    return ok


def wall_form_a(O):
    """Two rungs on wall A. Basis (sigma(3), xi(3), r1..r4); g_a = sum_b O_ab r_{1+b}."""
    l = O[1]
    h = [[F(0)] * 10 for _ in range(10)]
    for c in range(3):
        for d in range(3):
            h[c][d] = (1 if c == d else 0) - l[c] * l[d]
    h[3][3] = h[4][4] = F(-1)
    h[5][5] = F(1)
    h[6][6] = F(1)                                    # r1 positive
    for b in range(3):
        for d in range(3):
            h[7 + b][7 + d] = O[0][b] * O[0][d] - O[2][b] * O[2][d]   # g1 positive, g2 null, g3 negative
    for c in range(3):
        for b in range(3):
            h[c][7 + b] = h[7 + b][c] = l[c] * O[1][b]                # theta pairs with g2
    return h


def standard_a(O, t):
    h = [[F(0)] * 10 for _ in range(10)]
    G = wall_a(O, t)
    for i in range(6):
        for j in range(6):
            h[i][j] = G[i][j]
    for i in range(2):
        h[6 + i][8 + i] = h[8 + i][6 + i] = F(1)     # two hyperbolic planes
    return h


def negative_frame_a(O):
    xi1, xi2 = unit(3, 10), unit(4, 10)
    th_g2 = list(O[1]) + [F(0)] * 4 + [-x for x in O[1]]
    g3 = [F(0)] * 7 + list(O[2])
    n = [xi2, th_g2, g3]
    return [xi1] + [[sum(O[b][a] * n[b][i] for b in range(3)) for i in range(10)] for a in range(3)]


def check_wall_a_two_rung_wall_form_has_a_global_negative_frame():
    premise("synthesis.lens-space-wall-rung-count-sees-the-integral-twist")
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    premise("synthesis.imported-stiefel-connectivity-and-grassmannian-classification")
    ok = True
    for s in ROTORS:
        R = rotor(*s)
        O, OB = adjoint(R), adjoint(mul(B, R, E3))
        h0 = wall_form_a(O)
        ok = ok and wall_form_a(OB) == h0
        ok = ok and [row[:6] for row in h0[:6]] == wall_a(O, F(0))
        ok = ok and congruence_signature(h0) == (6, 4, 0) == congruence_signature(standard_a(O, F(1)))
        f = negative_frame_a(O)
        ok = ok and f == negative_frame_a(OB)
        ok = ok and congruence_signature([[bil(h0, x, y) for y in f] for x in f]) == (0, 4, 0)
    # the standard form's negative frame: xi1, xi2, a1 - b1, a2 - b2, constant
    h1 = standard_a(adjoint(rotor(*ROTORS[1])), F(1, 2))
    c = [unit(3, 10), unit(4, 10), [F(0)] * 6 + [F(1), F(0), F(-1), F(0)], [F(0)] * 6 + [F(0), F(1), F(0), F(-1)]]
    ok = ok and [[bil(h1, x, y) for y in c] for x in c] == [[-1, 0, 0, 0], [0, -1, 0, 0], [0, 0, -2, 0], [0, 0, 0, -2]]
    GA.check("wall A: two-rung wall form restricts to G, signature (6,4), global negative 4-frame", ok)
    return ok


def wall_form_b(O, z):
    """Three rungs on wall B. Basis (sigma(3), xi(3), r1..r6); g_a = sum_b O_ab r_{3+b}."""
    h = [[F(0)] * 12 for _ in range(12)]
    G0 = wall_b(O, z, F(0))
    for i in range(6):
        for j in range(6):
            h[i][j] = G0[i][j]
    h[6][6] = F(-1)                                   # r1 negative
    h[7][7] = h[8][8] = F(1)                          # r2, r3 positive
    for b in range(3):
        for d in range(3):
            h[9 + b][9 + d] = O[0][b] * O[0][d] - O[2][b] * O[2][d]
    for c in range(3):
        for b in range(3):
            h[c][9 + b] = h[9 + b][c] = O[1][c] * O[1][b]
    return h


def standard_b(O, z, t):
    h = [[F(0)] * 12 for _ in range(12)]
    G = wall_b(O, z, t)
    for i in range(6):
        for j in range(6):
            h[i][j] = G[i][j]
    for i in range(3):
        h[6 + i][9 + i] = h[9 + i][6 + i] = F(1)
    return h


def negative_frame_b(O):
    r1 = unit(6, 12)
    th_g2 = list(O[1]) + [F(0)] * 6 + [-x for x in O[1]]
    g3 = [F(0)] * 9 + list(O[2])
    n = [r1, th_g2, g3]
    return [[sum(O[b][a] * n[b][i] for b in range(3)) for i in range(12)] for a in range(3)]


def check_wall_b_three_rung_wall_form_and_its_negative_bundle():
    premise("synthesis.lens-space-wall-rung-count-sees-the-integral-twist")
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    premise("synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two")
    premise("synthesis.imported-stiefel-connectivity-and-grassmannian-classification")
    ok = True
    for s in ROTORS[:5]:
        R = rotor(*s)
        O, OB = adjoint(R), adjoint(mul(B, R, E3))
        fr = frame_b(O)
        for z in POINTS:
            h0 = wall_form_b(O, z)
            ok = ok and wall_form_b(OB, z) == h0
            ok = ok and [row[:6] for row in h0[:6]] == wall_b(O, z, F(0))
            ok = ok and congruence_signature(h0) == (7, 5, 0) == congruence_signature(standard_b(O, z, F(1)))
            f = negative_frame_b(O)
            ok = ok and f == negative_frame_b(OB)
            ok = ok and congruence_signature([[bil(h0, x, y) for y in f] for x in f]) == (0, 3, 0)
            # the framed part is orthogonal to the complement V1 of the dying line in T*M,
            # on whose module block the form is minus the position vector
            ok = ok and all(bil(h0, f[a], fr[i] + [F(0)] * 6) == 0 for a in range(3) for i in range(5))
            Z = zmat(z)
            ok = ok and all(bil(h0, fr[i] + [F(0)] * 6, fr[j] + [F(0)] * 6) == -Z[i][j]
                            for i in range(4) for j in range(4))
    GA.check("wall B: three-rung wall form restricts to G, signature (7,5), negative bundle = eigenbundle + R^3", ok)
    return ok


def check_clutching_of_the_eigenbundle_is_one_full_turn():
    premise("synthesis.position-vector-eigenbundle-in-codimension-three-has-a-class-of-order-two")
    premise("synthesis.imported-euler-class-of-oriented-vector-bundles")
    ok = True
    e12 = mul(gen(0), gen(1), E3)
    quadrants = []
    for u in [F(0), F(1, 3), F(1), F(3), F(-3), F(-1), F(-1, 3)]:
        c, s = (1 - u * u) / (1 + u * u), 2 * u / (1 + u * u)       # equator point cos a e1 + sin a e2
        x = vec((c, s, F(0)))
        pi = add(sc(F(1, 2)), scal(F(1, 2), x))
        n1, n2 = mul(pi, S_BASIS[0], E3), mul(pi, mul(e12, P_IDEM, E3), E3)
        s1, s2 = mul(pi, S_BASIS[1], E3), mul(pi, S_BASIS[2], E3)
        ok = ok and s1 == add(scal(c, n1), scal(-s, n2)) and s2 == add(scal(s, n1), scal(c, n2))
        ok = ok and sprod(n1, n1) == F(1, 4) == sprod(s1, s1) and sprod(n1, n2) == 0
        ok = ok and mul(x, n1, E3) == n1 and mul(x, s2, E3) == s2      # both frames lie in the +1 eigenbundle
        quadrants.append((c > 0) - (c < 0) + 3 * ((s > 0) - (s < 0)))
    # the transition matrix [[c, -s], [s, c]] visits the four quadrants once in order: winding number one
    ok = ok and quadrants == [1, 4, 3, 2, -4, -3, -2]
    GA.check("south frame = north frame turned by the angle of the equator point: one full turn", ok)
    return ok


def smith_cyclic_order(rows):
    """For integer row vectors spanning a subgroup of Z (one column): the index, 0 if the subgroup is 0."""
    g = 0
    for r in rows:
        a, b = abs(r), g
        while b:
            a, b = b, a % b
        g = a
    return g


def check_fourth_cohomology_of_the_product_and_the_obstruction_class():
    premise("synthesis.cohomology-of-the-quarter-turn-lens-spaces-from-the-equivariant-cell-structure")
    premise("synthesis.imported-euler-class-of-oriented-vector-bundles")
    premise("synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line")   # two-sided: same condition
    # equivariant cells of S^3 under Z_4 = <g>: boundary of e_{2r+1} is (g - 1) e_{2r}, of e_{2r} is N e_{2r-1}
    g_minus_1 = [-1, 1, 0, 0]
    norm = [1, 1, 1, 1]
    aug = lambda coeffs: sum(coeffs)                  # the invariant cochain eps_k sums the coefficients
    d_eps = {0: aug(g_minus_1), 1: aug(norm), 2: aug(g_minus_1)}   # delta eps_k = d_eps[k] eps_{k+1}
    ok = d_eps == {0: 0, 1: 4, 2: 0}
    # S^2 with one 0-cell and one 2-cell: cochains kappa_0, kappa_2, zero coboundary.
    # Product cochains in degree n: eps_i (x) kappa_j, i + j = n, i in 0..3, j in {0, 2}.
    basis = lambda n: [(i, j) for i in range(4) for j in (0, 2) if i + j == n]
    ok = ok and basis(3) == [(1, 2), (3, 0)] and basis(4) == [(2, 2)] and basis(5) == [(3, 2)]
    # coboundary of eps_i (x) kappa_j is (delta eps_i) (x) kappa_j
    image_in_4 = [d_eps[i] if (i + 1, j) == (2, 2) else 0 for (i, j) in basis(3)]
    kills_4 = [d_eps[i] for (i, j) in basis(4)]       # delta of the 4-cochain: zero, so it is a cocycle
    order = smith_cyclic_order(image_in_4)
    ok = ok and kills_4 == [0] and image_in_4 == [4, 0] and order == 4
    # Euler classes: +-2 y for L + L (stored), +-1 for the eigenbundle (one full turn); product +-2 (y x h)
    product = 2 * 1
    ok = ok and product % order == 2 and product % order != 0
    # for comparison: a plane bundle of even Euler number on the sphere (its tangent bundle, number 2) gives 0
    ok = ok and (2 * 2) % order == 0
    # the same class as a Bockstein: w_2(eigenbundle) u x is eps_1 (x) kappa_2 modulo 2; the coboundary of
    # its integral lift is 4 eps_2 (x) kappa_2, and half of it is the integral Bockstein
    lift_coboundary = d_eps[1] * 1
    ok = ok and lift_coboundary % 2 == 0 and (lift_coboundary // 2) % order == product % order == 2
    GA.check("H^4(L(4,1) x S^2; Z) = Z_4; e(eigenbundle) u e(L + L) = 2 mod 4 = Bockstein of w_2 x, not zero", ok)
    return ok


def check_ranges_and_ranks():
    premise("synthesis.imported-stiefel-connectivity-and-grassmannian-classification")
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    d, p, q = 5, 4, 2
    ok = p + q == d + 1
    out = []
    for k in (2, 3):
        m, r = p + q + 2 * k, q + k                   # rank of T_k and of the negative subbundle
        out.append((m, r, m - r - 1, d <= m - r - 1, k >= q, 2 * k > d, k >= p))
    # k = 2: m = 10, r = 4, room 5 >= d; the stored criterion (k >= p and 2k > d) does not apply
    # k = 3: m = 12, r = 5, room 6 >= d
    ok = ok and out == [(10, 4, 5, True, True, False, False), (12, 5, 6, True, True, True, False)]
    # signatures: wall form (p - 1, q) + (k + 1, k) = (p + k, q + k)
    ok = ok and [(p - 1 + k + 1, q + k) for k in (2, 3)] == [(6, 4), (7, 5)]
    GA.check("ranges: 5 <= 10 - 4 - 1 and 5 <= 12 - 5 - 1; negative comparison needs k >= q = 2", ok)
    return ok


if __name__ == "__main__":
    for fn in [check_position_vector_on_the_least_module,
               check_two_walls_share_wall_radical_determinant_and_signatures,
               check_wall_a_two_rung_wall_form_has_a_global_negative_frame,
               check_wall_b_three_rung_wall_form_and_its_negative_bundle,
               check_clutching_of_the_eigenbundle_is_one_full_turn,
               check_fourth_cohomology_of_the_product_and_the_obstruction_class,
               check_ranges_and_ranks]:
        fn()
