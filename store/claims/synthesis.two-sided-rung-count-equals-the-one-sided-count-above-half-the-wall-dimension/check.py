"""synthesis.two-sided-rung-count-equals-the-one-sided-count-above-half-the-wall-dimension: exact checks.

Rational rotors of Cl(3,0) (GA) for the wall on L(4,1) with physical side of signature (3,1), matrices over
Fractions. Checks:
  (1) the explicit passage through the wall: from the stored two-rung wall form to (cometric at t = -1) + K,
      K of signature (3,1), through forms of constant signature, K's positive part containing the dying line;
  (2) the three deformations of the proof on a sheared wall form (the complement W of V1 not aligned with
      the rungs): ranks stay q + k and the end is N(Gbar) + L + N_K;
  (3) two rungs: in the even subalgebra of Cl(3,0) the complement of a line R n has the frame n e2e3, n e3e1,
      n e1e2, each odd in n;
  (4) the ranges: 2k > d forces k >= min(p, q); negative room is k - q, positive room k - p;
  (5) the stored lens, torus, cylinder and projective walls with a determined count fall under one of the first
      four equality cases;
  (6) the wall on (RP^3)^3 of type (4,6): tame, k_1 = ht(x) = 4, none of the first four cases, the fifth holds.
"""
from fractions import Fraction as F

import GA
from GA import add, congruence_signature, gen, mul, reverse, sc, scal
from tp_premise import premise

E3 = (1, 1, 1)
B = {(1, 2): F(1)}


def rotor(w, x, y, z):
    return add(sc(w), scal(x, {(1, 2): F(1)}), scal(-y, {(0, 2): F(1)}), scal(z, {(0, 1): F(1)}))


def adjoint(R):
    r = mul(R, reverse(R), E3).get((), F(0))
    O = [[F(0)] * 3 for _ in range(3)]
    for b in range(3):
        v = mul(mul(R, gen(b), E3), reverse(R), E3)
        for a in range(3):
            O[a][b] = v.get((a,), F(0)) / r
    return O


ROTORS = [(1, 0, 0, 0), (1, 2, 0, 1), (2, -1, 1, 3), (0, 1, 1, 1), (3, 1, -2, 0)]


def bil(M, u, v):
    return sum(u[i] * M[i][j] * v[j] for i in range(len(u)) for j in range(len(v)))


def rank(vectors):
    return GA.rank_of_vectors([list(v) for v in vectors]) if vectors else 0


def wall_form(O, a, b, c):
    """Basis (sigma1..3, dt, r1..r4), g_a = sum_b O_ab r_{1+b}. On T*M: 1 - l l^T + a l l^T on sigma, -1 on dt
    (the cometric of the wall at parameter a). On the plane (theta, g2): Gram [[a, b], [b, c]].
    r1, g1 positive, g3 negative. (a, b, c) = (0, 1, 0) is the stored two-rung wall form."""
    l = O[1]
    h = [[F(0)] * 8 for _ in range(8)]
    for i in range(3):
        for j in range(3):
            h[i][j] = (1 if i == j else 0) - (1 - a) * l[i] * l[j]
    h[3][3] = F(-1)
    h[4][4] = F(1)
    for i in range(3):
        for j in range(3):
            h[5 + i][5 + j] = O[0][i] * O[0][j] + c * O[1][i] * O[1][j] - O[2][i] * O[2][j]
    for i in range(3):
        for j in range(3):
            h[i][5 + j] = h[5 + j][i] = b * l[i] * O[1][j]
    return h


def check_explicit_passage_through_the_wall():
    premise("synthesis.lens-space-wall-rung-count-sees-the-integral-twist")
    premise("synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line")
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    ok = True
    for s in ROTORS:
        R = rotor(*s)
        O, OB = adjoint(R), adjoint(mul(B, R, E3))
        for tau in [F(0), F(1, 4), F(1, 2), F(3, 4), F(1)]:
            h = wall_form(O, -tau, 1 - tau, tau)
            ok = ok and wall_form(OB, -tau, 1 - tau, tau) == h           # single valued
            ok = ok and congruence_signature(h) == (5, 3, 0)             # never degenerate, signature kept
        end = wall_form(O, F(-1), F(0), F(1))
        # the end is block diagonal: the far cometric at t = -1 plus K on the rungs
        ok = ok and all(end[i][4 + j] == 0 for i in range(4) for j in range(4))
        G_far = [row[:4] for row in end[:4]]
        K = [row[4:] for row in end[4:]]
        ok = ok and congruence_signature(G_far) == (2, 2, 0) and congruence_signature(K) == (3, 1, 0)
        g2, g3 = [F(0)] + list(O[1]), [F(0)] + list(O[2])
        ok = ok and bil(K, g2, g2) == 1 and bil(K, g3, g3) == -1 and bil(K, g2, g3) == 0
        # g2 and g3 change sign under the quarter turn: both span copies of the dying line
        ok = ok and [F(0)] + list(OB[1]) == [-x for x in g2] and [F(0)] + list(OB[2]) == [-x for x in g3]
    GA.check("stored two-rung wall form passes to G(-1) + K, K of signature (3,1), dying line in K's positive part", ok)
    return ok


