"""The reciprocal on points against the free first-order equation: exact checks.

Cl(1,n-1), signature (+,-,...,-); n = 4 unless said. A polynomial field is a dict {exponents: multivector}.
For a field psi the map of clause (i) is (K psi)(x) = x psi(x^{-1}) / Q(x)^2 with x^{-1} = x / Q(x). A rational
field N / Q^p, N polynomial, has gradient (Q grad N - 2 p x N) / Q^(p+1), so every statement below is an identity
between polynomial fields, or an evaluation at rational points with Q(x) != 0.

(i)   grad(K psi) = -Q^{-1} K(grad psi); K K = identity; the weight 2 is the only one of 1, 3/2, 2, 5/2, 3;
(ii)  a mass m in the stored even form goes to -m / Q(x), on the even field and on the left ideal;
(iii) x F(x^{-1}) x / Q^3 preserves the solutions of grad F = 0 on bivectors (degrees 0 to 3 and the whole
      space of degree 1, real dimension 16);
(iv)  x W(x^{-1})(x B x) x / Q^5 preserves the solutions of the free first-order curvature equation
      (degrees 0, 1, 2 on two null momenta), and the lemma behind it;
(v)   the grade-preserving inversion x A x / Q^p of a constant r-vector in Cl(1,n-1) has zero gradient only
      for n = 2r, p = r + 1; the one-sided x A / Q^p has zero gradient for every grade exactly at p = n/2;
      the null symbol has a hyperbolic partner in every one of these algebras.
"""
from fractions import Fraction as F

import GA
from GA import add, gen, mul, scal, sub
from tp_premise import premise

N4 = 4
S4 = GA.sig(1, 3)
HALF = F(1, 2)
I4 = {(0, 1, 2, 3): F(1)}
SIGMA3 = {(0, 3): F(-1)}                 # gamma_3 gamma_0
ISIGMA3 = {(1, 2): F(-1)}                # I sigma_3 = gamma_2 gamma_1
G0 = gen(0)
BLADES2 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

WEIGHTS = (F(1), F(3, 2), F(2), F(5, 2), F(3))     # exponents tried for the one-sided map
POINTS = ((2, 1, 0, 1), (1, 3, -2, 1), (3, 1, 1, -2))  # rational points, Q = 2, -13, 3
MASS = F(3)
NULLS = ((3, 2, 2, 1), (5, 3, 0, 4))    # null momenta
POLS = ((0, 1, -1, 0), (0, 0, 1, 0))    # vectors orthogonal to them
COEFFS = ((F(2), F(-1)), (F(1), F(3)))  # numbers a + b I4 on the two curvature lines
SCAN_DIMS = (3, 4, 5, 6)
ONE = F(1)
FIELD_DEGREES = (0, 1, 2, 3)            # degrees of the fields of (i) and of the Maxwell solutions of (iii)
MIXED_DEGREES = (0, 1, 2)               # degrees summed in the evaluations at points
MAXWELL_EXPS = (2, 3, 4)                # exponents j tried in x F x / Q^(j + d)
CURV_DEGREES = (0, 1, 2)
CURV_EXPS = (4, 5, 6)                   # exponents j tried in x W(x B x) x / Q^(j + d)
PROBE_BLADE = (0, 1)                    # the blade B = e0 e1 on which failing exponents are pinned
PROBES_I = [F(7, 16), F(233, 28561), F(-109, 81)]      # scalar part of grad(K psi) at the three points
# coefficient of e_0 in Q grad N - 2 (j + d) x N at the third point, B = e0 e1: (d, j, value)
PROBES_IV = [(0, 4, F(2940)), (0, 5, F(0)), (0, 6, F(-2940)),
             (1, 4, F(81420)), (1, 5, F(0)), (1, 6, F(-81420)),
             (2, 4, F(1786740)), (2, 5, F(0)), (2, 6, F(-1786740))]
