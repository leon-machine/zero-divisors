"""The two reflections and the reciprocal on the tube-point spaces of the free first-order curvature: exact checks.

Cl(1,3), signature (+,-,-,-), I4 = e0 e1 e2 e3. A map W of the bivectors that commutes with I4 is held by its
three values F_j = W(s_j) on s_j = e_j e0; a field is a polynomial in x^0..x^3 with multivector coefficients;
numbers of span{1, I4} multiply the values on the left. Helicity two (weight 3, three entries) and helicity
one (weight 2, a bivector field, one entry). A rational field is num / q^p with q = Q(x - t e0), t = +-I4.

    Theta W (x) = W(-x),        Pi W (x)(C) = e0 W(e0 x e0)(e0 C e0) e0,
    C_t p = T(t e0) K_2 T(-t e0/2) p,   K_2 p = N p / Q^(2w-1+n) on a homogeneous p of degree n.

The helper functions for polynomial and rational fields, the fifteen generators, the map N, the solutions of
the free equation and the map C_t are those of the check of the pinned theorem on tube-point levels.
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


def wedge_vec(a, b):
    """a ^ b for vectors given by components."""
    return grade_part(scal(HALF, sub(mul(vec(a), vec(b), S), mul(vec(b), vec(a), S))), 2)


def contract_vec(B, b):
    """B . b as a tuple of components, for a bivector B and a vector b given by components."""
    Bb = grade_part(scal(HALF, sub(mul(B, vec(b), S), mul(vec(b), B, S))), 1)
    return tuple(GA.dot(Bb, REC[m], S) for m in range(4))


# ---------------------------------------------------------------------------------------------------------
# sample inputs (generic; the expected values are inside the check functions)
# ---------------------------------------------------------------------------------------------------------
HELICITIES = (2, 1)
FRAME = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
FRAME3 = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)]
VECTORS = ((1, 0, 0, 0), (0, 1, 0, 0), (2, 0, -1, 3))
COMM_PAIRS = ((FRAME[0], FRAME[0]), (FRAME[0], FRAME[1]), (FRAME[1], FRAME[1]), (FRAME[2], FRAME[3]),
              (FRAME[3], FRAME[0]))
RECIPROCAL_FIELDS = slice(0, 5)
ALGEBRA_FIELDS = slice(2, 6)
LOWEST, FIRST, TOP = 0, 1, 2
DEGREES = (0, 1, 2)
TWO_SOLUTIONS = slice(0, 2)
LOWEST_PICKS = {2: (0, 1, 2, 3, 4, 7), 1: (0, 1, 2, 3, 4, 5)}   # a basis over span{1, I4} and one product with I4
LEVEL_ONE_PICKS = (0, 15)
LADDER_VALUES = (0, -1)
FORM_LEFT, FORM_RIGHT = slice(0, 3), slice(2, 6)
ROTATION = mul(E[1], E[2], S)
BOOST = SIG[0]
TIME = UNIT[0]


def vdot4(a, b):
    return F(sum(ETA[m] * a[m] * b[m] for m in range(4)))


def degree(W):
    return max([sum(e) for c in W for e in c] + [0])


def _test_fields(s):
    """Fields of degree at most one with values in every map commuting with I4 (not only solutions)."""
    vals = general_values(s)
    out = [vals[0], vals[-1]]
    picks = [(1, 0), (2, 1), (3, 2), (4 % len(vals), 3), (5 % len(vals), 1)]
    for (iv, mu) in picks:
        out.append(fpmul(coord(mu), vals[iv]))
    out.append(fadd(fpmul(padd(coord(0), pscal(2, coord(3))), vals[1]), fpmul(coord(2), vals[2])))
    return out


def _energy_level_ok(s, n, picks, energy):
    """H C_t p = t energy C_t p and C_t p solves the equation, for t = +I4 and -I4; the other sign fails."""
    sols = solutions(s, n)
    ok = True
    for sgn in TUBE:
        for k, idx in enumerate(picks):
            num, q, pw = cayley(sols[idx], n, sgn)
            ok = ok and not fzero(num)
            ok = ok and fzero(rat_energy_defect(num, q, pw, scal(sgn * energy, I4)))
            ok = ok and all(not c for c in rat_grad(num, q, pw))
            if k == 0:
                ok = ok and not fzero(rat_energy_defect(num, q, pw, scal(-sgn * energy, I4)))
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


# ---------------------------------------------------------------------------------------------------------
# the two reflections and the reciprocal on fields
# ---------------------------------------------------------------------------------------------------------
TUBE_THEOREM = "synthesis.conformal-action-on-the-free-first-order-curvature-and-the-energy-levels-of-a-tube-point"
MINUS = -1


def alpha(c):
    """e0 c e0."""
    return mul(mul(E[0], c, S), E[0], S)


def theta_p(p):
    """p(-x)."""
    return clean({e: scal(MINUS ** (sum(e) + 1), c) for e, c in p.items()})


def pi_p(p):
    """e0 p(e0 x e0) e0 on a multivector-valued polynomial."""
    return clean({e: scal(MINUS ** (e[1] + e[2] + e[3]), alpha(c)) for e, c in p.items()})


def Theta(W):
    return [theta_p(c) for c in W]


def Pi(W):
    """(Pi W)(s_j) = e0 W(xbar)(e0 s_j e0) e0 = -e0 F_j(xbar) e0 at helicity two; e0 F(xbar) e0 at helicity one."""
    sgn = MINUS if len(W) == 3 else 1
    return [pscal(sgn, pi_p(c)) for c in W]


def hom(W, d):
    return [clean({e: c for e, c in comp.items() if sum(e) == d}) for comp in W]


def recip_num(num, n, pw):
    """R with K_2(num / q^pw) = R / (Q^(n + 2s) q^pw): the numbers 1/q(x^-1)^pw are conjugated by N, and the
    conjugate of q(x/Q) is -q(x)/Q."""
    s = 1 if len(num) == 1 else 2
    top = 2 * n + 2 * s
    out = [dict() for _ in num]
    for d in range(top + 1):
        part = hom(num, d)
        if not fzero(part):
            out = fadd(out, fpmul(ppow(QP, top - d), Nmap(part)))
    return fscal(MINUS ** pw, out), n + 2 * s, degree(num) <= top


def conj_num(z):
    return add(grade_part(z, 0), scal(-1, grade_part(z, 4)))


SAMPLE_VECTORS = FRAME + [(2, 0, -1, 3)]
SAMPLE_BIVECTORS = (mul(E[1], E[2], S), mul(E[1], E[0], S), add(mul(E[2], E[3], S), scal(2, mul(E[3], E[0], S))))
TABLE_FIELDS = slice(2, 6)
FRAME_BIVECTORS = [mul(E[i], E[j], S) for i in range(4) for j in range(i + 1, 4)]
FORM_VALUE_PICKS = (0, 3, -1)
FORM_PAIRS = (((1, 0, 0, 0), (0, 1, 0, 0)), ((0, 1, 0, 0), (0, 1, 0, 0)), ((0, 0, 1, 0), (0, 0, 0, 1)),
              ((1, 0, 0, 0), (1, 0, 0, 0)))
SPATIAL = ((0, 1, 0, 0), (0, 0, 0, 1))
SPATIAL_PLANES = ((1, 2), (2, 3), (1, 3))


def check_conjugation_table_of_the_two_reflections():
    """Theta: P_a, K_a -> -P_a, -K_a; D, M_B fixed; linear. Pi: P_a, K_a -> P_abar, K_abar; D fixed;
    M_B -> M_{e0 B e0}; antilinear. Both are involutions and commute with the map N of the reciprocal."""
    premise(TUBE_THEOREM)
    ok = True
    for s in HELICITIES:
        for W in _test_fields(s)[TABLE_FIELDS]:
            IW = fpmul(const(I4), W)
            ok = ok and fzero(fsub(Theta(Dil(W)), Dil(Theta(W)))) and fzero(fsub(Pi(Dil(W)), Dil(Pi(W))))
            ok = ok and fzero(fadd(Pi(IW), fpmul(const(I4), Pi(W)))) and not fzero(Pi(IW))
            ok = ok and fzero(fsub(Theta(IW), fpmul(const(I4), Theta(W))))
            ok = ok and fzero(fsub(Pi(Pi(W)), W)) and fzero(fsub(Theta(Theta(W)), W))
            ok = ok and fzero(fsub(Pi(Nmap(W)), Nmap(Pi(W)))) and fzero(fsub(Theta(Nmap(W)), Nmap(Theta(W))))
            for a in SAMPLE_VECTORS:
                ab = bar(a)
                ok = ok and fzero(fadd(Theta(P(a, W)), P(a, Theta(W))))
                ok = ok and fzero(fadd(Theta(K(a, W)), K(a, Theta(W))))
                ok = ok and fzero(fsub(Pi(P(a, W)), P(ab, Pi(W))))
                ok = ok and fzero(fsub(Pi(K(a, W)), K(ab, Pi(W))))
            for B in SAMPLE_BIVECTORS:
                ok = ok and fzero(fsub(Theta(Mrot(B, W)), Mrot(B, Theta(W))))
                ok = ok and fzero(fsub(Pi(Mrot(B, W)), Mrot(alpha(B), Pi(W))))
        # the count on the fifteen generators of the frame: how many each reflection commutes with
        W = fadd(*[fscal(i + 1, V) for i, V in enumerate(_test_fields(s))])      # a generic field of degree one
        gens = [lambda V, a=a: P(a, V) for a in FRAME] + [lambda V, a=a: K(a, V) for a in FRAME] + [Dil]
        gens += [lambda V, B=B: Mrot(B, V) for B in FRAME_BIVECTORS]
        for R, commuting, anticommuting in ((Theta, 7, 8), (Pi, 6, 9)):
            plus = sum(1 for X in gens if fzero(fsub(R(X(W)), X(R(W)))))
            minus = sum(1 for X in gens if fzero(fadd(R(X(W)), X(R(W)))))
            ok = ok and len(gens) == 15 and plus == commuting and minus == anticommuting
    GA.check("conjugation table of the two reflections on the fifteen generators, weights 3 and 2", ok)
    return ok


def check_reflections_exchange_the_two_tube_point_spaces_on_levels_zero_to_two():
    """Theta C_t p = (-1)^n C_{-t} p and Pi C_t p = C_{-t} Pi p as rational fields, n = 0, 1, 2."""
    premise(TUBE_THEOREM)
    real_dimension = {2: (10, 24, 42), 1: (6, 16, 30)}      # 2 (n + 1)(n + 2s + 1)
    exponent = {2: 5, 1: 3}                                 # 2w - 1
    picks = {0: ((0, 1), (3, -1)), 1: ((5, 1), (15, -1)), 2: ((0, 1),)}
    ok = True
    for s in HELICITIES:
        for n in DEGREES:
            sols = solutions(s, n)
            ok = ok and len(sols) == real_dimension[s][n]
            for idx, sgn in picks[n]:
                p = sols[idx]
                num, q, pw = cayley(p, n, sgn)
                num_m, q_m, pw_m = cayley(p, n, -sgn)
                ok = ok and pw == exponent[s] + n and pw == pw_m
                ok = ok and not psub(theta_p(q), q_m) and bool(psub(q, q_m))
                sign = (-1) ** n
                ok = ok and fzero(fsub(Theta(num), fscal(sign, num_m)))
                ok = ok and not fzero(fadd(Theta(num), fscal(sign, num_m)))
                num_p, q_p, pw_p = cayley(Pi(p), n, -sgn)
                ok = ok and pw == pw_p and not psub(pi_p(q), q_p)
                ok = ok and fzero(fsub(Pi(num), num_p)) and not fzero(num_p)
    GA.check("Theta C_t p = (-1)^n C_{-t} p and Pi C_t p = C_{-t} Pi p on levels 0, 1, 2", ok)
    return ok


def _reciprocal_ok(s, n, p, sgn, constant):
    num, q, pw = cayley(p, n, sgn)
    R, qpow, fits = recip_num(num, n, pw)
    num_s, q_s, pw_s = cayley(Pi(p), n, sgn)
    target = fpmul(ppow(QP, qpow), num_s)
    ok = fits and pw == pw_s and not psub(q, q_s) and qpow == n + 2 * s
    ok = ok and fzero(fsub(R, fscal(constant, target)))
    return ok and not fzero(fsub(R, fscal(-constant, target)))


def check_reciprocal_keeps_each_tube_point_space_on_the_lowest_level():
    """K_2 C_t v = c C_t Pi v with c = -1 at helicity two and +1 at helicity one, both signs of t. Both sides
    are antilinear in v, so a basis of the constants over span{1, I4} is enough: the first half of the real
    basis, whose second half is I4 times the first."""
    premise(TUBE_THEOREM)
    constant = {2: -1, 1: 1}
    basis_size = {2: 10, 1: 6}
    ok = True
    for s in HELICITIES:
        sols = solutions(s, LOWEST)
        half = basis_size[s] // 2
        ok = ok and len(sols) == basis_size[s]
        ok = ok and all(fzero(fsub(sols[half + i], fpmul(const(I4), sols[i]))) for i in range(half))
        for p in sols[:half]:
            for sgn in TUBE:
                ok = ok and _reciprocal_ok(s, LOWEST, p, sgn, constant[s])
    GA.check("K_2 C_t v = -C_t Pi v (helicity two), +C_t Pi v (helicity one) on the constants", ok)
    return ok


def check_reciprocal_on_level_one_samples():
    """The same identity on one field of level one at each helicity (the proof obtains the level by raising)."""
    premise(TUBE_THEOREM)
    constant = {2: -1, 1: 1}
    pick = {2: (15, 1), 1: (5, -1)}
    ok = True
    for s in HELICITIES:
        idx, sgn = pick[s]
        ok = ok and _reciprocal_ok(s, FIRST, solutions(s, FIRST)[idx], sgn, constant[s])
    GA.check("K_2 C_t p = -C_t Pi p (helicity two), +C_t Pi p (helicity one) on samples of level one", ok)
    return ok


def check_forms_under_the_reflections_and_the_compact_generators_on_the_lowest_level():
    """h0(Pi v, Pi u) is the conjugate of h0(v, u); the level-one formula -(1/4) h0(v, P_a K_bbar u) is carried
    to its conjugate; (P_a + K_a)/2 C_t v = -t C_t(M_{a^e0} v) for spatial a and is not zero; the maps of the
    constants that commute with I4 and the spatial rotations are the numbers."""
    premise(TUBE_THEOREM)
    ok = True
    for s in HELICITIES:
        vals = value_basis(s)
        for v in vals[FORM_LEFT]:
            for u in vals[FORM_RIGHT]:
                ok = ok and GA.is_zero(sub(h0(Pi(v), Pi(u)), conj_num(h0(v, u))))
                for a, b in FORM_PAIRS:
                    lhs = h0(Pi(v), P(bar(a), K(b, Pi(u))))
                    rhs = conj_num(h0(v, P(a, K(bar(b), u))))
                    ok = ok and GA.is_zero(sub(lhs, rhs))
        ok = ok and any(not GA.is_zero(grade_part(h0(v, u), 4)) for v in vals for u in vals)
        for sgn in TUBE:
            t = scal(sgn, I4)
            for v in [vals[i] for i in FORM_VALUE_PICKS]:
                num, q, pw = cayley(v, LOWEST, sgn)
                for a in SPATIAL:
                    B = wedge_vec(a, FRAME[LOWEST])
                    lhs = fscal(HALF, fadd(rat_apply(lambda W: P(a, W), lambda c: _vf_P(a, c), num, q, pw),
                                           rat_apply(lambda W: K(a, W), lambda c: _vf_K(a, c), num, q, pw)))
                    num_m, q_m, pw_m = cayley(Mrot(B, v), LOWEST, sgn)
                    ok = ok and fzero(fsub(lhs, fpmul(q, fpmul(const(scal(-1, t)), num_m))))
        moved = sum(1 for v in vals if not fzero(Mrot(wedge_vec(SPATIAL[LOWEST], FRAME[LOWEST]), v)))
        ok = ok and len(vals) == {2: 10, 1: 6}[s] and moved == {2: 10, 1: 4}[s]
        # commutant of I4 and the three spatial rotations on the constants
        exps = [Z4]
        rows = [flat(v, exps) for v in vals]
        nv = len(vals)
        ok = ok and GA.rank_of_vectors(rows) == nv

        def coords(W):
            r = flat(W, exps)
            cols = [[rows[j][i] for j in range(nv)] + [r[i]] for i in range(len(r))]
            ker = kernel(cols, nv + 1)
            return [-x / ker[0][nv] for x in ker[0][:nv]]

        ops = [lambda W: fpmul(const(I4), W)]
        for (i, j) in SPATIAL_PLANES:
            ops.append((lambda B: (lambda W: rho(const(B), W)))(mul(E[i], E[j], S)))
        mats = [[coords(op(v)) for v in vals] for op in ops]
        eqs = []
        for m in mats:
            for i in range(nv):
                for j in range(nv):
                    row = [F(0)] * (nv * nv)
                    for k in range(nv):
                        row[i * nv + k] += m[j][k]
                        row[k * nv + j] -= m[k][i]
                    eqs.append(row)
        ok = ok and len(eqs) == 4 * nv * nv and len(kernel(eqs, nv * nv)) == 2
    GA.check("forms under Pi, the compact generators on the lowest level, and the commutant of the rotations", ok)
    return ok