def diagonalise(vectors, M):
    """Rational congruence diagonalisation of M restricted to span(vectors): returns an M-orthogonal basis."""
    vs = [list(v) for v in vectors]
    out = []
    while vs:
        i = next((j for j, v in enumerate(vs) if bil(M, v, v) != 0), None)
        if i is None:
            # all isotropic: combine two with nonzero pairing
            pair = next(((j, k) for j in range(len(vs)) for k in range(j + 1, len(vs))
                         if bil(M, vs[j], vs[k]) != 0), None)
            if pair is None:
                out.extend(vs)
                break
            j, k = pair
            vs[j] = [x + y for x, y in zip(vs[j], vs[k])]
            continue
        v = vs.pop(i)
        nv = bil(M, v, v)
        vs = [[x - bil(M, w, v) / nv * y for x, y in zip(w, v)] for w in vs]
        out.append(v)
    return out


def check_deformations_on_a_sheared_wall_form():
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    premise("synthesis.lens-space-wall-rung-count-sees-the-integral-twist")
    premise("sheaf.degeneration-sheaf")
    ok = True
    q, k = 1, 2
    for s in ROTORS[:4]:
        O = adjoint(rotor(*s))
        h0 = wall_form(O, F(0), F(1), F(0))
        # shear: r_j -> r_j + (a combination of the complement V1 of the dying line in T*M); fixes T*M
        v1 = [list(O[0]) + [F(0)] * 5, list(O[2]) + [F(0)] * 5, [F(0)] * 3 + [F(1)] + [F(0)] * 4]
        coef = [[F(1, 2), F(-1), F(1, 3)], [F(0), F(2), F(-1, 2)], [F(1), F(1, 5), F(0)], [F(-2, 3), F(0), F(1)]]
        S = [[F(1) if i == j else F(0) for j in range(8)] for i in range(8)]
        for j in range(4):
            for a in range(3):
                for i in range(8):
                    S[i][4 + j] += coef[j][a] * v1[a][i]
        h = [[sum(S[a][i] * h0[a][b] * S[b][j] for a in range(8) for b in range(8)) for j in range(8)]
             for i in range(8)]
        ok = ok and [row[:4] for row in h[:4]] == [row[:4] for row in h0[:4]]     # still restricts to G
        ok = ok and congruence_signature(h) == (5, 3, 0)
        theta = list(O[1]) + [F(0)] * 5
        # W = V1-perp for h: solve h(w, v1_a) = 0; a basis: theta and r_j corrected by V1
        gram = [[bil(h, x, y) for y in v1] for x in v1]
        ok = ok and congruence_signature(gram) == (2, 1, 0)

        def project_out_v1(w):
            # w - sum_a c_a v1_a with h(result, v1_b) = 0
            rhs = [bil(h, w, y) for y in v1]
            c = GA.field_solve(gram, rhs)
            return [x - sum(c[a] * v1[a][i] for a in range(3)) for i, x in enumerate(w)]

        rung = [[F(1) if i == 4 + j else F(0) for i in range(8)] for j in range(4)]
        W0 = [project_out_v1(r) for r in rung]                 # W meet (V1 + rungs)
        ok = ok and all(bil(h, w, y) == 0 for w in W0 + [theta] for y in v1)
        ok = ok and rank(W0 + [theta] + v1) == 8
        # theta'' in W0 with h(theta, theta'') = 1, orthogonal (for the standard metric) to W0 meet theta-perp
        pair = [bil(h, theta, w) for w in W0]
        ker = diag_ker = None
        j0 = next(j for j in range(4) if pair[j] != 0)
        kerW0 = [[x - pair[j] / pair[j0] * y for x, y in zip(W0[j], W0[j0])] for j in range(4) if j != j0]
        # metric-orthogonal complement of kerW0 inside W0
        gm = [[sum(x * y for x, y in zip(u, v)) for v in kerW0] for u in kerW0]
        cc = GA.field_solve(gm, [sum(x * y for x, y in zip(W0[j0], v)) for v in kerW0])
        tpp = [x - sum(cc[a] * kerW0[a][i] for a in range(3)) for i, x in enumerate(W0[j0])]
        tpp = [x / bil(h, theta, tpp) for x in tpp]
        ok = ok and bil(h, theta, tpp) == 1 and all(sum(x * y for x, y in zip(tpp, v)) == 0 for v in kerW0)
        bb = bil(h, tpp, tpp)
        # R = P-perp in W, P = span(theta, tpp): correct the vectors of kerW0
        Rb = [[x - bil(h, w, tpp) * t for x, t in zip(w, theta)] for w in kerW0]
        ok = ok and all(bil(h, w, theta) == 0 and bil(h, w, tpp) == 0 for w in Rb)
        dR = diagonalise(Rb, h)
        signs = sorted(bil(h, v, v) > 0 for v in dR)
        ok = ok and signs == [False, True, True]              # R has signature (k, k - 1) = (2, 1)
        Rminus = [v for v in dR if bil(h, v, v) < 0]
        c = 1 / (1 + abs(bb))
        ell = [x - c * y for x, y in zip(theta, tpp)]
        ok = ok and bil(h, ell, ell) < 0 and all(bil(h, ell, v) == 0 for v in Rminus)
        dt = [F(0)] * 3 + [F(1)] + [F(0)] * 4                  # N(Gbar)
        NW = [ell] + Rminus
        neg = [dt] + NW
        ok = ok and congruence_signature([[bil(h, x, y) for y in neg] for x in neg]) == (0, 3, 0)

        def pr(w):
            # projection along V1 onto span(theta) + rungs (standard-metric orthogonal: V1 is orthogonal to both)
            return [x - sum(sum(a * b for a, b in zip(w, y)) * y[i] for y in v1o) for i, x in enumerate(w)]

        v1o = [list(O[0]) + [F(0)] * 5, list(O[2]) + [F(0)] * 5, dt]   # orthonormal basis of V1
        rho2 = pr(tpp)
        ok = ok and all(rho2[i] == 0 for i in range(4)) and any(rho2[i] != 0 for i in range(4, 8))
        for tau in [F(0), F(1, 3), F(2, 3), F(1)]:
            # homotopy 1: (1 - tau) id + tau pr on N_W
            cur = [[(1 - tau) * x + tau * y for x, y in zip(w, pr(w))] for w in NW]
            ok = ok and rank([dt] + cur) == q + k
            # homotopy 2: remove the theta-component of pr(R_-)
            lam = [sum(a * b for a, b in zip(pr(v), theta)) for v in Rminus]
            cur2 = [pr(ell)] + [[x - tau * lam[i] * t for x, t in zip(pr(v), theta)] for i, v in enumerate(Rminus)]
            ok = ok and rank([dt] + cur2) == q + k
            # homotopy 3: theta - (1 - tau) c rho''
            NK = [[x - lam[i] * t for x, t in zip(pr(v), theta)] for i, v in enumerate(Rminus)]
            cur3 = [[x - (1 - tau) * c * y for x, y in zip(theta, rho2)]] + NK
            ok = ok and rank([dt] + cur3) == q + k
        ok = ok and all(v[i] == 0 for v in NK for i in range(4))      # N_K lies in the rungs
        ok = ok and rank(NK + [rho2]) == k                             # rho'' is not in N_K
    GA.check("sheared wall form: three deformations keep rank q + k and end at N(Gbar) + L + N_K", ok)
    return ok