LEMMA_TERMS = 142                       # nonzero terms among the 3 * 6 * 2 * 4 terms of the lemma's sums
SCAN_P = tuple(F(j, 2) for j in range(0, 17))
SCAN_POINTS = ((2, 1, -1, 3, 1, -2), (1, 3, 2, -1, 2, 1))


# ---------------------------------------------------------------------------------------------------------
# algebra and polynomial fields
# ---------------------------------------------------------------------------------------------------------
def prod(S, *xs):
    out = GA.sc(1)
    for x in xs:
        out = mul(out, x, S)
    return out


def grade(x, g):
    return {b: c for b, c in x.items() if len(b) == g}


def vec(c):
    return {(i,): F(x) for i, x in enumerate(c) if x != 0}


def unit(i, n):
    return tuple(1 if j == i else 0 for j in range(n))


def fadd(*fs):
    out = {}
    for f in fs:
        for e, v in f.items():
            out[e] = add(out.get(e, {}), v)
    return {e: v for e, v in out.items() if v}


def fscal(c, f):
    return {e: scal(c, v) for e, v in f.items() if scal(c, v)}


def fmul(f, g, S):
    out = {}
    for e1, v1 in f.items():
        for e2, v2 in g.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            out[e] = add(out.get(e, {}), mul(v1, v2, S))
    return {e: v for e, v in out.items() if v}


def fconst(v, n):
    return {tuple([0] * n): v} if v else {}


def fx(n):
    """The vector field x."""
    return {unit(i, n): gen(i) for i in range(n)}


def fq(S, n):
    """The scalar field Q(x)."""
    return {tuple(2 if j == i else 0 for j in range(n)): GA.sc(S[i]) for i in range(n)}


def fgrad(f, S, n):
    out = {}
    for e, v in f.items():
        for a in range(n):
            if e[a] > 0:
                e2 = tuple(x - 1 if j == a else x for j, x in enumerate(e))
                term = scal(e[a] * S[a], mul(gen(a), v, S))      # reciprocal frame vector e^a = S[a] e_a
                out[e2] = add(out.get(e2, {}), term)
    return {e: v for e, v in out.items() if v}


def feval(f, x):
    out = {}
    for e, v in f.items():
        c = F(1)
        for xi, ei in zip(x, e):
            c *= F(xi) ** ei
        out = add(out, scal(c, v))
    return out


def fpow_linear(p, d, S, n):
    """The scalar field (p . x)^d."""
    lin = {unit(i, n): GA.sc(S[i] * F(p[i])) for i in range(n) if p[i] != 0}
    out = fconst(GA.sc(1), n)
    for _ in range(d):
        out = fmul(out, lin, S)
    return out


def qval(x, S):
    return sum(S[i] * F(x[i]) ** 2 for i in range(len(x)))


def inverted_numerator_gradient(Nf, p, S, n):
    """Q grad N - 2 p x N: the numerator of grad(N / Q^p) over Q^(p+1)."""
    return fadd(fmul(fq(S, n), fgrad(Nf, S, n), S), fscal(-2 * p, fmul(fx(n), Nf, S)))


def sample_field(d, even_only=False):
    """A fixed homogeneous polynomial field of degree d in Cl(1,3) with values on many blades."""
    blades = [b for b in GA.all_blades(N4) if not even_only or len(b) % 2 == 0]
    monos = [e for e in _monomials(d, N4)]
    out = {}
    for i, e in enumerate(monos):
        v = {}
        for j, b in enumerate(blades):
            c = (3 * i + 5 * j + 2 * d + 1) % 7 - 3
            if c != 0 and (i + j) % 3 != 1:
                v[b] = F(c)
        if v:
            out[e] = v
    return out


def _monomials(d, n):
    if n == 1:
        return [(d,)]
    return [(a,) + rest for a in range(d, -1, -1) for rest in _monomials(d - a, n - 1)]


def nullspace(rows, ncols):
    M = [list(r) for r in rows]
    piv = []
    r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for fc in free:
        v = [F(0)] * ncols
        v[fc] = F(1)
        for i, c in enumerate(piv):
            v[c] = -M[i][fc]
        basis.append(v)
    return basis


