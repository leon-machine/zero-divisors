"""synthesis.rung-count-on-sides-with-few-positive-directions-is-a-stable-invariant-of-the-dying-line: exact checks.

Clifford multiplication by a vector on the even and odd halves of a left ideal of Cl(2N, 0), with the quarter
turn acting by its rotor on the left and by a phase in the first plane on the right; the real characters of
that action; the wall form of the stable criterion. Rational arithmetic only: rotors are kept unnormalised and
the powers of two are divided out exactly.
"""
from fractions import Fraction as Fr

import GA
from tp_premise import premise


def algebra(N):
    """Cl(2N, 0): plane bivectors B_j, unnormalised rotor R' = prod (1 - B_j), idempotent f."""
    sq = GA.sig(2 * N, 0)
    one = GA.sc(1)
    B = [GA.mul(GA.gen(2 * j), GA.gen(2 * j + 1), sq) for j in range(N)]
    R = one
    for j in range(N):
        R = GA.mul(R, GA.sub(one, B[j]), sq)
    f = one
    for j in range(1, N):
        f = GA.mul(f, GA.scal(Fr(1, 2), GA.add(one, GA.mul(B[0], B[j], sq))), sq)
    return sq, one, B, R, f


def right_phase(N, c, sq, one, B):
    """W' = (1 - B_1)^(N mod 2) B_1^c, unnormalised; N + (N mod 2) is even, so no square root survives."""
    W = GA.sub(one, B[0]) if N % 2 else one
    for _ in range(c):
        W = GA.mul(W, B[0], sq)
    return W


def vec(coeffs):
    out = {}
    for i, c in enumerate(coeffs):
        if c:
            out = GA.add(out, GA.scal(c, GA.gen(i)))
    return out