def check_complement_of_a_line_in_four_dimensions_is_three_copies_of_it():
    premise("std-algebra.spin-double-cover")
    premise("sheaf.imported-real-line-bundles")
    ok = True
    units = [{(1, 2): F(1)}, scal(-1, {(0, 2): F(1)}), {(0, 1): F(1)}]      # e2e3, e3e1, e1e2
    for s in [(1, 2, 0, 1), (2, -1, 1, 3), (0, 1, 1, 1), (3, 1, -2, 0), (1, 1, 2, -3)]:
        n = rotor(*s)
        nn = mul(reverse(n), n, E3)
        ok = ok and set(nn) <= {()} and nn[()] == sum(x * x for x in s)
        frame = [n] + [mul(n, u, E3) for u in units]
        gram = [[mul(reverse(a), b, E3).get((), F(0)) for b in frame] for a in frame]
        ok = ok and gram == [[nn[()] if i == j else F(0) for j in range(4)] for i in range(4)]
        ok = ok and all(mul(scal(-1, n), u, E3) == scal(-1, mul(n, u, E3)) for u in units)
    GA.check("n, n e2e3, n e3e1, n e1e2 orthogonal of equal square, the last three odd in n", ok)
    return ok


def check_ranges():
    premise("synthesis.imported-stiefel-connectivity-and-grassmannian-classification")
    premise("synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line")
    ok = True
    triples = stable = exceptions = 0
    for d in range(1, 13):
        for p in range(1, d + 2):
            q = d + 1 - p
            for k in range(1, d + 3):
                triples += 1
                m = p + q + 2 * k
                ok = ok and (m - (q + k) - 1) - d == k - q      # room for the negative subbundles
                ok = ok and (m - (p + k) - 1) - d == k - p      # room for the positive subbundles
                if 2 * k > d:
                    stable += 1
                    ok = ok and k >= min(p, q)
                elif k >= 3 and p >= 2 and q >= 1:
                    exceptions += 1
                    ok = ok and d >= 6
    ok = ok and (triples, stable, exceptions) == (908, 565, 142)
    # dimension at most five: k <= 2 or 2k > d always
    ok = ok and all(k <= 2 or 2 * k > d for d in range(1, 6) for k in range(1, 9))
    GA.check("2k > d forces k >= min(p,q); a difference needs d >= 6, 3 <= k <= d/2, p >= 2, q >= 1", ok)
    return ok