def pairing_times(f, C):
    """(f | C) f for bivectors f, C: (<fC>_0 + <fC>_4) f, a number of span{1, I4} times f."""
    fc = mul(f, C, S4)
    num = add(grade(fc, 0), grade(fc, 4))
    return mul(num, f, S4)


# ---------------------------------------------------------------------------------------------------------
# (i) the one-sided map
# ---------------------------------------------------------------------------------------------------------
def check_reciprocal_on_points_intertwines_the_vector_derivative():
    premise("transport.totality")
    x = fx(N4)
    table = []
    for d in FIELD_DEGREES:
        psi = sample_field(d)
        good = []
        for w in WEIGHTS:
            # K_w psi = x psi / Q^(w + d);  grad = [grad(x psi) - 2 (w + d) psi] / Q^(w + d);
            # -Q^{-1} K_w(grad psi) = -x grad(psi) / Q^(w + d)
            lhs = fadd(fgrad(fmul(x, psi, S4), S4, N4), fscal(-2 * (w + d), psi))
            rhs = fscal(-1, fmul(x, fgrad(psi, S4, N4), S4))
            if not fadd(lhs, fscal(-1, rhs)):
                good.append(w)
        table.append((d, len(psi), good))
    ok_identity = table == [(0, 1, [F(2)]), (1, 4, [F(2)]), (2, 10, [F(2)]), (3, 20, [F(2)])]
    # evaluation at the reciprocal point, mixed degrees, and the involution
    parts = [sample_field(d) for d in MIXED_DEGREES]
    psi = fadd(*parts)
    ok_points = True
    probes = []
    for x0 in POINTS:
        q = qval(x0, S4)
        y0 = tuple(F(c) / q for c in x0)
        xv = vec(x0)
        grad_k = {}
        for d, pd in zip(MIXED_DEGREES, parts):
            num = fadd(fgrad(fmul(x, pd, S4), S4, N4), fscal(-2 * (2 + d), pd))
            grad_k = add(grad_k, scal(1 / q ** (2 + d), feval(num, x0)))
        rhs = scal(-1 / q ** 3, mul(xv, feval(fgrad(psi, S4, N4), y0), S4))
        k_at_y = scal(1 / qval(y0, S4) ** 2, mul(vec(y0), feval(psi, x0), S4))       # (K psi)(y0), y0^{-1} = x0
        kk = scal(1 / q ** 2, mul(xv, k_at_y, S4))
        ok_points = ok_points and GA.eq(grad_k, rhs) and GA.eq(kk, feval(psi, x0)) and qval(y0, S4) * q == 1
        probes.append(rhs.get((), F(0)))
    qs = [qval(x0, S4) for x0 in POINTS]
    ok = ok_identity and ok_points and qs == [2, -13, 3] and probes == PROBES_I
    GA.check("grad(K psi) = -K(grad psi)/Q for (K psi)(x) = x psi(x^{-1})/Q(x)^2 on fields of degree 0 to 3, the "
             "weight 2 alone among 1, 3/2, 2, 5/2, 3; at three rational points with the field evaluated at x^{-1} "
             "(scalar parts pinned); K K = identity", ok)
    return ok