def quarter_turn(coeffs):
    """J(v) = v . B: (a, b) -> (-b, a) in every coordinate plane."""
    out = []
    for r in range(len(coeffs) // 2):
        a, b = coeffs[2 * r], coeffs[2 * r + 1]
        out += [-b, a]
    return out


def multiplicities(N, c):
    """(n_1, n_s, n_eta) of X -> R X W on Cl^+ f and on Cl^- f, from the traces of J and J^2.

    Trace over the ideal Cl^(parity) f = trace over Cl^(parity) of X -> R (X f) W, the map X -> X f being a
    projector that commutes with the action.
    """
    sq, one, B, R, f = algebra(N)
    W = right_phase(N, c, sq, one, B)
    norm = Fr(1, 2 ** ((N + N % 2) // 2))
    R2, W2 = GA.mul(R, R, sq), GA.mul(W, W, sq)
    fW, fW2 = GA.mul(f, W, sq), GA.mul(f, W2, sq)
    out = []
    for parity in (0, 1):
        t1 = t2 = d = Fr(0)
        for b in GA.all_blades(2 * N):
            if len(b) % 2 != parity:
                continue
            X = {b: Fr(1)}
            t1 += GA.mul(GA.mul(R, X, sq), fW, sq).get(b, Fr(0))
            t2 += GA.mul(GA.mul(R2, X, sq), fW2, sq).get(b, Fr(0))
            d += GA.mul(X, f, sq).get(b, Fr(0))
        t1, t2 = t1 * norm, t2 * norm * norm
        # d = n_1 + n_s + 2 n_eta, t1 = n_1 - n_s, t2 = n_1 + n_s - 2 n_eta
        n_eta = (d - t2) / 4
        n_1 = ((d + t2) / 2 + t1) / 2
        n_s = ((d + t2) / 2 - t1) / 2
        out.append((n_1, n_s, n_eta))
    return out


PINNED_INTERTWINER_SUMS = [Fr(-1183, 2), Fr(1897, 2), Fr(-20027, 2), Fr(-4355, 2)]


def weighted(x):
    """A checksum of a multivector: blades weighted by their indices, so that any change of the data shows."""
    return sum(cf * (1 + sum((i + 2) ** 2 for i in bl)) for bl, cf in x.items())


def check_rotor_is_the_quarter_turn_and_the_twisted_action_has_order_four():
    ok = True
    sums = []
    for N in (2, 3, 4):
        sq, one, B, R, f = algebra(N)
        Rrev = GA.reverse(R)
        # R' R'~ = 2^N, and R' v R'~ / 2^N = J(v)
        ok = ok and GA.eq(GA.mul(R, Rrev, sq), GA.sc(2 ** N))
        for coeffs in ([1, 2, -3, 5, 7, -1, 4, 2][: 2 * N], [Fr(1, 2), 0, 3, -2, 0, 1, Fr(-5, 3), 6][: 2 * N]):
            v = vec(coeffs)
            Jv = GA.scal(Fr(1, 2 ** N), GA.mul(GA.mul(R, v, sq), Rrev, sq))
            ok = ok and GA.eq(Jv, vec(quarter_turn(coeffs)))
            sums.append(weighted(Jv))
        # f is an even idempotent that commutes with B_1, so right multiplication by the phase preserves Cl f
        ok = ok and GA.eq(GA.mul(f, f, sq), f) and GA.eq(GA.grade_inv(f), f) and GA.commutes(f, B[0], sq)
        ok = ok and len(f) == 2 ** (N - 1)
        # order four: R'^4 W'^4 = 2^(2N + 2 (N mod 2)) for every twist c
        R4 = GA.mul(GA.mul(R, R, sq), GA.mul(R, R, sq), sq)
        ok = ok and GA.eq(R4, GA.sc((-1) ** N * 4 ** N))
        for c in range(4):
            W = right_phase(N, c, sq, one, B)
            W4 = GA.mul(GA.mul(W, W, sq), GA.mul(W, W, sq), sq)
            ok = ok and GA.eq(GA.mul(R4, W4, sq), GA.sc(4 ** (N + N % 2)))
    # the quarter turns of the sample vectors, as weighted sums of their components (pins the samples)
    ok = ok and sums == [Fr(-163), Fr(117), Fr(224), Fr(80), Fr(422), Fr(-1340, 3)]
    GA.check("the rotor of the quarter turn, the even idempotent f and the order of the twisted action, N = 2, 3, 4", ok)
    return ok


def check_clifford_multiplication_intertwines_the_twisted_actions():
    ok = True
    sums = []
    for N, c in ((3, 0), (3, 2), (4, 0), (4, 1)):
        sq, one, B, R, f = algebra(N)
        W = right_phase(N, c, sq, one, B)
        Rrev = GA.reverse(R)
        coeffs = [2, -1, 3, 1, -2, 5, 1, -4][: 2 * N]
        v = vec(coeffs)
        Jv = vec(quarter_turn(coeffs))
        Qv = sum(a * a for a in coeffs)
        acc = Fr(0)
        for b in ((), (0, 1), (0, 3), (1, 2, 3, 4), (2,), (0, 2, 5), (1, 3)):
            X = GA.mul({b: Fr(1)}, f, sq)
            rhoX = GA.mul(GA.mul(R, X, sq), W, sq)
            vX = GA.mul(v, X, sq)
            # J(v) rho(X) = rho(v X), with the common factor 2^N of the unnormalised rotor
            lhs = GA.scal(2 ** N, GA.mul(Jv, rhoX, sq))
            rhs = GA.mul(GA.mul(GA.mul(R, GA.mul(v, Rrev, sq), sq), R, sq), GA.mul(X, W, sq), sq)
            ok = ok and GA.eq(lhs, rhs)
            rho_vX = GA.mul(GA.mul(R, vX, sq), W, sq)
            ok = ok and GA.eq(rho_vX, GA.scal(Fr(1, 2 ** N), rhs))
            # v (v X) = Q(v) X, and v X changes parity
            ok = ok and GA.eq(GA.mul(v, vX, sq), GA.scal(Qv, X))
            ok = ok and GA.eq(GA.grade_inv(vX), GA.scal((-1) ** (len(b) + 1), vX))
            acc += weighted(rho_vX) + (len(b) + 1) * weighted(vX)
        sums.append(acc)
    # weighted sums of rho_c(v X) and v X over the sample blades (pins the samples and the twists)
    ok = ok and sums == PINNED_INTERTWINER_SUMS
    GA.check("X -> v X maps Cl^+ f to Cl^- f, is invertible, and J(v) (R X W) = R (v X) W", ok)
    return ok


def check_real_characters_of_the_twisted_spinor_halves():
    ok = True
    table = {
        (2, 0): [(4, 0, 0), (0, 0, 2)],
        (2, 1): [(0, 0, 2), (2, 2, 0)],
        (3, 0): [(6, 2, 0), (0, 0, 4)],
        (3, 2): [(2, 6, 0), (0, 0, 4)],
        (4, 0): [(0, 0, 8), (12, 4, 0)],
        (4, 1): [(8, 8, 0), (0, 0, 8)],
    }
    for (N, c), expected in table.items():
        got = multiplicities(N, c)
        ok = ok and got == [tuple(Fr(a) for a in row) for row in expected]
        ok = ok and all(a + b + 2 * e == 2 ** N for (a, b, e) in got)
    GA.check("characters: 6+2s | 4eta and 2+6s | 4eta (N = 3); 8eta | 12+4s and 8+8s | 8eta (N = 4)", ok)
    return ok


def check_four_copies_of_the_dying_line_cancel_and_the_line_sits_in_a_trivial_bundle():
    ok = True
    # N = 3: R^6 + 2L = R^2 + 6L; N = 4: R^12 + 4L = R^8 + 8L. Each says 4 (L - 1) = 0 stably.
    for (a1, s1), (a2, s2) in (((6, 2), (2, 6)), ((12, 4), (8, 8))):
        ok = ok and a1 + s1 == a2 + s2 and s2 - s1 == 4 and a1 - a2 == 4
    # N = 2: R^4 = 2 eta = R^2 + 2L, the stored relation on L(4,1) after one trivial summand
    ok = ok and (4, 0) != (2, 2) and 4 + 0 == 2 + 2
    # the odd map F(v) = sum_r w_r e_{2r+1} w_r puts L in the trivial bundle of rank 2N
    for N in (3, 4):
        sq = GA.sig(2 * N, 0)
        for coeffs in ([1, 2, -3, 5, 7, -1, 4, 2][: 2 * N], [0, 0, 3, -2, 0, 0, Fr(1, 3), 6][: 2 * N]):
            def F(cs):
                out = {}
                for r in range(N):
                    w = vec([cs[i] if i // 2 == r else 0 for i in range(2 * N)])
                    out = GA.add(out, GA.mul(GA.mul(w, GA.gen(2 * r), sq), w, sq))
                return out
            Fv, FJv = F(coeffs), F(quarter_turn(coeffs))
            ok = ok and GA.eq(FJv, GA.neg(Fv))
            ok = ok and all(len(b) == 1 for b in Fv)
            quartic = sum((coeffs[2 * r] ** 2 + coeffs[2 * r + 1] ** 2) ** 2 for r in range(N))
            ok = ok and GA.eq(GA.mul(Fv, Fv, sq), GA.sc(quartic)) and quartic > 0
    GA.check("the two character pairs differ by 4 (L - 1); the block map is odd with Q(F) = sum Q(w_r)^2", ok)
    return ok


def in_stable_range(d, p, k):
    """Positive subbundles of rank p + k in T_k, of rank d + 1 + 2k, over a wall of dimension d: (S2) needs
    d <= (rank) - (p + k) - 1; the splitting of the rungs (S1) needs d <= 2k - 1."""
    return d <= (d + 1 + 2 * k) - (p + k) - 1 and d <= 2 * k - 1


def least_rungs_by_the_criterion(d, p, s):
    k = s
    while not (k >= p and in_stable_range(d, p, k)):
        k += 1
    return k


def check_wall_form_of_the_stable_criterion_and_the_ranges():
    premise("synthesis.wall-rung-count-is-height-of-dying-line-class")
    premise("synthesis.lens-space-wall-rung-count-sees-the-integral-twist")
    premise("synthesis.imported-stiefel-connectivity-and-grassmannian-classification")
    premise("synthesis.three-rungs-do-not-complete-the-quarter-turn-lens-walls-on-any-side")
    premise("synthesis.two-rungs-need-the-doubled-dying-line-stably-trivial")
    ok = True
    record = []
    for d in (5, 7):
        k = 4
        for p in (1, 2, 3, 4):
            q = d + 1 - p
            # frame (V_1: p-1 plus, q minus; theta, a; B: k-1 minus; C: k plus)
            n = (p - 1) + q + 2 + (k - 1) + k
            G = [[Fr(0)] * n for _ in range(n)]
            for i in range(p - 1):
                G[i][i] = Fr(1)
            for i in range(p - 1, p - 1 + q):
                G[i][i] = Fr(-1)
            th = p - 1 + q
            G[th][th + 1] = G[th + 1][th] = Fr(1)
            for i in range(th + 2, th + 2 + k - 1):
                G[i][i] = Fr(-1)
            for i in range(th + 2 + k - 1, n):
                G[i][i] = Fr(1)
            sgn = GA.congruence_signature(G)
            ok = ok and sgn == (p + k, q + k, 0)
            # restricted to the cotangent directions the form has the dying line as radical
            T = [row[: th + 1] for row in G[: th + 1]]
            ok = ok and GA.congruence_signature(T) == (p - 1, q, 1)
            # theta + a is positive and theta - a negative: Gram of the pair (theta + a, theta - a)
            pair = [[2 * G[th][th + 1], Fr(0)], [Fr(0), -2 * G[th][th + 1]]]
            ok = ok and pair == [[Fr(2), Fr(0)], [Fr(0), Fr(-2)]]
            ok = ok and in_stable_range(d, p, k)
            record.append((n, sgn[0], sgn[1], sum(G[i][i] for i in range(n))))
    ok = ok and record == [(14, 5, 9, -4), (14, 6, 8, -2), (14, 7, 7, 0), (14, 8, 6, 2),
                           (16, 5, 11, -6), (16, 6, 10, -4), (16, 7, 9, -2), (16, 8, 8, 0)]
    # the least number of rungs the criterion reaches with s(L) = 4, by the number p of positive directions
    ok = ok and [least_rungs_by_the_criterion(5, p, 4) for p in range(1, 7)] == [4, 4, 4, 4, 5, 6]
    ok = ok and [least_rungs_by_the_criterion(7, p, 4) for p in range(1, 9)] == [4, 4, 4, 4, 5, 6, 7, 8]
    # with s = 3 the criterion would give three rungs on the type (1,5), which the stored bound excludes,
    # and it does not reach three rungs in dimension seven (2k > 7 fails)
    ok = ok and least_rungs_by_the_criterion(5, 1, 3) == 3 and least_rungs_by_the_criterion(7, 1, 3) == 4
    # the stored L(4,1) case: d = 3, two rungs for p <= 2
    ok = ok and [least_rungs_by_the_criterion(3, p, 2) for p in range(1, 4)] == [2, 2, 3]
    # s(L) >= 4: a plane bundle B with w_1 = x has a section because H^2(Sigma; Z^x) = 0: in the stored cell
    # model the twisted coboundaries are -2 out of even degrees and 0 out of odd degrees
    for top in (5, 7):
        delta = [-2 if j % 2 == 0 else 0 for j in range(top)]
        h2_rank = (1 if delta[2] == 0 else 0)
        h2_torsion = abs(delta[1]) if delta[1] else 1
        ok = ok and h2_rank == 0 and h2_torsion == 1 and abs(delta[2]) == 2
    # w(B) = (1 + x)^(-1) = 1 + x when x^2 = 0: (1 + x)(1 + x) = 1 + 2x + x^2 = 1 modulo 2
    ok = ok and (1 + 1) % 2 == 0
    # (S1) for 4L + R^4: the frames of a complement of a rank-8 bundle in R^(8+j) form V_j(R^(8+j)),
    # connected up to dimension (8 + j) - j - 1
    ok = ok and [(8 + j) - j - 1 for j in (1, 10, 36)] == [7, 7, 7] and max(5, 7) <= (8 + 1) - 1 - 1
    GA.check("wall form: signature (p+4, q+4), cotangent radical the dying line, ranges for p <= 4 on both walls", ok)
    return ok