def check_stored_walls_fall_under_the_equality_cases():
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    premise("synthesis.lens-space-wall-rung-count-sees-the-integral-twist")
    premise("synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line")
    premise("synthesis.eigenbundle-class-of-a-corank-one-wall-is-the-dying-line")
    premise("synthesis.three-rungs-do-not-complete-the-quarter-turn-lens-walls-on-any-side")   # lower bound 4
    # (name, d, p, q, stored one-sided count)
    walls = [("twisted cylinder", 1, 2, 0, 2), ("torus wall", 2, 2, 1, 2), ("three-torus, definite", 3, 4, 0, 2),
             ("L(4,1), (3,1)", 3, 3, 1, 2), ("L(4,1), (2,2)", 3, 2, 2, 2), ("L(4,1), (1,3)", 3, 1, 3, 2),
             ("L(4,1), definite", 3, 4, 0, 3),
             ("L^5(4), (1,5)", 5, 1, 5, 4), ("L^5(4), (2,4)", 5, 2, 4, 4), ("L^5(4), (3,3)", 5, 3, 3, 4),
             ("L^5(4), (4,2)", 5, 4, 2, 4), ("L^5(4), definite", 5, 6, 0, 5),
             ("L^7(4), (1,7)", 7, 1, 7, 4), ("L^7(4), (2,6)", 7, 2, 6, 4), ("L^7(4), (3,5)", 7, 3, 5, 4),
             ("L^7(4), (4,4)", 7, 4, 4, 4), ("L^7(4), definite", 7, 8, 0, 6)]
    walls += [("RP^%d, definite" % n, n, n + 1, 0, n + 1) for n in range(1, 9)]
    cases = []
    ok = True
    for name, d, p, q, k1 in walls:
        ok = ok and p + q == d + 1
        # on each of these walls the stored lower bound follows from the isomorphism N(Gbar) + L + N =
        # N(Gbar) + R^k alone, which the two-sided count satisfies: so k_2 = k_1 and the cases are read at k_1
        which = [k1 <= 2, 2 * k1 > d, p == 1, q == 0]
        ok = ok and any(which)
        cases.append(sum(1 << i for i, w in enumerate(which) if w))
    ok = ok and len(walls) == 25 and cases[:17] == [11, 3, 11, 3, 3, 7, 10, 6, 2, 2, 2, 10, 6, 2, 2, 2, 10]
    ok = ok and cases[17:] == [11, 10, 10, 10, 10, 10, 10, 10]
    # first quarter-turn lens wall not covered: stored lower bound 4, and 2 * 4 <= 2n + 1 first at n = 4
    ok = ok and [n for n in range(2, 8) if 2 * 4 <= 2 * n + 1][0] == 4
    GA.check("25 stored lens, torus, cylinder and projective walls: each under k <= 2, 2k > d, p = 1 or q = 0", ok)
    return ok


def height_of_sum_mod_two(n, N):
    """Least j with (x_1 + ... + x_N)^j = 0 in Z_2[x_1..x_N]/(x_i^{n+1})."""
    poly = {tuple([0] * N): 1}
    j = 0
    while poly:
        j += 1
        nxt = {}
        for mono, _ in poly.items():
            for i in range(N):
                if mono[i] + 1 <= n:
                    m2 = list(mono)
                    m2[i] += 1
                    m2 = tuple(m2)
                    nxt[m2] = nxt.get(m2, 0) ^ 1
        poly = {m: 1 for m, v in nxt.items() if v}
    return j