# ---------------------------------------------------------------------------------------------------------
# (ii) the mass
# ---------------------------------------------------------------------------------------------------------
def check_mass_is_carried_to_minus_m_over_q():
    premise("synthesis.two-units-on-the-range-of-a-null-projector-and-the-null-vacuum-they-share")
    x = fx(N4)
    qproj = scal(HALF, add(GA.sc(1), SIGMA3))
    w = mul(add(GA.sc(1), G0), qproj, S4)
    ok = GA.eq(mul(G0, w, S4), w) and GA.eq(mul(ISIGMA3, w, S4), mul(w, I4, S4))
    parts = [sample_field(d, even_only=True) for d in (0, 1, 2)]
    psi = fadd(*parts)
    resid = fadd(fmul(fgrad(psi, S4, N4), fconst(ISIGMA3, N4), S4), fscal(-MASS, fmul(psi, fconst(G0, N4), S4)))
    effective = []
    for x0 in POINTS:
        q = qval(x0, S4)
        y0 = tuple(F(c) / q for c in x0)
        xv = vec(x0)
        grad_k, k_psi = {}, {}
        for d, pd in zip((0, 1, 2), parts):
            num = fadd(fgrad(fmul(x, pd, S4), S4, N4), fscal(-2 * (2 + d), pd))
            grad_k = add(grad_k, scal(1 / q ** (2 + d), feval(num, x0)))
            k_psi = add(k_psi, scal(1 / q ** (2 + d), mul(xv, feval(pd, x0), S4)))
        rhs = scal(-1 / q ** 3, mul(xv, feval(resid, y0), S4))                 # -Q^{-1} K(residual)
        m_eff = -MASS / q
        lhs = sub(mul(grad_k, ISIGMA3, S4), scal(m_eff, mul(k_psi, G0, S4)))
        lhs_same_mass = sub(mul(grad_k, ISIGMA3, S4), scal(MASS, mul(k_psi, G0, S4)))
        # the same on the left ideal: (grad Psi) I4 - m Psi with Psi = psi w
        lhs_ideal = sub(prod(S4, grad_k, w, I4), scal(m_eff, mul(k_psi, w, S4)))
        # the even field: K+ psi = (K psi) gamma_0 has even values and obeys the even form with the mass -m/Q
        k_plus = mul(k_psi, G0, S4)
        lhs_even = sub(prod(S4, grad_k, G0, ISIGMA3), scal(m_eff, mul(k_plus, G0, S4)))
        even = all(len(b) % 2 == 0 for b in k_plus) and bool(k_plus)
        ok = ok and GA.eq(lhs, rhs) and not GA.eq(lhs_same_mass, rhs) and GA.eq(lhs_ideal, mul(rhs, w, S4)) \
            and even and GA.eq(lhs_even, mul(rhs, G0, S4))
        effective.append(m_eff)
    ok = ok and effective == [F(-3, 2), F(3, 13), F(-1)]
    GA.check("for an even field psi, K psi satisfies the stored even form with the mass -m/Q(x) whenever psi does "
             "with mass m (residuals compared at three points, m = 3: masses -3/2, 3/13, -1), not with the mass m; "
             "the same on the left ideal Cl(1,3) q", ok)
    return ok


# ---------------------------------------------------------------------------------------------------------
# (iii) bivectors in four dimensions: every solution
# ---------------------------------------------------------------------------------------------------------
def check_reciprocal_preserves_every_polynomial_maxwell_solution_tested():
    premise("field-theory.fock-space-maxwell-modes")
    premise("field-theory.imported-standard-field-theory")
    x = fx(N4)
    ok = True
    table = []
    for d in FIELD_DEGREES:
        Fd = {}
        for p, e in zip(NULLS, POLS):
            f = mul(vec(p), vec(e), S4)
            ok = ok and not mul(vec(p), f, S4) and grade(f, 2) == f
            Fd = fadd(Fd, fmul(fpow_linear(p, d, S4, N4), fconst(f, N4), S4))
        ok = ok and not fgrad(Fd, S4, N4)
        num = fmul(fmul(x, Fd, S4), x, S4)
        passing = [j for j in MAXWELL_EXPS if not inverted_numerator_gradient(num, j + d, S4, N4)]
        table.append((d, passing))
    ok = ok and table == [(0, [3]), (1, [3]), (2, [3]), (3, [3])]
    # the whole space of solutions of degree one
    unknowns = [(a, b) for a in range(N4) for b in BLADES2]
    blades = GA.all_blades(N4)
    cols = []
    for a, b in unknowns:
        g = fgrad({unit(a, N4): {b: ONE}}, S4, N4)
        v = g.get(tuple([0] * N4), {})
        cols.append([v.get(bl, F(0)) for bl in blades])
    rows = [list(r) for r in zip(*cols)]
    sols = nullspace(rows, len(unknowns))
    passing_dims = []
    for j in MAXWELL_EXPS:
        count = 0
        for sol in sols:
            Fs = {}
            for c, (a, b) in zip(sol, unknowns):
                if c != 0:
                    Fs = fadd(Fs, {unit(a, N4): {b: c}})
            num = fmul(fmul(x, Fs, S4), x, S4)
            if not fgrad(Fs, S4, N4) and not inverted_numerator_gradient(num, j + 1, S4, N4):
                count += 1
        passing_dims.append((j, count))
    ok = ok and len(unknowns) == 24 and len(sols) == 16 and passing_dims == [(2, 0), (3, 16), (4, 0)]
    GA.check("x F(x^{-1}) x / Q^3 has zero gradient for the solutions (p.x)^d f, d = 0 to 3, on two null momenta "
             "(exponent 3 + d alone among 2 + d, 3 + d, 4 + d) and for all 16 basis solutions of degree one, none of "
             "which passes with the exponents 2 + 1 or 4 + 1", ok)
    return ok


