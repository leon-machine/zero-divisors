"""Conformal generators on the free first-order curvature equation, and the conformal energy of a tube point.

Cl(1,3), signature (+,-,-,-), I4 = e0 e1 e2 e3. A map W of the bivectors that commutes with I4 is held by its
three values F_j = W(s_j) on s_j = e_j e0 (j = 1, 2, 3); a field is a polynomial in x^0..x^3 whose coefficients
are multivectors: {exponents: multivector}. Numbers of span{1, I4} multiply the values on the left.

Weight w and exponent 2w - 1: helicity two (w = 3; W in the space of free curvatures) and helicity one (w = 2; a
bivector field F, held as a list with one entry).

    P_a = -a.d,  D = x.d + w,  M_B = -rho(B) + ((B.x).d),  K_a = -Q(x) a.d + 2 (a.x)(x.d + w) - 2 rho(x ^ a),
    rho(B)W (C) = B x W(C) - W(B x C)  (commutator products),   rho(B)F = B x F,
    N W (C) = x W(x C x) x,  N F = x F x,   K_2 p = N p / Q^(2w-1+n) on a homogeneous p of degree n.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement

import GA
from GA import add, mul, scal, sub
from tp_premise import premise

S = GA.sig(1, 3)
ETA = (1, -1, -1, -1)
E = [GA.gen(i) for i in range(4)]
REC = [scal(ETA[i], E[i]) for i in range(4)]
I4 = {(0, 1, 2, 3): F(1)}
ONE = GA.sc(1)
SIG = [mul(E[j], E[0], S) for j in (1, 2, 3)]
HALF = F(1, 2)
QUARTER = F(1, 4)
Z4 = (0, 0, 0, 0)
UNIT = [tuple(1 if i == j else 0 for i in range(4)) for j in range(4)]

WEIGHT = {2: 3, 1: 2}                 # helicity -> conformal weight of the curvature
LEVEL_DIMS = {2: (10, 24, 42, 64), 1: (6, 16, 30, 48)}   # real dimensions 2 (n+1)(n+2s+1), n = 0..3
GRAM_SIGNATURE = {2: (24, 0, 16), 1: (16, 0, 8)}         # level one: positive on the quotient, null elsewhere
TUBE = (1, -1)                        # the two tube points +I4 e0 and -I4 e0


# ---------------------------------------------------------------------------------------------------------
# multivector-valued polynomials
# ---------------------------------------------------------------------------------------------------------
def clean(p):
    out = {}
    for e, c in p.items():
        c = {b: v for b, v in c.items() if v != 0}
        if c:
            out[e] = c
    return out


def padd(*ps):
    out = {}
    for p in ps:
        for e, c in p.items():
            out[e] = add(out[e], c) if e in out else c
    return clean(out)


def pscal(a, p):
    return clean({e: scal(a, c) for e, c in p.items()})


def psub(p, q):
    return padd(p, pscal(-1, q))


def pmul(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            c = mul(c1, c2, S)
            out[e] = add(out[e], c) if e in out else c
    return clean(out)


def pder(p, mu):
    out = {}
    for e, c in p.items():
        if e[mu]:
            e2 = tuple(x - (1 if i == mu else 0) for i, x in enumerate(e))
            out[e2] = scal(e[mu], c)
    return clean(out)


def const(c):
    return {Z4: c}


def coord(mu):
    return {UNIT[mu]: ONE}


XV = padd(*[{UNIT[mu]: E[mu]} for mu in range(4)])                    # the position vector x
QP = padd(*[{tuple(2 * u for u in UNIT[mu]): GA.sc(ETA[mu])} for mu in range(4)])   # Q(x)


def adot_x(a):
    return padd(*[{UNIT[mu]: GA.sc(F(a[mu]) * ETA[mu])} for mu in range(4) if a[mu]])


def vec(a):
    return add(*[scal(F(a[mu]), E[mu]) for mu in range(4)])


def ddir(p, a):
    return padd(*[pscal(F(a[mu]), pder(p, mu)) for mu in range(4) if a[mu]])


def euler(p):
    return padd(*[pmul(coord(mu), pder(p, mu)) for mu in range(4)])


def ppow(p, n):
    out = const(ONE)
    for _ in range(n):
        out = pmul(out, p)
    return out


def pcomm(p, q):
    return pscal(HALF, psub(pmul(p, q), pmul(q, p)))


def grade_part(c, g):
    return {b: v for b, v in c.items() if len(b) == g}


def pair_coeff(i, p):
    """(s_i | value) = <s_i v>_0 + <s_i v>_4, coefficient by coefficient: a polynomial with values in span{1, I4}."""
    out = {}
    for e, c in p.items():
        z = mul(SIG[i], c, S)
        out[e] = add(grade_part(z, 0), grade_part(z, 4))
    return clean(out)


# ---------------------------------------------------------------------------------------------------------
# fields: lists of bivector-valued polynomials (three entries for helicity two, one for helicity one)
# ---------------------------------------------------------------------------------------------------------
def fmap(f, W):
    return [f(c) for c in W]


def fadd(*Ws):
    return [padd(*cs) for cs in zip(*Ws)]


def fsub(W, V):
    return [psub(a, b) for a, b in zip(W, V)]


def fscal(a, W):
    return [pscal(a, c) for c in W]


def fpmul(p, W):
    """Multiplication by a polynomial with values in span{1, I4}."""
    return [pmul(p, c) for c in W]


def fzero(W):
    return all(not c for c in W)


def apply_map(W, b):
    """W(b) for a bivector-valued polynomial b, W commuting with I4."""
    return padd(*[pmul(pair_coeff(i, b), W[i]) for i in range(3)])


def rho(B, W):
    """rho(B) for a bivector-valued polynomial B."""
    if len(W) == 1:
        return [pcomm(B, W[0])]
    return [psub(pcomm(B, W[j]), apply_map(W, pcomm(B, const(SIG[j])))) for j in range(3)]


def Nmap(W):
    if len(W) == 1:
        return [pmul(pmul(XV, W[0]), XV)]
    return [pmul(pmul(XV, apply_map(W, pmul(pmul(XV, const(SIG[j])), XV))), XV) for j in range(3)]


def weight(W):
    return 2 if len(W) == 1 else 3


def P(a, W):
    return fscal(-1, fmap(lambda c: ddir(c, a), W))


def Dil(W):
    return fadd(fmap(euler, W), fscal(weight(W), W))


def K(a, W):
    xa = pscal(HALF, psub(pmul(XV, const(vec(a))), pmul(const(vec(a)), XV)))     # x ^ a
    t1 = fpmul(pscal(-1, QP), fmap(lambda c: ddir(c, a), W))
    t2 = fpmul(pscal(2, adot_x(a)), Dil(W))
    return fadd(t1, t2, fscal(-2, rho(xa, W)))


def Mrot(B, W):
    """Generator of the rotor action for a constant bivector B."""
    Bx = pscal(HALF, psub(pmul(const(B), XV), pmul(XV, const(B))))              # B . x, a vector field
    orb = []
    for c in W:
        terms = []
        for mu in range(4):
            comp = clean({e: {(): GA.dot(v, REC[mu], S)} for e, v in Bx.items()})   # (B.x)^mu
            terms.append(pmul(comp, pder(c, mu)))
        orb.append(padd(*terms))
    return fadd(fscal(-1, rho(const(B), W)), orb)


def grad(W):
    return [padd(*[pmul(const(REC[mu]), pder(c, mu)) for mu in range(4)]) for c in W]


def monomials(n):
    out = []
    for combo in combinations_with_replacement(range(4), n):
        e = [0, 0, 0, 0]
        for i in combo:
            e[i] += 1
        out.append(tuple(e))
    return out


def value_basis(s):
    """Real basis of the values: bivectors (s = 1), or the free curvatures as triples (s = 2)."""
    if s == 1:
        return [[const(b)] for b in SIG] + [[const(mul(I4, b, S))] for b in SIG]
    mats = []
    for (i, j) in ((0, 1), (0, 2), (1, 2)):
        m = [[0] * 3 for _ in range(3)]
        m[i][j] = m[j][i] = 1
        mats.append(m)
    mats.append([[1, 0, 0], [0, -1, 0], [0, 0, 0]])
    mats.append([[0, 0, 0], [0, 1, 0], [0, 0, -1]])
    out = []
    for unit in (ONE, I4):
        for m in mats:
            out.append([const(add(*[scal(m[i][j], mul(unit, SIG[i], S)) for i in range(3)] + [{}]))
                        for j in range(3)])
    return out


def general_values(s):
    """Values not restricted to the free curvatures: every map commuting with I4 (s = 2)."""
    if s == 1:
        return value_basis(1)
    out = []
    for unit in (ONE, I4):
        for i in range(3):
            for j in range(3):
                out.append([const(mul(unit, SIG[i], S)) if jj == j else {} for jj in range(3)])
    return out


def flat(W, exps):
    """Coordinates of a field on the monomials exps and the six blades, entry by entry."""
    row = []
    for c in W:
        for e in exps:
            v = c.get(e, {})
            for b in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)):
                row.append(v.get(b, F(0)))
    return row


def kernel(rows, ncols):
    """Basis of the null space of a rational matrix given by rows."""
    m = [list(r) for r in rows]
    piv_cols = []
    r = 0
    for col in range(ncols):
        piv = next((i for i in range(r, len(m)) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][col]
        m[r] = [a / pv for a in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col] != 0:
                f = m[i][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        piv_cols.append(col)
        r += 1
        if r == len(m):
            break
    free = [c for c in range(ncols) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [F(0)] * ncols
        v[fc] = F(1)
        for i, pc in enumerate(piv_cols):
            v[pc] = -m[i][fc]
        basis.append(v)
    return basis


_SOL = {}


def solutions(s, n):
    """A real basis of the homogeneous polynomial solutions of degree n of grad W(B) = 0 (helicity s)."""
    if (s, n) in _SOL:
        return _SOL[(s, n)]
    vals = value_basis(s)
    exps = monomials(n)
    unknowns = [fpmul({e: ONE}, v) for e in exps for v in vals]
    eq_exps = monomials(n - 1) if n else []
    odd = [(0,), (1,), (2,), (3,), (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
    if n == 0:
        basis = unknowns
    else:
        cols = []
        for u in unknowns:
            g = grad(u)
            col = []
            for c in g:
                for e in eq_exps:
                    v = c.get(e, {})
                    col.extend(v.get(b, F(0)) for b in odd)
            cols.append(col)
        rows = [[cols[j][i] for j in range(len(cols))] for i in range(len(cols[0]))]
        basis = []
        for v in kernel(rows, len(unknowns)):
            basis.append(fadd(*[fscal(c, u) for c, u in zip(v, unknowns) if c != 0]))
    _SOL[(s, n)] = basis
    return basis


def in_free_curvatures(W):
    """Symmetric and trace-free over span{1, I4}: the triple is a field with values in the free curvatures."""
    if len(W) == 1:
        return True
    ok = True
    for i in range(3):
        for j in range(i + 1, 3):
            ok = ok and not psub(pair_coeff(i, W[j]), pair_coeff(j, W[i]))
    return ok and not padd(*[pair_coeff(i, W[i]) for i in range(3)])


# ---------------------------------------------------------------------------------------------------------
# rational fields num / q^p with q = Q(x - t e0), t in span{1, I4}
# ---------------------------------------------------------------------------------------------------------
def shift_time(p, t):
    """p(x - t e0) for t a number of span{1, I4}."""
    out = {}
    x0mt = padd(coord(0), const(scal(-1, t)))
    powers = [const(ONE)]
    for e, c in p.items():
        while len(powers) <= e[0]:
            powers.append(pmul(powers[-1], x0mt))
        rest = {(0,) + e[1:]: c}
        out = padd(out, pmul(powers[e[0]], rest))
    return out


def cayley(p_field, n, sgn):
    """C p = T(t e0) K_2 T(-t e0 / 2) p for t = sgn I4: numerator, q and the exponent 2w - 1 + n."""
    w = weight(p_field)
    t = scal(sgn, I4)
    ps = fmap(lambda c: shift_time(c, scal(-HALF, t)), p_field)
    num = [dict() for _ in ps]
    for d in range(n + 1):
        part = [clean({e: c for e, c in comp.items() if sum(e) == d}) for comp in ps]
        if fzero(part):
            continue
        num = fadd(num, fpmul(ppow(QP, n - d), Nmap(part)))
    num = fmap(lambda c: shift_time(c, t), num)
    return num, shift_time(QP, t), 2 * w - 1 + n


def rat_der(num, q, p, mu):
    """q^(p+1) times the derivative of num / q^p."""
    dq = pder(q, mu)
    return fsub(fpmul(q, fmap(lambda c: pder(c, mu), num)), fpmul(pscal(p, dq), num))


def rat_energy_defect(num, q, p, lam):
    """q^(p+1) times (H - lam) (num / q^p), H = (P_e0 - K_e0)/2, lam in span{1, I4}; zero for an eigenvector."""
    w = weight(num)
    d = [rat_der(num, q, p, mu) for mu in range(4)]
    qnum = fpmul(q, num)
    eul = fadd(*[fpmul(coord(mu), d[mu]) for mu in range(4)])
    e0 = (1, 0, 0, 0)
    xa = pscal(HALF, psub(pmul(XV, const(vec(e0))), pmul(const(vec(e0)), XV)))
    kpart = fadd(fpmul(pscal(-1, QP), d[0]), fpmul(pscal(2, coord(0)), fadd(eul, fscal(w, qnum))),
                 fscal(-2, rho(xa, qnum)))
    h = fscal(HALF, fsub(fscal(-1, d[0]), kpart))
    return fsub(h, fpmul(const(lam), qnum))


def rat_grad(num, q, p):
    return [padd(*[pmul(const(REC[mu]), rat_der(num, q, p, mu)[k]) for mu in range(4)]) for k in range(len(num))]


# ---------------------------------------------------------------------------------------------------------
# the Hermitian form on the values and on level one
# ---------------------------------------------------------------------------------------------------------
def dagger(b):
    """A^dagger = e0 rev(A) e0 on a bivector: fixes e_j e0, reverses I4 e_j e0."""
    return mul(mul(E[0], GA.reverse(b), S), E[0], S)


def h0(V, W):
    """Hermitian form on constant values, antilinear in V for the unit I4: a number of span{1, I4}."""
    tot = {}
    for a, b in zip(V, W):
        va, vb = a.get(Z4, {}), b.get(Z4, {})
        if len(V) == 1:
            z = mul(dagger(va), vb, S)
            tot = add(tot, grade_part(z, 0), grade_part(z, 4))
        else:
            for i in range(3):
                ca = pair_coeff(i, {Z4: va}).get(Z4, {})
                cb = pair_coeff(i, {Z4: vb}).get(Z4, {})
                cbar = add(grade_part(ca, 0), scal(-1, grade_part(ca, 4)))
                tot = add(tot, mul(cbar, cb, S))
    return tot


def bar(a):
    """e0 a e0: the time component kept, the space components reversed."""
    return (a[0], -a[1], -a[2], -a[3])


def scalar_part(z):
    return z.get((), F(0))


# ---------------------------------------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------------------------------------
def _test_fields(s):
    """Fields of degree at most one with values in every map commuting with I4 (not only solutions)."""
    vals = general_values(s)
    out = [vals[0], vals[-1]]
    picks = [(1, 0), (2, 1), (3, 2), (4 % len(vals), 3), (5 % len(vals), 1)]
    for (iv, mu) in picks:
        out.append(fpmul(coord(mu), vals[iv]))
    out.append(fadd(fpmul(padd(coord(0), pscal(2, coord(3))), vals[1]), fpmul(coord(2), vals[2])))
    return out


def check_special_conformal_generator_is_the_reciprocal_conjugate_of_a_translation():
    """K_2 K_a = P_a K_2 on homogeneous fields: N(K_a p) = -Q a.d(N p) + 2 (2w - 1 + n)(a.x) N p."""
    premise("synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol")
    ok = True
    for s in (2, 1):
        w = WEIGHT[s]
        fields = _test_fields(s)
        for W in fields[:5]:
            n = max(sum(e) for c in W for e in c) if not fzero(W) else 0
            NW = Nmap(W)
            ok = ok and fzero(fsub(Nmap(NW), fpmul(ppow(QP, 4 if s == 2 else 2), W)))     # K_2 is an involution
            for a in ((1, 0, 0, 0), (0, 1, 0, 0), (2, 0, -1, 3)):
                lhs = Nmap(K(a, W))
                rhs = fadd(fpmul(pscal(-1, QP), fmap(lambda c: ddir(c, a), NW)),
                           fpmul(pscal(2 * (2 * w - 1 + n), adot_x(a)), NW))
                ok = ok and fzero(fsub(lhs, rhs))
    GA.check("K_a = K_2 P_a K_2 in closed form, weights 3 and 2, on fields of degree 0 and 1", ok)
    return ok


def check_fifteen_generators_close_into_the_conformal_algebra():
    """[D,P_a] = -P_a, [D,K_a] = K_a, [K_a,P_b] = 2 (a.b) D - 2 M_{a^b}, [K_a,K_b] = 0, [P_b, M_B] = P_{B.b}."""
    ok = True
    frame = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    for s in (2, 1):
        for W in _test_fields(s)[2:6]:
            for a in frame:
                ok = ok and fzero(fadd(fsub(Dil(P(a, W)), P(a, Dil(W))), P(a, W)))
                ok = ok and fzero(fsub(fsub(Dil(K(a, W)), K(a, Dil(W))), K(a, W)))
            for a, b in ((frame[0], frame[0]), (frame[0], frame[1]), (frame[1], frame[1]), (frame[2], frame[3]),
                         (frame[3], frame[0])):
                ab = F(sum(ETA[m] * a[m] * b[m] for m in range(4)))
                B = scal(HALF, sub(mul(vec(a), vec(b), S), mul(vec(b), vec(a), S)))
                lhs = fsub(K(a, P(b, W)), P(b, K(a, W)))
                rhs = fsub(fscal(2 * ab, Dil(W)), fscal(2, Mrot(B, W))) if B else fscal(2 * ab, Dil(W))
                ok = ok and fzero(fsub(lhs, rhs))
                ok = ok and fzero(fsub(K(a, K(b, W)), K(b, K(a, W))))
    GA.check("commutation relations of P, D, K and the rotor generators on fields of degree 1", ok)
    return ok


def check_polynomial_solutions_are_a_graded_module_generated_by_the_constants():
    """Dimensions 2 (n+1)(n+2s+1); K_a maps solutions to solutions with values in the free curvatures and
    K(Pol_n) spans Pol_(n+1); D = n + w."""
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    ok = True
    frame = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    for s, top in ((2, 2), (1, 2)):
        dims = [len(solutions(s, n)) for n in range(top + 1)]
        ok = ok and tuple(dims) == LEVEL_DIMS[s][:top + 1]
        for n in range(top):
            exps = monomials(n + 1)
            rows = []
            for p in solutions(s, n):
                ok = ok and fzero(fsub(Dil(p), fscal(n + WEIGHT[s], p)))
                for a in frame:
                    kp = K(a, p)
                    ok = ok and fzero(grad(kp)) and in_free_curvatures(kp)
                    rows.append(flat(kp, exps))
            ok = ok and GA.rank_of_vectors(rows) == LEVEL_DIMS[s][n + 1]
    GA.check("polynomial solutions: dimensions, K_a preserves them, K(Pol_n) spans Pol_(n+1), n <= 1", ok)
    return ok


def check_tube_point_energy_is_diagonal_on_the_images_of_the_polynomial_solutions():
    """H C p = t (n + w) C p for t = +I4 and -I4, C p regular rational solutions; levels 0 (all) and 1 (sampled)."""
    premise("synthesis.reciprocal-on-points-acts-on-free-first-order-fields-exactly-at-zero-mass-whatever-the-type-of-the-symbol")
    premise("synthesis.free-first-order-gravitational-curvature-is-the-helicity-two-field-with-one-line-per-null-momentum")
    ok = True
    for s in (2, 1):
        w = WEIGHT[s]
        for n, take in ((0, None), (1, 3)):
            sols = solutions(s, n)
            sols = sols if take is None else sols[::max(1, len(sols) // take)][:take]
            for sgn in TUBE:
                for p in sols:
                    num, q, pw = cayley(p, n, sgn)
                    lam = scal(sgn * (n + w), I4)
                    ok = ok and not fzero(num)
                    ok = ok and fzero(rat_energy_defect(num, q, pw, lam))
                    ok = ok and all(not c for c in rat_grad(num, q, pw))
                    wrong = scal(-sgn * (n + w), I4)
                    ok = ok and not fzero(rat_energy_defect(num, q, pw, wrong))
    # the denominator Q(x -+ I4 e0) = Q(x) - 1 -+ 2 I4 x^0 has no zero at a real x
    q = shift_time(QP, I4)
    expect = padd(QP, const(GA.sc(-1)), {UNIT[0]: scal(-2, I4)})
    ok = ok and not psub(q, expect)
    GA.check("energy of the tube points +-I4 e0 on C(Pol_n): eigenvalue +-I4 (n + w), n = 0, 1, both helicities", ok)
    return ok


def check_invariant_form_is_positive_on_the_two_lowest_levels_and_degenerate_on_the_relations():
    """h(K_abar v, K_bbar w) = -(1/4) h0(v, P_a K_bbar w): Hermitian, kernel = relations, positive on the quotient."""
    ok = True
    frame = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    for s in (2, 1):
        vals = value_basis(s)
        # level zero: positive definite, rotations skew, boosts symmetric
        g0 = [[scalar_part(h0(v, u)) for u in vals] for v in vals]
        ok = ok and GA.congruence_signature(g0) == (len(vals), 0, 0)
        rot = mul(E[1], E[2], S)
        boost = SIG[0]
        for v in vals[:3]:
            for u in vals[2:6]:
                ok = ok and GA.is_zero(add(h0(rho(const(rot), v), u), h0(v, rho(const(rot), u))))
                ok = ok and GA.is_zero(sub(h0(rho(const(boost), v), u), h0(v, rho(const(boost), u))))
        # level one
        gens = [(a, v) for a in frame for v in vals]
        img = [K(bar(a), v) for (a, v) in gens]
        gram = [[scalar_part(scal(-QUARTER, h0(v, P(a, img[j])))) for j in range(len(gens))]
                for (a, v) in gens]
        ok = ok and all(gram[i][j] == gram[j][i] for i in range(len(gens)) for j in range(len(gens)))
        ok = ok and GA.congruence_signature(gram) == GRAM_SIGNATURE[s]
        exps = monomials(1)
        rows = [flat(x, exps) for x in img]
        ok = ok and GA.rank_of_vectors(rows) == GRAM_SIGNATURE[s][0]
        # every relation among the K_abar v is a null vector of the form
        cols = [[rows[j][i] for j in range(len(rows))] for i in range(len(rows[0]))]
        for rel in kernel(cols, len(rows)):
            ok = ok and all(sum(gram[i][j] * rel[j] for j in range(len(rel))) == 0 for i in range(len(rel)))
    GA.check("invariant Hermitian form: positive definite on levels 0 and 1, null exactly on the relations", ok)
    return ok


def _vf_P(a, q):
    return pscal(-1, ddir(q, a))


def _vf_D(q):
    return euler(q)


def _vf_K(a, q):
    return padd(pmul(pscal(-1, QP), ddir(q, a)), pmul(pscal(2, adot_x(a)), euler(q)))


def _vf_M(B, q):
    Bx = pscal(HALF, psub(pmul(const(B), XV), pmul(XV, const(B))))
    terms = []
    for mu in range(4):
        comp = clean({e: {(): GA.dot(v, REC[mu], S)} for e, v in Bx.items()})
        terms.append(pmul(comp, pder(q, mu)))
    return padd(*terms)


def rat_apply(op, vf, num, q, p):
    """q^(p+1) times X(num / q^p) for a first-order operator X = (vector field) + (multiplier): op is X on
    polynomial fields and vf its vector field on a polynomial with values in span{1, I4}."""
    return fsub(fpmul(q, op(num)), fpmul(pscal(p, vf(q)), num))


def check_lowering_and_raising_operators_of_the_tube_point_energy():
    """C P_a C^-1 = K_a + P_abar + t (2 M_{a^e0} - 2 a0 D) annihilates the lowest level, and
    C K_abar C^-1 = (1/4)(K_a + P_abar - t (2 M_{a^e0} - 2 a0 D)) carries it to the image of K_abar v."""
    ok = True
    frame = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)]
    for s in (2, 1):
        vals = value_basis(s)
        for sgn in TUBE:
            t = scal(sgn, I4)
            for v in (vals[0], vals[-1]):
                num, q, pw = cayley(v, 0, sgn)
                for a in frame:
                    ab = bar(a)
                    B = scal(HALF, sub(mul(vec(a), E[0], S), mul(E[0], vec(a), S)))      # a ^ e0
                    x_part = fadd(rat_apply(lambda W: K(a, W), lambda c: _vf_K(a, c), num, q, pw),
                                  rat_apply(lambda W: P(ab, W), lambda c: _vf_P(ab, c), num, q, pw))
                    y_part = fscal(-2 * a[0], rat_apply(Dil, _vf_D, num, q, pw))
                    if B:
                        y_part = fadd(y_part, fscal(2, rat_apply(lambda W: Mrot(B, W), lambda c: _vf_M(B, c),
                                                               num, q, pw)))
                    ty = fpmul(const(t), y_part)
                    ok = ok and fzero(fadd(x_part, ty))                                   # lowering kills level 0
                    up = fscal(QUARTER, fsub(x_part, ty))
                    num1, q1, pw1 = cayley(K(ab, v), 1, sgn)
                    ok = ok and pw1 == pw + 1 and not psub(q, q1)
                    ok = ok and fzero(fsub(up, num1)) and not fzero(num1)
    GA.check("C P_a C^-1 annihilates the lowest level and C K_abar C^-1 is a quarter of its conjugate", ok)
    return ok


def check_no_invariant_form_on_the_polynomial_solutions_for_the_real_algebra():
    """D = n + w > 0 on degree n: a form with D skew vanishes; and D + D on a pair of degrees is never zero."""
    ok = True
    for s in (2, 1):
        w = WEIGHT[s]
        for n in (0, 1, 2):
            for p in solutions(s, n)[:2]:
                ok = ok and fzero(fsub(Dil(p), fscal(n + w, p)))
        ok = ok and all((n + w) + (m + w) > 0 for n in range(6) for m in range(6))
    GA.check("dilation has the real eigenvalue n + w on degree n", ok)
    return ok


if __name__ == "__main__":
    import time
    for f in (check_special_conformal_generator_is_the_reciprocal_conjugate_of_a_translation,
              check_fifteen_generators_close_into_the_conformal_algebra,
              check_polynomial_solutions_are_a_graded_module_generated_by_the_constants,
              check_tube_point_energy_is_diagonal_on_the_images_of_the_polynomial_solutions,
              check_invariant_form_is_positive_on_the_two_lowest_levels_and_degenerate_on_the_relations,
              check_no_invariant_form_on_the_polynomial_solutions_for_the_real_algebra):
        t = time.time()
        f()
        print("   %.1fs" % (time.time() - t))