def check_power_of_projective_three_space_falls_under_the_fifth_case_only():
    premise("synthesis.external-tensor-powers-of-a-dying-line-need-boundedly-many-rungs")
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    premise("sheaf.imported-real-line-bundles")
    n, N = 3, 3
    d, p, q, k1 = n * N, 4, 6, 4
    ok = p + q == d + 1
    # height of x_1 + x_2 + x_3 on (RP^3)^3: 4, the stored count on every side; one factor has height n + 1 = 4 too
    ok = ok and height_of_sum_mod_two(n, N) == 4 == k1 and height_of_sum_mod_two(n, 1) == 4
    ok = ok and height_of_sum_mod_two(2, 2) == 4 and height_of_sum_mod_two(1, 3) == 2
    # n = 1: every power of the circle has count 2, the first case, whatever the dimension
    ok = ok and [height_of_sum_mod_two(1, M) for M in (2, 4, 6)] == [2, 2, 2]
    # least dimension in which the first four cases fail: n >= 2, N >= 2, n N >= 2 k_1, k_1 = ht
    least = min(m * M for m in range(2, 9) for M in range(2, 5) if m * M >= 2 * height_of_sum_mod_two(m, M))
    ok = ok and least == 8 and height_of_sum_mod_two(2, 4) == 4      # (RP^2)^4: d = 8 = 2 k_1
    ok = ok and height_of_sum_mod_two(2, 3) == 4 and 2 * 3 < 2 * 4      # (RP^2)^3, d = 6: second case holds
    # none of the first four cases
    ok = ok and [k1 <= 2, 2 * k1 > d, p == 1, q == 0] == [False, False, False, False]
    # the wall: dying line spanned by the product u1 u2 u3 of unit even elements (one per factor, each up to
    # sign) in the first four coframe directions; cometric t on it, +1 on its complement there, -1 on six more
    samples = [((1, 2, 0, 1), (2, -1, 1, 3), (0, 1, 1, 1)), ((3, 1, -2, 0), (1, 1, 2, -3), (1, 0, 0, 2)),
               ((1, 0, 0, 0), (0, 0, 1, 0), (2, 2, 1, 0))]
    comps = [(), (1, 2), (0, 2), (0, 1)]

    def line(us, signs):
        prod = sc(1)
        norm2 = F(1)
        for s, sg in zip(us, signs):
            r = rotor(*s)
            norm2 *= sum(x * x for x in s)
            prod = mul(prod, scal(sg, r), E3)
        return [prod.get(b, F(0)) for b in comps], norm2

    for us in samples:
        l, n2 = line(us, (1, 1, 1))
        ok = ok and sum(x * x for x in l) == n2            # the product of unit elements is a unit element
        for t in [F(1), F(1, 3), F(0), F(-1, 2)]:
            def cometric(ll):
                G = [[F(0)] * 10 for _ in range(10)]
                for i in range(4):
                    for j in range(4):
                        G[i][j] = (1 if i == j else 0) - (1 - t) * ll[i] * ll[j] / n2
                for i in range(4, 10):
                    G[i][i] = F(-1)
                return G
            G = cometric(l)
            for signs in [(-1, 1, 1), (1, -1, 1), (1, 1, -1)]:
                l2, _ = line(us, signs)
                ok = ok and l2 == [-x for x in l] and cometric(l2) == G     # the line changes sign with each factor
            sig = (4, 6, 0) if t > 0 else ((3, 6, 1) if t == 0 else (3, 7, 0))
            ok = ok and congruence_signature(G) == sig
            # the dying line is an eigenline with eigenvalue t: corank one at t = 0, first order in t
            ok = ok and all(sum(G[i][j] * (l + [F(0)] * 6)[j] for j in range(10)) == t * (l + [F(0)] * 6)[i]
                                                   for i in range(10))
    GA.check("(RP^3)^3 wall of type (4,6): tame, k_1 = ht(x) = 4, 2k_1 <= d = 9: only the fifth case applies", ok)
    return ok


if __name__ == "__main__":
    for fn in [check_explicit_passage_through_the_wall, check_deformations_on_a_sheared_wall_form,
               check_complement_of_a_line_in_four_dimensions_is_three_copies_of_it, check_ranges,
               check_stored_walls_fall_under_the_equality_cases,
               check_power_of_projective_three_space_falls_under_the_fifth_case_only]:
        fn()