# ---------------------------------------------------------------------------------------------------------
# (iv) the free first-order curvature
# ---------------------------------------------------------------------------------------------------------
def check_reciprocal_preserves_the_free_first_order_curvature_equation():
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    x = fx(N4)
    lines = []
    for p, e, (a, b) in zip(NULLS, POLS, COEFFS):
        f = mul(vec(p), vec(e), S4)
        lines.append((p, f, add(GA.sc(a), scal(b, I4))))
    # the lemma: sum_a e^a W(<e_a u B>_2) = 0 for W = c (f|.) f, every vector u and bivector B; the two parts of
    # the sum (from the vector and from the trivector part of u B) are not zero separately in general
    lemma = True
    nonzero_terms = 0
    for u0 in POINTS:
        for bl in BLADES2:
            tot = {}
            for p, f, c in lines:
                for a in range(N4):
                    arg = grade(prod(S4, gen(a), vec(u0), {bl: ONE}), 2)
                    term = scal(S4[a], prod(S4, gen(a), c, pairing_times(f, arg)))
                    nonzero_terms += 1 if term else 0
                    tot = add(tot, term)
            lemma = lemma and not tot
    table = []
    probes = []
    for d in CURV_DEGREES:
        row = []
        for j in CURV_EXPS:
            good = True
            for bl in BLADES2:
                xbx = fmul(fmul(x, fconst({bl: ONE}, N4), S4), x, S4)
                val = {}
                for p, f, c in lines:
                    wb = {e: mul(c, pairing_times(f, v), S4) for e, v in xbx.items()}
                    wb = {e: v for e, v in wb.items() if v}
                    val = fadd(val, fmul(fpow_linear(p, d, S4, N4), wb, S4))
                num = fmul(fmul(x, val, S4), x, S4)
                g = inverted_numerator_gradient(num, j + d, S4, N4)
                if bl == PROBE_BLADE:
                    probes.append((d, j, feval(g, POINTS[2]).get((0,), F(0))))
                if g or not num:
                    good = False
            if good:
                row.append(j)
        table.append((d, row))
    # the fields themselves solve the equation: grad[(p.x)^d c (f|B) f] = 0
    solves = []
    for d in CURV_DEGREES:
        good = True
        for bl in BLADES2:
            W = {}
            for p, f, c in lines:
                W = fadd(W, fmul(fpow_linear(p, d, S4, N4), fconst(mul(c, pairing_times(f, {bl: ONE}), S4), N4), S4))
            good = good and not fgrad(W, S4, N4)
        solves.append((d, good))
    ok = lemma and nonzero_terms == LEMMA_TERMS and solves == [(0, True), (1, True), (2, True)] \
        and table == [(0, [5]), (1, [5]), (2, [5])] and probes == PROBES_IV
    GA.check("x W(x^{-1})(x B x) x / Q^5 solves the free first-order curvature equation for W = sum (p.x)^d c (f|.) f, "
             "d = 0, 1, 2, on two null momenta and all six blades B (exponent 5 + d alone among 4 + d, 5 + d, 6 + d, "
             "the failing gradients pinned at one point); sum_a e^a W(<e_a u B>_2) = 0", ok)
    return ok


# ---------------------------------------------------------------------------------------------------------
# (v) the grade-preserving inversion and the type of the symbol
# ---------------------------------------------------------------------------------------------------------
def check_grade_preserving_inversion_holds_only_in_the_middle_grade_with_one_type_of_symbol():
    premise("transport.no-fourth-rule")
    found = []
    one_sided = []
    formula = True
    type_n = True
    for n in SCAN_DIMS:
        S = GA.sig(1, n - 1)
        x = fx(n)
        for r in range(1, n):
            blades = [b for b in GA.all_blades(n) if len(b) == r]
            for p in SCAN_P:
                if all(not inverted_numerator_gradient(fmul(fmul(x, fconst({b: ONE}, n), S), x, S), p, S, n)
                       for b in blades):
                    found.append((n, r, p))
            # the closed form at one exponent and two points
            b0 = blades[0]
            A = {b0: ONE}
            num = inverted_numerator_gradient(fmul(fmul(x, fconst(A, n), S), x, S), F(1), S, n)
            for x0 in SCAN_POINTS:
                xv = vec(x0[:n])
                xa = mul(xv, A, S)
                dot, wed = grade(xa, r - 1), grade(xa, r + 1)
                rhs = scal((-1) ** (r - 1) * qval(x0[:n], S),
                           sub(scal(2 * n - 2 * r + 2 - 2, dot), scal(2 * r + 2 - 2, wed)))
                formula = formula and GA.eq(feval(num, x0[:n]), rhs)
        # the one-sided field x A / Q^p on every basis blade of every grade 0 <= r <= n: exponents that pass
        every = [{b: ONE} for b in GA.all_blades(n)]
        passing = [p for p in SCAN_P
                   if all(not inverted_numerator_gradient(fmul(x, fconst(A, n), S), p, S, n) for A in every)]
        mixes_grades = all(len({len(b) for b in mul(vec(SCAN_POINTS[0][:n]), {bl: ONE}, S)}) == 2
                           for bl in GA.all_blades(n) if 0 < len(bl) < n)
        one_sided.append((n, passing, mixes_grades))
        # the null symbol k = e_0 + e_1 with its partner and idempotent
        k = add(gen(0), gen(1))
        wv = scal(F(1, 4), sub(gen(0), gen(1)))
        idem = mul(wv, k, S)
        type_n = type_n and not mul(k, k, S) and not mul(wv, wv, S) \
            and GA.eq(add(mul(k, wv, S), mul(wv, k, S)), GA.sc(1)) and GA.eq(mul(idem, idem, S), idem) \
            and not mul(k, sub(GA.sc(1), idem), S)
    ok = found == [(4, 2, F(3)), (6, 3, F(4))] and formula and type_n \
        and one_sided == [(3, [F(3, 2)], True), (4, [F(2)], True), (5, [F(5, 2)], True), (6, [F(3)], True)]
    GA.check("x A x / Q^p of a constant r-vector, 0 < r < n, in Cl(1,n-1), n = 3 to 6, p = 0, 1/2, ..., 8: zero "
             "gradient exactly for (n, r, p) = (4, 2, 3), (6, 3, 4); the closed form; the one-sided x A / Q^p has "
             "zero gradient on every blade of every grade exactly for p = n/2 and mixes two grades; the null symbol "
             "has a partner and its idempotent in each algebra", ok)
    return ok


if __name__ == "__main__":
    check_reciprocal_on_points_intertwines_the_vector_derivative()
    check_mass_is_carried_to_minus_m_over_q()
    check_reciprocal_preserves_every_polynomial_maxwell_solution_tested()
    check_reciprocal_preserves_the_free_first_order_curvature_equation()
    check_grade_preserving_inversion_holds_only_in_the_middle_grade_with_one_type_of_symbol()
